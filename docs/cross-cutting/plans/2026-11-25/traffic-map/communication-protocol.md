# 통신 규약 v1 — 요청 ID · 호출자 · 접속 기록 · 스트림 항목 (T1, 11-25 초안 · 리뷰 반영 1차)

⑬ 통신 지도 · 요청 추적의 뒤 조각들(T2 요청 ID · T4 접속 기록 · T5 에이전트 · T6 관측 서버 · T8 지도 · T9 내부 연결 · T11 엣지)이 따로 구현해도 맞물리게 하는 계약이다. 정본 명세는 같은 폴더의 `requirement-spec.md`이고, 이 문서는 그 명세가 "규약 문서(T1)"로 넘긴 칸을 정한다. 명세와 다르면 명세가 앞선다.

근거는 각 저장소의 `main`(front `e138dec` · backend `bfa52be` · llm `b8826a9` · alert `db71f95` · observe `b9a7635` · admin `018e8a6` · ci-cd `5314245`)에서 읽었다. 위치는 `저장소:경로:줄`로 적고, Kotlin 의 소스 뿌리(`src/main/kotlin/` 아래 패키지 경로 + `<서비스>/`)는 `…/`로 줄인다. 퀴즈 브랜치(front · backend 의 `feat/study-quiz-progress`)가 바꾼 것은 따로 표시했다. nginx 문서 · 공식 이미지의 일반 지식으로 적은 것은 "(외부 지식)", 서버에서만 알 수 있는 것은 "(서버 미확인)"이다. 11-25 듀얼 리뷰(D1~D15)의 판정을 반영했다.

## 0. 결론 한눈에

| 항목 | 정한 것 |
|---|---|
| 요청 ID | 머리글 `X-Request-Id`는 늘 **추적의 ID**다. 꼴 `^[A-Za-z0-9_-]{1,64}$`. 사설 대역에서 온 꼴 맞는 값만 받고, 아니면 처음 받은 쪽이 16진수 32자로 만든다. 본문의 `request_id`(배포 · sync)는 **일의 ID**로 따로 두고 머리글로 올리지 않는다 |
| 호출자 머리글 | `X-Caller-Service`. 값 `front` `backend` `llm-wrapper` `alert` `observe` `admin` `ci-master` `ci-agent`. 기록하는 값에는 `edge` · `outside`가 더 있다. 인증에 쓰지 않는다 |
| 접속 기록 | 한 줄 JSON. nginx 는 14칸, ci-cd 앱은 15칸(`loopback` — 연결이 루프백에서 왔는가, 참 · 거짓. nginx 줄에는 없고 ci-cd 줄에는 반드시 있는 칸). 쓰는 곳은 **nginx 여섯**(front · backend · llm · alert · observe · admin)과 **ci-cd 앱 둘**(마스터 · 에이전트 — nginx 가 없어 앱이 같은 줄을 직접 쓴다). 경로는 요청 대상의 첫 `?` 앞 1024자까지. 주소 · 쿼리 · 리퍼러 · User-Agent · 쿠키 · 인증 머리글은 싣지 않는다 |
| 스트림 | **따로의 스트림 `traffic`**(`MAXLEN ~ 5000`). 항목 하나 = 에이전트가 읽은 범위 하나(30초쯤마다). 구간 묶음은 줄의 `ts`로 30초 칸에 나눠 싣고 관측 서버가 칸에 더한다. 요청별 줄은 약 90줄(32KB 가 먼저 걸린다) + 버린 수. 멱등 열쇠 `(server, generation, seq)` |
| 읽은 자리 | 에이전트는 **먼저 적고 보낸다**: 순번 · 범위를 파일에 적고 → 보내고 → 보냈음을 적는다. 죽었다 살아나면 같은 범위를 같은 순번으로 다시 보낸다. 줄을 잃는 것은 도커가 그 줄을 더는 갖고 있지 않을 때뿐이고, 그때는 `missing`에 이유를 적는다 — 되짚어 추측하지 않는다 |

## 1. 요청 ID

### 1.1 지금 만드는 꼴과 받는 규칙 (조사)

ID 를 만드는 곳이 여섯이고 받는 규칙이 넷이다. 표는 만드는 쪽의 꼴과 근거다.

| 만드는 곳 | 꼴 | 예 | 근거 |
|---|---|---|---|
| front | `req-` + 16진수 12자 | `req-3f9a0c1b2d4e` | `front:src/shared/api/backend.ts:7-9` |
| backend | `req-` + UUID 앞 12자(9번째가 `-`) | `req-3f9a0c1b-2d4` | `backend:…/shared/infra/RequestLog.kt:19` |
| ci-cd | `req-` + 나노초 16진수 | `req-187a…` | `ci-cd:internal/shared/logger.go:80-82` |
| admin nginx | `$request_id` 16진수 32자 | — | `admin:deploy/nginx/nginx.conf:59` |
| admin 로그인 | 받은 값이 `^[A-Za-z0-9-]{1,64}$`가 아니면 UUID 36자 | — | `admin:src/app/api/auth/login/route.ts:34` |
| GitHub 배포 | `gh-<run_id>-<attempt>` | — | 각 저장소 `.github/workflows/deploy.yml:17` |
| 고정 낱말 | `health` · `metrics` | — | `llm:wrapper/src/app/api.py:191`, `ci-cd:internal/agent/resource_metrics.go:150,159,172` |

받는 규칙은 backend · ci-cd · front 배포 중계가 `^[A-Za-z0-9_-]{1,64}$`(`backend:…/shared/infra/RequestLog.kt:22-24`, `ci-cd:internal/shared/logger.go:85-97`, `front:src/features/deploy/lib/relay.ts:37`), admin 로그인이 밑줄을 뺀 `^[A-Za-z0-9-]{1,64}$`, llm 이 길이 1~64 만(`llm:wrapper/src/app/api.py:25,71` — 글자 검사 없음), observe 가 점을 더한 `^[A-Za-z0-9_.-]{1,80}$`(`observe:…/log/LogEntry.kt:38`, `…/api/LogController.kt:152`)다.

### 1.2 규약 — 추적의 ID 와 일의 ID

요청 하나에는 ID 가 둘 있을 수 있다. 추적의 ID 는 그 요청이 거친 길을 잇는 값이고, 일의 ID 는 배포 · sync 처럼 같은 일을 두 번 하지 않게 하는 멱등 열쇠다. 둘은 만드는 사람과 믿을 수 있는 정도가 달라서 섞지 않는다. 일의 ID 는 바깥(GitHub)이 정하고, 그 바깥을 중계하는 front 는 비밀값을 검증하지 않는다(`front:src/features/deploy/lib/relay.ts:9`). 일의 ID 를 추적의 ID 로 올리면 바깥이 고른 값이 사설 구간의 추적에 들어온다.

- **꼴**: `^[A-Za-z0-9_-]{1,64}$`. 위 표의 꼴이 모두 들어가고, 로그 한 줄의 구분자 `:`가 들어갈 수 없다(로그 형식 `<요청ID>:<서비스>:<내용>` — `observe:…/log/LogEntry.kt:31-38`). observe 의 더 넓은 꼴은 이 꼴을 포함하므로 그대로 둔다. admin 로그인의 꼴은 밑줄을 받도록 넓힌다(T2).
- **머리글 `X-Request-Id` = 추적의 ID**: 요청을 처음 받는 쪽(nginx, ci-cd 는 앱)이 1.3 의 규칙으로 정한다. 받은 값을 쓰지 못하면 16진수 32자를 만든다(nginx 는 `$request_id`, ci-cd 앱은 같은 꼴의 난수). 머리글 이름은 대소문자 무관으로 읽는다.
- **앱의 의무**: 들어온 `X-Request-Id`를 그 요청의 로그에 쓰고(새로 만들지 않는다), 다른 서비스를 부를 때 같은 값을 `X-Request-Id`로 싣는다. llm 은 머리글을 추적의 ID 로 쓴다. backend 가 본문에 싣는 `request_id`(`backend:…/shared/infra/LlmClient.kt:28`)는 호환을 위해 그대로 두고, 머리글과 다르면 머리글을 쓰고 경고 한 줄을 남긴다(경고는 llm 서버의 로그에만 — 스트림으로 보내지 않는다: 11-29 T2 에서 경고의 전송이 응답을 늦추는 것이 실측돼 정함). **들어온 요청 없이 스스로 시작하는 호출**(alert 의 감시 · 자리 확인, observe 가 알림 서버로 보내는 호출)은 호출마다 16진수 소문자 32자를 새로 만들어 싣는다(nginx 의 `$request_id` 와 같은 꼴 — 다음 바퀴에 같은 일을 다시 보낼 때도 새 값). **바깥 서비스**(웹훅 · 메일 · Ollama · GitHub)를 부를 때는 싣지 않는다.
- **본문 `request_id` = 일의 ID**: 배포 접수(`ci-cd:internal/master/master.go:117`)와 sync(`backend:…/sync/api/SyncController.kt:29`)는 본문 값을 멱등 열쇠로 쓴다. 중계(front)는 본문을 그대로 넘기고 머리글로 올리지 않는다. 대신 두 ID 를 잇는 로그 한 줄을 추적의 ID 로 남긴다: `<추적 ID>:front:deploy relay job=<본문 request_id> -> <상태>`(sync 는 `sync relay job=…`). 본문 `request_id`는 바깥이 고른 글자이므로 1.2 의 꼴(`^[A-Za-z0-9_-]{1,64}$`)에 맞을 때만 그대로 적고, 아니면 `job=invalid`로 적는다. 추적 화면은 `job=` 낱말로 일의 ID 를 찾는다.
- **들어온 요청 없이 시작되는 호출**: 배포의 진행(마스터 → 에이전트) · 예약 작업 · 감시의 주기 호출처럼 받은 요청 없이 시작되는 호출은 부르는 쪽이 새 추적 ID 를 만들어 싣는다. 그 일의 ID 가 있으면 위와 같은 꼴의 잇는 줄(`<추적 ID>:<서비스>:<내용> job=<일의 ID>`)을 남긴다. 접수 요청의 추적 ID 를 뒤쪽 호출까지 끌고 가지 않는다 — 접수는 202 로 끝난 요청이다. 그래서 추적 화면에서 배포 하나를 따라가려면 추적의 ID 가 아니라 일의 ID 로 로그를 찾는다(`job=` 줄과, 일의 ID 로 쓰인 마스터 · 에이전트의 기존 로그 — `ci-cd:internal/master/master.go:161,221`).
- **응답에 돌려준다**: 처음 받는 쪽이 `X-Request-Id: <추적의 ID>`를 응답 머리글로 낸다. 지금은 어느 서비스도 내지 않는다(검색 응답 본문에만 있다 — `backend:…/search/api/SearchController.kt:56`). 브라우저 개발자 도구와 운영자가 이 값으로 추적 화면을 연다.

### 1.3 바깥에서 온 ID — 사설 대역의 값만 받는다

처음 받는 쪽은 연결 주소가 사설 대역 · 루프백(IPv4 와 IPv6 — 3.3 의 `geo`)일 때만 들어온 ID 를 꼴 검사 뒤 받는다. 그 밖(인터넷 · 엣지)에서 온 연결의 `X-Request-Id`는 버리고 새로 만든다. 주소는 이 판정에만 쓰고 기록하지 않는다.

판정에 쓰는 주소는 **nginx 가 본 연결 주소**다. 도커의 포트 중계가 주소를 바꾸면(외부 지식 — 예: IPv6 로 들어온 연결을 IPv4 컨테이너로 넘기는 중계) 연결은 브리지 게이트웨이 주소(사설)로 보인다. front · llm 의 nginx 는 모든 인터페이스에 게시돼 있어(`front:docker-compose.yml:39`, `llm:docker-compose.yml:71-72`), 서버에 바깥에서 닿는 IPv6 가 있으면 인터넷 방문자가 사설로 판정될 수 있다(11-25 리뷰 실행). 지금 여섯 nginx 는 IPv4 로만 듣으므로(`listen <포트>;`) 3.3 의 IPv6 줄은 아직 걸리지 않는다. 서버에서 확인할 것은 6절에 있다.

까닭은 위조된 ID 로 남의 요청에 로그를 섞는 위험이다. ID 를 응답 머리글로 돌려주므로 방문자는 자기 요청의 ID 를 안다. 바깥의 값을 받으면 누구든 그 ID 를 붙여 요청을 보내 다른 사람의 추적 화면에 줄을 끼워 넣을 수 있다. 바깥 값을 받아서 얻는 것은 엣지가 만든 ID 와의 연속뿐인데, 엣지의 nginx 가 지금 방문자의 값을 어떻게 다루는지 모른다(6절). 그래서 T4 에서는 엣지에서 온 값도 버리고, T11 에서 엣지가 방문자의 값을 버리고 항상 새로 만든다는 것을 확인한 뒤에 엣지 값을 받는 줄을 켠다(6절의 순서).

