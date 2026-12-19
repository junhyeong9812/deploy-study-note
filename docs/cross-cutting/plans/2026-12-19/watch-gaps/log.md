# log — 감시의 빈틈 메우기 (watch-gaps)

> 사용자(12-17): 이어 갈 구현 넷 — PR 검사 넓히기(끝남 12-19) → **감시의 빈틈 메우기** → 헬스 확인의 통신 분류 → ⑫ 문제 분석 12-7 이후. 사용자(12-19 13:30쯤): "진행하고 다음작업 해볼까?" — 이 폴더는 둘째.
> 출발점 = NEXT 의 통신 지도 줄("메울 감시의 빈틈" — `2026-12-13/traffic-map-flow/` 에서 컨테이너마다의 감시 표시를 그리며 드러난 것): 자원 지표뿐인 `alert-app-blue/green` · `backend-redis-aof-rewrite` · 헬스 감시 없는 `alert-nginx` · 로그를 보내지 않는 앱(observe · alert · claude-runner · runner-app) · 간접뿐인 DB · Redis · 검색 엔진 · 임베딩.

## 타임라인

| 시각 | 사건 | 결과 |
|---|---|---|
| 12-19 13:32 | 작업 폴더를 만듦 → 조사(읽기만 — 각 저장소 `origin/main`)를 맡김 | 조사가 끝나면 인터뷰 |
| 12-19 13:38 | 조사 회수(Opus 워커 · 읽기만 · 약 18만 — 각 저장소 `origin/main`: alert `583b6f1` · admin `6956dd6` · observe `0cae631` · backend `948c07e` · ci-cd `26d3671` · claude `2095f55` · runner `6fb74f2`) | **헬스 감시의 출처** = 알림 서버 DB 의 판(`settings/MonitorRevisions.kt:69 ~ :98` — 판이 없을 때만 `monitors.yml`) · 주소는 환경변수 `MONITOR_*_URL` + 경로 → 감시 하나 더하기 = 서버 `.env` + 다시 띄움 + 어드민 화면(코드 변경 없음). **observe 의 규칙**은 모두 환경변수(`METRICS_ALERT_*` · `LOG_ALERT_SERVICES` · `LOG_ALERT_PATTERNS`) — 컨테이너 단위 규칙은 `restarts` 하나 · 컨테이너 `state` 로 판정하는 규칙 없음. **지도의 표** = admin `src/features/traffic-map/lib/traffic-watch-coverage.ts:31 ~ :84`. 빈틈마다: ① `alert-app` — 지도 표에는 없으나 엣지 감시자(`edge/watchdog.sh`)가 1분마다 봄 · 다만 디스코드로만 알리고 설치 때 주소를 비웠다는 기록뿐(채웠다는 기록 없음 — 서버에서 확인 필요) ② `backend-redis-aof-rewrite` — 상시 컨테이너(30분마다 `BGREWRITEAOF`) · 실패는 stderr 뿐 → `redis-cli XADD logs` 로도 보내고 observe 글자 규칙 ③ `alert-nginx` — 죽으면 사건 접수가 모두 실패하는데 활성 앱은 프록시 실패를 조용히 삼킴(`monitor/ActiveSlot.kt:26 ~ :37`) → 설정만(`MONITOR_ALERT_PROXY_URL` + 화면) 또는 코드(내장 감시) ④ 로그를 안 보내는 넷 — observe 는 Redis 의존이 이미 있음(자기 스트림 되먹임 위험) · runner 는 ci-cd `stream.go` 를 옮기면 새 의존성 없음 · **alert 와 claude-runner 는 새 의존성이거나 RESP 를 직접 써야 함** ⑤ DB · Redis · 검색 · 임베딩 — `backend-deps` 가 구성 요소로 보고 이름을 실어 알림 → 지도 분류만 바꾸거나 NEXT ⑯-4(내부 지표)와 묶음. 알림 채널: 운영은 메일뿐. **메인이 다시 본 것**: admin 표 `:31 ~ :71`(워커의 표와 같음) · `edge/watchdog.sh` 의 `send_discord`(주소가 비면 로그만) · alert `docker-compose.yml:7` `ALERT_SLOT_PROBE_URL: http://nginx:16000/health`. 워커가 알린 것: `docs/` 전체 grep 에 `docs/secrets.md` 의 두 줄(값 없는 글)이 걸림 — 열어 읽지 않음. **확인하지 않은 것**: 서버 `.env` 의 실제 값(엣지 디스코드 · `LOG_ALERT_*`) · 알림 서버 컨테이너에서 `nginx:16000` 으로 감시가 닿는지 · observe 의 로그 빈도 · ci-cd 에이전트가 도커 health 를 수집하는지 → 인터뷰 |
| 12-19 14:12 | 인터뷰(둘에 나눠 여덟 물음) → 명세 → 합의("진행하자" 14:10) → `set-state` spec-approved · mode auto → task 01 구현 워커 넷 시작 | 답은 명세 0절 · `decisions.md`. 함께: study-note PR #43(이슈 기록) 병합 `e1542e0`(사용자 "진행하자"). 작업 트리 넷 `~/.cache/claude-worktrees/…/wg-{alert,observe,claude,runner}`(브랜치 `feat/log-stream` · 기준 alert `583b6f1` · observe `0cae631` · claude `2095f55` · runner `6fb74f2`) · 공통 브리핑 `review/wg-01-brief.md`(계약: `XADD <stream> MAXLEN ~ 10000 * level <수준> line <줄>` — ci-cd `internal/shared/logger.go` · `stream.go` 와 관측 서버 `log/LogEntry.kt:44 ~ :50` 을 메인이 읽고 옮김). 워커 WG-01-alert · -observe · -claude · -runner(Opus · 구현과 스모크 — 테스트는 다른 워커가 명세에서). **task 05 는 멈춤**: 엣지 서버의 접속 정보가 작업 자리에 없음(`runner-hosts.txt` · `admin-host.txt` 뿐) → 사용자에게 여쭘 |
| 12-19 14:41 | task 01 구현 워커 넷 회수(메인) → 테스트 워커 넷 시작 | **alert** `c6580ad` · `f048fdc`(5파일 +134 · 빌드 파일 그대로): logback appender 한 곳 · 로그를 남긴 스레드가 직접 보냄(연결 · 응답 읽기 300ms · 실패하면 30초 쉼) · 워커의 스모크: Redis 있음 `XLEN` 17 = 출력 17줄 · 주소 없음 · 닫힌 포트 · 응답 없는 소켓에서 `/health` 6 ~ 7ms. **메인이 다시 돌린 것**: 첫 실행은 `:test UP-TO-DATE`(3초 — 캐시된 결과를 읽은 것이라 세지 않음) → `cleanTest test` 로 새로 396 통과 · 실패 0 · 건너뜀 0(3분 23초). 워커가 알린 것: 정리 중 `pkill -f <자기 작업 ID>` 한 번(금지 — 다른 프로세스에 맞을 낱말이 아님 · 남은 프로세스 · 컨테이너 0 을 메인이 확인) · 소켓 쓰기에 시간 제한 없음 · 잠금 하나라 실패하는 한 번(최대 약 600ms) 동안 다른 스레드의 로그도 기다림. **observe** `6467a50` · `6320047`(5파일 +145): logback `AsyncAppender`(`neverBlock`) + `ThresholdFilter WARN` 뒤에 보내는 appender — 앱 스레드는 대기열에 넣기만 · 워커의 스모크: 정상 소비 경로가 스트림에 더한 줄 0(XLEN 12 → 18 = 넣은 6) · 엔진 테스트 343 통과. 메인: `cleanTest test` 612 통과 · 실패 0 · 건너뜀 0. 워커가 알린 것: DB 가 오래 죽으면 바퀴 실패가 하루 약 8천 줄(고리는 아님 — 1만 줄 창에서 다른 앱의 미수집 줄을 밀어냄) · 예외의 문구와 스택은 싣지 않음. **claude** `9ce7c1e` · `3b6ecc5`(5파일 +92 −14): print 11곳을 `log_line` 하나로 · 요청 스레드에서 직접 보냄(0.3초 · 30초 쉼). 메인: `python3 -m unittest` Ran 408 · OK(421초). 워커가 알린 것: `run` 줄을 `run_lock` 을 쥔 채 남겨 Redis 가 느리면 다음 호출이 `busy` 일 수 있음 · 스모크 서버를 따로 띄우면 테스트의 `/tmp/claude-runner-test-*` 가 지워짐. **runner** `108f453` · `d734a16`(5파일 +198 −2 · `go.mod` 그대로): `log.New` 의 writer 한 곳 · 버퍼 1024칸의 채널 뒤 고루틴 하나가 보냄 · 스트림의 서비스 이름 `practice-runner`(출력에는 `runner` 그대로). 메인: `go vet` 통과 · `go test ./internal/... ./cmd/... -count=1` 모두 ok. **미회수**: runner 의 blackbox — 워커의 실행은 313 통과였으나 끝의 볼륨 검사에 이름 없는 볼륨 3개가 잡혀 패키지 FAIL(다른 워커의 Redis 컨테이너 것으로 보임 — 확정 못 함 · 지우지 않음 · 쓰이지 않는 볼륨이 이 머신에 73개) → 워커가 모두 끝난 뒤 메인이 다시 돌림. 네 구현의 보내는 방식이 갈림(alert · claude 는 부른 스레드에서 · observe · runner 는 대기열 뒤) — 테스트 워커에게 "실패가 앱을 늦추지 않는다"를 명세의 눈으로 시험하게 함(브리핑 `review/wg-01-test-brief.md`). 테스트 워커: WG-01-{alert,observe,runner,claude}-test(Opus) |
| 12-19 14:49 | 테스트 워커 둘 회수(메인) — runner 통과 · **alert 는 결함 둘 재현 → 구현 워커에게 되돌림** | **runner-test** `e99341d`(테스트 파일 둘 +777 · 운영 코드 그대로): 최상위 18 · 하위 28 — 계약의 XADD 바이트 대조 · 줄 꼴 22가지 · 닫힌 포트 · 답하지 않음 · 읽지 않음 + 5MB 줄 · `-ERR` · 쉼 · 여러 고루틴 800줄 · 출력 바이트 그대로 · Flush. **메인이 다시 돌린 것**: `go vet` 통과 · `go test ./internal/... ./cmd/... -count=1 -v` PASS 245 · FAIL 0 · SKIP 0 · **고장 내기**(복사본 `logstream.go:124` 쉼을 0 으로): `logstream_test.go:298: 오류 응답 뒤 연결 수 = 9, 1 이어야 한다` 를 비롯해 셋 FAIL. 워커의 수(다시 돌리지 않음): `-race` · `-count=20` 통과 · 고장 내기 열둘. 워커가 알린 판단거리: 추적 ID 81 ~ 128자는 관측 서버에서 `unknown`(러너는 128자까지 받고 파서는 80자 — 원래 있던 어긋남) · 포트 없는 주소(`redis://host`)와 비밀번호가 든 주소는 알림 없이 30초마다 실패만 되풀이(ci-cd 도 같은 꼴). **alert-test** `bc5591a`(통과하는 17개만 커밋) + 추적되지 않은 `LogStreamAppenderBlockingTest.kt`(둘 — 결함의 재현): ① 소켓 쓰기에 시간 제한 없음 — 읽지 않는 상대 + 약 5MB 줄에서 로그 호출이 15초 넘게 돌아오지 않음 ② 잠금이 하나라 그동안 다른 스레드의 로그 호출도 기다림(감시 바퀴가 붙잡히는 길). **메인이 다시 돌린 것**: 그 두 테스트 `2 tests completed, 2 failed`(`…BlockingTest.kt:27` · `:41`). 판정: 명세 4절("시간 제한 없는 소켓 금지" · "Redis 없이도 감시")을 어김 → 지금 고친다. 구현 워커에게: `AsyncAppender`(`neverBlock`) 뒤로 옮기고 쓰기에 기한(일꾼이 영영 멈추지 않게) · 단언을 느슨하게 하지 않음 · 스모크의 Redis 는 `docker rm -f -v` 로(이름 없는 볼륨까지). 같은 꼴의 위험이 observe(일꾼의 쓰기에 기한 없음)에도 있음 — observe 테스트 워커가 시험 중 |
| 12-19 15:10 | claude · observe 테스트 워커 회수 → 둘 다 구현 워커에게 되돌림 · alert 수정 회수(메인) | **claude-test** `0e8da24`(`tests/test_log_stream.py` 18개 · 워커의 전체 Ran 426 · OK): 메인이 새 테스트만 다시 돌려 Ran 18 · OK · 재현 스크립트도 다시 돌림. **결함**: 시간 제한 안에서 0.25초 늦게 답하는 Redis 아래, A 의 `run` 줄을 보내는 동안 온 B 가 `429 busy`(`run_lock` 을 쥔 채 요청 스레드가 보냄) · 이름 풀이가 2초면 한 줄에 2.0초 → 지금 고친다(대기열 + 데몬 스레드 · 그것을 지키는 테스트). **observe-test** `92986ad` · `40e1c78`(16개 · 워커의 전체 628 통과 · 엔진 343 통과 — 메인은 수정 뒤에 다시 돌림): **결함** 소켓 쓰기에 시간 제한이 없어 읽지 않는 상대 + 큰 줄에서 일꾼 스레드가 멈추고 그 뒤로 경고가 가지 않음(재현 테스트 `review/wg-01-observe-LogStreamStuckWriteTest.kt` — 작업 트리 밖) · `-ERR` 를 성공으로 침 → 둘 다 지금 고친다. **후보로 남김(고치지 않음)**: DB 가 오래 죽으면 `threshold/ThresholdRound.kt:118`(둘) · `:86` 이 30초마다 같은 줄을 남김(하루 약 8,640줄 — 1만 줄 창에서 다른 앱의 미수집 줄을 밀어냄 · 원인은 원래 있던 호출) — 메인의 판단 · 사용자에게 알림. 워커가 알린 것: `scripts/engine-test.sh` 가 작업 트리 `build/` 에 root 소유 파일을 남김(복사본에서 테스트 · 작업 트리를 지울 때 sudo 필요). **alert 수정** `72d641f` · `b72833d`(`LogStreamAppender` 가 logback `AsyncAppender` 를 상속 — 대기열 1024 · `neverBlock` · 쓰기와 응답 읽기에 `timeoutMillis` 뒤 `socket.close()` 를 예약해 푼다 · 막힘 테스트 넷을 함께 커밋 · 빌드 파일 그대로). **메인이 다시 돌린 것**: `cleanTest test` 새로 417 통과 · 실패 0 · 건너뜀 0(3분 14초) · **고장 내기**(복사본 `LogStreamAppender.kt:109` 의 `socket.close()` 를 빈 것으로): `LogStreamAppenderBlockingTest > 큰 줄의 쓰기가 막혀도 일꾼이 기한 뒤 풀려 쉼이 끝나면 다음 줄을 보낸다() FAILED`(`:74`) — 넷 중 하나. 워커의 수(다시 돌리지 않음): 로그 테스트 21개 20번 되풀이 통과 · 스모크 `XLEN` 17 = 출력 17 · 응답 없는 소켓에서 `/health` 5.7ms. 남은 한계: 300ms 안에 못 보내는 큰 줄은 실패로 세어 그 뒤 30초의 줄도 가지 않음 · 대기열이 넘쳐 버린 줄은 흔적 없음 |
| 12-19 15:30 | claude · observe 수정 회수(메인) → 듀얼 리뷰(Opus ∥ codex — 저장소마다) → 종합 → 반영을 구현 워커에게 | **claude 수정** `803948a` · `ac6069e`(`log_line` 은 한도 1000줄의 대기열에 넣고 데몬 스레드 하나가 보냄 · 끝날 때 1초까지 비움 · 테스트 22개). 메인: 전체 Ran 430 · OK(427초) · **고장 내기**(복사본에서 `log_stream.enqueue` 를 `send` 로): `tests.test_log_stream` Ran 22 — FAIL 3 · ERROR 1(busy · 이름 풀이 · 대기열 · 일꾼 예외). **observe 수정** `9d868cd`(쓰기와 응답 읽기에 기한 — `socket.close()` 예약 · `-` 응답을 실패로). 메인(작업 트리의 `build/` 가 root 소유라 `git archive` 복사본에서): `cleanTest test` 631 통과 · 실패 0 · 건너뜀 0 · **고장 내기**(`LogStreamAppender.kt:56` 의 닫기를 빈 것으로): `LogStreamStuckWriteTest` 2 중 2 FAILED. 엔진 테스트 343 은 워커의 수(다시 돌리지 않음). **리뷰**: packet = 명세 발췌(1절 · 2절 task 01 · 4 ~ 5절) + 계약의 본보기(ci-cd `logger.go` · observe `LogEntry.kt`) + `origin/main..HEAD` 누적 diff + 바뀐 파일 전문(IP 가림) — `scratchpad/wg-review/packet-<저장소>.md` · 프롬프트 `prompt.md`(가설 없음 · 명세로 판정). 리뷰한 SHA: runner `e99341d` · alert `b72833d` · observe `9d868cd` · claude `ac6069e`(claude 는 진행 중). 보내기 전 검사: runner 0 · claude 0 · alert 2(테스트의 자리표시 `alert.secret=secret` — 오탐) · observe 2(테스트가 지어낸 `password=hunter2` — 오탐). 메인이 실파일로 본 것: alert · observe 의 `application*.yml` 에 `logging` 설정 없음 · 두 저장소의 `build.gradle.kts` 가 테스트에 `SERVER_NAME=front` 를 줌(alert `:42` · observe `:48`). 판정은 아래 리뷰 ledger. 반영 브리핑 `review/wg-01-fix-common.md`(공통 C1 · C2) + 저장소마다 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|---|---|---|---|---|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| T01 | 명세 2절 task 01 줄 1 | 줄은 출력에 그대로 · 같은 줄이 스트림 `logs` 에도(규약의 꼴) | | 열림 |
| T01 | 명세 2절 task 01 줄 2 | 로그 보내기의 실패가 앱의 일을 멈추거나 늦추지 않는다 | | 열림 |
| T01 | 명세 2절 task 01 줄 3 | `LOG_REDIS_URL` 이 비면 지금과 같다 | | 열림 |
| T01 | 명세 2절 task 01 줄 4 | `MAXLEN ~ 10000` | | 열림 |
| T01 | 명세 2절 task 01 줄 5 | observe 는 경고 이상만 · 되먹임이 끝없이 늘지 않는다 | | 열림 |
| T01 | 명세 2절 task 01 줄 6 | 새 의존성 0 | | 열림 |
| T01 | 명세 2절 task 01 줄 7 | 비밀값 · 토큰 · 본문을 새로 싣지 않는다 | | 열림 |
| T02 | 명세 2절 task 02 줄 1 | aof-rewrite 의 실패 글을 스트림에도(성공은 넣지 않음) | | 열림 |
| T02 | 명세 2절 task 02 줄 2 | 스트림에 넣기가 실패해도 반복은 멈추지 않는다 | | 열림 |
| T02 | 명세 2절 task 02 줄 3 | 관측 서버의 글자 규칙이 그 줄에 걸려 알림 사건이 된다 | | 열림 |
| T02 | 명세 2절 task 02 줄 4 | 다시 쓰기의 동작은 그대로 | | 열림 |
| T03 | 명세 2절 task 03 줄 1 | 알림 서버가 자기 앞의 nginx 를 LAN 주소로 감시(`alert-proxy`) | | 열림 |
| T03 | 명세 2절 task 03 줄 2 | 기존 감시 열둘과 내장 감시는 그대로 | | 열림 |
| T03 | 명세 2절 task 03 줄 3 | nginx 를 멈추면 알림 · 다시 띄우면 복구 알림 | | 열림 |
| T04 | 명세 2절 task 04 줄 1 | `alert-nginx` 에 헬스 감시가 보인다 | | 열림 |
| T04 | 명세 2절 task 04 줄 2 | `alert-app` 은 엣지 감시자가 본다는 정적 표시 | | 열림 |
| T04 | 명세 2절 task 04 줄 3 | 새로 로그를 보내는 넷과 aof-rewrite 가 "로그 보냄" | | 열림 |
| T04 | 명세 2절 task 04 줄 4 | 구성 요소로 보는 컨테이너는 "구성 요소로 직접" | | 열림 |
| T04 | 명세 2절 task 04 줄 5 | 운영 지도의 "자원뿐" 목록을 log 에 | | 열림 |
| T04 | 명세 2절 task 04 줄 6 | 지도의 다른 표시는 바뀌지 않는다 | | 열림 |
| T05 | 명세 2절 task 05 줄 1 | 엣지 감시자의 알림 주소가 들어 있는지 여부만 읽는다 | | 열림 |
| T05 | 명세 2절 task 05 줄 2 | 엣지에서 아무것도 바꾸지 않는다 | | 열림 |

