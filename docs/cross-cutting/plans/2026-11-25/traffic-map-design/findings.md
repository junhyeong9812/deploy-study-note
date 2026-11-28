# ⑬ 통신 지도 · 요청 추적 — 조사 (11-25, L0 · 읽기만)

저장소 경로는 `study-note-deploy-system-<이름>/` 를 줄여 `<이름>/` 로 적는다. 서버에는 접속하지 않았다 — 서버에서만 알 수 있는 것은 "미확인"으로 적었다.

## 0. 이미 정해진 것 (NEXT.md 39행 — 사용자 결정 11-24)

- 요청 단위의 수치는 **각 서비스 앞단 nginx 의 접속 기록**에서 낸다.
- nginx 를 거치지 않는 연결(Redis · DB · 검색 엔진)은 **연결 수준**으로 본다.
- **몇 초마다 자동 갱신** — 이 화면에 한해 브라우저 스크립트를 쓴다.
- 바깥 유입은 **합계만**, 접속 주소는 다루지 않는다.
- "외부 api 도 a→b→c 를 통과 중이면 그 요청이 어디까지 진행됐고 돌아가는지 추적".
- 수집 길은 ④ 와 같다: agent → 스트림 → 관측 서버 → 어드민.
- 착수 때 정하기로 한 것: 호출한 쪽을 가리는 방법 · 요청 ID 가 모든 구간에 전달되는지 · span 구분 · 접속 기록의 보관 기간과 양 · 어드민 nginx 는 접속 기록이 꺼져 있음.

## 1. 지금 있는 재료

### 1.1 요청 ID — 어디서 만들고 어디서 끊기나

| 구간 | 전달 | 근거 |
|---|---|---|
| 브라우저 → front | front 가 진입에서 만든다(`req-` + 12자) | `front/src/shared/api/backend.ts:7-9` |
| front → backend (문서 · 트리 · 검색) | 머리글 `X-Request-Id` | `front/src/shared/api/backend.ts:22-23`, backend 는 받아 검증 후 그대로 씀(`backend/.../content/api/ContentController.kt:21-23`) |
| front → backend (**채팅**) | **싣지 않는다** — 프록시가 `Content-Type` · `Accept` · `cookie` 만 넘긴다. backend 가 새 ID 를 만든다 | `front/src/app/api/chat/route.ts:8-18`, `backend/.../chat/api/ChatController.kt:66` |
| backend → llm | 머리글이 아니라 **본문의 `request_id`** | `backend/.../shared/infra/LlmClient.kt:28`, `LlmChatStreamClient.kt:80`, 받는 쪽 `llm/wrapper/src/app/api.py:43` |
| backend → Claude 통로 | 머리글 `X-Request-Id` | `backend/.../shared/infra/ClaudeBridgeClient.kt:32` |
| 어드민 nginx → 어드민 앱 | nginx 가 `$request_id` 를 만들어 넘긴다 | `admin/deploy/nginx/nginx.conf:59` |
| alert | 요청 ID 를 다루는 코드가 없다(소스 검색 0건) | — |

정리: **채팅은 front 구간과 backend 구간의 ID 가 다르고**(가장 오래 걸리고 가장 많은 서비스를 거치는 요청이 끊겨 있다), **llm 의 nginx 는 요청 ID 를 볼 수 없다**(본문에 있어서). 접속 기록으로 요청을 이으려면 이 둘을 먼저 고쳐야 한다.

### 1.2 nginx 접속 기록

- front · backend · llm · alert · observe 의 nginx 설정에는 `log_format` 도 `access_log` 도 없다(예: `backend/deploy/nginx/nginx.conf` 전문 37줄). → 이미지의 기본값으로 돈다. **추측**: 공식 nginx 이미지는 기본 형식(접속 주소 · 시각 · 요청 줄 · 상태 · 크기 · 리퍼러 · 브라우저)으로 표준 출력에 쓴다 — 접속 주소는 들어 있고 요청 ID · 걸린 시간 · 뒤쪽 응답 시간은 없다. 서버의 실제 설정은 미확인.
- 어드민만 `access_log off`(`admin/deploy/nginx/nginx.conf:39` — "접속 IP 는 관측 서버의 로그인 시도 기록에만 남긴다").
- 어느 compose 에도 로그 크기 제한(`logging:`)이 없다(검색 0건 — NEXT 20행이 이미 적어 둔 것).
- nginx 는 호출한 쪽에 대해 `X-Forwarded-For` 만 넘긴다(각 설정 28~31행). **호출한 서비스가 누구인지는 어디에도 없다** — `.9` 한 대에 front · 어드민 · 알림 · 배포 마스터가 함께 있어 주소로는 가를 수 없다.
- 엣지(오라클)의 nginx 설정은 이 트리에 없다(문서에만 언급). 엣지 → 집 구간은 저장소만으로는 볼 수 없다.