nginx 에 `set_real_ip_from` · `real_ip_header`를 두지 않는다(불변식). 두면 `$remote_addr`가 머리글의 값으로 바뀌어 사설 대역 판정을 바깥이 정하게 된다. 지금 여섯 nginx 에는 없다.

### 1.4 지금 끊기는 곳 (T2 · T4 가 고칠 목록)

표의 위치는 고칠 줄이다. "퀴즈 브랜치"는 병합 전 `feat/study-quiz-progress`의 같은 파일이다.

| # | 구간 | 지금 | 위치 |
|---|---|---|---|
| 1 | 브라우저 → front 앱 | 앱이 들어온 ID 를 읽지 않고 backend 를 부를 때마다 새로 만든다 | `front:src/app/page.tsx:9`, `src/app/wiki/[...slug]/page.tsx:13`, `src/app/tree/page.tsx:9`, `src/app/search/page.tsx:15`, `src/app/api/doc/route.ts:13`, `src/app/api/suggest/route.ts:12`, 퀴즈 브랜치 `src/shared/api/backendRelay.ts:19-20` |
| 2 | front → backend 채팅 | ID 를 싣지 않는다 — backend 가 새로 만든다 | `front:src/app/api/chat/route.ts:10-14`(퀴즈 브랜치 11-15), `src/app/api/chat/history/route.ts:9`, `src/app/api/chat/escalate/route.ts:8-9` |
| 3 | front → master · backend 중계 | 머리글에 중계가 새로 만든 ID, 받는 쪽은 본문의 일의 ID 로 로그를 쓴다 — 두 ID 를 잇는 줄이 없다 | `front:src/features/deploy/lib/relay.ts:12,24,45`, `src/features/sync/lib/relay.ts:12,24` |
| 4 | front → alert 중계 | ID 를 싣지 않는다(사건 접수 · 헬스 중계) | `front:src/features/ops/lib/alertRelay.ts:15,25,35-37` |
| 5 | backend → llm | 본문 `request_id`만, 머리글 없음 — llm 의 nginx 가 ID 를 못 본다 | `backend:…/shared/infra/LlmClient.kt:26-28`, `…/shared/infra/LlmChatStreamClient.kt:79-86` |
| 6 | backend 처리 못 한 예외 | 들어온 ID 를 버리고 새로 만들어 로그를 남긴다 | `backend:…/shared/api/GlobalErrorHandler.kt:28` |
| 7 | admin → observe · alert · master · backend | ID 를 싣지 않는다 | `admin:src/shared/lib/upstream-fetch.ts:43-49`, `src/features/resources/lib/resource-metrics-client.ts:249`, `src/features/auth/lib/observe-client.ts:69-71`, `src/features/auth/lib/alert-client.ts:34-36` |
| 8 | master · agent → alert, observe → alert | ID 를 싣지 않는다 | `ci-cd:internal/shared/alert.go:35-41`, `observe:…/threshold/AlertSender.kt:48` |
| 9 | master → agent 배포 | 본문에만 싣는다(git 조회 중계는 머리글로 싣는다 — `git_relay.go:79`) | `ci-cd:internal/master/master.go:287-292` |
| 10 | ci-cd 가 받는 ID | 주소와 상관없이 꼴만 보고 받는다 | `ci-cd:internal/shared/logger.go:85-97`, `internal/master/git_relay.go:72` |
| 11 | 응답 머리글 | 어느 nginx · 앱도 ID 를 돌려주지 않는다 | 여섯 nginx 설정 · ci-cd 앱 |

backend → 임베딩 · 검색 엔진 · Redis 와 Claude 통로는 nginx 를 거치지 않는다. 통로에는 이미 머리글로 싣고(`backend:…/shared/infra/ClaudeBridgeClient.kt:32`), 나머지는 5절의 연결 수준으로만 본다. alert 과 observe 는 로그를 스트림에 싣지 않으므로(소스에 `XADD` · `opsForStream` 0건) 추적 화면의 로그에는 나오지 않고, 받는 쪽 접속 기록으로만 보인다.

## 2. 호출자 머리글

### 2.1 서비스 이름 — 지금 로그와 지표에 찍히는 이름 (조사)

규약의 이름은 로그의 서비스 이름과 같은 낱말을 쓴다. 표는 서비스마다 지금 찍히는 이름이다.

| 서비스 | 로그의 서비스 이름 | 근거 | 다른 곳의 이름 | 규약 이름 |
|---|---|---|---|---|
| 공부 노트 front | `front` | `front:docker-compose.yml:9`, `src/shared/lib/logger.ts:5` | 배포 · 감시 `front` | `front` |
| backend | `backend` | `backend:docker-compose.yml:13`, `…/shared/infra/RequestLog.kt:16` | 감시 `backend` · `backend-deps` | `backend` |
| llm | `llm-wrapper` | `llm:docker-compose.yml:14`, `wrapper/src/app/logger.py:11` | 배포 · 감시 `llm` | `llm-wrapper` |
| 알림 서버 | 스트림에 없음 | 소스에 XADD 0건. compose `SERVER_NAME: alert`(`alert:docker-compose.yml:5`) | 배포 `alert` | `alert` |
| 관측 서버 | 스트림에 없음 | stdout 줄 `observe:observe:…`(`observe:…/metric/MetricCollector.kt:126`) | 배포 · 감시 `observe` | `observe` |
| 어드민 | `admin` | `admin:src/shared/lib/logger.ts:7` | 배포 · 감시 `admin` | `admin` |
| 배포 마스터 | `ci-master` | `ci-cd:.env.example:6`, 없으면 `ci-` + MODE(`internal/shared/logger.go:24-27`) | 감시 `deploy-master` | `ci-master` |
| 에이전트 | `ci-agent-<서버>`(서버마다 다름) | `ci-cd:.env.example:15` | 지표의 `server` 도 같은 값(`resource_metrics.go:73-76`), 감시 `deploy-agent-front` 등 | `ci-agent` |

불일치는 셋이다. llm 은 로그 이름(`llm-wrapper`)과 배포 · 감시 이름(`llm`)이 다르다. 에이전트의 로그 이름은 서비스가 아니라 서버를 가리킨다. 알림 서버의 감시 이름(`deploy-master` · `deploy-agent-*` · `backend-deps`)은 셋 모두와 다르다.

규약은 로그 이름을 따른다. 추적 화면(T3 · T7)이 접속 기록의 구간과 기존 로그를 서비스 이름으로 겹치기 때문이다. 그래서 llm 은 `llm-wrapper`이고 이름을 바꾸지 않는다(바꾸면 지난 7일의 로그 검색이 둘로 나뉜다). 에이전트만 예외로, 로그 이름 `ci-agent-<서버>`를 규약 이름 `ci-agent`로 읽는다. 지도에서 `ci-agent`는 노드 하나다. 에이전트가 받은 요청은 스트림 항목의 `server`로 어느 서버인지 알지만, 에이전트가 **부른** 쪽의 기록에는 어느 서버의 에이전트였는지가 남지 않는다.

### 2.2 규약

- **이름**: `X-Caller-Service`. 지금 쓰는 곳이 없다(전 저장소 검색 0건).
- **보내는 쪽**: 위 표의 서비스가 다른 서비스를 부를 때 자기 규약 이름을 싣는다. 값은 코드의 상수로 둔다. `SERVER_NAME`에서 읽지 않는다 — 에이전트의 `SERVER_NAME`은 서버 이름이고 llm 의 것은 바뀔 수 있다. 바깥(GitHub API 등)을 부를 때는 싣지 않는다. 실어야 하는 호출처는 7.1 의 T4 줄에 모았다.
- **받는 쪽이 기록하는 값의 닫힌 목록**: 위 여덟 이름 + `edge` + `outside`. 엣지에서 온 연결(`$from_edge` = 1)은 머리글과 상관없이 `edge`다(admin 은 이미 `include edge-allow.conf`와 서버의 파일이 있다 — `admin:deploy/nginx/nginx.conf:11-12`. front 에 같은 `include`를 두는 것은 T11 이다 — 그 전까지 front 의 `$from_edge`는 0 이라 엣지 연결은 `outside`로 기록된다). 사설 대역에서 온 연결이 목록 안의 이름을 보내면 그 이름이다. 그 밖(목록 밖의 값 · 머리글 없음 · 인터넷에서 온 연결)은 모두 `outside`다. ci-cd 앱도 같은 규칙으로 판정한다(엣지 판정은 없다 — 늘 0).
- **앱으로 넘기는 값**: nginx 는 바깥이 보낸 값을 그대로 넘기지 않고, 정한 값으로 덮어써 넘긴다(`proxy_set_header X-Caller-Service $protocol_caller`). 앱은 이 값을 다른 서비스로 옮겨 싣지 않는다 — 자기 이름을 싣는다.
- **신뢰 경계가 아니다**: 사설 대역의 누구나 아무 이름이나 보낼 수 있다. 인증 · 권한 · 속도 제한에 쓰지 않고 지도의 표시에만 쓴다. 비밀값 머리글(`X-Deploy-Secret` 등)이 하던 일을 대신하지 않는다.
- **누락의 신호**: backend · alert · observe 의 nginx 는 `BIND_ADDR`(LAN 주소)에만 열린다(`backend:docker-compose.yml:55`, `alert:docker-compose.yml:48`, `observe:docker-compose.yml:48`). 이 셋에 `outside`가 0 이 아니면 머리글을 싣지 않은 호출처가 남아 있다는 뜻이다(T10 에서 이것으로 찾는다). llm 의 nginx 는 모든 인터페이스에 열려 있어(`"8000:8000"` — `llm:docker-compose.yml:71-72`) 이 신호로 쓰지 않는다.

## 3. 접속 기록 한 줄

### 3.1 칸

받는 쪽이 응답을 마친 뒤 **표준 출력**에 JSON 한 줄을 쓴다(표준 오류에 쓰지 않는다 — 에이전트는 표준 출력만 읽는다, 4.4). 표는 칸의 이름 · 형 · 단위와 nginx 의 출처다(ci-cd 앱이 채우는 법은 3.4).

| 칸 | 형 · 단위 | nginx 변수 | 비고 |
|---|---|---|---|
| `v` | 수 | 고정 `1` | 형식의 판(7.2) |
| `ts` | 수, 초(소수 셋째 자리) | `$msec` | 줄을 쓴 시각 = 응답이 끝난 시각 |
| `request_id` | 글 | `$protocol_request_id` | 1.3 의 규칙 |
| `caller` | 글 | `$protocol_caller` | 2.2 의 닫힌 목록 |
| `service` | 글 | 설정의 글자 그대로 | 받은 서비스의 규약 이름 |
| `method` | 글 | `$request_method` | nginx 가 요청 줄을 해석하지 못한 응답(400 · 414 · 505 · TLS 바이트 · `%00`)에서는 `""`(실측). 맞는 줄이다 |
| `path` | 글 | `$protocol_path` | 3.2. 요청 줄을 해석하지 못한 응답에서는 `""` |
| `path_truncated` | 참 · 거짓 | `$protocol_path_truncated` | 1024자를 넘어 잘렸는가 |
| `status` | 수 | `$status` | 444 · 499 포함 |
| `request_time` | 수, 초(ms 해상도) | `$request_time` | 첫 바이트를 읽은 때부터 마지막 바이트를 보낸 때까지. 스트림은 연결의 길이 |
| `upstream_time` | 글 | `$upstream_response_time` | `0.012` · `0.010, 0.020` · `0.010 : 0.020` · 없음은 `""` 또는 `"-"` |
| `upstream_status` | 글 | `$upstream_status` | 같은 꼴. nginx 가 관측한 값일 뿐 502 를 누가 냈는지 가르지 않는다(뒤쪽을 고르지 못해도 502 가 들어갈 수 있다) |
| `slot` | 글 | `$deploy_slot` | `blue` · `green`. 자리가 없는 곳(ci-cd 앱 · 엣지)은 `""` |
| `bytes_sent` | 수, 바이트 | `$body_bytes_sent` | 본문만 |

`upstream_*`가 글인 것은 값이 숫자 하나가 아닐 수 있어서다. 읽는 쪽의 계산은 4.3 의 표 하나에 모았다.

### 3.2 경로

`path`는 요청 줄의 요청 대상(`$request_uri`)에서 **첫 번째 날것 `?`** 앞이다. `;`와 `%3F`는 경로에 남는다(`/search;q=x`는 `/search;q=x`, `/search%3Fq=x`는 그대로). 절대 주소 꼴의 요청 줄(`GET http://example.test/a?b`)도 `/a`가 된다(11-25 실행 — 8절).

