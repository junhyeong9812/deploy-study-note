# ⑤ 방문 추적 — 조사한 사실 (11-25, 읽기만)

기준: front `feat/study-quiz-progress`(작업 트리, 다른 워커 사용 중) · backend 같은 브랜치 · observe `feat/resource-metrics` · admin `feat/resource-metrics`. 서버 · `.env` · 엣지 설정은 보지 않았다.

## 로드맵이 정해 둔 것
- `NEXT.md:18` — 방문 기록은 관측 서버(PostgreSQL)가 모으고, 통로는 Redis Stream 의 **새 스트림**, "그때 Redis 디스크 저장을 켠다", 보관 90일.
- `NEXT.md:31` — ⑤ = "Redis Stream → 관측 서버(90일), 푸터 고지", 의존 ②(적용됨).
- 자원 지표 명세 `2026-11-24/resource-metrics/requirement-spec.md:108` — Redis 디스크 저장 켜기는 ⑤ 에서 정한다.
- 무엇을 방문으로 세는지, 방문자를 어떻게 가르는지, IP 를 남기는지는 **어디에도 정해져 있지 않다.**

## front (요청이 지나는 길)
- 길: 엣지(TLS) → front nginx → 앱(두 자리). nginx 는 `X-Forwarded-For` 를 덧붙여 넘긴다(`deploy/nginx/nginx.conf:28`). 엣지가 진짜 방문자 주소를 그 헤더 맨 앞에 넣는지는 **확인하지 못했다**(엣지 설정은 읽지 않는 곳).
- `middleware` 가 없다. 화면은 서버 컴포넌트 셋 — 첫 화면(`src/app/page.tsx:9`) · 주제(`src/app/wiki/[...slug]/page.tsx:13`) · 검색(`src/app/search/page.tsx:15`) — 이고 각자 요청 번호를 만들어 backend 를 부른다. 이 화면들은 지금 요청 헤더 · 쿠키를 읽지 않는다(`headers()` · `cookies()` 사용 0건).
- Redis 로 보내는 부품이 이미 있다: `src/shared/lib/logger.ts` — `ioredis`, 스트림 `logs`, `MAXLEN ~ 10000`, 300ms 제한, 실패하면 30초 쉼, 예외는 전부 삼킨다("로그가 요청을 인질로 잡지 않는다"). 주소는 `LOG_REDIS_URL`(`docker-compose.yml:8`).
- 지금 로그에 남는 것은 "backend 경로 · 걸린 시간"뿐이다(`backend.ts:40`) — 어느 화면을 누가 봤는지는 없다. 화면 하나에 로그가 2~3줄이라 로그로 방문 수를 세면 부풀려진다.
- **푸터가 없다**(`src/app/layout.tsx` 는 `<body>{children}</body>` 뿐, 푸터 낱말 0건). 푸터는 ⑩ 의 task 05 가 처음 만든다(⑩ 명세 46 · 156 · 164줄 — "공부 기록(쓴 답 포함) · 대화 이력을 저장합니다 + 내 기록 지우기").
- Next 15.5 · React 19(`package.json:13-14`). 화면 사이 이동은 클라이언트 이동이라 서버 컴포넌트의 실행 횟수와 사람이 본 횟수가 같지 않다(링크 미리 받기가 서버를 부른다 — 일반 지식, 이 저장소에서 재 보지 않음).

## backend
- Redis 는 `.158` 의 `backend-redis`, **디스크 저장 꺼짐**(`docker-compose.yml:84` — `--appendonly no --save ""`, 주석 "로그 큐 — 영속 불필요"). LAN 에 열려 있어 다른 서버가 XADD 한다(`:86`).
- 같은 Redis 에 대화 이력(7일)도 있다 — 지금도 Redis 가 다시 뜨면 사라진다.
- `RequestLog.kt:36-42` — 스트림 `logs`, `MAXLEN 10000`, 실패 무해.

## observe (수집 · 보관의 기존 꼴)
- 스트림마다 수집기 하나: 로그(`collect/LogCollector.kt` · `RedisLogStreamSource.kt`, 스트림 `logs` · 그룹 `observe` — `application.yml:15-16`), 지표(`metric/MetricCollector.kt` · `RedisMetricStreamSource.kt`, 스트림 `metrics` — `application.yml:26-27`). 소비자 그룹 · 미확인분 다시 읽기 · 저장 뒤 ack.
- 표는 첫 사용 때 `CREATE TABLE IF NOT EXISTS`(`log/LogStore.kt:51`), 보관은 하루 한 번(`ObserveSchedule.kt:123` — 03:40 KST)에 `DELETE … WHERE … < ?`(`LogStore.kt:105`).
- 90일 보관의 선례: 로그인 시도 기록(`application.yml:24` — `OBSERVE_AUTH_RETENTION:90d`, `auth/AuthAttemptStore.kt`).
- 조회는 `X-Observe-Secret` 헤더로 지킨다(`api/LogController.kt:28-35`).
- 관측 서버 DB 연결은 ④ 에서 자리당 21개로 늘었다 — 수집기를 하나 더하면 다시 세어야 한다.

## admin
- 화면은 `src/app/<이름>/page.tsx` + `src/features/<이름>/{lib,server,ui}`(deploys · logs · status · resources · login-attempts). 관측 서버를 서버 쪽에서만 부른다. 화면 목록을 고정하는 테스트가 있다(`protected-routes.test.ts` · `screen-data-entries.test.ts`) — 화면을 더하면 함께 바뀐다.
- 그래프는 ④ 에서 만든 `ResourceGraph.tsx`(클라이언트 스크립트 없음)가 있다.

## ⑩ 과 겹치는 곳
- ⑩ 의 쿠키 `study_visitor` 는 **첫 답을 낼 때만** 발급된다(명세 §11.2) — 읽기만 하는 방문자 대부분은 이 쿠키가 없다. 방문 추적의 식별로 쓰면 퀴즈를 푼 사람만 구분된다.
- `study_visitor` 는 `HttpOnly` 이고 서버에는 해시만 있다 — 방문 기록에 그 해시를 실으면 "공부 기록(쓴 답)"과 "어느 글을 언제 봤는지"가 한 사람으로 묶인다. 그러면 ⑩ 의 "내 기록 지우기"가 관측 서버의 방문 기록까지 지워야 말이 맞는다(지금은 backend 의 DB 와 Redis 만 지운다).
- 푸터 파일은 ⑩ task 05 가 만든다 — ⑤ 는 거기에 문장 하나를 더한다(같은 파일).

## 지금 묶여 있는 저장소
- observe · admin: ④ 의 브랜치가 병합 전(로컬). ⑤ 는 그 위에 쌓거나 병합 뒤에 시작해야 한다.
- front · backend: ⑩ 이 진행 중(front 는 task 04 · 05 가 레이아웃 · 푸터를 만진다).