### 1.3 로그 저장과 어드민의 로그 추적 — 요청 하나의 길은 이미 얼마나 보이나

- 관측 서버는 로그 한 줄을 `level · service · request_id · message` 로 나눠 `log_entry` 에 저장하고 요청 ID 색인이 있다(`observe/.../log/LogEntry.kt:23-29`, `LogStore.kt:51-62`).
- 어드민의 로그 추적은 고른 로그에 요청 ID 가 있으면 그 ID 로 연관 로그를 묶는다(`admin/src/features/log-trace/lib/log-trace-view.ts:208-214`).
- 즉 **"한 요청이 어느 서비스들에서 무슨 로그를 남겼나"는 지금도 보인다.** 없는 것: 구간(누가 누구를 불렀나) · 구간별 걸린 시간 — 지금은 메시지 글 안에만 있다(`front/src/shared/api/backend.ts:41` 의 `… ok 123ms`, `llm/wrapper/src/app/api.py:43`) · 채팅 요청의 front 쪽(1.1) · 진행 중인지 끝났는지.

### 1.4 ④ 의 지표 길 — 다시 쓸 수 있는 것

- 지표 스트림의 항목에는 `kind` 칸이 있고, 관측 서버는 `resource` 가 아닌 종류를 **세고 넘긴다**(`observe/.../metric/MetricEntry.kt:169`, `MetricCollector.kt:117-128`, 헬스의 `skipped_other_kind` — `MetricHealth.kt:116`). 새 종류(예: `traffic`)를 같은 스트림에 얹을 자리가 이미 있다. 단, 지금 배포된(또는 곧 배포될) 관측 서버는 그 종류를 버리므로 **관측 서버를 먼저 올린 뒤 agent 를 올려야** 한다.
- 저장 표(`metric_sample` · `metric_container` · `metric_gpu`)는 자원 전용 열이다(`MetricStore.kt:151-209`). 구간 수치에는 새 표가 필요하다. 5분 묶음 표(`metric_rollup` — 서버 · 범위 · 이름 · 묶음 시각 · 값 이름, `MetricStore.kt:224-233`)는 꼴이 일반적이라 다시 쓸 수 있어 보인다(**추측** — 묶음 계산 코드가 자원 값에 묶여 있는지는 읽지 않았다).
- agent 의 Docker 호출에는 **컨테이너 로그를 읽는 함수가 없다**(`ci-cd/internal/agent/docker_api.go` 의 함수: 목록 · 조회 · 통계 · exec 뿐). 접속 기록을 agent 가 읽으려면 로그 읽기를 더해야 한다.
- ④ 가 재는 컨테이너 값은 CPU · 메모리 · 재시작 · 상태뿐이다(`MetricEntry.kt:48-54`). 컨테이너별 네트워크 양은 없다 — "연결 수준"의 재료로 바로 쓸 것은 서버 전체의 송수신량뿐이다(`MetricEntry.kt:40-41`).

### 1.5 어드민 화면의 관례

- 브라우저 스크립트로 도는 조각은 로그인 폼과 로그아웃 단추 둘뿐이다(`"use client"` 검색: `features/auth/ui/LoginForm.tsx` · `LogoutButton.tsx`). 나머지는 서버에서 그리고, 서버 자원 화면은 `<meta refresh>` 로 30초마다 다시 받는다.
- 어드민의 소스와 nginx 설정에서 `Content-Security-Policy` 설정은 찾지 못했다(검색 범위: `src/` · `next.config.mjs` · `deploy/nginx/nginx.conf`). 스크립트를 막는 정책이 다른 곳에 있는지는 미확인.

## 2. 없는 재료 — 구간별 수치를 내려면