`$uri`를 쓰지 않는 까닭은 셋이다. `$uri`는 nginx 가 `%XX`를 풀고 `//`를 합치고 `..`를 푼 값이고, `rewrite` · `try_files` · `error_page`가 돌면 내부에서 바뀐 값이 된다(외부 지식). 그래서 바깥이 보낸 것과 다를 수 있고, 풀린 바이트(따옴표 · 제어 문자 · UTF-8 이 아닌 바이트)가 그대로 들어온다. `$request_uri`는 요청 줄 그대로라 퍼센트 인코딩이 남아 대부분 ASCII 이고, 쿼리를 확실히 뗄 수 있다.

- **길이**: nginx 의 정규식 map 이 앞 1024**바이트**만 잡는다(정규식이 바이트로 센다). 1025바이트째가 있으면 `path_truncated: true`. 에이전트와 관측 서버는 같은 상한 1024 를 **UTF-16 단위**로 다시 건다(관측 서버의 `String.length` — 4바이트 글자는 2로 센다). 바이트 1024 안이면 UTF-16 으로도 1024 안이라 nginx 가 낸 줄은 걸리지 않는다. 넘는 줄은 에이전트가 `unparsed` 로 뺀다(11-29 T5 리뷰 — 에이전트가 룬으로 재던 것을 고침).
- **인코딩되지 않은 바이트**: `escape=json`은 0x80 이상 바이트를 그대로 둔다(외부 지식). `json-file` 로그 드라이버는 UTF-8 이 아닌 바이트를 U+FFFD 로 바꿔 저장한다(11-25 리뷰 실행). 다른 드라이버는 `[구현 검증]`.
- **경로에 비밀을 싣지 않는다**(규약의 요구): 쿼리를 떼도 경로는 7일 동안 남는다. `/reset/<토큰>` 같은 경로를 이 서비스들에 두지 않는다. 지금의 경로를 서비스마다 훑어 확인하는 것은 T4 다 `[구현 검증]`.

### 3.3 nginx 설정 예시 (그대로 붙여 쓴다)

`http` 블록에 넣는다. 서비스마다 다른 것은 `"service":"backend"`의 글자와 엣지 판정의 출처(admin 은 이미 있는 `include /etc/nginx/edge-allow.conf;`를 그대로 쓴다. front 를 포함한 나머지는 T4 에서 아래의 기본값 `geo $from_edge { default 0; }` — front 의 `include`는 T11 에서 더한다. 배포 에이전트는 `nginx.conf`와 `upstream.conf`만 서버의 설정 폴더로 복사하므로, include 한 파일이 서버에 먼저 놓여 있지 않으면 `nginx -t`가 실패해 전환이 되돌려지고 컨테이너가 다시 뜰 때 nginx 가 뜨지 않는다) 둘이다(자리가 없는 nginx 는 주석 처리된 `$deploy_slot` 줄을 켜 `slot`을 `""`로 낸다 — 지금 여섯은 모두 `upstream.conf`가 정의한다, 예: `backend:deploy/nginx/upstream-blue.conf:3`). admin 은 `geo $from_private`가 이미 있으므로(`admin:deploy/nginx/nginx.conf:15-21`) 아래 것으로 바꾸고(IPv6 를 더한다), `access_log off;`(`:39`)를 아래 `access_log`로 바꾼다.

```nginx
# --- 통신 규약 v1 — docs/cross-cutting/plans/2026-11-25/traffic-map/communication-protocol.md
# 연결 주소는 아래 판정에만 쓴다. 접속 기록에는 싣지 않는다. set_real_ip_from 을 두지 않는다(1.3).
geo $from_private {
    default        0;
    127.0.0.0/8    1;
    10.0.0.0/8     1;
    172.16.0.0/12  1;
    192.168.0.0/16 1;
    ::1/128        1;
    fc00::/7       1;
    fe80::/10      1;
}
geo $from_edge { default 0; }   # admin 은 이 줄 대신 include /etc/nginx/edge-allow.conf; (front 는 T11 에서 바꾼다)
# map "" $deploy_slot { default ""; }   # 자리(blue/green)가 없는 nginx 에만 — upstream.conf 가 없을 때

# 요청 ID: 사설 대역(엣지 아님)에서 온 꼴 맞는 값만 받고, 아니면 nginx 가 만든다(1.3).
# T11 의 전환(6절) 뒤: 정규식 앞의 "01:" 을 "(01|1[01]):" 으로 넓혀 엣지 값도 받는다(엣지가 사설 주소로 붙는 11 포함).
map "$from_edge$from_private:$http_x_request_id" $protocol_request_id {
    "~^01:(?<incoming_request_id>[A-Za-z0-9_-]{1,64})$" $incoming_request_id;
    default                                              $request_id;
}

# 호출자: 엣지 연결은 edge, 사설 대역의 아는 이름은 그 이름, 나머지는 outside(2.2).
map "$from_edge$from_private:$http_x_caller_service" $protocol_caller {
    "01:front"       front;
    "01:backend"     backend;
    "01:llm-wrapper" llm-wrapper;
    "01:alert"       alert;
    "01:observe"     observe;
    "01:admin"       admin;
    "01:ci-master"   ci-master;
    "01:ci-agent"    ci-agent;
    "~^1"            edge;
    default          outside;
}

# 경로: 첫 ? 앞의 1024자까지(3.2).
map $request_uri $protocol_path {
    "~^(?<request_path_head>[^?]{0,1024})" $request_path_head;
    default                                 "";
}
map $request_uri $protocol_path_truncated {
    "~^[^?]{1025}" true;
    default        false;
}

log_format protocol_v1 escape=json
    '{"v":1,"ts":$msec,"request_id":"$protocol_request_id","caller":"$protocol_caller",'
    '"service":"backend","method":"$request_method","path":"$protocol_path",'
    '"path_truncated":$protocol_path_truncated,"status":$status,"request_time":$request_time,'
    '"upstream_time":"$upstream_response_time","upstream_status":"$upstream_status",'
    '"slot":"$deploy_slot","bytes_sent":$body_bytes_sent}';
access_log /dev/stdout protocol_v1;
```

`proxy_pass`가 있는 자리(front · backend · llm · alert · observe 는 `location /` 안, admin 은 `server` 안 — 예: `backend:deploy/nginx/nginx.conf:23-35`, `admin:deploy/nginx/nginx.conf:53-59`)에는 아래 넷을 더한다. nginx 는 `proxy_set_header`와 `add_header`를 한 단계에서라도 다시 쓰면 위 단계의 것을 모두 버린다(외부 지식). 그래서 `add_header`는 지금의 `X-Deploy-Slot`과 같은 `server` 단계에, `proxy_set_header`는 지금 그것들이 있는 단계에 둔다.

```nginx
proxy_set_header X-Request-Id     $protocol_request_id;   # admin 은 지금의 $request_id 줄을 이것으로 바꾼다
proxy_set_header X-Caller-Service $protocol_caller;
proxy_hide_header X-Request-Id;                           # 앱이 낸 값과 겹치지 않게
# server 단계, X-Deploy-Slot 옆:
add_header X-Request-Id $protocol_request_id always;
```

지도의 SSE(T8)는 admin 에서 오래 열려 있는 연결이다. admin nginx 에는 지금 버퍼링 설정이 없고 `proxy_read_timeout 30s`가 `server` 단계에 있다(`admin:deploy/nginx/nginx.conf:66`). 그 경로만 아래처럼 따로 둔다. 경로 이름은 T8 이 정하고 3.6 의 표에 더한다. `location` 안에서 `proxy_set_header` · `add_header`를 다시 쓰지 않아야 위의 것을 물려받는다. 서버가 30초보다 짧은 간격으로 주석 줄을 보내면 기본 시간 제한으로도 끊기지 않는다(외부 지식 — 시간 제한은 두 번의 읽기 사이의 간격이다). 리로드 뒤 옛 연결은 `worker_shutdown_timeout 30s`(`:4`)에 끊기고, 화면은 명세 2절대로 다시 붙는다.

```nginx
location = /api/traffic/stream {          # 이름은 예 — T8 이 정한다
    proxy_pass http://$deploy_upstream;
    proxy_buffering off;
    proxy_cache off;
}
```

### 3.4 ci-cd 앱이 쓰는 줄

ci-cd 의 마스터와 에이전트는 nginx 없이 Go 앱이 포트를 직접 연다(`ci-cd:docker-compose.yml:9,26` — `network_mode: host`, 15000 · 15001). 그래서 front → 마스터(배포 접수 · 상태 조회), 마스터 → 에이전트(배포 · git 중계), 감시 → 마스터 · 에이전트 구간은 nginx 의 기록으로 생기지 않는다. 두 앱은 받은 요청마다 같은 판의 줄을 표준 출력에 직접 쓴다 — nginx 와 같은 14칸에 `loopback`을 더한 15칸이다(`loopback`은 nginx 줄에는 없고 ci-cd 줄에는 반드시 있다). 표는 칸마다 채우는 법이다.

| 칸 | ci-cd 앱이 채우는 값 |
|---|---|
| `v` | `1` |
| `ts` | 응답을 마친 때의 벽시계, epoch 초를 소수 셋째 자리까지 적은 JSON 의 **수**(nginx 의 `$msec`와 같은 형 — 3.1 의 형이 정본) |
| `request_id` | 1.3 의 규칙을 앱이 한다: 연결 주소(`RemoteAddr`)가 3.3 의 `geo`와 같은 대역이고 값이 꼴에 맞으면 받고, 아니면 16진수 32자 난수. 이 값을 그 요청의 로그 · 다음 호출의 머리글 · 응답 머리글에 쓴다 |
| `caller` | 2.2 의 규칙을 앱이 한다(사설 대역 + 닫힌 목록, 아니면 `outside`) |
| `service` | `ci-master` 또는 `ci-agent`(MODE 로) |
| `method` · `path` · `path_truncated` | `path`는 `URL.EscapedPath()`, 1024자까지. `RequestURI`를 쓰지 않는다 — Go 는 절대 주소 꼴의 요청(`GET http://user:pw@host/a`)에서 `RequestURI`에 사용자 정보와 호스트를 그대로 준다(11-25 리뷰어가 Go 1.27 로 실행해 확인) |
| `status` | 핸들러가 쓴 상태 코드(쓰지 않았으면 200) |
| `request_time` | 핸들러에 들어온 때부터 응답을 다 쓴 때까지, 초 소수 셋째 자리. nginx 와 달리 요청 머리글을 읽는 시간은 들지 않는다 |
| `upstream_time` · `upstream_status` · `slot` | `""`(없음) |
| `method` | 요청의 메서드 — **꼴 `^[A-Z_-]{1,32}$` 일 때만 그대로**, 그 밖(소문자 · 숫자가 든 토큰 · 33자 이상 — Go 는 아무 토큰이나 받는다)은 `""`(3.1 의 "해석하지 못한 요청"과 같게 · 읽는 쪽과 관측 서버가 받는 꼴과 같다 — 11-27 T4c 리뷰) |
| `loopback`(15번째 — nginx 줄에는 없고 ci-cd 줄에는 반드시 있다) | 참 · 거짓 — 연결 주소(`RemoteAddr`)가 루프백(127.0.0.0/8 · ::1)인가. nginx 여섯의 줄에는 이 칸이 없고, 없으면 거짓으로 읽는다(7.2) |
| `bytes_sent` | 쓴 본문 바이트 |

줄을 쓰는 감싸개는 mux 전체에 씌운다(경로가 맞지 않는 404 도 줄을 남기게). Go 서버가 핸들러 앞에서 끊는 요청(잘못된 요청 줄의 400 · 머리글이 너무 큰 431 · 머리글 시간 초과)은 줄이 생기지 않는다 — nginx 와 다른 점으로 알고 둔다. ci-cd 의 테스트에는 절대 주소 꼴 · 사용자 정보가 든 요청의 경우를 넣는다.

줄은 `{"v":`로 시작한다. 지금 ci-cd 의 로그 줄은 시각으로 시작하므로(`ci-cd:internal/shared/logger.go:42` — `<RFC3339> <level> <요청ID>:<서비스>:<내용>`) 에이전트는 첫 글자로 가른다(4.3 의 `ignored`). 마스터 · 에이전트의 `/health`는 3.6 의 헬스 표에 든다. compose 의 헬스 확인은 컨테이너 안에서 자기 `/health`를 머리글 없이 부른다(`ci-cd:docker-compose.yml:16,37`). 이 줄은 `loopback: true`로 적혀 3.6 의 `health` 갈래에 든다 — compose 명령에 머리글을 붙이지 않는다.

### 3.5 넣지 않는 것 · 확인하는 방법 · 오류 기록

아래 변수는 `log_format`에 쓰지 않고, ci-cd 앱도 같은 값을 싣지 않는다. 쿼리에는 검색어가 들어가고(`front:src/app/search/page.tsx:15`), 나머지는 방문자를 가리키거나 비밀값이다.