## 고장 내기 (테스트 코드가 있는 작업 — `playbooks/testing.md` §2)

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

| id | task | loop | source | 근거 | repro | impact | need | disposition | status |
|---|---|---|---|---|---|---|---|---|---|
| C1 | T01 | 1 | opus(runner F2 · observe O-1) | runner `internal/logstream/logstream.go:164 ~ :172` · observe `LogStreamAppender.kt:51` · `:94 ~ :103` — 주소가 스킴 없는 꼴 · 인증 · `rediss` · DB 번호면 말없이 꺼지거나 끝없이 실패 | 리뷰어의 글(꼴마다 `New`/`configure` 뒤 출력이 비어 있음) — 메인은 코드로 확인 | 가용성 | 반드시 필요 | 채택 — 네 저장소 공통: 쓸 수 없는 꼴이면 보내지 않고 뜰 때 출력에 한 줄(값은 싣지 않음) | open |
| C2 | T01 | 1 | opus(alert F4) | alert `LogStreamAppender.kt:115` — 첫 바이트가 `-` 가 아니면 성공 | 가짜 서버가 `HTTP/1.1 400` 으로 답하면 연결 수 6(기대 1) — 리뷰어의 글 | 데이터 | 하면 좋다 | 채택 — 공통: `$` 로 시작하는 응답만 성공 | open |
| R-1 | T01 | 1 | opus(runner F1) | runner `cmd/runner/main.go:76 ~ :82` — `http.Server` 에 `ErrorLog` 없음 | 핸들러 패닉 뒤 스트림에 `http: panic serving` 줄 없음 — 리뷰어의 글 | 계약 | 반드시 필요 | 채택 | open |
| R-2 | T01 | 1 | opus(runner F3) · 테스트 워커 | runner `logstream.go:42` · `:112 ~ :116` — 추적 ID 81 ~ 128자 | 테스트의 81 · 128자 경우가 `unknown` 을 기대값으로 둠 | 계약 | 하면 좋다 | 채택 — 80자를 넘으면 `-` · 원래 ID 는 내용에 | open |
| R-3 | T01 | 1 | codex(runner R5) · opus(runner F5) | runner `logstream_test.go:22` 와 쓰는 곳들 — 20ms · 기한 + 40ms 의 절대 문턱 | 실행하지 않음(부하에서 흔들림 — 추정) | 검증 | 반드시 필요(ci-cd 에서 겪은 종류) | 채택 | open |
| R-4 | T01 | 1 | opus(runner F4b) | `TestMain` 이 운영 값을 덮어써 30초 · 300ms 를 보는 단언이 없음 | 값을 바꿔도 통과 — 리뷰어의 글 | 검증 | 하면 좋다 | 채택 | open |
| R-5 | T01 | 1 | opus(runner F6) | runner `README.md:120` · `:141` · `main.go:25 ~ :43` | 글 대조 | 문서 | 하면 좋다 | 채택 | open |
| A-1 | T01 | 1 | opus(alert F1) | alert `LogStreamAppender.kt:48` — `neverBlock` 을 지워도 전부 통과 | 리뷰어의 글(`replyDelayMillis = 250` · 1100줄) | 검증 | 반드시 필요 | 채택 | open |
| A-2 | T01 | 1 | codex(alert R3) · opus(alert F7) | alert `LogStreamAppenderTest.kt:190 ~ :197` · `:226 ~ :250` | 실행하지 않음(시점에 기댐) | 검증 | 반드시 필요 | 채택 | open |
| A-3 | T01 | 1 | opus(alert F3 · F5) | alert `README.md:133` · `.env.example:9` | 글 대조 | 문서 | 하면 좋다 | 채택 | open |
| O-1 | T01 | 1 | opus(observe O-3) | 줄바꿈 · 긴 줄의 정상 경로 테스트 없음 | — | 검증 | 하면 좋다 | 채택 | open |
| O-2 | T01 | 1 | opus(observe O-4 · O-6) | observe `README.md:3` · `:6` · `:29` | 글 대조 | 문서 | 하면 좋다 | 채택 | open |
| X-1 | T01 | 1 | codex(runner R1) | runner `cmd/runner/main.go:78` — 표준 출력의 접속 줄(JSON)은 스트림에 가지 않음 | — | 데이터 | 있으면 좋다 | 기각 — 명세 2절 줄 1 의 "규약의 꼴" 줄이 아니고 본보기 ci-cd 도 보내지 않음 · README 가 밝힘(사용자에게 알림) | — |
| X-2 | T01 | 1 | codex(runner R2 · alert R1 · observe R1) | 대기열이 차면 줄을 버림 | — | 데이터 | — | 기각 — 명세 2절 줄 2(앱을 늦추지 않는다)가 먼저 · 버린 수를 남기는 것은 후보 B | — |
| X-3 | T01 | 1 | codex(observe R3) | 테스트가 서비스 이름 `front` 를 기대 | — | 검증 | — | 기각 — observe `build.gradle.kts:48` 이 테스트 환경에 준다(packet 에 그 파일이 없었음) | — |
| X-4 | T01 | 1 | codex(runner R4) | 보내는 고루틴을 닫는 길 없음 | — | 가용성 | — | 기각 — `cmd/runner/main.go` 에서 프로세스에 하나 | — |
| K-1 | T01 | 1 | codex(claude C3) | claude `runner/server.py:70` — `redis://host:0` 이 6379 로 바뀜 | `redis_address("redis://redis-host:0")` 가 `(redis-host, 6379)` — 리뷰어의 글 | 계약 | 하면 좋다 | 채택 — 공통 C1 에 넣음 | open |
| K-2 | T01 | 1 | opus(claude — 확인하지 못한 것) → main-synthesis | claude `runner/server.py` 의 일꾼 스레드가 모듈을 읽을 때(권한을 내려놓기 전) 뜬다 | 메인은 `privileges.py` 를 읽지 않음 — 구현 워커가 읽고 결론(file:line) · 필요하면 고침 | 보안 | 반드시 필요 | 채택(확인 → 어긋나면 고침) | open |
| K-3 | T01 | 1 | opus(claude C3) · codex(claude C5) | claude `tests/test_log_stream.py:277 ~ :347` · `:481 ~ :515` — 보내는 쪽의 시간 제한 값을 붙잡지 않음 · 50ms 여유 · 줄바꿈 줄의 정상 경로 없음 | `timeout=4` 로 바꿔도 통과 — 리뷰어의 글 | 검증 | 하면 좋다 | 채택 | open |
| K-4 | T01 | 1 | opus(claude C4) | claude `.env.example:18` ↔ `docker-compose.yml:17` | `docker compose config` — 리뷰어의 글 | 문서 | 하면 좋다 | 채택 | open |
| N-7 | T01 | 1 | opus(claude C2) | 응답 읽기의 시간 초과(느리지만 성공한 XADD)에도 30초 쉼 — 본보기 ci-cd 는 응답 읽기의 실패를 무시 | 리뷰어의 글(`before_reply` 0.5초) | 데이터 | 있으면 좋다 | 후보 B — 네 저장소가 같은 규칙(답하지 않는 상대에 줄마다 붙잡히지 않게) · AOF 다시 쓰기 중의 지연에서 30초를 잃을 수 있음 | — |
| N-1 | T01 | 1 | codex(alert R2 · observe R2) · opus(alert F3 · observe O-4) | 이름 풀이에 시간 제한 없음(일꾼 안) | — | 가용성 | 있으면 좋다 | 후보 B — 앱은 막지 않음 · 운영 주소는 서버 설정에서 정함 | — |
| N-2 | T01 | 1 | opus(runner F4a · alert F2 · observe O-2) | 연결 시간 제한을 빼도 떨어지는 테스트 없음 | 리뷰어의 글 | 검증 | 하면 좋다 | 후보 A | — |
| N-3 | T01 | 1 | opus(observe O-5) | observe 자신의 주기적 경고가 전체 무수신 감시(`log_silent_all`)에서 "받음"으로 세짐 | 운영 조합 — 글로만 | 계약 | 하면 좋다 | 후보 A — 사용자에게 알림 | — |
| N-4 | T01 | 1 | opus(alert F6) | alert `LogStreamAppender.kt:62 ~ :65` — 내려갈 때 쓰기 중인 소켓이 남을 수 있음 | 시점에 기댐 | 가용성 | 있으면 좋다 | 후보 B | — |
| N-5 | T01 | 1 | opus(runner F4c) · codex(runner R3) | 끝나기 전 Flush 의 테스트 · `SERVER_NAME` 의 꼴 검사 | — | 검증 | 있으면 좋다 | 후보 B | — |
| N-6 | T01 | 1 | 테스트 워커(observe) | DB 가 오래 죽으면 `threshold/ThresholdRound.kt:118` · `:86` 이 30초마다 같은 줄(하루 약 8,640줄) | 워커의 스모크 | 데이터 | 하면 좋다 | 후보 A — 사용자에게 알림 | — |

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)