1. **받는 쪽 접속 기록의 형식**: 요청 ID · 호출한 서비스 · 경로(쿼리 제외) · 상태 · 걸린 시간 · 뒤쪽 응답 시간 · 활성 자리(blue/green). **접속 주소와 쿼리 문자열은 넣지 않는다**(쿼리에는 검색어가 들어간다 — `front` 의 검색 · 추천 경로).
2. **호출한 쪽을 가리는 머리글**: 서비스가 다른 서비스를 부를 때 자기 이름을 싣는다. 받는 쪽 nginx 가 그 값을 기록한다. 바깥에서 온 요청은 값이 없으므로 "바깥"으로 센다(엣지가 그 머리글을 지우거나, 받는 쪽이 아는 이름만 인정해야 속일 수 없다).
3. **요청 ID 의 전 구간 전달**: 채팅 프록시가 ID 를 만들고 싣기 · backend → llm 을 머리글로도 싣기(본문은 그대로 두고) · nginx 가 ID 가 없는 요청에 `$request_id` 를 붙이기.
4. **끝나기 전의 요청**: nginx 접속 기록은 응답이 끝날 때 한 줄이 찍힌다. 채팅 스트림은 최대 180초다(`front/src/app/api/chat/route.ts:17`). "어디까지 진행됐나"를 **진행 중에** 보려면 접속 기록만으로는 안 되고, 각 서비스가 요청을 받은 순간의 로그(시작 줄)를 남겨야 한다.
5. **nginx 를 거치지 않는 호출**: backend → 검색 엔진 · Redis · 임베딩(`backend/docker-compose.yml:63-98` — 내부 전용), 네 서비스 → `.158` 의 Redis(로그 · 지표 스트림), 관측 서버 → PostgreSQL, ⑩ 이후 backend → PostgreSQL. 요청 단위 기록이 없다.
6. **수치를 읽어 나를 것**: agent 의 컨테이너 로그 읽기(1.4) — 다시 시작 뒤 어디서부터 읽을지, 같은 줄을 두 번 세지 않는 법, 줄이 몰릴 때의 상한이 필요하다.

## 3. 겹치는 다른 작업

- **⑤ 방문 추적**: 재료가 같다(front 앞단의 접속 기록). ⑤ 는 "누가 무엇을 봤나"(90일 · 푸터 고지), ⑬ 은 "서비스 사이에 얼마나 오갔나". 접속 기록 형식과 읽어 나르는 길을 한 번만 만들고 둘이 나눠 쓰는 것이 맞다 — 형식을 ⑬ 에서 정할 때 ⑤ 가 필요한 칸(경로)을 함께 본다. 접속 주소를 다루지 않는다는 ⑬ 의 결정이 ⑤ 에도 적용되는지는 ⑤ 에서 다시 묻는다.
- **⑨ 로그 기반 알림**(오류 급증 · 로그가 안 들어옴): 구간별 오류율이 생기면 "오류 급증"의 재료가 하나 더 생긴다. ⑨ 의 기준은 며칠치 분포를 본 뒤 정하기로 했으므로 ⑬ 이 먼저 수치를 쌓는 것은 도움이 된다.
- **④ 자원 지표**: 같은 스트림 · 같은 agent · 같은 관측 서버 모듈을 만진다. ④ 가 세 저장소에서 아직 병합되지 않았다 — ⑬ 의 구현은 ④ 병합 뒤라야 한다.
- **⑩ 퀴즈**: front 의 채팅 프록시(`chat/route.ts`)를 ⑩ 이 쿠키 전달 때문에 고친다(⑩ 명세 11.1). ⑬ 의 "채팅 프록시가 요청 ID 를 싣는다"와 같은 파일이다.
- **⑫ 문제 분석**: 요청 추적 화면은 ⑫ 의 "근거 모아 보이기"가 가리킬 근거가 된다.

## 4. 확인하지 못한 것

- 서버에서 nginx 가 실제로 무엇을 어디에 쓰고 있는가(기본값이라는 것은 추측).
- 하루 요청 수 — 보관 양의 계산에 필요하다(헬스 확인 요청이 대부분일 가능성: compose 의 헬스 확인 · 알림 서버의 감시 · agent 의 자리 확인).
- 엣지 nginx 의 설정과 엣지에서 요청 ID · 호출자 머리글을 다루는 법.
- 묶음 계산 코드를 구간 수치에 다시 쓸 수 있는지.
- 어드민에 스크립트를 막는 정책이 있는지.