| 넣지 않는 것 | 변수 | 까닭 |
|---|---|---|
| 접속 주소 | `$remote_addr` · `$realip_remote_addr` · `$binary_remote_addr` · `$http_x_forwarded_for` · `$proxy_add_x_forwarded_for` · `$http_x_real_ip` | 주소를 다루지 않는다(명세 1절) |
| 쿼리 | `$args` · `$query_string` · `$arg_*` · `$request_uri`(그대로) · `$request`(요청 줄 전체) · `$is_args` | 검색어 |
| 리퍼러 · 브라우저 글 | `$http_referer` · `$http_user_agent` | 방문자를 가리킨다 |
| 쿠키 · 인증 | `$http_cookie` · `$cookie_*` · `$http_authorization` · `$remote_user` · `$http_x_*_secret` | 비밀값 |
| 내부 주소 · 이름 | `$upstream_addr` · `$host` · `$server_addr` | 자리는 `slot`으로 충분하다. 실제 도메인을 남기지 않는다 |

ci-cd 앱의 `loopback` 칸은 주소가 아니라 참 · 거짓 하나다("자기 자신에서 왔다"는 것만 남고 어느 주소인지는 남지 않는다). 그래서 이 불변식과 부딪히지 않는다.

**확인하는 방법(T4 테스트가 따른다)**: 실제 `nginx:1.27-alpine` 컨테이너에 이 설정을 올리고 뒤쪽 컨테이너를 둔다. 표시 글자를 심은 요청을 보낸다 — 쿼리 `?q=MARKER-query`, `Referer` · `User-Agent` · `Cookie` · `Authorization`에 표시 글자, `X-Forwarded-For: 203.0.113.9`, `X-Real-IP: 198.51.100.7`. 경우에는 `;` · `%3F` · 1025자 경로 · 절대 주소 꼴 · 400 · 414 · 505 · 뒤쪽 없음(502)을 넣는다. 그 뒤 **표준 출력**에서 `MARKER`와 주소를 검색해 0건임을 보고, 규약 줄이 모두 JSON 이며 칸이 nginx 는 14개 · ci-cd 앱은 15개(`loopback` 포함)인지, 사설 대역 밖으로 꾸민 연결이 보낸 ID · 호출자가 버려지는지 본다. ci-cd 앱은 같은 경우를 앱의 테스트로 본다.

**오류 기록은 알고 둔다(메인 판단)**: nginx 의 오류 기록(표준 오류)은 `client: <주소>`와 쿼리가 든 요청 줄 · `host` · `referrer`를 찍는다(11-25 리뷰 실행 — 뒤쪽 이름을 못 찾는 502). 이것은 수집하지 않는다. 에이전트는 표준 출력의 규약 줄만 읽고, 오류 기록은 그 서버의 도커 로그에만 남아 크기 상한(3.6)으로 밀려난다. 뒤쪽 장애의 까닭을 볼 때 쓴다. 그래서 이 규약의 불변식(주소 · 쿼리 없음)은 **접속 기록 줄과 스트림 항목**에 대한 것이고 **도커 로그 전체**에 대한 것이 아니다. T4 의 테스트도 표준 출력을 본다.

### 3.6 갈래(헬스 · 스트림) · 로그 크기

에이전트는 줄을 세 갈래로 가른다: `request`(보통 요청), `health`(헬스 확인), `stream`(오래 열려 있거나 오래 걸리는 것이 정상인 요청). 판정 차례는 `health` → `stream` → `request`다(한 경로가 두 표에 함께 오르면 `health`가 앞선다). `health`와 `stream`은 수와 상태만 세고 응답 시간 분포에 넣지 않으며 요청별 줄에 싣지 않는다. `health`의 조건은 셋 모두다: `caller`가 `alert` 또는 `ci-agent`이거나 `loopback`이 참(ci-cd 앱의 줄 — 3.4), `method`가 `GET` 또는 `HEAD`, `path`가 아래 표의 그 서비스 목록과 **정확히 같음**(끝에 `/`가 붙으면 헬스가 아니다). front 의 헬스 경로가 첫 화면 `/`라서 경로만으로는 방문과 가를 수 없어 호출자를 조건에 넣는다. `loopback`은 ci-cd 앱이 판정해 적는다 — 컨테이너 안의 compose 헬스 확인이 앱을 직접 부르기 때문이다. nginx 쪽은 해당 없음이다 — 여섯 저장소의 compose 헬스 확인은 모두 앱 컨테이너 안에서 앱 포트를 부르고 nginx 를 거치지 않는다(`front:docker-compose.yml:12-14`, `backend:docker-compose.yml:27-29`, `llm:docker-compose.yml:22-23`, `alert:docker-compose.yml:15-17`, `observe:docker-compose.yml:17-19`, `admin:docker-compose.yml:22-24`, nginx 서비스에는 `healthcheck`가 없다). `stream`은 호출자와 상관없이 메서드 · 경로로 가른다. 지도의 SSE 와 에이전트의 배포 호출(`POST /agent/ci` · `POST /agent/cd` — 몇 분 걸리는 동기 요청, `ci-cd:internal/agent/agent.go:100-101`)이 여기에 든다 — 분포에 넣으면 그 구간의 95% 가 배포 시간이 된다. 채팅의 스트림은 응답 시간에 뜻이 있으므로 `request`다.

| 서비스 | `health` 경로 | `stream` 경로 | 근거 |
|---|---|---|---|
| front | `/` | 없음 | `alert:src/main/resources/monitors.yml:5` |
| backend | `/actuator/health` · `/api/health/dependencies` | 없음 | `monitors.yml:6-7`, `ci-cd:.env.example:26` |
| llm-wrapper | `/health` | 없음 | `monitors.yml:8` |
| alert | `/health` | 없음 | `ci-cd:.env.example:41`, 자기 자리 확인 `alert:docker-compose.yml:7` |
| observe | `/health` | 없음 | `monitors.yml:13` |
| admin | `/api/health` | `GET /api/traffic/stream`(통신 지도의 SSE — T8 이 정한 이름 · 에이전트의 표에는 11-27 T8b 에서 들어감) | `monitors.yml:14`, `ci-cd:.env.example:63` |
| ci-master | `/health` | 없음 | `monitors.yml:9`, `ci-cd:cmd/server/main.go:19-21` |
| ci-agent | `/health` | `POST /agent/ci` · `POST /agent/cd` | `monitors.yml:10-12`, `ci-cd:internal/agent/agent.go:100-101` |

**`stream` 의 줄이 생기는 때 · 상태(11-27 T8b 리뷰의 실측 — 실제 nginx)**: nginx 는 연결이 **끝난 뒤**에 줄을 쓴다 — 40초 열려 있던 SSE 는 열린 때가 아니라 **닫힌 때의 구간**에 한 번 세어지고, 몇 시간 열어 둔 탭은 닫힐 때까지 지도에 0 이다("stream 의 수 = 지금 지도를 보는 사람 수"가 아니다). 브라우저가 닫은 SSE 는 **499 가 아니라 200** 으로 적힌다(응답 머리를 이미 보낸 뒤라 nginx 가 보낸 상태를 적는다 — 지도를 여닫아도 어드민의 오류 수는 늘지 않는다 · 499 는 머리가 나가기 전에 닫힌 경우뿐). 표의 경로와 **글자가 정확히 같지 않은** 꼴(`//…` · `/./` · `%2F` · 끝의 `/` · 대소문자 · `HEAD`)로 연 SSE 는 `request` 로 세어져 시간의 분포에 그 길이가 든다 — 브라우저의 코드는 고정된 주소만 쓰므로 받아들인 한계다.

받아들인 한계가 셋이다. admin 상태 화면이 부르는 alert · observe 의 `/health`와 backend 의 `/api/health/dependencies`(`admin:src/features/status/lib/status-overview.ts:209-212`)는 호출자가 `admin`이라 `request`로 센다. front 가 엣지 감시자를 위해 중계하는 알림 서버 헬스(`front:src/features/ops/lib/alertRelay.ts:15`, 1분마다)도 호출자가 `front`라 `request`다. 엣지 감시자가 front 의 `/`를 1분마다 부르는 줄은 `caller: edge`로 들어와 방문으로 센다.

로그 크기는 지금 어느 compose 에도 제한이 없다(`logging:` 검색 0건, 데몬 기본값은 서버 미확인). T4 는 nginx 여섯과 ci-cd 두 서비스에 `logging: { driver: json-file, options: { max-size: "10m", max-file: "3" } }`을 둔다. 에이전트가 도커 API 로 로그를 읽으려면 드라이버가 `json-file` · `local` · `journald` 중 하나여야 한다(외부 지식).

> **11-26 덧붙임(T4 리뷰)**: 경로 없이 절대 주소 꼴로 온 요청(`GET http://host?x HTTP/1.1`)은 정상 응답(200)이어도 `path:""` 다 — "`path` 가 빈 값이면 4xx"라고 가정하지 않는다. 그리고 6절 8번("도커의 포트 중계가 연결 주소를 바꾸는가")은 서버에서 확인할 일이 아니었다: 포트 중계(기본값 켜짐)는 **IPv6 로 들어온 연결의 주소를 게이트웨이의 사설 주소로 늘 바꾼다**(실측) — 그래서 모든 인터페이스에 열던 front · llm 의 포트를 IPv4 에만 묶었다(`0.0.0.0:…`). 서버에서 확인할 것으로 남는 것은 "엣지 → front 의 연결이 IPv4 인가"와 "방문자를 받아 넘기는 다른 프록시가 있는가" 둘이다.

## 4. 스트림 항목 (에이전트 → 관측 서버)

### 4.1 따로의 스트림 `traffic`

통신 수치는 자원 지표의 스트림 `metrics`가 아니라 **따로의 스트림 `traffic`**에 싣는다. 스트림의 `MAXLEN`은 개수 상한이고, 관측 서버가 확인(XACK)해도 항목은 지워지지 않는다. 그래서 상한까지 늘 차 있다고 보고 메모리를 셈해야 한다. 이 Redis 는 backend 의 것이고(`observe:docker-compose.yml:3`, `backend:docker-compose.yml:82-86`) 메모리 상한이 없다(`backend:docs/design/implementation-verification.md:10` — "Redis requirepass·maxmemory … 보류"). 같은 스트림에 실으면 한쪽이 몰릴 때 다른 쪽의 항목을 밀어낸다.

| 값 | 정한 것 |
|---|---|
| 스트림 | `traffic`(에이전트 설정 `TRAFFIC_STREAM`, 기본 `traffic`). Redis 주소는 로그 · 지표와 같은 `LOG_REDIS_URL` |
| 상한 | `XADD traffic MAXLEN ~ 5000 * …`, body 는 32KB(32768 UTF-8 바이트) 이하 |
| 상시 최악 메모리 | 5000 × 32KB ≈ 160MB(156MiB, 칸 이름 · Redis 덧붙임 제외 — 직접 계산) |
| 관측 서버가 멈췄을 때 버티는 시간 | 항목은 평소 서버마다 30초에 하나다(4.4 — 몰렸을 때만 잇달아 여럿). 서버 셋: 30초에 3 항목 = 1시간 360 → 5000 ÷ 360 ≈ 13.9시간. 엣지까지 넷: 1시간 480 → 5000 ÷ 480 ≈ 10.4시간(직접 계산) |
| 관측 서버 | 지표 수집과 같은 수집 코드(소비자 그룹 · 저장 뒤 확인 · 헬스)를 스트림 이름만 달리해 한 번 더 돌린다 |

자원 지표의 스트림은 그대로다(`MAXLEN ~ 20000`, body 64KB — `ci-cd:internal/agent/resource_metrics.go:46-47`). 엣지의 에이전트가 자원 지표도 보내면 그 스트림의 버티는 시간은 서버 셋의 약 55.6시간(20000 ÷ 360)에서 넷의 약 41.7시간(20000 ÷ 480)으로 준다(직접 계산). 그 스트림의 메모리는 둘로 나눠 본다. 이론 상한은 모든 항목이 64KiB 일 때 20000 × 65536 바이트 ≈ 1.31GB 다. 실제 항목은 작다: body 의 꼴(`ci-cd:internal/agent/resource_sample.go:16-54`)로 어림하면 컨테이너 하나가 약 170바이트(이름 · 앞 12자 ID · 프로젝트 · 값 넷), 서버 값이 약 250바이트라 컨테이너 상한 50개에서도 10KB 안쪽이다(어림 — 직접 계산, `[구현 검증]` T5 에서 서버의 실제 항목 크기를 잰다). `traffic` 스트림은 위의 상시 최악 약 160MB 다.

### 4.2 항목 하나 = 읽은 범위 하나

에이전트는 그 서버의 nginx 컨테이너와 ci-cd 컨테이너(`ci-cd-master` · `ci-cd-agent`)의 표준 출력을 도커 API 로 읽는다. 항목 하나는 **에이전트가 읽은 범위 하나**다 — 컨테이너마다 "읽은 자리 A 부터 B 앞까지"의 줄 전부. 에이전트는 30초쯤마다 그때까지 읽은 것을 한 항목으로 보낸다. 항목 안의 구간 묶음은 줄마다의 `ts`(nginx 가 찍은 시각)로 30초 칸에 나눠 싣는다. 늦게 읽힌 줄도 제 `ts`의 칸으로 가고, 관측 서버는 같은 칸에 **더한다**. 그래서 한 칸이 여러 항목에 걸쳐 채워질 수 있다.

