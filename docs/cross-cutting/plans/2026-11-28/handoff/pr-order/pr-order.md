# PR 순서표의 밑감 (2026-11-28 · 읽기 전용 조사)

표기: **[확인]** = 이 조사에서 명령을 돌려 본 것 · **[추정]** = 돌려 보지 못하고 diff · 문서에서 읽어 낸 것.
쓴 명령: `git for-each-ref` · `rev-list --count` · `merge-base` · `merge-tree --write-tree`(가지 끝 둘씩) · `diff` · `log` · `show` · `gh pr list/view` · `gh api …/commits/main`(GET — 원격 main 의 끝을 읽는 데만).

## 0. 먼저 알아 둘 것 [확인]

- **앞선 병합은 모두 병합 커밋이다(스쿼시 아님).** 여덟 저장소에서 병합된 PR 의 `mergeCommit` 은 모두 부모가 둘이다 — ci-cd #28(`59e4d08` = `5314245` + `2f2c3c9`) · observe #3(`eca413d` = `b9a7635` + `b576cd2`) · admin #3(`7a77b54` = `018e8a6` + `09a9f3d`) 포함. 그래서 "겹친 커밋이 다시 보인다"는 문제는 없다 — 쌓인 가지를 base=main 으로 차례로 올리면 PR 에는 자기 몫의 커밋만 보인다. **이번에도 병합 커밋으로 병합한다. 스쿼시를 한 번이라도 쓰면 그 위에 쌓인 가지 전부에서 앞 가지의 커밋이 다시 보이고 충돌한다.**
- **admin 의 로컬 `origin/main` 이 낡았다**: 로컬 `018e8a6` · 원격 `7a77b54`(PR #3 visit-screen 이 들어간 판). 로컬에서 `origin/main` 과 비교하면 "충돌 없음"으로 나오지만 실제 원격 main 과는 충돌한다 — PR #2 는 GitHub 에서 이미 `CONFLICTING`. 아래 admin 의 판정은 `feat/visit-screen`(원격 main 과 같은 내용)을 대신 써서 냈다. 올리기 전에 `git fetch` 가 필요하다(이 조사는 fetch 하지 않았다).
- 로컬 `main` 이 뒤처진 저장소: observe(12 뒤) · ci-cd(5 뒤). 가지들은 영향이 없다(ci-cd 의 사슬은 원격 main 의 `2f2c3c9` 위에 있다 · observe 의 가지는 `b9a7635` 에서 나왔고 원격 main 은 그 뒤에 visit-tracking 12 커밋을 얹었다).
- 메인이 준 쌓임 · 커밋 수는 모두 맞다. 다른 점 둘: ① admin `feat/incident-analysis` 는 한 줄이 아니라 **`feat/incident-evidence` 와 `feat/claude-usage` 를 병합한 가지**다(병합 커밋 `0a85c68` · `d2ec851` — 자기 몫 12 = evidence 6 + 분석 4 + 병합 2) ② claude `feat/claude-runner` 는 로컬 main(`715a02b` "저장소 시작") 위로 8 커밋(시작 커밋까지 9).
- 충돌의 수: **파일 21개**(front 2 · backend 4 · observe 6 · admin 9 · llm · alert · ci-cd · claude 0) — `conflicts.tsv` 의 줄로는 41(가지 쌍 × 파일). 코드를 손으로 합쳐야 하는 것은 observe 의 `CollectorHealth.kt` · `ObserveConfiguration.kt` · `ObserveSchedule.kt` 와 backend 의 `GitRepository.kt` 넷이고, 나머지는 "양쪽 줄을 모두 남긴다"(한 줄짜리 목록 · import · README · 설정의 같은 자리).

## 1. 저장소마다 PR 의 차례

공통: base 는 모두 `main` · 병합은 모두 **병합 커밋**(까닭 = 0절) · 앞 PR 이 병합된 뒤에 다음 PR 을 연다(먼저 열어 두면 앞 가지의 커밋이 함께 보인다).
묶음 번호: ⑤ 방문 기록 · ⑥ 버전 재배포 · ⑧ 문서 이력 · ⑨ 로그 알림 · ⑩ 퀴즈 · ⑪ Claude 실행 자리 · ⑫ 문제 화면 · ⑬ 통신 지도(T2 요청 ID · T4 nginx 접속 기록 · T4b 호출자 머리글 · T5 에이전트 · T6 관측 수집 · T7/T8 추적 · 지도 · T9 의존) · ⑭ 실습.

### ci-cd — 병합해도 배포되지 않는다(워크플로 없음 [확인]) · 서버에서 손으로 올린다

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | feat/deploy-failure-output | 배포 실패의 전체 출력(⑫ 12-2) | 11 | — | 없음 | 마스터 · 에이전트를 함께 새 판으로 · `DEPLOY_OUTPUT_DIR`(비면 기본) |
| 2 | feat/claude-service | 배포 대상에 claude(⑪) | 2 | 1 | 없음 | 마스터 `AGENT_URL_CLAUDE` · `.158` 에이전트 `DEPLOY_DIR_CLAUDE` · `DEPLOY_SVC_CLAUDE` · `DEPLOY_HEALTH_CLAUDE` · `DEPLOY_TEST_CONTEXT_CLAUDE` |
| 3 | feat/traffic-agent | 에이전트의 접속 기록 수집(⑬ T5) | 4 | 2 | 없음 | 서버마다 `.env.agent` 에 `TRAFFIC_CONTAINERS` · `SERVER_NAME` · `LOG_REDIS_URL` · compose 의 `./data-agent:/data` — **설정은 T4(nginx 로그 상한)와 observe T6 뒤에 넣는다**(설정이 없으면 수집만 꺼진 채 돈다 — QA 13-9a) |
| 4 | feat/request-id-through | 마스터의 추적 ID(⑬ T2) | 4 | 3 | 없음 | — |
| 5 | feat/caller-header | ci-master · ci-agent 머리글(⑬ T4b) | 2 | 4 | 없음 | — |
| 6 | feat/traffic-access-lines | 마스터 · 에이전트 자신의 접속 줄(⑬) | 4 | 5 | 없음 | — |
| 7 | feat/traffic-stream-admin | 어드민 SSE 를 stream 갈래로(⑬) | 2 | 6 | 없음 | — |

한 줄 사슬이고 원격 main 과 충돌이 없다 [확인 — 끝 `42f3151` × `origin/main` clean]. 배포가 없으므로 일곱을 하루에 차례로 병합해도 서버는 그대로다.

### claude — 원격이 없다 [확인: `git remote` 비어 있음 · GitHub 에 저장소 없음(404)]

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 0 | main | 저장소 시작 | 1 | GitHub 저장소 만들기 · main push(사용자 확인) | — | — |
| 1 | feat/claude-runner | 실행 자리(⑪) | 8 | 0 | 없음 | `.158` 에 clone · `.env`(구독 토큰 · 호출용/설정용 비밀값 · `BIND_ADDR`) — QA 0-2 · 0-3 · 11-실행자리 |
| 2 | feat/analysis-purpose | 분석 용도(⑫ 12-3) | 4 | 1 | 없음 | — |
| 3 | feat/failing-health | 이어지는 실패를 헬스로(⑪) | 2 | 2 | 없음 | — |
| 4 | feat/api-key-first | API 키 먼저(⑪) | 4 | 3 | 없음 | API 키의 env [추정 — `.env.example` 을 열어 보지 않았다] |

작업 트리에 `.github/workflows/deploy.yml` 이 있다 — 병합 = 배포가 되려면 ci-cd 의 claude-service(마스터 · `.158` 에이전트 설정)가 서버에 먼저 있어야 한다. 토큰이 없으면 헬스 503 → 배포가 `cd_health` 로 실패한다(QA 0-2).

### backend — 병합 = 배포

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌하는 파일과 푸는 법 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | fix/hidden-docs-read (PR #42 · 열림 · MERGEABLE) | 숨김 글 읽기 막기(⑧ 에서 뗀 것) | 2 | — | 지금은 없음. **뒤의 2 · 3 · 4 에서 충돌을 만든다**(아래) | — |
| 2 | feat/traffic-access-log | nginx 접속 기록(⑬ T4) | 3 | — | 없음 | 배포 뒤 `docker compose up -d --force-recreate nginx`(README — 로그 상한은 컨테이너를 다시 만들어야 걸린다) |
| 3 | feat/study-quiz-progress | 퀴즈 · 공부 기록 DB(⑩) | 20 | **`.env` 에 `STUDY_DB_NAME/USER/PASSWORD` 가 먼저** — compose 가 `${…:?set-in-env}` 라 없으면 compose 가 실패한다 [확인] | #42 가 먼저 들어갔으면 `GitRepository.kt`(readFileAt) — 사슬 쪽 꼴에 `"$sha^{commit}:$path"` 를 넣는다 | `postgres` 컨테이너를 처음 띄우기 [추정 — 배포 에이전트가 자리 밖 서비스를 띄우는지 보지 않았다] |
| 4 | feat/content-history | 문서 이력 · 전체 이력 받기(⑧) | 16 | 3 | #42 가 먼저 들어갔으면 `GitRepositoryReadAtObjectTest.kt`(add/add) — 사슬 쪽. `GitRepository.kt` 도 다시 [추정] | 첫 동기화 때 깊게 받기(시간 제한 300초) |
| 5 | feat/owner-mark | 주인 판정(⑪) | 3 | 4 · `OWNER_COOKIE_SECRET`(없어도 뜬다 — 누구도 주인이 아님) | #42 가 먼저면 `HiddenDocumentPathTest.kt`(add/add) — 사슬 쪽 | `OWNER_COOKIE_SECRET`(admin 과 같은 값) |
| 6 | feat/practice-hidden | 실습 폴더 숨김(⑭ P3a) | 2 | 5 | 없음(뒤 사슬과 clean [확인]) | 이것이 운영에 나간 **뒤** study-note 의 `feat/practice-problems` 병합(QA 14-차례) |
| 7 | feat/claude-auto-escalate | LLM 이 꺼지면 Claude 로(⑪) | 7 | 5 | 없음 | `CLAUDE_RUNNER_URL` · `CLAUDE_RUNNER_SECRET`(비면 넘김 없음) |
| 8 | feat/request-id-through | 추적 ID 를 llm 으로(⑬ T2) | 2 | 7 · **2(T4) 가 운영에** · llm 의 T2 보다 먼저 | 없음 | — |
| 9 | feat/claude-refusal-cause | "못 씀"의 까닭 로그(⑪ 6d) | 1 | 8 | 없음 | — |
| 10 | feat/dependency-took-ms | 의존 칸의 걸린 시간(⑬ T9) | 3 | 9 | 없음 | — |
| 11 | feat/caller-header | X-Caller-Service(⑬ T4b) | 2 | 10 | 없음 | — |
| 12 | feat/redis-persistence | Redis 디스크 저장 AOF(⑤ V6a) | 5 | 3 | `README.md` — 같은 자리에 절: 둘 다 | **Redis 컨테이너를 다시 만든다**(command · 볼륨이 바뀐다 — 메모리의 스트림 · 대화 이력 · 그날의 소금이 사라진다 [추정]) · 곁 서비스 `redis-aof-rewrite` 띄우기 · `scripts/redis-persistence-check.sh` |

- #42 와 사슬은 **같은 수정을 따로 들고 있다** [확인]: 사슬의 content-history 에 같은 수정 둘(`3c36b8e` · `a3437e9`)과 같은 테스트가 있다(테스트 파일의 차이는 `GitRepositoryReadAtObjectTest.kt` 10줄뿐). #42 를 먼저 넣으면 3 · 4 · 5 에서 충돌을 풀어야 하고, #42 를 닫으면 수정은 4 가 나갈 때 함께 나간다(4절의 물음 1).
- 12(redis-persistence)는 3 뒤 어디에나 둘 수 있다. Redis 를 다시 만드는 일이 있으므로 **front 의 방문 기록(⑤)을 켜기 전**에 두는 쪽이 낫다 [추정].

### llm — 병합 = 배포

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | feat/traffic-access-log | nginx 접속 기록(⑬ T4) | 3 | — | 없음 | nginx 컨테이너 다시 만들기 · 포트를 IPv4 에만 묶는다 — QA 0-11 · 0-13 |
| 2 | feat/request-id-through | 머리글의 추적 ID(⑬ T2) | 6 | 1 · **backend 의 request-id-through 가 운영에**(아니면 요청마다 `request id mismatch` 경고 — 동작은 한다) | 없음 | — |
| 3 | feat/dependency-components | 헬스의 의존 칸(⑬ T9) | 3 | 2 | 없음 | — |

### alert — 병합 = 배포 · 한 줄 사슬

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | feat/traffic-access-log | nginx 접속 기록(⑬ T4) | 3 | — | 없음 | nginx 컨테이너 다시 만들기 |
| 2 | feat/request-id-through | 감시 호출의 추적 ID(⑬ T2) | 2 | 1 | 없음 | — |
| 3 | feat/monitor-claude-runner | 감시 대상에 실행 자리(⑪ 6c) | 1 | 2 · **`.env` 에 `MONITOR_CLAUDE_RUNNER_URL` 이 먼저 — 없으면 알림 서버가 뜨지 않는다**(QA 11-감시1) · 실행 자리가 떠 있어야 DOWN 알림이 울리지 않는다 | 없음 | `MONITOR_CLAUDE_RUNNER_URL` |
| 4 | feat/caller-header | X-Caller-Service(⑬ T4b) | 2 | 3 | 없음 | — |

### observe — 병합 = 배포 · 충돌이 가장 무겁다

원격 main 이 visit-tracking(#3)으로 앞서 나가, **두 사슬 모두 main 과 충돌한다** [확인].

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌하는 파일과 푸는 법 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | feat/traffic-access-log | nginx 접속 기록(⑬ T4) | 3 | — | 없음 | nginx 컨테이너 다시 만들기 |
| 2 | feat/log-alerts | 모르는 규칙 건너뛰기(02a) + 로그 무수신(⑨) | 17 | — | main 과 셋: `ObserveConfiguration.kt`(import · collectorHealth 의 인자 — 둘 다) · `CollectorHealth.kt`(visits 칸 + log_alerts 칸을 차례로) · `application.yml`(둘 다) | **설정(`LOG_ALERT_SERVICES` 등)은 배포 뒤 헬스의 `skipped_unknown_rule_alerts` 를 본 다음에 넣는다**(QA 0-10a ③) · 기준값은 QA 0-8 의 조회 뒤 |
| 3 | feat/log-pattern-alerts | 로그 글자 규칙(⑨ · ⑪ 감시3) | 4 | 2 | 자기 몫이 `.env.example` · `README` · `ObserveConfiguration.kt` · `application.yml` 을 다시 고친다 — 2 의 풀이 뒤에 또 충돌할 수 있다 [추정] | `LOG_ALERT_PATTERNS`(두 자리에 같은 값) |
| 4 | feat/traffic-collect | 통신 수치 받기(⑬ T6) | 6 | 에이전트(T5)의 설정보다 먼저 | main(visits + 로그 알림)과: `.env.example` · `README` · `application.yml`(모두 둘 다) · `ObserveConfiguration.kt`(import · 빈 · collectorHealth 인자 — 셋 다) · `ObserveSchedule.kt`(import · 생성자 인자 — 둘 다) · **`CollectorHealth.kt` — 손으로**: traffic 쪽의 `SECTION_READER` · sections 목록 꼴에 visits 칸과 log_alerts 칸을 넣는다(main 쪽의 `UNDEFINED_TABLE` · `SQLException` import 를 지킨다) [풀이는 추정] | `TRAFFIC_*`(모두 기본값 있음) · DB `max_connections` 54 넘게(QA 13-9d) |
| 5 | feat/request-id-through | 알림 호출의 추적 ID(⑬ T2) | 2 | 4 | 자기 몫은 `README` 뿐 | — |
| 6 | feat/dependency-components | 헬스의 의존 칸(⑬ T9) | 2 | 5 | `README`(헬스 칸 표 — 둘 다) · 자기 몫이 `CollectorHealth.kt` 를 다시 고친다 — 4 의 풀이 뒤에 또 충돌할 수 있다 [추정] | — |
| 7 | feat/caller-header | X-Caller-Service(⑬ T4b) | 2 | 6 | 자기 몫은 `README` 뿐 | — |

- 2 를 4 보다 먼저 두는 까닭: ⑨ 의 02a 가 먼저여야 한다(QA 0-10a) · 큰 손 병합(`CollectorHealth.kt`)을 한 번(4)에 모은다.
- `AlertSender.kt`: 두 사슬이 다 고치지만 자동으로 합쳐진다 [확인 — log 쪽은 `AlertDispatcher` 의 KDoc 2줄 · traffic 쪽은 `HttpAlertSender` 의 머리글]. 보내는 곳이 `HttpAlertSender` 하나라 로그 알림도 합친 뒤 추적 ID · 호출자 머리글을 싣는다 — 덮지 못하는 호출처는 없다 [확인: log 사슬의 `HttpRequest.newBuilder` 는 그 한 곳].

### front — 병합 = 배포

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌하는 파일과 푸는 법 | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | feat/traffic-access-log | nginx 접속 기록(⑬ T4) | 3 | — | 지금의 main 과 없음(2 와도 clean [확인]) | nginx 컨테이너 다시 만들기 · 엣지 → front 가 IPv4 인지(QA 0-11) |
| 2 | feat/study-quiz-progress | 퀴즈(⑩) | 10 | backend 3 | 없음 | — |
| 3 | feat/visit-tracking | 방문 기록(⑤) | 8 | 2 · observe 의 visit-tracking(이미 main) | `README.md` — 1 과 같은 자리(라우트 줄): 접속 기록 절 3줄 + 고친 라우트 줄 둘 다 | `VISITS_REDIS_URL` · `VISITS_TRUSTED_PROXIES`(QA 5-6) |
| 4 | feat/owner-mark | 주인에게만 Claude 단추(⑪) | 2 | 3 · backend 5(`GET /api/owner`) | 자기 몫이 `README` — [추정] 다른 자리라 clean | — |
| 5 | feat/claude-auto-escalate | 넘김 표시(⑪) | 4 | 4 · backend 7 | 〃 | — |
| 6 | fix/tree-test-types | 테스트의 형 고침 | 1 | 5 | 없음 | — |
| 7 | feat/request-id-through | 추적 ID 잇기(⑬ T2) | 2 | 6 · **1(T4) 이 운영에**(README 의 "전제") | 자기 몫이 `README` 의 `requestId:` 줄을 고친다 — 1 이 그 바로 위에 줄을 더해 또 충돌할 수 있다 [추정] | — |
| 8 | feat/caller-header | X-Caller-Service(⑬ T4b) | 2 | 7 | 없음 [추정] | — |
| 9 | feat/content-history | 최근 바뀐 글 · 변경 이력 · 옛 판(⑧) | 6 | 2 · backend 4 | `README.md`(라우트 줄 · 절 — 둘 다) · `src/app/wiki/[...slug]/page.tsx`(import 두 줄 — 합친다) + **합친 뒤 고칠 것**(2절) | — |

content-history 를 맨 끝에 두는 까닭: 끝 가지라 풀이가 한 번이고(뒤에 쌓인 가지가 없다), 추적 ID 의 규칙을 새 호출처에 그때 한 번에 입힌다. 앞(2 바로 뒤)에 두면 충돌 없이 들어가지만 3 · 7 에서 README · `page.tsx` 를 사슬 안에서 풀어야 한다.

### admin — 병합 = 배포 · PR 마다 main 과 충돌한다

원격 main 의 visit-screen 이 한 줄짜리 목록 셋(`admin-screens.ts` · `screen-data-imports.test.ts` · `auth-boundary.test.ts`)과 `.env.example` · `README` · `docker-compose.yml` · `server-config.ts` 를 고쳤다. 화면을 더하는 가지는 모두 같은 줄을 고친다 [확인: 가지마다 자기 몫이 닿는 파일을 셈].

| 차례 | 브랜치 | 기능(묶음) | 커밋 | 앞서 있어야 하는 것 | 충돌하는 파일(모두 "둘 다 남긴다") | 서버의 손작업 |
|---|---|---|---|---|---|---|
| 1 | feat/traffic-access-log | nginx 접속 기록(⑬ T4) | 3 | — | 없음 | nginx 컨테이너 다시 만들기(접속 기록이 새로 생긴다) |
| 2 | feat/version-redeploy (PR #2 · 열림 · **CONFLICTING**) | 버전 목록 · 재배포(⑥) | 8 | **ci-cd 마스터가 version-redeploy 판으로 서버에**(#28 은 병합됐지만 ci-cd 는 자동 배포가 없다) | 목록 셋 | 계정 이름에 `@` 가 없는지(QA 0-9) |
| 3 | feat/claude-usage | Claude 사용량 · 상한(⑪) | 6 | 2 · 실행 자리 | 목록 셋 + `.env.example` · `README` · `docker-compose.yml` · `server-config.ts` | `CLAUDE_RUNNER_URL` · `CLAUDE_RUNNER_SETTINGS_SECRET` |
| 4 | feat/incident-evidence | 문제 화면 · 근거 묶음(⑫) | 6 | — | 목록 셋 + `README` (2 · 3 과의 충돌은 `0a85c68` 이 풀어 둔 꼴을 따른다) | — |
| 5 | feat/incident-analysis | 분석 요청(⑫ 12-4) | 4 + 병합 2 | 3 · 4 · ci-cd 1(전체 출력) · claude 2(분석 용도) | 자기 몫이 `nginx.conf` · `.env.example` · `README` · `docker-compose.yml` · `check-client-bundle.sh` · 목록 둘 · `server-config.ts` | `CLAUDE_RUNNER_SECRET` · `LOG_REDIS_URL` |
| 6 | feat/owner-mark | 주인 표시 심기 · 지우기(⑪) | 4 | 5 · backend 5 | 목록 셋 + `.env.example` · `README` · `docker-compose.yml` · `check-client-bundle.sh` · `server-config.ts` | `OWNER_COOKIE_SECRET`(backend 와 같은 값) · `OWNER_COOKIE_DOMAIN` |
| 7 | feat/incident-actions | 문제에서 되돌리기 · 다시 배포(⑫ 12-6) | 6 | 6 | 자기 몫은 `README` 뿐 | — |
| 8 | feat/claude-service | 배포 목록에 claude(⑪) | 4 | 7 · ci-cd 2 | 자기 몫은 `README` 뿐 | — |
| 9 | feat/traffic-map-trace | 요청 추적 · 통신 지도(⑬ T7 · T8) | 12 | observe 4 · ci-cd 3 | 목록 셋 + `README` + `deploy/nginx/nginx.conf`(5 의 `location = /api/incidents/analysis` 와 같은 자리 — location 둘 다) | — |
| 10 | feat/dependency-lines | 지도의 의존 선(⑬ T9d) | 4 | 9 · backend 10 · llm 3 · observe 6 | `.env.example` · `README` · `docker-compose.yml` · `check-client-bundle.sh`(VALUE_NAMES 한 줄) · `server-config.ts` | `LLM_URL` |
| 11 | feat/caller-header | X-Caller-Service(⑬ T4b) | 3 | 10 | 자기 몫은 `README` + **합친 뒤 고칠 것**(2절) | — |
| 12 | feat/request-id-through | 추적 ID 잇기(⑬ T2g) | 5 | 11 · 1(T4) | 〃 | — |

- PR 열둘 가운데 2 · 3 · 4 · 5 · 6 · 9 · 10 은 PR 을 올릴 때마다 main 을 그 가지에 병합해 풀어야 한다(앞 PR 에서 푼 것이 다음 가지에는 없다 — 한 줄짜리 목록이라 매번 같은 줄에서 만난다). 7 · 8 · 11 · 12 는 `README` 만 [추정]. 이 되풀이를 줄이는 길은 4절의 물음 2.
- `feat/visit-screen` 은 이미 원격 main 에 있다(#3 · 병합 커밋).

## 2. 충돌은 없지만 합친 뒤에 깨지거나 규칙이 닿지 않는 곳

| 저장소 | 어디 | 무엇 | 근거 |
|---|---|---|---|
| front | `src/app/wiki/[...slug]/page.tsx` 66행(content-history 가 더한 옛 판 읽기) | `newRequestId()` 를 부른다 — import 충돌을 request-id 쪽으로 풀면 **컴파일이 깨진다**. 그 쪽의 `requestId`(= `await serverRequestId()`)를 넘기도록 고친다 | [확인: 두 가지의 그 파일] |
| front | `src/app/api/history/doc/route.ts` 23행 · `src/app/recent/page.tsx` 8행 | `newRequestId()` — 컴파일은 되지만 들어온 `X-Request-Id` 를 잇지 않는다. route 는 `incomingRequestId(request.headers)` · 쪽은 `serverRequestId()` 로. 호출자 머리글은 `backendGet` 이 스스로 싣는다(고칠 것 없음) | [확인] 테스트(`requestIdRoutes.test.ts` · `requestIdPages.test.tsx`)의 목록에 새 경로를 더하는 것은 [추정] |
| admin | `src/features/deploy-redeploy/lib/redeploy-accept-client.ts` 102행 | 마스터를 `options.fetch` 로 직접 부른다 — `withRequestId(withCallerService(…))` 가 없다 | [확인] |
| admin | `src/features/claude-usage/lib/claude-runner-client.ts` | `getUpstream` 2곳이 합친 뒤에는 기본값으로 `X-Caller-Service` · `X-Request-Id` 를 실행 자리에 싣는다 — `ourService: false` 로 끈다(`upstream-fetch.ts` 의 주석이 "다른 브랜치의 Claude 실행 자리 클라이언트 포함"이라 적었다). 직접 fetch 1곳(237행)과 `incident-analysis/lib/analysis-runner-client.ts` 73행은 싣지 않는 채로 맞다 | [확인 — 판정의 근거는 코드 주석] |
| admin | `getUpstream` 을 쓰는 새 클라이언트: `incident-analysis/lib/deploy-failure-output-client.ts` · `incidents/lib/incidents-screen.ts` · `visits/lib/visit-summary-client.ts`(이미 main) · `deploy-versions` · `deploy-redeploy` 의 조회 | 호출자 머리글은 스스로 실린다. 추적 ID 는 **진입이 `inRequestScope` 로 감싸지 않아 호출마다 다른 새 값**이 된다("한 요청 = 한 값"이 깨진다) | [확인: `request-scope.ts` 의 `currentRequestId()`] |
| admin | 진입 16곳: `/api/claude-usage` · `/api/claude-usage/limits` · `/api/deploys/redeploy` · `/api/deploys/versions` · `/api/incidents` · `/api/incidents/analysis` · `/api/owner-mark` · `/api/owner-mark/clear` · `/api/visits` 의 route 와 `claude-usage` · `deploys/redeploy` · `deploys/versions` · `incidents` · `incidents/analysis` · `owner-mark` · `visits` 의 page | `inRequestScope` 가 없다 · 로그 줄의 ID 자리가 `screen-*` 고정 낱말 [추정 — 다른 화면에서 고친 꼴로 보아] | [확인: request-id 사슬에 그 파일들이 없다] |
| admin | `src/app/caller-service-calls.test.ts` · `src/app/request-id-calls.test.ts` | 진입을 이름으로 늘어놓는 테스트라 새 진입을 보지 않는다 — 더하지 않으면 위의 빈 곳이 초록으로 지나간다 | [확인: import 목록] |
| admin | 다른 사슬의 테스트 가운데 보낸 머리글을 통째로 견주는 것 | `getUpstream` 이 머리글 둘을 더 실어 깨질 수 있다 | [추정 — 돌려 보지 않았다] |
| observe | `CollectorHealth` 의 테스트 셋(visits · log_alerts · traffic/components) | 손으로 합친 뒤 세 쪽의 테스트가 모두 돌아야 한다 | [추정] |
| backend | #42 뒤의 `GitRepository.readFileAt` | 사슬 쪽을 그대로 고르면 `^{commit}` 이 빠져 수정이 조용히 되돌려진다(study-quiz-progress 에는 그 수정이 없다 — content-history 에서 들어온다) | [확인] |

덮지 못하는 곳이 없는 저장소: backend(곁가지 practice-hidden · redis-persistence 는 바깥 호출을 더하지 않는다) · observe(보내는 곳 하나) · llm · alert · ci-cd(한 줄 사슬) [확인].

## 3. 저장소 사이의 차례 — 물결

| 물결 | 무엇을 올리나 | 켜지는 것 | 그 물결 뒤에 확인할 것 |
|---|---|---|---|
| 0 준비(병합 없음) | 서버의 env: backend `STUDY_DB_*`(필수) · `OWNER_COOKIE_SECRET` · alert `MONITOR_CLAUDE_RUNNER_URL`(필수) · front `VISITS_*` · admin `SITE_ORIGIN` · `LLM_URL` · `CLAUDE_RUNNER_*`. admin 의 `git fetch`. claude 의 GitHub 저장소. 물음 1 · 2 의 답 | — | QA 0절의 0-2 ~ 0-13 |
| 1 기반(받는 쪽 · nginx) | **ci-cd 1~7 전부**(배포 없음) → 서버에서 마스터 · 에이전트를 손으로(수집 설정은 아직) · **T4 여섯**: backend 2 · llm 1 · alert 1 · observe 1 · front 1 · admin 1 → 서버마다 nginx 컨테이너 다시 만들기 · backend 1(#42) · observe 2 · 3(설정은 뒤에) | 접속 기록의 한 줄 · 로그 상한 · 바깥의 `X-Request-Id` 버리기 · 숨김 글 막기 · 모르는 규칙 건너뛰기 · 마스터의 실패 출력 · 재배포 접수 | QA 13-5 · 13-6 · 13-7 · 13-8 · 0-14 의 두 요청 · 9-1(`skipped_unknown_rule_alerts`) · 12-6a~e |
| 2 backend 의 기능 · 실행 자리 | backend 3 → 4 → 5 → 6 → 12(redis) → 7 · claude 0~4 와 첫 배포 · observe 4(T6) → 에이전트의 `TRAFFIC_CONTAINERS` | 퀴즈 · 이력 API · 주인 판정 · 실습 숨김 · AOF · Claude 넘김 · 실행 자리 · 통신 수치 받기 | QA 11-1 ~ 11-6 · 11-8 · 13-9a ~ 13-9d · 6-Redis · 8절 |
| 3 추적 ID · 의존 칸 · 호출자 | backend 8 → 9 → 10 → 11 → **그 뒤에** llm 2 → 3 · observe 5 → 6 → 7 · alert 2 → 3 → 4 · observe 의 `LOG_ALERT_*` 설정 | 한 ID 로 이어지는 로그 · `components` · `X-Caller-Service` · 실행 자리 감시 · 로그 알림 | QA 13-순서 · 13-순서2(`request id mismatch` 0줄) · 11-감시1 ~ 3 · 9-설정 |
| 4 사용자 화면(front) | front 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 | 퀴즈 화면 · 방문 기록 · Claude 단추 · 추적 ID · 최근 바뀐 글 · 변경 이력 | QA 5절(퀴즈) · 6절(방문 — 주소가 로그에 없는지 5-2) · 7절(이력) · 11-7d ~ 11-7f |
| 5 운영 화면(admin) | admin 2 → 3 → 4 → 5 → 6 → 7 → 8 · 9 → 10 → 11 → 12 (+ 2절의 고침) | 버전 재배포 · Claude 사용량 · 문제 화면 · 분석 · 주인 표시 · 요청 추적 · 통신 지도 | QA 1절 · 3절 · 2절(13-1 ~ 13-4 · 13-9e ~ 13-9l) · 11-7a ~ 11-7c · 11-7h |

- 물결의 뼈대는 QA 0-10 의 순서(ci-cd → observe → alert → backend → llm → front → admin)에 "받는 쪽이 먼저"를 얹은 것이다. 다른 점 하나: QA 는 claude 를 맨 끝에 두었지만, alert 의 monitor-claude-runner 가 실행 자리를 감시하므로 **실행 자리를 alert 3 보다 먼저** 둔다(아니면 DOWN 알림이 울린다) [추정 — 감시의 첫 판정을 돌려 보지 않았다].
- 먼저 나가면 깨지는 조합 [문서 · diff 로 읽음]: T2 가 T4 보다 먼저(방문자가 고른 ID 가 로그에) · llm T2 가 backend T2 보다 먼저(경고가 쌓임 — 동작은 함) · 에이전트 T5 의 설정이 T4 의 로그 상한 · observe T6 보다 먼저 · admin 2 가 ci-cd 마스터의 새 판보다 먼저 · alert 3 이 env 보다 먼저(뜨지 않음) · backend 3 이 `STUDY_DB_*` 보다 먼저(compose 실패) · study-note 의 실습 글이 backend 6 보다 먼저.
- front · admin 의 새 화면이 backend · observe 의 새 끝점보다 먼저 나가면 그 화면만 실패 문구를 보인다(받는 쪽이 먼저면 생기지 않는다).

## 4. 이미 병합된 것 · 올리지 않을 것

| 저장소 | 브랜치 | 상태 |
|---|---|---|
| ci-cd | feat/version-redeploy | PR #28 병합(병합 커밋 `59e4d08`) — **서버 반영은 손으로**(했는지는 모른다) |
| observe | feat/visit-tracking | PR #3 병합(병합 커밋 `eca413d`) |
| admin | feat/visit-screen | PR #3 병합(병합 커밋 `7a77b54` — 로컬 `origin/main` 에는 아직 없다) |
| observe · admin · ci-cd | feat/resource-metrics | 병합됨(④) |
| admin | preview/admin-combined | 올리지 않는다 — 미리보기 전용 병합 셋(`aa93492` · `0f2da53` · `1a40f6e`, 커밋 글에 "올리지 않는다"). 담긴 커밋은 모두 다른 가지에 있다 [확인: request-trace 넷은 traffic-map-trace 에] |
| backend | feat/20-history | 로컬에만 · main 보다 앞선 커밋 0 — 올릴 것 없음 |
| 열려 있는 PR | backend #42(MERGEABLE · CLEAN) · admin #2(CONFLICTING) | — |

## 5. 사용자에게 물어야 하는 것

1. **backend PR #42** — (가) 먼저 병합(숨김 글이 바로 막힌다 · 대신 backend 3 · 4 · 5 에서 충돌을 세 번 풀고 `^{commit}` 을 지켜야 한다) (나) 닫고 content-history(backend 4)에 실려 나가게(충돌 없음 · 물결 2 까지 운영은 지금 그대로). QA 0-14 는 (가)를 정해 두었다 — 그대로인지.
2. **admin 의 PR 을 어떻게 끊나** — (가) 기능마다 12개(일곱 번은 main 을 가지에 병합해 푼다 · 배포 12번) (나) 사슬의 끝으로 묶어 넷: traffic-access-log · claude-service 까지(⑥ ⑪ ⑫) · request-id-through 까지(⑬) · 2절의 고침. "기능별 PR"과 어긋나므로 묻는다.
3. **충돌을 푸는 꼴** — 가지에 `main` 을 병합한 커밋을 더한다(커밋 ID 가 그대로) / 가지를 main 위로 다시 쌓는다(rebase — 아직 push 하지 않은 가지라 규칙에는 걸리지 않지만 작업 트리 서른 남짓의 가지가 모두 바뀐다). 권함: 병합 커밋.
4. **2절의 고침을 어디에 싣나** — 마지막 PR 의 충돌 풀이에 함께(front 9 · admin 12) / 따로 `fix/…` PR 로(리뷰가 쉽다 · 그 사이 운영에 규칙이 닿지 않는 호출처가 잠깐 있다).
5. **observe 의 `CollectorHealth.kt` 손 병합** — 코드 병합이라 구현 워커 + 테스트가 든다(stakes 중간으로 보는지).
6. **claude 저장소** — GitHub 저장소의 이름 · 공개 여부 · main 의 첫 push.
7. **ci-cd 의 서버 반영** — 일곱 PR 을 다 병합한 뒤 한 번에 올리나, 물결 1 에서 마스터만 먼저 올리나. #28(version-redeploy)의 판이 지금 서버에 있는가.
8. **병합의 간격** — 병합마다 배포가 돈다. 한 저장소에서 앞 배포가 끝나기를 기다린 뒤 다음을 병합하는가(backend 12번 · admin 12번 · front 9번).
9. **front 의 content-history 를 맨 끝에** 두어도 되는가(backend 의 이력 API 는 물결 2 에 나가지만 화면은 물결 4 의 끝).
10. 물결 0 의 env 가운데 **없으면 배포가 실패하는 둘**(`STUDY_DB_*` · `MONITOR_CLAUDE_RUNNER_URL`)이 서버에 있는가.

## 6. 확인하지 못한 것

- **셋 이상을 차례로 넣은 결과**: `git merge-tree` 로 가지 끝을 둘씩만 견주었다(git 2.43 은 커밋 없이 앞 병합의 결과를 다음 병합에 물릴 수 없고, 커밋을 만들지 않기로 했다). "앞 PR 에서 푼 뒤 다음 가지가 또 충돌하는가"는 가지마다 자기 몫이 닿는 파일로 어림했다 — 표의 [추정].
- 합친 뒤의 **빌드 · 테스트**는 한 번도 돌리지 않았다.
- 배포 워크플로가 **잇단 병합**을 어떻게 다루는지(줄 세움 · 취소) · 배포 에이전트가 backend 의 `postgres` · `redis-aof-rewrite` 를 띄우는지 · Redis 를 다시 만들 때 잃는 것.
- 서버의 지금 상태(ci-cd 마스터의 판 · env · nginx 컨테이너).
- 계획 폴더의 `requirement-spec.md` · `log.md` 는 읽지 않았다 — `qa-checklist.md`(1~141행은 통째로 · 그 뒤는 낱말로 찾아) 와 `NEXT.md` 의 "서버 반영 때 지킬 순서"만 읽었다. 묶음 번호와 가지 이름의 짝은 QA 문서와 커밋 글에서 맞춘 것이다(⑦ alert-settings 는 이번 가지에 없다).
- claude 저장소의 `.env.example` · 워크플로의 내용 · admin 의 다른 사슬 테스트가 머리글을 통째로 견주는지.
- 원격 main 의 끝은 `gh api`(GET)로 읽었다 — 지시의 `gh pr list/view` 밖의 읽기 명령 하나.