이 설계에서는 윈도우를 "닫지" 않는다. 무엇을 보냈는지는 시각이 아니라 범위(도커가 준 줄의 차례)로 정해지므로, 같은 범위를 다시 읽으면 같은 내용이 나온다. 앞 설계를 버린 까닭은 8절에 적었다.

| 칸 | 값 |
|---|---|
| `kind` | `traffic` |
| `v` | `1` |
| `server` | 에이전트의 `SERVER_NAME`(꼴 `^[a-z0-9][a-z0-9._-]{0,62}$` — `observe:…/metric/MetricEntry.kt:141`). 없으면 통신 수치를 보내지 않고 시작 로그에 한 줄 남긴다 — 기본값(`ci-` + MODE, `resource_metrics.go:73-76`)은 서버마다 같아 열쇠가 겹친다. 서버마다 다르다는 것은 설치하는 사람(`.env`)이 지킨다 |
| `generation` | 세대. 에이전트가 읽은 자리의 파일을 **새로 만들 때마다** 정하는 무작위 16진수 16자(64비트). 파일이 있는 동안은 바뀌지 않는다 |
| `seq` | 순번. 세대마다 1 부터 하나씩 올리는 10진 정수 글자. 빈 항목도 순번을 하나 쓴다 |
| `at` | 에이전트가 그 범위를 다 읽은 때의 벽시계, epoch 밀리초(범위와 함께 파일에 적고, 다시 보낼 때도 같은 값). 관측 서버는 이 값으로 항목을 버리지 않는다(4.5) — 헬스의 진단과 읽기 진도(4.5)에 쓴다 |
| `body` | 아래 JSON, 32KB(32768 UTF-8 바이트) 이하 |

멱등 열쇠는 `(server, generation, seq)`다. 세대를 붙이는 것은 읽은 자리의 파일을 잃으면 순번도 잃기 때문이다 — 세대 없이 1 부터 다시 세면 관측 서버가 이미 본 순번과 겹쳐 새 항목이 조용히 버려진다.

```json
{
  "sources":  [{"container": "backend-nginx", "container_id": "3f9a0c1b2d4e",
                "from": {"docker_ts": "2025-11-25T04:00:00.012345678Z", "skip": 0},
                "to":   {"docker_ts": "2025-11-25T04:00:30.020001000Z", "skip": 2},
                "lines": 812, "unparsed": 0, "ignored": 0}],
  "missing":  [],
  "segments": [{"bucket_start_ms": 1764043200000, "service": "backend", "caller": "front", "class": "request",
                "count": 640, "status": {"2xx": 630, "3xx": 0, "4xx": 8, "5xx": 2, "other": 0},
                "buckets": [210, 180, 150, 60, 20, 10, 5, 3, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], "max_ms": 4100}],
  "requests": [{"request_id": "req-3f9a0c1b2d4e", "service": "backend", "caller": "front", "method": "GET",
                "path": "/api/doc", "path_truncated": false, "status": 200, "end_ms": 1764043201234,
                "duration_ms": 41, "upstream_ms": 40, "upstream_status": "200", "slot": "blue", "bytes_sent": 5120}],
  "requests_dropped": 0,
  "dependencies": []
}
```

- **`sources`**: 이 항목이 덮은 컨테이너마다 하나. `from` · `to`는 읽은 자리(4.4)이고 범위는 `from` 부터 `to` 앞까지다. 범위를 싣기로 한 까닭: 컨테이너 하나에 약 150바이트(서버마다 컨테이너 너댓)라 32KB 에 비해 작고, 이웃한 순번의 `to`와 `from`이 이어지는지로 잃은 줄을 관측 서버 쪽에서도 볼 수 있다. `lines` · `unparsed` · `ignored`는 **항목마다**(그 범위 안에서) 센다 — `unparsed` · `ignored` 줄은 쓸 수 있는 `ts`가 없어 칸에 넣을 수 없다.
- **`segments`**: 열쇠는 `(bucket_start_ms, service, caller, class)`이고 서버는 항목의 `server`다. `bucket_start_ms`는 `floor(end_ms / 30000) × 30000`. 범위 안의 모든 규약 줄을 센다 — 요청별 줄의 상한과 무관하다(명세 2절).
- **`buckets`**(분포): `class`가 `request`인 줄의 `duration_ms`를 20칸으로 센다. 칸의 위쪽 경계(이하)는 `5, 10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000, 15000, 20000, 30000, 45000, 60000, 90000, 120000, 180000` ms 이고 20번째 칸은 180초 초과다. 채팅의 최대 대기 180초(`front:src/app/api/chat/route.ts:17`)가 마지막 경계에 든다. 화면은 중앙값 · 95% 가 든 칸의 **위쪽 경계**를 보인다(보간하지 않는다 — "≤ 250ms", 20번째 칸이면 "> 180s"). 칸끼리 더하는 법(관측 서버의 누적 · 5분 묶음 모두): `count` · `status` · `buckets`는 칸마다 더하고 `max_ms`는 큰 쪽을 둔다.
- **`requests`**: `class`가 `request`인 줄만, 제 `end_ms`로 싣는다. 상한은 항목 하나에 100줄과 body 32KB 다. 실제로는 32KB 가 먼저 걸려 약 90줄이다(한 줄 약 350바이트 — 어림). `(end_ms, request_id, service, method, path)` 오름차순으로 앞에서부터 싣고, 넘친 줄은 모두 `requests_dropped`에 센다. 구간 묶음은 줄이지 않는다 — 묶음만으로 32KB 를 넘으면 범위를 줄인다(4.4).
- **`missing`**: 4.4 의 경우표에서 잃은 것 · 읽지 못한 것을 `<컨테이너>:<이유>`로.
- **`dependencies`**: 5절. T9 전까지 빈 배열이다.
- **차례**: 같은 범위로 다시 만든 항목이 글자까지 같게(진단용) 배열을 정렬한다 — `sources`는 `container`, `segments`는 열쇠 순, `requests`는 위 순, `missing`은 글자 순, `dependencies`는 `(service, dependency)`. 객체의 칸 차례는 위 예시대로.

### 4.3 값의 계산 — 단위 · 없음 · 0 · 생략

두 구현이 같은 수를 내도록 칸마다의 계산을 한 표에 모은다. 칸은 생략하지 않는다 — 값이 없으면 `null`이고, 배열 · 객체는 비어도 낸다.

| 칸 | 계산 |
|---|---|
| `end_ms` | 접속 기록의 `ts` 글자에서 `.`을 빼고 정수(`1764048001.234` → `1764048001234`). 소수는 **정확히 세 자리**여야 한다(nginx 의 `$msec` · `$request_time` 은 늘 세 자리다 — 아니면 그 줄은 `unparsed`: 검사 도구와 같은 규칙). 부동소수 곱셈을 쓰지 않는다 |
| `duration_ms` | `request_time` 글자를 같은 방법으로 정수 ms(`1.005` → `1005`) |
| `upstream_ms` | `upstream_time`을 `,` · `:`로 나누고 앞뒤 공백을 지운 조각마다 위 방법으로 ms 로 바꿔 더한다. `""` · `"-"` 조각은 건너뛴다. 더할 조각이 없으면 `null` |
| `upstream_status` | 접속 기록 그대로의 글. `""` 또는 `"-"`면 `null` |
| `slot` | `""`면 `null`(접속 기록의 `slot`은 map 이 정한 값이라 `"-"`가 나오지 않는다) |
| `status`(갈래) | 첫 자리 2 · 3 · 4 · 5 로, 그 밖은 `other`. 다섯 열쇠는 0 이어도 낸다 |
| `buckets` | 늘 20개. `class`가 `request`가 아닌 묶음은 모두 0 |
| `max_ms` | 그 묶음의 `duration_ms` 최댓값. `class`가 `request`가 아니면 `null`. 묶음은 줄이 하나 이상일 때만 생긴다 |
| `sources[].lines` | 범위 안에서 `{"v":`로 시작하고 해석된 규약 줄의 수 |
| `sources[].unparsed` | 범위 안에서 `{"v":`로 시작하는데 JSON · 칸 꼴이 틀린 줄 |
| `sources[].ignored` | 범위 안에서 `{"v":`로 시작하지 않는 줄(nginx 이미지가 시작할 때 표준 출력에 쓰는 줄 · ci-cd 의 기존 로그 줄) |
| `requests_dropped` | 상한으로 싣지 않은 `request` 줄 수 |
| `method` · `path`가 `""`인 줄 | 버리지 않는다 — `request` 갈래 · 경로 없음으로 구간 묶음에 센다(`buckets` · `status` 포함). 요청별 줄(`requests`)에는 넣지 않는다 |
| `took_ms`(5절) | 부른 쪽이 단조 시계로 잰 왕복, 정수 ms 로 내림. 응답을 받지 못하면 `null` |
| body 크기 | 직렬화한 body 의 UTF-8 바이트 |

### 4.4 읽은 자리의 파일 · 먼저 적고 보낸다

**읽은 자리**(컨테이너마다)는 `(도커 시각, skip)`이다: 도커가 그 줄을 받은 시각(`timestamps=1`로 받은 값, 나노초 글자 그대로)과, 그 시각을 가진 줄 가운데 이미 읽은 수. 그 자리부터 다시 읽을 때는 도커 API 에 그 시각을 `since`로 주고(`stdout=1&stderr=0&timestamps=1`), 그 시각보다 앞의 줄과 그 시각의 앞 `skip`줄을 건너뛴다. 범위에 드는지는 도커 시각의 비교만으로 정한다.

**표준 출력만 읽는다**(`stdout=1&stderr=0`). 둘을 섞으면 API 가 주는 차례와 도커 시각의 차례가 달라 자리의 표시가 깨진다(11-25 실측: 섞으면 90,000줄 가운데 15,312곳에서 시각이 뒤로 감, 표준 출력만은 60,000줄에서 0).

**실측으로 확인한 도커 API 의 성질**(11-25, Docker 29 · `json-file`): `since`는 소수 초(나노초 9자리)를 받고 기준 시각과 같은 줄을 포함한다. 거르는 기준은 시각이다(파일 위치가 아니다). 같은 요청을 두 번 읽으면 바이트까지 같다. 같은 나노초 시각을 가진 줄은 140,000줄에서 0건이었다 — 그래서 `skip`은 만일의 장치다. 로그를 돌린 뒤 `since=<옛 자리>`는 남은 가장 오래된 줄부터 주고, 잃은 줄의 수는 알 수 없다.

**돌려졌음의 판정**: 자리의 시각을 가진 줄이 `skip`개보다 적게 돌아오거나 자리보다 뒤의 줄부터 돌아오면 로그가 돌려진 것으로 본다(아래 경우표의 `rotated`). nginx 의 `ts`와 도커 시각은 0.6~1.7ms 차이가 나므로(11-25 리뷰 실측) 범위는 언제나 도커 시각으로 잡는다.

**읽은 자리의 파일**에 적는 것(어디에 둘지는 T5 가 정한다):

| 칸 | 뜻 |
|---|---|
| 형식의 판 | 파일 꼴의 판(모르는 판이면 파일을 잃은 것으로 본다) |
| `generation` | 이 파일을 만들 때 정한 세대 |
| 컨테이너마다 | 이름 · 컨테이너 ID · 다음에 읽을 자리 `(도커 시각, skip)` |
| 마지막 항목 | `seq` · `at` · 컨테이너마다의 범위(`from` · `to`) · **만든 항목의 글자 그대로**(스트림의 칸 일곱 — `dependencies` 는 body 안에) · 상태 `written`(적음) 또는 `sent`(보냄) |

쓰는 차례는 셋이다. (1) 범위를 정하고(컨테이너마다 `from` = 지금의 읽은 자리, `to` = 이번에 읽은 끝) 파일에 `seq` · 범위 · 상태 `written`을 적는다. (2) 파일에 적은 글자 그대로 `XADD`한다 — 다시 보낼 때도 그 글자를 보내고 도커를 다시 읽지 않는다(11-29 T5: "범위로부터 다시 만든다"는 그 사이 로그가 돌려지면 같은 내용이 나오지 않아 버렸다). (3) 성공하면 상태를 `sent`로 바꾸고 읽은 자리를 `to`로 옮긴다. `written` 을 적지 못하면 보내지 않고, `sent` 를 적지 못하면 메모리의 상태도 `written` 으로 되돌려 다음 주기에 같은 순번을 같은 바이트로 다시 보낸다(관측 서버가 뒤의 것을 버린다). 쓰기 실패는 에이전트 헬스의 `cursor_write_failures` 로 드러난다. 파일은 늘 임시 파일에 쓰고 `fsync`한 뒤 이름을 바꾸고(원자적), 그 뒤 **부모 디렉터리도 `fsync`**한다. 파일을 백업에서 되살리지 않는다 — 되살려야 하면 파일을 지워 새 세대로 시작한다(옛 판의 파일로 돌아가면 같은 순번이 다른 범위로 다시 쓰여, 관측 서버가 새 줄을 이미 받은 순번으로 버린다). 상태가 `written`인 항목이 있는 동안에는 다음 항목을 만들지 않고 같은 순번을 다시 보낸다(Redis 가 멈춘 동안 새 줄은 도커에 남아 기다린다).

**보내는 때**: 30초쯤마다(에이전트의 벽시계). 벽시계는 언제 보낼지만 정하고 내용은 정하지 않는다 — 내용은 범위로 정해진다. 읽은 줄이 없어도 빈 항목을 보낸다(에이전트가 살아 있다는 신호 — 순번이 이어지는데 칸이 비면 "요청이 없었다"로 읽는다). **몰렸을 때**: 한 번에 읽는 범위를 잘라 여러 항목으로 보낸다 — 구간 묶음과 `sources`만으로 body 가 32KB 를 넘지 않도록 `to`를 앞당기고(요청별 줄을 넣기 전의 크기로 잰다 — 요청별 줄은 남은 자리만큼 들어간다), 남은 줄은 다음 순번이 곧바로(30초를 기다리지 않고) 이어 받는다. 범위가 파일에 적히므로 자른 자리도 다시 만들 때 같다.

**다시 보낸 항목이 버려질 때**: 다시 보낸 순번을 관측 서버가 이미 받았으면 항목이 통째로 버려지므로, 다시 읽으며 새로 알게 된 `missing`(예: 그사이 돌려짐)은 관측 서버에 닿지 않는다. 에이전트의 헬스의 수로만 남는다.

**시계가 뒤로 뛸 때**: 도커 시각은 호스트의 벽시계다. 시계가 뒤로 당겨지면 그 뒤 줄의 시각이 읽은 자리보다 앞이 되어 읽히지 않는다. 알고 둔다. 에이전트는 돌려받은 줄의 시각이 줄어드는 것을 보면 헬스에 센다.

표는 경우마다 수치가 어떻게 되는지다. 원칙은 두 번 세지 않고, 잃은 것은 `missing`에 드러낸다는 것이다. 줄을 잃는 것은 도커가 그 줄을 더는 갖고 있지 않을 때뿐이다.

| 경우 | 에이전트가 하는 일 | 두 번 세지 않음 · 잃은 것의 드러남 |
|---|---|---|
| 보통 | 적음 → 보냄 → `sent`와 읽은 자리를 적음 | 각 줄이 한 순번에만 든다 |
| 범위를 적은 뒤 보내기 전에 죽음 | 다시 시작하면 `written`인 순번의 범위를 다시 읽어 같은 순번 · 같은 `at`으로 보낸다 | 관측 서버는 그 순번을 받은 적이 없어 한 번 센다 |
| 보낸 뒤 `sent`를 적기 전에 죽음 | 같은 순번을 같은 범위로 다시 보낸다 | 관측 서버가 `(server, generation, seq)`로 뒤의 것을 버리고 센다 |
| 다시 시작(`written` 없음) | 읽은 자리부터 다음 순번으로 이어 간다 | 범위가 이어지므로 빠짐 · 겹침 없음(도커가 그 줄을 가지고 있는 한) |
| 컨테이너가 바뀜(ID 다름) | 새 컨테이너는 **처음부터** 읽는다(새 컨테이너의 줄은 모두 아직 읽지 않은 줄이라 추측이 아니다). 대기 중인 순번이 옛 컨테이너의 범위를 가졌으면 아래 줄과 같이 처리한다(`to`는 그대로, 읽을 수 있는 만큼) | 옛 컨테이너의 읽지 못한 남은 줄만 잃는다 — `missing`에 `<컨테이너>:replaced` |
| 로그가 돌려져 범위의 앞이 사라짐 | 범위를 다시 적지 않는다. `to`는 처음 적은 그대로 두고, 읽을 수 있는 가장 오래된 줄부터 `to` 앞까지만 읽어 같은 순번으로 보낸다. `sources`의 `from`에는 실제로 읽기 시작한 자리를 싣는다(처음 적은 `from`과 다르다). 끝을 고정하므로 다음 순번이 어디서 시작하는지는 변하지 않는다 | 관측 서버가 그 순번을 이미 받았으면 버려져 두 번 세지 않는다. 받지 못했으면 줄어든 내용으로 들어간다. 어느 쪽이든 `missing`에 `<컨테이너>:rotated` |
| 읽은 자리의 파일을 잃음(없음 · 깨짐 · 모르는 판) | 새 세대로 파일을 만들고 순번 1 부터, 컨테이너마다 **지금부터** 읽는다. 되짚어 추측하지 않는다 | 새 세대의 순번은 옛 것과 겹치지 않는다. 옛 세대에서 보내지 못한 줄은 잃는다 — `missing`에 `<컨테이너>:cursor_lost` |
| 컨테이너를 읽지 못함 | 그 항목에서 그 컨테이너를 빼고 보낸다. 그 컨테이너의 읽은 자리는 움직이지 않는다 | 다음 항목이 같은 자리부터 다시 읽으므로 잃지 않는다(그사이 돌려지지 않는 한). `missing`에 `<컨테이너>:unreadable` |

### 4.5 관측 서버가 받는 규칙

- **저장 방식 — 추가만 하는 원본 행**: 항목마다의 구간 묶음을 원본 행으로 **추가만** 하고(칸 한 줄을 UPDATE 로 고치지 않는다), 칸의 값(합)은 읽을 때와 5분 묶음을 만들 때 낸다. 이 문서의 "칸에 더한다"는 이 뜻 — 같은 `(server, bucket_start_ms, service, caller, class)`의 원본 행을 합친 값이 그 칸의 값이다(`count` · `status` · `buckets`는 더하고 `max_ms`는 큰 쪽). 저장 순번 · 다시 계산 · 삭제 조건은 자원 지표의 방식(`observe:…/metric/MetricStore.kt`)을 그대로 쓴다. 요청별 줄도 그대로 넣는다.
- **순번으로 버린다**: 한 항목의 처리는 **한 트랜잭션**이고, 그 **첫 문장**이 열쇠 `(server, generation, seq)`의 고유 제약에 `INSERT … ON CONFLICT DO NOTHING`이다. 넣은 행이 0 이면 그 항목을 버리고 헬스에 센다. "있는지 확인한 뒤 쓰기"를 하지 않는다 — 두 자리(blue · green)가 함께 받는 때가 있다. 열쇠 · 원본 행 · 요청별 줄이 함께 성공하거나 함께 실패한다(실패하면 확인하지 않아 다시 받는다). 검사의 차례는 순번 → 칸마다의 앞섬 · 오래됨이다.
- **옛 칸 · 앞선 칸 — 칸마다만 본다**: 에이전트가 오래 멈췄다가 옛 줄을 읽어 보내면 그 줄은 옛 칸으로 간다. 그래서 앞섬 · 오래됨은 항목이 아니라 **칸마다** 검사한다: `bucket_start_ms`가 받은 시각보다 6일 넘게 뒤인 묶음과 `end_ms`가 그런 요청별 줄(자원 지표의 `TOO_OLD`와 같은 경계 — `observe:…/metric/MetricEntry.kt:111-115,139,178`, 보관 7일과 하루의 여유), 받은 시각보다 2분 넘게 앞선 묶음 · 줄은 넣지 않고 버린 수를 센다. 나머지는 넣는다. 순번은 버린 칸이 있어도 "받음"으로 적는다(다시 와도 버린다).
- **`at`은 세기만 한다**: 항목의 `at`이 받은 시각보다 2분 넘게 앞섰거나 6일보다 오래됐으면 그 수를 헬스에 따로 센다(시계가 틀린 에이전트의 신호). 항목은 버리지 않는다 — 에이전트는 `XADD`에 성공했으므로 다시 보내지 않고, 항목을 통째로 버리면 그 범위의 줄이 조용히 사라진다.
- **항목 전체를 버리는 경우**(이유를 세고 확인한다 — 자원 지표와 같은 방식): 모르는 `v`, 칸 빠짐, `generation` · `seq` 꼴 틀림, body 32KB 초과 · JSON 아님 · 꼴 틀림.
- **스트림 상한에 밀려 사라진 항목 — 복구하지 않고 드러낸다**: `(server, generation)`마다 받은 가장 큰 순번을 두고, 순번의 틈의 수를 헬스와 지도에 낸다. 빈 항목도 순번을 쓰므로 틈은 곧 잃은 것이다. 다시 온 같은 순번과 차례가 늦게 온 순번은 틈이 아니다(늦게 와서 메워지면 틈에서 뺀다).
- **읽기 진도 · 아직 채워지는 칸**: 관측 서버는 서버마다 "순번이 틈 없이 이어진 항목들의 가장 큰 `at`"을 **읽기 진도**로 조회 응답에 싣는다. 지도(T8)는 `읽기 진도 − 30초`보다 뒤에서 끝나는 칸을 "채우는 중"으로 표시하고, 수치의 판정(느림 · 오류율의 색)에 쓰지 않는다. 읽기 진도가 2분 넘게 멈추면 그 서버를 "수신 지연"으로 보인다.
- **모르는 칸은 무시한다**(7.2).
- **보관 · 5분 묶음**: 요청별 줄 7일, 구간 묶음은 원본 7일 뒤 5분 묶음 30일(명세 2절, ④ 와 같은 기간 — `docs/cross-cutting/plans/2026-11-24/resource-metrics/requirement-spec.md:62`). 칸은 늦게 채워질 수 있으므로(6일까지) 5분 묶음은 그 구간의 원본 행이 늘면 다시 계산하고, 원본을 지우기 전에 마지막으로 계산돼 있어야 한다. 받은 열쇠는 원본 행과 함께 지워진다(7일). 7일 넘게 대기한 순번은 사실상 없고(그사이 로그가 돌려진다), 와도 칸마다의 오래됨 검사(6일)가 막는다.
- **배포 순서**: 관측 서버(T6)를 먼저 올린 뒤 에이전트(T5)를 올린다. 따로의 스트림이라 순서가 바뀌어도 자원 지표에는 영향이 없고, 통신 항목은 상한 안에서 기다린다.

**T6 의 테스트 설계에서 정한 것(11-26 — 위 문단과 어긋나면 이 줄이 우선)**
- **읽기 진도와 틈의 확정**: 읽기 진도는 세대마다 관측 서버가 **처음 본 순번**부터 센다 — 처음 본 순번이 1 이 아니면 그 앞은 틈이 아니고, 조회 · 헬스의 `first_seq_seen` 으로 드러낸다. 틈난 순번은 그보다 뒤의 순번을 처음 받은 때부터 **10분**(`TRAFFIC_GAP_WAIT`)이 넘게 지나도록 오지 않으면 **잃음으로 확정**하고, 읽기 진도는 그 틈을 넘어 다음으로 이어진 항목까지 나아간다(정확히 10분이면 아직 기다린다). 확정 뒤 그 순번이 오면 저장하고 틈의 수를 하나 줄이며 진도는 그대로다. 틈의 수는 세대마다 0 아래로 내려가지 않는다. 까닭: 문자 그대로 "틈 없이 이어진 항목까지"로 두면, 스트림 상한에 밀려 영영 오지 않는 순번 하나가 그 서버의 진도를 영원히 멈춰 계속 "수신 지연" · 모든 칸이 "채우는 중"이 된다.
- **그 줄만 버리는 경우**: 요청별 줄의 경로에 `?` 가 있거나 주소 꼴(IPv4 · IPv6, 퍼센트 인코딩 포함)이 들어 있으면 **그 줄만** 버리고 `requests_rejected` 로 센다 — 항목과 구간 묶음은 그대로 저장한다(에이전트가 막는 것을 관측 서버가 받는 쪽에서 한 번 더 막는다).
- **오류율**은 5xx ÷ count 다(4xx · 499 는 오류가 아니다).
- **조회 경로**(이 문서에 없던 것 — T6 이 정했다): `GET /traffic/map?from=&to=`(기본 5분 · 최대 24시간) · `GET /traffic/series?service=&caller=&class=&from=&to=`(기본 1시간 · 최대 31일) · `GET /traffic/requests?request_id=`(최대 500 구간 · 넘치면 `truncated`). 인증 · 봉투 · 오류는 지표 조회와 같다. 답의 `servers[]` 에 서버마다 `read_progress_at` · `receive_delayed` · `sequence_gaps` · `first_seq_seen` · `missing` · `requests_dropped` · `requests_rejected`.

> **11-26 덧붙임(T6 리뷰)**: 틈의 확정은 **뒤의 항목을 받을 때** 한다 — 뒤에 아무것도 오지 않으면 확정되지 않는다(에이전트가 살아 있으면 30초마다 빈 항목이 온다). 처음 본 순번은 그 세대에서 받은 가장 작은 순번이다(먼저 커밋된 순번이 아니다). 요청별 줄은 경로에 날것 `?` · `%3F` · 주소 꼴이 들면 버린다 — IPv4 꼴은 판 번호(`/release/1.2.3.4`)도 버린다(받아들인 한계 · `requests_rejected` 로 드러남). 한 칸의 `count` · `buckets` 값은 10억까지.
> **11-26 덧붙임(T6 리뷰 루프 2)**: 항목 안의 세는 수(`count` · `buckets` · `status` 의 각 값 · `requests_dropped`)는 모두 10억 이하다. 읽기 진도는 **뒤로 갈 수 있다**(처음 본 순번이 낮아지고 그 사이에 잃은 순번이 있을 때 — 틈이 확정되면 다시 나아간다): T8 의 화면은 진도가 나아가기만 한다고 가정하지 않는다.
> **12-13 덧붙임(traffic-map-flow task 01)**: `GET /traffic/map` 의 `edges[]` 마다 `by_server[]` 를 덧붙인다 — 그 선의 칸을 기록한 서버(항목의 `server` = 접속 기록을 읽은 에이전트의 서버)마다 한 줄 `{server, count, status, error_rate, p50, p95, max_ms, filling_count}`. 선과 같은 계산(수치는 채워진 칸만 · 채우는 중인 칸의 요청 수는 `filling_count` · 채우는 중의 경계는 그 서버의 읽기 진도 − 30초)을 그 서버의 칸에만 한 것이다. 서버 이름순, 선마다 한 줄 이상. 서버마다의 `count` · `filling_count` · `status` 를 더하면 선의 값이다. `p50` · `p95` · `max_ms` · `error_rate` 는 서버마다 따로 낸 값이라 더하거나 평균 내지 않는다. 기존 칸은 그대로다(덧붙이기만 — 7.2).

## 5. nginx 를 거치지 않는 연결

### 5.1 지금 의존 서비스의 상태를 내는 곳 (조사)

이미 의존 서비스의 상태를 내는 경로는 넷이다. 응답 시간을 싣는 곳은 하나도 없다.

| 서비스 · 경로 | 본문 | 보는 의존 | 근거 |
|---|---|---|---|
| backend `GET /api/health/dependencies` | `{status, components:{<이름>:{status:"UP"\|"DOWN", detail?}}}`, 항상 200, 전체 3초 | elasticsearch · embedding · redis(퀴즈 브랜치에서 postgres 추가) | `backend:…/shared/api/DependencyHealthController.kt:29-45,64-73` |
| llm `GET /health` | `{status:"ok"\|"model_missing"\|"ollama_unreachable", model}`, 실패는 503 | ollama | `llm:wrapper/src/app/api.py:179-198` |
| observe `GET /health` | `{status:"ok"\|"unreachable"\|…, failure:"redis …; database …", …}`, ok 만 200 | redis · postgres(구성 요소별 칸 없이 글 하나) | `observe:…/collect/CollectorHealth.kt:45-72` |
| alert `GET /monitors` | `{monitors:[{name, status, down_since, reason}]}`(비밀값 머리글) | 감시 대상 10개 | `alert:…/AlertController.kt:85-94` |

front 와 admin 의 헬스는 자기 상태만 낸다(`admin:src/app/api/health/route.ts:9-12`). 로그 · 지표 스트림으로 가는 Redis 연결(front · admin · backend · llm · ci-cd)은 실패를 삼키고 아무 데도 내지 않는다(예: `front:src/shared/lib/logger.ts:34-36`, `ci-cd:internal/shared/logger.go:55-58`).

> **12-11 덧붙임(알림 경로의 감시 — `2026-12-11/alert-path-watch`)**: observe `GET /health` 의 `metrics` 에 `oldest_undelivered_alert_age_seconds`(정수 · 초)가 더해진다 — `undelivered_alerts` 와 같은 줄(거절된 것 제외 · 그 버전이 모르는 규칙의 줄 포함) 가운데 가장 이른 생성 시각부터 응답 시각까지(관측 서버의 시계로 계산 · 버림). 미발송이 없으면 0, 바퀴가 아직 세지 못했거나 마지막에 읽지 못했으면 -1(`undelivered_alerts` 와 같은 관례). 칸이 없으면 옛 버전이다. `status` 와 HTTP 상태는 이 칸과 무관하다(`observe:…/metric/MetricHealth.kt`). **읽는 쪽**: alert 의 감시 `observe-undelivered` 가 이 칸이 기준(기본 600초) 이상이면 문제로 판정하고, 음수 · 칸 없음 · 수가 아닌 값 · 닿지 못함은 판정하지 않는다. alert `GET /monitors` 에는 이 감시가 다른 대상과 같은 네 칸으로 나온다(판정하지 못하는 동안은 `UNKNOWN` + 까닭 — 문제 중이면 `DOWN` 유지).
>
> **12-12 덧붙임**: 같은 `metrics` 에 `oldest_undelivered_alert_last_failure`(글)가 더해진다 — 나이를 정한 그 줄(가장 오래된 미발송)에 적힌 마지막 실패의 까닭 — 값은 넷 가운데 하나다: `not_configured`(알림 서버 주소가 빔) · `http <세 자리 코드>`(알림 서버의 응답) · 예외 종류 이름(예: `ConnectException`) · 저장된 글이 이 꼴이 아니면 `other`. 미발송이 없거나 시도 전이거나 읽지 못했으면 빈 글. 주소 · 비밀값 · 예외의 본문은 싣지 않는다. `last_dispatch_failure`(보내기 바퀴가 예외로 끝났을 때의 예외 종류)와 다른 칸이다. **읽는 쪽**: alert 의 `observe-undelivered` 감시가 알림의 "마지막 실패"에 이 칸을 싣고, 비었거나 없으면 `last_dispatch_failure` 를 싣는다 — 판정에는 쓰지 않는다.

### 5.2 점선을 그리려면 더 필요한 것 (T9)

지도가 점선(연결됨 / 끊김 + 응답 시간)을 그리려면 세 가지가 더 필요하다. 첫째, 의존 상태의 본문이 한 꼴이어야 한다: `{status, components:{<의존>:{status:"UP"|"DOWN", took_ms, detail?}}}`. backend 는 `took_ms`만 더하면 되고, llm 과 observe 는 지금 칸을 두고 `components`를 더한다(칸을 더하는 것이라 admin 상태 화면 — `admin:src/features/status/lib/status-overview.ts:209-212` — 은 깨지지 않는다). 둘째, 누가 주기적으로 부를지다. 이 규약은 에이전트가 자기 서버의 의존 상태 경로를 항목마다 한 번 불러 `dependencies`에 싣는 것을 권하고, 정하는 것은 T9 다. 셋째, 싣는 꼴이다: `{"service":"backend","dependency":"elasticsearch","status":"up"|"down","took_ms":12|null,"checked_at_ms":…}`(`took_ms`는 4.3). 다시 보내는 항목이 같은 내용이 되도록, 그 항목에 싣기로 한 결과는 읽은 자리의 파일에 범위와 함께 적는다(4.4). 의존 이름은 `elasticsearch` · `embedding` · `redis` · `postgres` · `ollama`로 닫는다. Redis 스트림 연결의 상태는 지금 내는 곳이 없어 첫 판에서 그리지 않는다.

## 6. 엣지

엣지 구간에 이 규약이 요구하는 것은 넷이다. 엣지의 nginx 는 3절과 같은 형식(`service`는 `edge`, `slot`은 `""`)으로 접속 기록을 쓴다. 엣지는 방문자가 보낸 `X-Request-Id` · `X-Caller-Service`를 버리고 ID 를 새로 만들어 집으로 넘긴다. 엣지의 에이전트는 4절과 같은 항목(`server`는 엣지의 이름)을 만들어 집으로 보내기만 하고, 집 안으로 들어오는 새 문을 열지 않는다. 그 길은 기존의 엣지 → 집 길 위에서 비밀값 머리글로 간다 — 엣지 감시자가 이미 쓰는 front 의 사건 중계(`front:src/app/api/ops/alert-events/route.ts`, `src/features/ops/lib/alertRelay.ts:22`)와 같은 방식이 후보이고, 집에서 받는 쪽은 항목을 고치지 않고 `traffic` 스트림에 넣는다(T11 이 정한다).

**T11 의 전환 순서**는 셋이다. 먼저 사용자가 아래 1~2 를 확인해 주고, 엣지 nginx 가 방문자의 ID 를 버리고 새로 만들게 바꾼다(엣지 변경은 내용을 보이고 사용자 확인 뒤 — 명세 2절). 다음으로 엣지의 접속 기록과 에이전트를 켠다. 이어서 front 의 `edge-allow.conf`를 서버의 설정 폴더에 먼저 놓은 뒤 front nginx 에 `include`를 더한다(파일이 없으면 `nginx -t`가 실패한다 — 3.3). 이때부터 엣지 연결이 `outside`가 아니라 `edge`로 기록된다. 마지막으로 집의 front · admin nginx 가 엣지 값을 받는 줄(3.3 의 `(01|1[01]):`)을 켠다 — 전환 시험에 `01`(사설) · `10`(엣지, 공인 주소) · `11`(엣지, 사설 주소) 셋을 모두 넣는다. 이 마지막 단계 전에는 집이 엣지의 ID 를 버리므로, 엣지 구간과 집 구간이 추적 화면에 **따로의 요청**으로 보인다.

엣지의 설정은 이 PC 에 없어 추측해 적지 않았다. 아래는 사용자가 엣지 · 서버에서 확인해 줄 것이다.

1. 엣지 nginx 가 집으로 넘길 때 `X-Request-Id`를 어떻게 하는가 — 방문자의 값을 그대로 넘기는가, 지우는가, 덮어쓰는가.
2. 방문자가 보낸 다른 머리글(`X-Caller-Service` 같은 이름 모를 머리글)을 그대로 넘기는가.
3. 엣지 nginx 의 지금 `log_format` · `access_log`(접속 주소 · 쿼리가 들어 있는가)와 기록이 가는 곳(파일 · 도커 · journald).
4. 엣지 nginx 가 도커 안에서 도는가, 호스트에 깔려 있는가. 엣지의 CPU 종류(에이전트를 어떤 대상으로 빌드할지).
5. 엣지가 집으로 보내는 대상(front · admin 포트 외에 있는가)과, 그 연결이 집에서 `edge-allow.conf`의 주소로 보이는가(front 에 같은 파일을 놓기 전에 — T11). 엣지 감시자의 연결도 같은 주소인가.
6. 엣지의 시계 동기(NTP) — 관측 서버는 2분 넘게 앞선 칸을 더하지 않고 버린다(4.5).
7. 엣지 → 집 길에 30초마다 최대 32KB 를 더 실어도 되는가 — 그 길의 크기 제한 · 비밀값.
8. (서버) 서버에 바깥에서 닿는 IPv6 주소가 있는가, 도커의 포트 중계 방식(`userland-proxy` 사용 여부)은 무엇인가 — 1.3 의 사설 판정이 게이트웨이 주소에 속지 않는지.
9. (서버) 알림 서버의 `MONITOR_FRONT_URL`이 LAN 주소인가 공개 도메인(엣지 경유)인가 — 공개면 front 헬스가 `caller: edge`로 들어와 방문으로 세어진다. 각 `MONITOR_*_URL`에 경로 접두사가 있는가(있으면 3.6 의 헬스 경로가 맞지 않는다).

## 7. 조각별로 지킬 것 · 규약의 판

### 7.1 저장소별 할 일

| 조각 | 저장소 | 할 일 |
|---|---|---|
| T2 | front | 들어온 `X-Request-Id`를 읽어 backend · alert · master 를 부를 때 싣는다(1.4 #1~4). 배포 · sync 중계는 본문을 그대로 넘기고 `job=` 한 줄을 남긴다(1.2) |
| T2 | backend | llm 호출에 머리글도 싣는다(#5). 처리 못 한 예외에서 들어온 ID 를 쓴다(#6) |
| T2 | alert | 감시 · 자리 확인의 주기 호출(`…/monitor/MonitorProbe.kt:23`, `…/monitor/ActiveSlot.kt:17-23`)마다 새 추적 ID 를 싣는다(1.2) |
| T2 | observe | 알림 서버로 보내는 호출(`…/threshold/AlertSender.kt:48`)에 새 추적 ID 를 싣는다(1.2) |
| T2 | llm | 머리글 `X-Request-Id`를 추적의 ID 로 쓴다. 본문과 다르면 머리글을 쓰고 경고 한 줄 |
| T2 | admin | 로그인의 ID 꼴에 밑줄을 받는다(`login/route.ts:34`). 다른 서버를 부르는 곳에 ID 를 싣는다(#7) |
| T2 | ci-cd | 받는 ID 에 사설 대역 판정을 더한다(#10). 응답 머리글로 돌려준다. 들어온 요청 없이 시작되는 호출(배포의 진행 · 알림 서버로 보내기 — `internal/shared/alert.go:35-41`)은 새 추적 ID 를 싣고, 일의 ID 가 있으면 `job=` 잇는 줄(1.2) |
| T4 | nginx 여섯(front · backend · llm · alert · observe · admin) | 3.3 의 예시 · 응답 머리글 · compose `logging:`. front 의 `$from_edge`는 0(기본값) — 엣지에서 온 ID · 호출자를 아직 믿지 않으며 요청 ID 는 front 의 nginx 에서 새로 시작한다. 3.5 의 테스트 |
| T4 | ci-cd | 마스터 · 에이전트가 3.4 의 줄을 표준 출력에 쓴다. compose `logging:` |
| T4 | 앱 여섯(front · backend · admin · alert · observe · ci-cd) | 다른 서비스를 부르는 모든 곳에 `X-Caller-Service`(상수). 1.4 의 호출처와 헬스 호출 — 알림 감시(`alert:…/monitor/MonitorProbe.kt:23`) · 알림 자리 확인(`alert:…/monitor/ActiveSlot.kt:17-23`) · 에이전트의 배포 헬스(`ci-cd:internal/agent/pipeline.go:241`)와 자리 확인(`probeSlot` — `ci-cd:internal/agent/bluegreen.go:93-94`, `pipeline.go:133`) · admin 자원 조회(`admin:src/features/resources/lib/resource-metrics-client.ts:249`) · front 의 배포 상태 · 알림 헬스 중계(`front:src/features/deploy/lib/relay.ts:45`, `src/features/ops/lib/alertRelay.ts:15`). 경로에 비밀이 없는지 훑는다(3.2) |
| T5 | ci-cd agent | 도커 로그 읽기(지금 없음 — `internal/agent/docker_api.go`, 표준 출력만) · 3.6 의 갈래 · 4.2~4.4 의 항목 · 계산 · 읽은 자리의 파일(먼저 적고 보낸다 · 세대 · 순번 · 부모 디렉터리 `fsync` · 경우표 · 돌려졌음의 판정) · 몰렸을 때 범위 자르기 · 시각이 줄어듦을 헬스에 셈 · `traffic` 스트림. `SERVER_NAME`이 없으면 보내지 않는다. 합격 시험: 같은 시각의 줄을 `to`를 적기 전후로 더하고 다시 시작해도 한 번씩만 읽힌다 |
| T6 | observe | `traffic` 스트림의 두 번째 수집 · 4.5 의 규칙(추가만 하는 원본 행 · 첫 문장의 `ON CONFLICT DO NOTHING` · 칸마다의 앞섬 · 오래됨 · `at`의 진단 셈 · 순번의 틈 · 읽기 진도) · 보관 · 원본 행이 늘면 5분 묶음 다시 계산 · 조회 |
| T8 | admin | 지도의 SSE 경로를 정해 3.3 의 `location`과 3.6 의 `stream` 표에 더한다. SSE 는 30초보다 짧은 간격으로 주석 줄을 보낸다(admin nginx 의 읽기 시간 제한 30초 — 3.3). 읽기 진도로 "채우는 중" 칸 · "수신 지연" 서버 · 순번의 틈을 보인다(4.5) |
| T9 | backend · llm · observe · ci-cd | 5.2 의 본문 꼴과 `dependencies` |
| T3 · T7 | admin | 로그 이름 `ci-agent-<서버>`를 `ci-agent`로 읽는다(2.1). `job=` 줄로 일의 ID 를 찾는다(1.2) |
| T11 | ci-cd(+ 엣지 · front) | 6절의 순서 — 확인 목록의 답을 받은 뒤. front 의 `edge-allow.conf`를 서버에 먼저 놓고 front nginx 에 `include`를 더하는 것도 여기서 한다 |

### 7.2 판

접속 기록 줄의 `v`(수)와 스트림 항목의 `v`(글, `"1"`)는 따로 센다. 칸을 더하는 것은 호환이라 판을 올리지 않는다. 칸을 빼거나 이름 · 형 · 단위 · 뜻을 바꾸는 것(분포의 경계, 갈래의 뜻, 호출자 목록에서 이름을 빼는 것 포함)은 판을 올린다. 받는 쪽은 모르는 칸을 무시하고, nginx 줄에 없는 `loopback`은 거짓으로 읽고, 모르는 판은 버리고 이유를 센다(관측 서버의 `unsupported_version` — `observe:…/metric/MetricEntry.kt:91-92` — 와 같은 방식). 호출자 목록에 이름을 더하는 것은 호환이지만 여섯 nginx 와 ci-cd 앱을 함께 바꿔야 한다 — 바꾸지 않은 쪽은 새 이름을 `outside`로 센다. 3.6 의 경로표에 경로를 더하는 것은 호환이다. 관측 서버는 칸에 **더하므로**, 판이 다른 항목은 같은 칸에 더할 수 없다 — 예를 들어 분포의 경계가 바뀌면 옛 칸의 `buckets`와 새 칸의 `buckets`는 칸마다 뜻이 달라 더하면 틀린 분포가 된다. 그래서 판을 올리는 것은 관측 서버가 판마다 칸을 따로 두고 화면이 판의 경계에서 나눠 보인다는 뜻이다. 판을 올릴 때는 받는 쪽(관측 서버)이 두 판을 함께 읽게 먼저 올리고 보내는 쪽을 뒤에 올린다.

## 8. 판정함 · 아직 모르는 것

**판정함**(실행으로 확인한 것):

- 11-25 T1 작성자: 이 PC 의 `nginx:1.27-alpine`에 3.3 의 예시를 올려 실행 — 설정 검사 통과, 표시 글자 · 주소 0건, 칸 14개(nginx 줄), 모든 줄이 JSON, `X-Caller-Service: FRONT` → `front`(map 의 문자열 열쇠는 대소문자 무관), 꼴 틀린 ID · 사설 대역 밖 연결의 ID 와 호출자가 버려짐, 1100자 경로가 1024자로 잘리고 `path_truncated: true`, 절대 주소 꼴의 요청 줄도 경로만, 응답 머리글에 ID.
- 11-25 리뷰어(Opus): 실제 nginx 로 25가지 경우를 실행 — 표준 출력에 주소 · 쿼리 · 리퍼러 · User-Agent · 쿠키 · 인증 머리글 0건, 400 · 414 · 505 에서도 JSON 이 깨지지 않음. `upstream_*`의 없음이 `""`와 `"-"` 두 꼴로 나옴(499 가 두 꼴). `HEAD /health/`가 그대로 기록됨. nginx 이미지가 시작할 때마다 표준 출력에 줄 9개를 씀. `/search;q=…` · `/search%3Fq=…`가 `path`에 그대로. 도커 시각이 `ts`보다 0.57~1.67ms 늦음. `json-file`이 0x80 이상 바이트를 U+FFFD 로 바꿈. 502(뒤쪽 이름 못 찾음)에서 오류 기록에 주소 · 쿼리.
- 11-25 리뷰 반영 뒤 T1 작성자: 고친 3.3 의 세 예시(IPv6 를 더한 `geo` · 머리글 넷 · SSE `location`)를 그대로 올려 재실행 — 설정 검사 통과. `[::1]`에서 온 ID · 호출자가 받아짐(`req-v6_ok` · `front`). 칸은 모든 줄 14개(nginx 줄), 쿼리 표시 글자 · 주소 0건. `;` · `%3F` 뒤의 글자는 3.2 대로 `path`에 남음(`/search;q=…`, `/search%3Fq=…`). SSE `location`을 지난 줄도 같은 형식. 표준 출력의 규약 밖 줄 9개(이미지의 시작 줄)를 다시 봄.
- 11-25 4절 재점검(리뷰어 실측, Docker 29 · `json-file`): `since`가 나노초 9자리를 받고 기준 시각의 줄을 포함함 · 시각으로 거름 · 두 번 읽으면 바이트까지 같음 · 같은 나노초 시각의 줄 0/140,000 · 돌린 뒤 `since=<옛 자리>`는 남은 가장 오래된 줄부터 · 표준 출력과 오류를 섞으면 시각이 뒤로 감(15,312/90,000), 표준 출력만은 0/60,000.
- 11-25 T4 검증 도구(`tools/traffic-access-log-check/`, 실제 nginx): `X-Request-Id` 머리글이 둘이면 nginx 가 이어 붙여 꼴 검사에 걸려 새 ID 를 만든다 · 대문자 호출자는 소문자로 기록된다 · 이름을 찾지 못한 upstream 의 502 는 `upstream_status` · `upstream_time`이 `""` · 499 의 `upstream_time`은 수 · 요청 줄을 해석하지 못한 응답은 `method` · `path`가 `""`.

**이 설계로 바꾼 까닭**(11-25 재점검 — 같은 자리를 두 번 고쳐도 또 깨져 정지 규칙으로 바꿨다): 앞 설계는 nginx 시각으로 자른 30초 윈도우 하나를 바뀌지 않는 항목으로 삼았다. 그런데 줄이 도착하는 차례 · 도커가 받은 시각 · nginx 가 찍은 시각이 서로 달라, 윈도우를 "언제 닫는가"를 정하는 순간마다 경계의 줄이 두 번 세어지거나 빠졌다(다시 시작 뒤 다음 윈도우 앞 5초의 줄이 빠짐 · 벽시계로 닫은 직후의 줄이 빠짐 · 컨테이너가 여럿일 때 닫기의 정의가 둘). 지금 설계는 시각이 아니라 읽은 범위로 항목을 정하고, 시각은 칸을 고르는 데에만 쓴다. 같은 길(윈도우를 닫아 항목으로 삼기)로 돌아가지 않는다.

**아직 모르는 것**(`[구현 검증]`):

- `local` · `journald` 드라이버에서 0x80 이상 바이트가 어떻게 남는가 — T5.
- 32KB 안에 실제로 몇 줄이 드는가(4.2 의 약 90줄은 어림) — T5 의 실측(로컬): 요청 300줄을 몰아넣은 항목에 100줄 · 32,550바이트, 테스트의 고정 항목은 71줄 · 32,627바이트(경로 길이에 따라 다르다). 서버의 실제 줄로는 T10 에서 잰다.
- **도커의 로그 읽기 비용은 남은 로그의 크기에 비례한다** — T5 리뷰의 실측(로컬 · Docker 29 · `json-file`): 260MB(65만 줄)에서 `since=지금` 으로 읽어도 3.9~4.2초 · dockerd CPU 5.3~5.8초, 10MB × 3 이면 약 0.5초. 약 650MB 를 넘으면 에이전트의 읽기 기한(10초)에 걸린다(외삽). 그래서 읽을 nginx 컨테이너의 `logging:` 상한(3.3 의 compose)이 **필수**다. 서버의 Docker 판 · 실제 부담은 T10.
- 에이전트가 읽지 못하는 것: `tty: true` 로 띄운 컨테이너(프레임 머리가 없다 — 늘 `unreadable`). 자리가 한 번도 잡히지 않은 채 로그가 2초 몫보다 작게 돌려지면 잃은 줄이 `rotated` 로 드러나지 않는다(운영의 상한에서는 생기지 않는다).
- 자원 지표 항목의 실제 크기(4.1 의 어림) — T5 에서 서버의 항목을 잰다.
- 서비스마다 경로에 비밀이 실리는 곳이 없는가 — T4.
- Next.js 의 서버 화면(`page.tsx`)에서 들어온 머리글을 읽는 법 — T2.

**알고 두는 한계**: 스트림 상한에 밀려 사라진 항목의 수치는 되살리지 못하고 순번의 틈으로만 드러난다(4.5) — 에이전트가 관측 서버의 소비 확인까지 범위를 붙드는 안은 고르지 않았다(에이전트가 관측 서버의 소비 상태를 알아야 해서). 세대가 바뀌기 직전 꼬리에서 잃은 것은 순번의 틈으로 보이지 않고 `cursor_lost`로만 보인다. 호스트의 시계가 뒤로 뛰면 그 뒤의 줄이 읽히지 않을 수 있다(4.4 — 에이전트의 헬스에 센다).

**이 규약 밖의 위험**: 로그 · 지표 · 통신 스트림이 함께 쓰는 backend 의 Redis 에 메모리 상한(`maxmemory`)이 없다(`backend:docs/design/implementation-verification.md:10`). 스트림마다 개수 상한은 있지만 Redis 전체가 서버의 메모리를 얼마나 쓸지는 막지 않는다. 서버 운영의 후보로 남긴다.

**서버 미확인**: 지금 서버의 nginx 가 실제로 무엇을 쓰는지, 도커 데몬의 기본 로그 드라이버 · 상한.
