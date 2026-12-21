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
| 12-19 16:03 | 리뷰 반영 회수(메인 · 네 저장소) → post-fix 재점검(codex · 수정 diff 만) → 재점검의 새 지적 하나를 반영 → 회수 | **반영 커밋**: runner `f89e7d2` · `3460428` · `4f2f1f8` · alert `9619a7d` · `3a969b0` · `bf15262` · observe `5a59431` · `5503707` · claude `45d0965` · `680925c` · `cc1d4a6`. **메인이 다시 돌린 것(반영 뒤 · 새로)**: runner `go vet` 통과 · PASS 263 · FAIL 0 · SKIP 0 / alert `cleanTest test` 423 · 0 · 0 / observe(복사본) 634 · 0 · 0 / claude Ran 433 · OK(434초). **고장 내기**(복사본 · `$` 로 시작하는 응답만 성공이라는 줄을 옛 판정으로): runner `logstream_test.go:335: Redis 가 아닌 답 뒤 연결 수 = 6, 1 이어야 한다` · alert `LogStreamAppenderTest > Redis 가 아닌 서비스의 응답은 실패로 세어 쉰다() FAILED`(16 중 1) · observe `… Redis 가 아닌 상대의 답은 실패로 세어 쉬는 동안 다시 연결하지 않는다() FAILED`(11 중 1) · claude `FAIL: test_Redis_가_아닌_답이면_…`(25 중 1). **K-2(권한)**: 고치지 않음 — claude `runner/privileges.py:26 ~ :28` 이 `os.setgroups` · `os.setgid` · `os.setuid`(메인이 파일로 봄 — 모든 스레드에 퍼지는 호출) · 워커의 실측(이미지를 root 로 띄워 `/proc/self/task/*/status` 의 두 task 모두 0 → 10001 — 메인은 다시 재지 않음) · 지키는 테스트 없음(root 에서만 돎). **post-fix 재점검**(codex · `scratchpad/wg-review/post-<저장소>.md` = 앞서 리뷰한 SHA..HEAD 의 diff + 바뀐 파일 전문): 새 지적 P-1(세 저장소 공통 — 포트 0 · 범위 밖을 쓸 수 없는 꼴로 가르지 않음 · alert 는 0 이 6379 로 바뀜) = **채택** → runner `a316e64` · observe `040f904` · alert `bb13cf4`. 그 밖은 기각 · 후보(ledger). claude 의 재점검: 새 채택 0. **P-1 뒤 메인이 다시 돌린 것**: runner PASS 268 · FAIL 0 · SKIP 0 · observe(복사본) 634 · 0 · 0 · alert 423 · 0 · 0 · diff 를 읽음(runner `logstream.go:220 ~ :229` · observe `LogStreamAppender.kt:122` · alert `:58` · `:145 ~ :146`). P-1 은 재점검이 낸 것을 고친 것이라 다시 재점검하지 않음 — 그 줄을 보는 테스트와 메인의 diff 읽기로 갈음(中 의 재점검은 한 번). **미회수**: runner blackbox(도는 중 — 마지막 커밋에서 다시 돌림) · observe 엔진 테스트 343(워커의 수) · 워커들의 20번 되풀이와 나머지 고장 내기 |
| 12-19 16:27 | task 01 — push 전 검사 → push · PR 넷 → task 02 · 04 구현 워커 시작 | **push 전 검사**(작업 트리마다 `origin/main...HEAD` · 읽은 뒤 따로 push): alert 파일 11 · 걸린 것 0 · 확인 필요 0 / runner 파일 8 · 0 · 0 / observe 확인 필요 0(예시로 갈린 것: 테스트의 자리표시 비밀값 · 지어낸 사설 대역 주소) / **claude 확인 필요 2** → 본 것: `tests/test_log_stream.py:638` 의 `api_key` 는 길이 42 의 표지 글(`…KEY-MARKER-for-log-stream` — 실제 키가 아님 · "보내는 줄에 토큰이 없다"를 보는 테스트의 값) → 오탐으로 판정하고 push. 더해진 IP 글자: 네 저장소 모두 `127.0.0.1`(observe 는 지어낸 사설 대역 주소 하나도 — 테스트의 값). **PR**: alert #16 · observe #15 · claude #7 · runner #6(`feat/log-stream` → `main` · 본문은 파일로 · AI 표기 없음). **러너의 PR 검사 `test`**: alert · observe · claude = SUCCESS · `CLEAN`(규칙 아래 첫 실제 PR — `2026-12-17/pr-check-rollout/` 의 남은 확인) · runner 는 아래 행. **runner blackbox**(메인 · 작업 트리 · 다른 워커의 Redis 컨테이너가 없을 때 시작): `ok runner/blackbox 957.988s` · PASS 313 · FAIL 0 · SKIP 0 — 도는 중에 `a316e64`(포트 판정)가 커밋돼 어느 판을 빌드했는지 가를 수 없음 → 마지막 커밋에서 다시 돌리는 중. **task 02**: 작업 트리 `wg-backend`(브랜치 `feat/aof-rewrite-log-stream` · 기준 `948c07e`) · 워커 WG-02-backend(Opus — compose 의 셸에 보내는 줄 · 스모크는 따로 이름 붙인 compose 프로젝트로). **task 04**: 작업 트리 `wg-admin`(브랜치 `feat/watch-coverage-gaps` · 기준 `6956dd6`) · 워커 WG-04-admin(Opus). 두 task 의 테스트는 구현 뒤 다른 워커가 명세에서 |
| 12-19 16:34 | runner blackbox 를 마지막 커밋 `a316e64` 에서 다시 돌림(메인) — 패키지 FAIL(끝의 볼륨 검사) | `FAIL runner/blackbox 956.469s` · 테스트는 PASS 313 · FAIL 0 · SKIP 0 — 끝의 검사 한 줄: `테스트 동안 생긴 볼륨이 남았다(지우지 않았다 — 직접 확인): [b76c7619… backend-redis-check-…]`. 그 볼륨의 이름은 backend 의 확인 스크립트 것(같은 때 WG-02-backend 워커가 스모크를 돌림 — 메인이 워커를 겹쳐 띄운 탓 · runner 의 볼륨이 아님). 앞선 실행(`4f2f1f8` ~ `a316e64` 사이 · 다른 도커 작업이 없던 때)은 `ok` · 313 통과. 판정: runner 의 결함이 아님 · 깨끗한 `ok` 는 `a316e64` 에서 아직 없음 → 도커를 쓰는 워커가 모두 끝난 뒤 한 번 더 돌린다(병합을 여쭙기 전에) |
| 12-19 16:39 | WG-02-backend 회수(메인) → 테스트 워커 시작 · **사고: 이 머신의 도커 볼륨 `backend-redis-data` 가 지워짐** | 워커 packet(16:26 ~ 16:35 · `862d3ba` `docker-compose.yml` +12 −5 · `8c320ab` `README.md` +1): 받침 함수 `report()` — 표준 오류에 글을 남기고 같은 글을 `timeout 5 redis-cli -h redis XADD logs MAXLEN '~' 10000 '*' level error line "-:redis-aof-rewrite:<글>"` 로 뒤에서 넣음 · 실패 줄 다섯의 `echo … >&2` 를 `report …` 로(글자는 그대로). 워커의 스모크: 정상 세 차례에 `XLEN logs=0` · timeout 과 BAD-INTERVAL 은 한 항목씩 · Redis 를 멈춘 채 반복이 계속 돌고 `docker stop` 264 ~ 291ms. **메인이 다시 본 것**: diff 를 읽음(더해진 것은 `report` 와 주석 셋 · 다섯 줄의 바꿈) · 커밋 메시지에 AI 표기 없음. **메인이 다시 돌린 것**: `scripts/redis-persistence-check.sh`(text + run) exit 0 · PASS 53 · FAIL 0 · 남은 `backend-redis-check-*` 컨테이너 · 볼륨 0. **사고**: 워커가 스모크를 프로젝트 `wg-backend-aof` 로 띄웠다가 `docker compose -p wg-backend-aof down -v` 로 정리할 때, compose 가 고정 이름을 준 볼륨 `backend-redis-data`(`docker-compose.yml` 의 `name: backend-redis-data`)가 지워짐. 운영 서버와 무관(이 개발 머신의 도커). 그 볼륨이 워커의 `up` 전부터 있었는지는 확정 못 함 — 메인이 본 것: 이 머신에 backend 컨테이너 0 · 같은 compose 의 다른 볼륨(`*_es-data` · `*_study-note-repo`) 0 → 워커의 스모크가 새로 만든 것일 가능성이 높음(추정). 원인: 메인의 브리핑이 컨테이너 이름만 겹치지 않게 하라고 하고 고정 이름 볼륨을 짚지 않음. 사용자에게 알림(같은 시각). 뒤 워커에게: `docker compose up` · `down -v` 금지 — 기존 스크립트의 방식(`docker run` · 접미사 이름)만. 워커가 알린 한계: 디스크가 가득 찬 실패(`rewrite-error`)는 Redis 가 `XADD` 도 거부해 스트림에 못 들어감 — 주석과 README 에는 `rewrite-unknown` 만 적힘(테스트 뒤 문서에 더함). 테스트 워커 WG-02-backend-test(Opus — 확인 스크립트에 검사를 더함) |
| 12-19 16:46 | WG-04-admin 회수(메인) → 스크린숏을 사용자에게 보냄 → 테스트 워커 시작 | 워커 packet(16:26 ~ 16:44 · `749ba3e` — `src/features/traffic-map/` 의 네 파일 +242 −99: `lib/traffic-watch-coverage.ts` · `ui/TrafficMapBody.tsx`(범례 한 줄) · 테스트 둘의 기대값). 정한 것: `alert-proxy` 는 받은 `/monitors` 에 이름이 있을 때만 `alert-nginx` 에 이음(판을 더하기 전에는 "헬스 감시 없음") · `alert-app` 은 글자 **엣**(결 neutral — 상태를 아는 것처럼 보이지 않게) · 드물게 보내는 둘(observe · aof-rewrite)은 **드**(조용해도 문제로 그리지 않음) · 평소 보내는 셋은 줄이 없으면 **조**(무소식 감시 대상이 아니라 문제로 그리지 않음 — 과도기) · 구성 요소는 **구**(`backend-deps` 가 DOWN 이고 까닭이 `정상이 아닌 구성 요소: …` 꼴일 때만 구성 요소마다 가름 · 그 밖은 감시 전체의 상태). 기존 테스트 15개의 기대값을 바꿈(목록은 packet). **메인이 다시 본 것**: 범위 = 네 파일 · `package.json` · `package-lock.json` 변경 0줄 · 커밋 메시지에 AI 표기 없음 · 스크린숏 둘을 읽음(`01-production-figure.png` — 운영과 같은 구성에서 자원뿐 0 · `alert-nginx` 헬스 `–` · `02-alert-app-green-panel.png` — "엣지 감시자 … 이 화면은 그 상태를 받지 않는다"). **메인이 다시 돌린 것**: `npx vitest run`(node 20.19.6) 175 파일 · 8779 통과 · 실패 0. 워커의 수(다시 돌리지 않음): `docker build --target test .` 통과 · `tsc --noEmit` exit 0 · 기대값을 고치기 전 15 실패. 워커가 알린 것: 운영 고정값에 자원뿐인 컨테이너가 0 이 되어 기존 "자원뿐" 테스트가 그 장치를 검증하지 못함 · 고장 내기는 하지 않음. 스크린숏 아홉 장 `scratchpad/wg-admin-shots/`(가짜 응답 · 운영에 붙지 않음) — 넷을 사용자에게 보냄. 테스트 워커 WG-04-admin-test(Opus — 명세의 여섯 줄 · 구성 요소마다 가른 결과가 모르는 것을 정상으로 보이는 길을 따라가게 함) |
| 12-19 17:01 | WG-04-admin-test 회수(메인) → 판단거리 셋을 구현 워커에게 되돌림 · 사용자 "진행하자" | 워커 packet(16:46 ~ 16:57 · `881cfaf` — `lib/traffic-watch-gaps.test.ts` 21 · `ui/traffic-watch-gaps-render.test.ts` 5 · 받침 `traffic-watch-test-fakes.ts` 에 `extra`): 명세의 여섯 줄 ↔ 테스트 · 고장 내기 스물아홉. 구성 요소가 "정상"으로 나오는 길은 감시가 DOWN · 까닭이 정확한 꼴 · 실린 이름이 모두 아는 이름일 때 하나뿐(꼴이 어긋난 까닭 18가지는 모두 감시 전체의 상태로). **메인이 다시 돌린 것**: `npx vitest run` 177 파일 · 8805 통과 · 실패 0 · **고장 내기**(`traffic-watch-coverage.ts:245` 의 `status !== "DOWN"` 을 `=== "UNKNOWN"` 으로 → `AssertionError: ci-agent-158/backend-postgres: expected 'UP' to be null` · 21 중 1 실패 → `git checkout` 으로 되돌림 · 작업 트리 깨끗). **판정(메인 — 명세와 앞선 작업의 "받지 못한 값을 정상으로 보이지 않는다"에 비추어)**: G-1 전체 무소식 감시가 발화 중일 때 드물게 보내는 둘이 "조용한 것이 정상"으로 보임 = 지금 고친다(재현 테스트 `review/wg-04-admin-rare-all-silent.test.ts` — 지금 떨어짐) · G-2 규칙을 받지 못했을 때도 같은 둘이 "정상" = 지금 고친다 · G-3 감시 목록을 받지 못했을 때 alert-nginx 의 "표에 없음" 글 = 지금 고친다 · `backend-deps` 가 UP 인데 까닭이 실린 경우의 "정상" = 그대로(다른 감시와 같은 문턱). 사용자 "진행하자"(12-19 17:01) — 메인의 읽기: 하던 일을 이어 가라는 뜻(병합 · 배포는 아직 여쭙지 않았으므로 승인으로 치지 않음) |
| 12-19 17:08 | WG-04-admin 수정 회수(메인) → 듀얼 리뷰(Opus ∥ codex) → 종합 → 반영을 구현 워커에게 | 수정 `467e7a1`(G-1 · G-2 · G-3 — 판정의 차례: 최근에 들어옴 → 규칙을 받지 못함 → 무소식 대상 → 전체 무소식 발화 → 드물게 보냄 → 조용함). 메인: `npx vitest run` 177 파일 · 8807 통과 · 실패 0 · **고장 내기**(`rare_quiet` 를 전체 발화보다 앞에 → `AssertionError: ci-agent-158/observe-app-green: expected '로그 드물게 보냄 · 최근 2시간에 없음(조용한 것이 정상)' not to contain '정상'` · 23 중 1 → 되돌림). **리뷰**: packet `scratchpad/wg-review/packet-admin.md`(명세 1절 · 2절 task 04 · 4 ~ 5절 + `6956dd6..467e7a1` 의 diff + 바뀐 파일 전문 + `traffic-watch-sources.ts` · `traffic-watch-test-fakes.ts`) · 프롬프트 `prompt-admin.md` · 보내기 전 검사 0건 · 리뷰한 SHA `467e7a1`. 메인이 실파일로 본 것: alert `monitor/MonitorProbe.kt:86` 의 까닭 글 `정상이 아닌 구성 요소: …` · backend `DependencyHealthController.kt:97 ~ :113` 의 구성 요소 이름 넷(표와 같음). 판정은 리뷰 ledger(V-1 ~ V-4 채택) |
| 12-19 17:37 | task 04 반영 · 재점검 · PR / task 02 테스트 · 리뷰 · 반영 · 재점검 / observe 글자 규칙 테스트 · PR(메인) | **admin**: 반영 `babba78`(V-1 ~ V-4) → 메인 `npx vitest run` 177 파일 · 8809 통과 · 실패 0 · **고장 내기**("드"의 글을 옛 글로 → 543 중 2 실패 → 되돌림) → post-fix 재점검(codex · `467e7a1..babba78`): 낮음 둘(범례의 글 · "보내는 줄"의 단언) = 채택 → `24d9e2e` → push 전 검사 **확인 필요 1**(테스트의 지어낸 사설 대역 주소 하나 — 실제 주소가 아님을 봄 · 이 저장소의 다른 테스트처럼 문서용 대역으로 바꾸게 함) → `66e7174` → 메인 8809 통과 · 검사 파일 7 · 걸린 것 0 · 확인 필요 0 → push · **PR admin #22**. 스크린숏: 03 · 04 를 새 글로 다시 · 10 · 11 을 더함 — 사용자에게 03 · 11 을 보냄. **backend**: 테스트 `09977d9`(검사 8 — T17 · L1 ~ L7) → 메인 `redis-persistence-check.sh` exit 0 · PASS 61 · FAIL 0 · **고장 내기**(복사본에서 XADD 줄을 `true` 로 → `FAIL T17` · `L1` · `L5` · `L4` · `L6`) → 리뷰(Opus ∥ codex · packet `packet-backend.md` · 보내기 전 검사 0 · 리뷰한 SHA `09977d9`) → 채택 셋(B-1 rewrite-error 의 스트림 검사 없음 · B-2 디스크 가득의 한계가 문서에 없음 · B-3 `timeout 5` 를 빼도 통과) → 구현 워커 `50ecc5d`(주석 · README 만 — `DependencyHealthController.kt:101 ~ :111` 의 redis 확인은 PING · 예외는 DOWN: 워커가 읽음) · 테스트 워커 `7b13646`(T18 · L8 · L9 + L6 이 곁 서비스의 셸까지 넣기 프로세스로 세던 것을 고침 — 워커의 전체 실행 PASS 64 · FAIL 0 두 번) → post-fix 재점검(codex · `09977d9..7b13646`): **지적 없음**. 메인의 다시 돌리기(전체 · `timeout 5` 를 뺀 고장 내기)와 runner blackbox(마지막 커밋 `a316e64` · 도커를 쓰는 워커가 없을 때)는 도는 중. **observe 글자 규칙**(작업 트리 `wg-observe-pattern` · 브랜치 `test/aof-rewrite-log-pattern` · 워커 WG-02-observe-pattern · `4fc50f2` — 운영 코드 0줄 · 테스트 둘과 `.env.example` · README 의 예시): 규칙 `aof_rewrite_failed\|redis-aof-rewrite\|critical\|redis-aof-rewrite: FAILED;aof_rewrite_bad_interval\|redis-aof-rewrite\|warning\|redis-aof-rewrite: BAD-INTERVAL` 을 그대로 넣어 버려지는 규칙 0 · 다섯 줄이 규칙마다 사건 한 건 · 다른 서비스의 같은 글 · 소문자에는 안 걸림(엔진 층 — 실제 DB 의 `strpos`). 메인: 범위 = 테스트 둘 + 문서 둘(`src/main` 변경 0줄) · `cleanTest test` 614 통과 · 실패 0 · 건너뜀 0 · 검사 파일 4 · 0 · 0 → push · **PR observe #16**. 워커의 수(다시 돌리지 않음): 엔진 `LogPatternEngineTest` 8 통과 · 고장 내기 둘 |
| 12-19 18:14 | backend 마지막 회수 · PR / runner blackbox 를 마지막 커밋에서 깨끗하게(메인) | **backend**(`7b13646`): `redis-persistence-check.sh` exit 0 · PASS 64 · FAIL 0 · **고장 내기**(복사본에서 `timeout 5 ` 를 뺌 → PASS 63 · `FAIL L9 답하지 않는 Redis 에 넣기가 줄 뒤 7초에도 남아 있다(1 개 — 시간 제한이 없다)`) · 남은 `backend-redis-check-*` 컨테이너 · 볼륨 0 · 0 · 범위 = `README.md` · `docker-compose.yml` · `scripts/redis-persistence-check.sh` · push 전 검사 파일 3 · 걸린 것 0 · 확인 필요 0 → push · **PR backend #79**. **runner blackbox**(`a316e64` · 도커를 쓰는 워커가 없을 때): `ok runner/blackbox 915.457s` · PASS 313 · FAIL 0 · SKIP 0 — 12-19 16:34 의 미회수를 닫음. **러너의 PR 검사 `test`**: admin #22 · observe #16 = SUCCESS · `CLEAN`(backend #79 는 도는 중). 지금 열려 있는 PR 일곱: alert #16 · observe #15 · #16 · claude #7 · runner #6 · admin #22 · backend #79 — 병합 · 배포 · 서버 설정은 사용자 확인 뒤 |
| 12-19 18:43 | 사용자 "진행하고 …"(18:15쯤 — 병합 · 문서 push 승인) → 문서 push → PR 일곱을 하나씩 병합 · 배포 → 서버 읽기 · **메인의 말이 틀렸던 것 하나** | 문서 저장소 `16f13b0..ea0eb3e`(검사 0 · 0). **병합(병합 커밋 · 하나씩 · 병합 전 `CLEAN` · `test:SUCCESS` → `deploy` 실행 success → 사이트 200 을 보고 다음)**: admin #22 `c8a701d`(deploy 50469770097) · observe #16 `7bc2fbf`(50470018223) · observe #15 `ccb4c20`(50470306021) · alert #16 `2b757ae`(50470552660) · claude #7 `f26acd2`(50471084291) · runner #6 `974b79e`(50471806882) · backend #79 `e970133`(50471988447 — 병합 전: 최근 15분의 backend 로그에 색인 줄 0 · 글 동기화의 마지막 실행은 네 시간 넘게 전). 스크립트가 두 번 멈춤: ① observe #16 직후 #15 의 `mergeStateStatus` 가 `UNKNOWN`(GitHub 가 다시 셈하는 중) — 잠시 뒤 `CLEAN` 을 보고 `UNKNOWN` 이면 기다리게 고쳐 이어 감 ② backend 배포 직후 사이트 **504 한 번**(자리 전환의 순간) — 그 뒤 다섯 번 200(0.37 ~ 0.51초) · API 200 · `backend-app-green` healthy · ERROR 줄 0. **서버에서 읽은 것**: `.158` `observe-app-green` · `claude-runner` · `runner-app` · `backend-app-green` healthy · 재시작 0 / `.9` `alert-app-green` · `admin-app-blue` healthy. **메인의 말이 틀렸던 것**: "서버 `.env` 에 주소를 넣기 전에는 네 앱이 스트림으로 아무것도 보내지 않는다"고 사용자에게 여러 번 말하고 PR 본문에도 적었으나, 배포된 네 컨테이너의 환경에는 `LOG_REDIS_URL` 이 이미 들어 있음(값의 해시가 같은 서버의 배포 에이전트 · admin · front 의 것과 같음 — 네 저장소의 서버 `.env` 에는 그 키가 없음 → 배포 에이전트가 자기 환경을 compose 에 넘겨 `${LOG_REDIS_URL:-}` 가 채워진 것으로 보임 · 추정) → **네 앱은 배포된 때부터 보내고 있음**: 스트림의 최근 2000줄에 `alert` 16 · `practice-runner` 1 · `claude-runner` 1(observe 는 경고 이상만 — 0). 해는 없음(주소의 꼴이 맞고 줄이 들어감) · 서버 `.env` 에 로그 주소를 넣는 일은 필요 없어짐. 확인하지 않은 것: 관측 서버의 DB 에 그 줄이 저장됐는지 · 어드민의 운영 지도(로그인 필요) |
| 12-20 01:37 | 사용자 "진행하자"(서버 작업 1 · 2 승인) → 관측 서버 `.env` 의 글자 규칙 둘 → observe 재배포 → aof-rewrite 컨테이너만 다시 만듦 → 읽기 확인(메인) | **글자 규칙**: `.158` observe 폴더의 `.env` 를 `~/env-backups/observe.env.20261219-163116`(서버 시각 UTC · 권한 600)로 백업한 뒤 `LOG_ALERT_PATTERNS` 줄 끝에 규칙 둘을 이어 붙임(줄 수 12 → 12 · 다른 줄의 해시 같음 · 규칙 넷 → 여섯). **observe 다시 띄우기**: 손으로 compose 를 돌리면 배포 에이전트가 넘기던 `LOG_REDIS_URL` 과 이미지 태그가 빠지므로, 마지막 배포 실행 50470306021 을 다시 돌림(attempt 2 · `gh-50470306021-2` · ci_running → cd_running → succeeded · 26초) — 새 자리 `observe-app-blue` healthy · 컨테이너 환경의 규칙 6 · `LOG_REDIS_URL` 있음 · 헬스 `pattern_rules` 6 · `pattern_rules_dropped` 0 · 뜰 때 출력에 `watching aof_rewrite_failed on redis-aof-rewrite (critical)` · `… aof_rewrite_bad_interval … (warning)` · 판정이 돈 뒤 `log_pattern_state` 에 두 이름이 생김(`pattern_last_judged_at` 16:36 UTC · `pattern_last_failure` 빔). **aof-rewrite**: 미리 보기(`--dry-run`)로 그 컨테이너 하나만 바뀌는 것을 본 뒤 backend 폴더에서 `docker compose up -d --no-deps --force-recreate redis-aof-rewrite` — 새 컨테이너 running · 재시작 0 · 명령에 `XADD` 있음(앞선 것은 0) · Redis 본체의 시작 시각 그대로 · 다른 backend 컨테이너 그대로 · 실행 전 최근 15분의 색인 줄 0(걸린 한 줄은 문서 조회). 첫 다시 쓰기 차례의 결과는 아직 보지 않음(30분 주기). **관측 DB 에 저장된 줄**(`log_entry` · 12-19 09:00 UTC 뒤): `alert` info 16 · `claude-runner` info 1 · `practice-runner` info 1 · `observe` warning 4 · error 4 — 그 전 24시간에는 이 이름들의 줄 0 → 명세 5절 "네 앱의 로그가 들어오는지"를 닫음. **새로 본 것**: observe 의 여덟 줄은 재배포로 옛 자리가 내려가던 순간(16:31:56 UTC)의 것 — 수집기 넷이 닫힌 Redis 연결에서 `collect failed — will retry: RedisSystemException`(error 4) + lettuce 의 `Connection is already closed`(warning 4). 전에는 출력에만 남던 것이 이제 스트림에 들어옴 → 배포마다 error 4줄(후보 N-10). **가정 1**(읽기): 알림 서버의 활성 컨테이너 안에서 LAN 주소 `:16000/health` → 200 · 2ms · `X-Deploy-Slot: green` — 성립. 알림 서버 `.env` 의 `MONITOR_*_URL` 은 열하나 · `MONITOR_ALERT_PROXY_URL` 없음 |
| 12-20 01:43 | 사용자 "진행하자"(알림 서버 `.env` 한 줄 · 재배포 승인) → task 03 의 서버 쪽(메인) | `.9` alert 폴더의 `.env` 를 `~/env-backups/alert.env.20261219-164105`(UTC · 600)로 백업 → 끝에 `MONITOR_ALERT_PROXY_URL=http://<알림 서버 LAN 주소>:16000` 한 줄(줄 수 23 → 24 · 앞 줄들의 해시 같음 · `MONITOR_*_URL` 12). 마지막 배포 실행 50470552660 을 다시 돌려 무중단으로 다시 띄움 → `alert-app-blue` healthy · 재시작 0 · 컨테이너 환경에 그 키 있음. **`/monitors` 전후 대조**(컨테이너 안에서 컨테이너의 인증값으로 — 값은 출력하지 않음): 열셋의 이름과 상태가 같음(`llm` · `deploy-agent-llm` 은 앞뒤 모두 DOWN — `.164` 가 내려가 있는 시간) → 명세 task 03 줄 2 의 서버 쪽. 새 자리의 출력: `watching 12 monitors (revision 5)` · `taking over monitoring — 13 monitors, 2 already down` · WARN · ERROR · 발송 줄 0. 남은 것: 어드민 화면에서 감시 `alert-proxy`(주소 설정 `MONITOR_ALERT_PROXY_URL` · 경로 `/health`)를 더하는 판 — 로그인이 필요해 사용자가 |
| 12-20 11:32 | 사용자 "alert-proxy 감시 추가했어 확인해줘"(02:40쯤) → 읽으니 없음 → 사용자 "너가 추가해볼래?" → 메인이 알림 서버의 판 API 로 더함 | **읽은 것(02:41)**: `/monitors` 열셋 그대로 · 판 5 그대로 · 알림 서버 nginx 의 접속 기록에 판을 만드는 요청 없음 · 어드민 출력에 관련 줄 없음 → 화면의 추가가 저장까지 가지 않은 것(어드민의 추가는 두 걸음짜리 폼 — admin `src/app/api/alert-settings/monitors/add/route.ts` 의 주석 · 화면에서 무엇이 있었는지는 확인하지 못함). **더하기(11:30)**: 판 5 의 목록(이름 · 주소 설정 · 경로 · 기준 네 칸)을 읽어 끝에 `alert-proxy`(`MONITOR_ALERT_PROXY_URL` · `/health` · `status`)를 붙여 `POST /settings/revisions`(`base_revision` 5 · `requested_by` `ops·watch-gaps` · 인증값은 컨테이너의 환경에서 — 출력하지 않음) → `201` · `revision 6`. 첫 시도는 `docker exec -i` 가 ssh 로 넘긴 스크립트의 입력을 삼켜 아무것도 보내지 않고 끝남(판 5 그대로임을 다음 실행이 봄) → 스크립트를 파일로 올려 다시. **확인(11:32)**: `/monitors` 열넷 — `alert-proxy` UP · 기존 열셋의 이름 그대로(상태의 차이는 `llm` · `deploy-agent-llm` 이 DOWN → UP — `.164` 가 올라온 것) · 출력 `revision 6 stored by 'ops·watch-gaps' — 13 monitors` → `watching revision 6 — 13 monitors` · WARN · ERROR 0. 되돌리기 = 화면이나 `POST /settings/revisions/5/restore` |
| 12-20 11:40 | 사용자 "진행하자"(울리는지 확인 둘 승인 · 11:34쯤) → 운영 확인(메인) | **(나) 글자 규칙**: 02:35:07 UTC 에 `.158` 의 스트림에 한 줄(`XADD logs MAXLEN ~ 10000 * level error line "-:redis-aof-rewrite:redis-aof-rewrite: FAILED (운영 확인용으로 넣은 줄 — 실제 실패가 아님)"`) → observe 출력 02:35:47 `log pattern round created 1 alerts` · 02:35:56 `alerts delivered 1 · retrying 0 · rejected 0` · 헬스 `undelivered_alerts` 0 → 알림 서버 `/incidents` 02:35:56 `event` · key `log_pattern:aof_rewrite_failed` · `[observe] 로그 글자 규칙 aof_rewrite_failed — redis-aof-rewrite` · `1줄 맞음` · `delivered_by` mail(넣은 뒤 49초). **(가) alert-nginx**: 02:36:14 `docker stop alert-nginx` → 02:38:30 `docker start`(멈춘 시간 2분 16초 · 스크립트가 중간에 죽어도 다시 띄우게 `trap`) → `/incidents`: 02:37:31 `monitor_down` `응답 없음: alert-proxy`(`unreachable` · mail) · 02:38:31 `monitor_up` `복구: alert-proxy`(끊긴 시간 1분 0초 · mail) → 끝난 뒤 `alert-nginx` Up · `/monitors` 열넷 모두 UP. 함께 보인 것: 판 6 의 `settings_change`(02:30:57 · mail — 누가 `ops·watch-gaps` · 더함 `alert-proxy`). **확인하지 않은 것**: 메일이 실제로 받은편지함에 닿았는지(알림 서버의 `delivered_by` 로만 봄 — 사용자의 메일함) · 멈춘 2분 16초 동안 다른 서버가 보낸 사건이 있었는지(observe 헬스의 미발송 0 은 멈추기 전의 값). 알림 서버는 접수 · 발송을 출력에 남기지 않아 출력으로는 볼 수 없었음(이력은 `/incidents`) |
| 12-21 08:26 | 사용자 "마감 진행하자 로그인도 너가 해서 확인할 수 있잖아" → 운영 통신 지도를 로그인해 읽음(메인) → 마감 시작 | 머리 없는 브라우저(설치된 크롬 + npx 캐시의 playwright · 계정은 `docs/secrets.md` 의 어드민 절에서 스크립트가 읽어 넣음 — 출력하지 않음 · 스크립트 `scratchpad/prod-map/view.cjs`)로 로그인 200 → `/traffic` 의 칩 속성을 읽음: **칩 31 · `data-watch-only-resource="true"` 0 · "자원뿐" 글자 0 · 받지 못한 갈래 0** → 명세 task 04 줄 5 = 자원뿐 0(남은 것 없음). 칩마다: `alert-nginx` 헬스 **직 · 정상**(판 6 의 `alert-proxy`) · `alert-app-blue`(활성) 헬스 **엣**(상태는 받지 않음) · `backend-postgres` · `backend-redis` · `backend-es` · `backend-embedding` · `observe-postgres` · `llm-ollama` **구 · 정상** · `backend-redis-aof-rewrite` · `observe-app-blue` 로그 **드** · `claude-runner` · `runner-app` · `alert-app-blue` 로그 **조**(최근 2시간에 줄 없음 — 무소식 감시 대상 아님) · nginx 넷은 **간**. 화면 `scratchpad/prod-map/production-traffic.png`. **함께 본 것(이 작업 밖)**: `.164` 의 다섯 칩이 `상태 모름 · 자원 지표 오래됨 · 통신 수집이 밀림`(헬스는 정상) — 그 서버의 에이전트 지표가 오래된 것으로 보임(까닭은 보지 않음). **메인의 잘못**: 계정 정보의 자리를 찾던 `grep` 의 가림 식이 표의 줄에 맞지 않아 `docs/secrets.md` 의 값 몇 개(쿠키 서명 키 · GitHub 읽기 토큰 · Claude 실행 자리의 비밀값 둘 · 서버 주소)가 도구 출력에 그대로 나옴 — 저장소 · 문서 · 외부로는 나가지 않았고 이 세션의 기록 파일(로컬)에만 남음 → 사용자에게 알림 |
| 12-21 08:31 | 마감 — 작업 트리 정리 · 마감 문서 회수(메인) | **작업 트리**: 병합됐고 바뀐 파일이 0 임을 본 뒤 `git worktree remove` — `wg-alert` · `wg-observe-pattern` · `wg-claude` · `wg-runner` · `wg-backend` · `wg-admin` · 옛 `study-note-archive` 지움 · `wg-observe` 는 root 소유 `build/` 때문에 남음(sudo 필요 — 사용자에게 알림). **마감 문서**(워커 WG-CLOSE-docs · Opus · 약 20만 · 08:27 ~ 08:31): 이 log 의 완료 요약 · `NEXT.md` · `measurement-log.md`. 메인이 다시 본 것: 바뀐 파일이 그 셋뿐 · NEXT 의 diff 를 읽음 · backend 스니펫을 `origin/main:docker-compose.yml:166 ~ :169` 와 대조(같음). 이슈 기록(워커 WG-CLOSE-issues — study-note 의 작업 트리 `study-note-archive-1221` · 브랜치 `archive/2026-12-21`)은 도는 중. T05 의 두 줄은 열림 그대로 — NEXT 로 넘길지 사용자에게 여쭘 |
| 12-21 08:42 | 이슈 기록 회수(메인 — 워커 WG-CLOSE-issues · Opus · 약 26만 · 08:27 ~ 08:41) | study-note 브랜치 `archive/2026-12-21`(기준 `f209d29e` · 작업 트리 `study-note-archive-1221`) — 기존 카드 일곱의 `3-answer.md` 에 방안 비교를 덧붙임(새 카드 0 · 7파일 +650): 아카이브: `issue/cross-cutting/concurrency/critical-section-design` ⓒ `29179521` · `issue/java/http-request-timeout-scope` ⓒ `d0a59580` · `issue/cross-cutting/testing/green-masking` ⓒ `4c3f3e23` · `issue/cross-cutting/infra/shared-daemon-blast-radius` ⓒ `136b57b3` · `issue/cross-cutting/os/subprocess-lifecycle-and-pipes` ⓒ `3198731d` · `issue/cross-cutting/infra/compose-variable-resolution-timing` ⓒ `d9477c82` · `issue/cross-cutting/reliability/fail-closed-guard` ⓒ `0ec9fa38`. 기존 카드 `issue/cross-cutting/reliability/fail-closed-guard` 동일 — 무변경(응답의 첫 바이트 판정). 뺀 것: 테스트의 절대 시간 문턱(실제로 흔들린 기록이 없음). **메인이 다시 본 것**: 커밋 일곱의 메시지(AI 표기 없음) · 범위 = `issue/` 의 일곱 파일 · 작업 트리 깨끗 · push 전 검사 파일 7 · 걸린 것 0 · 확인 필요 0 · `fail-closed-guard` 의 더한 글을 읽음(값은 가짜). 워커의 수(다시 돌리지 않음): 문서 검사 301 OK · `check_notes.py --all` 869 PASS(이 검사는 `issue/` 를 보지 않음). **워커가 새로 잰 것**: compose 의 고정 이름 볼륨은 다른 프로젝트가 만든 것이면 `down -v` 가 지우지 않고(라벨을 봄) 없을 때 자기가 만든 것만 지움 → 12-19 16:39 의 사고는 스모크가 새로 만든 볼륨이었다는 추정과 같은 쪽 |
| 12-21 10:53 | 사용자 "진행하자"(문서 저장소 push · study-note `archive/2026-12-21` push 와 PR · T05 를 다음 후보로 넘겨 닫기 승인) | T05 두 줄을 넘김으로 닫음 → push 전 검사를 다시 읽고 push |
| 12-21 23:42 | push · study-note PR(메인) — 사용자 "200 나왔어 push 진행하자" | 이 PC 의 인터넷이 한동안 끊겨(공유기까지만 닿음 · 이름 풀이와 IP 직접 연결 모두 실패) 세 번 미룸 → 돌아온 뒤 두 저장소를 fetch 하고 push 전 검사를 다시 읽음: 문서 저장소 파일 3 · 걸린 것 0 · 확인 필요 0 / study-note 파일 7 · 0 · 0(뒤처진 커밋 0) → 문서 저장소 `ea0eb3e..d0830db` · study-note `archive/2026-12-21` push · **PR study-note #45**(본문은 파일로 · AI 표기 없음). **PR 의 검사**: 같은 커밋의 `notes-check` 가 push 쪽은 실패 · PR 쪽은 성공 — 실패한 것은 `scripts/sync/tests/test_request_sync.py:577`(`test_실제_요청_연결이_안_되면_열_번_뒤_실패한다` — 기대 `[60] * 9` 인데 잠든 시간 목록에 `0.001` · `0.002` 가 섞임 · 이번에 바꾼 `issue/` 와 무관한 테스트) → 실패한 실행 50824535892 를 다시 돌려 성공 · PR `CLEAN`. main 의 최근 다섯 실행은 모두 성공 → 그 테스트가 가끔 흔들리는 것으로 보임(추정 — 후보). 병합은 사용자 확인 뒤 |
| 12-22 08:19 | study-note PR #45 병합(메인) — 사용자 "진행하자" | 병합 전 상태: 열림 · 검사 둘 성공 · 병합 가능 · 머리 `0ec9fa38` → 병합 커밋 `bc4f44ba`(merge commit). 병합 뒤 main 의 `notes-check` · `sync-wiki` 둘 다 성공. 작업 트리 `study-note-archive-1221` 은 변경 없음 · 머리가 main 에 들어간 것을 확인한 뒤 제거. 남은 것: `wg-observe`(root 소유 `build/` — 사용자가 직접) |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|---|---|---|---|---|
| 12-19 16:27 | T01 | 리뷰에서 나온 것 가운데 명세에 없던 동작 셋을 넣음: ① 주소가 쓸 수 없는 꼴이면 보내지 않고 뜰 때 출력에 한 줄(값은 싣지 않음) ② `$` 로 시작하는 응답만 성공으로 세고 그 밖은 실패로 쉼 ③ runner 는 net/http 가 남기는 줄도 스트림에(`error`) · 80자를 넘는 추적 ID 는 `-` 로 | 명세의 "실패는 삼킨 뒤 쉰다"와 "관측 서버의 파서가 받는 꼴"을 지키는 방향 · 조용히 꺼지는 길을 막는 것(실패를 드러내기) · 주소가 비어 있을 때의 동작은 그대로 | T03 이후 서버에 주소를 넣을 때 꼴을 지켜야 함(`redis://host:port` — 호스트 이름에 밑줄 불가) |
| 12-19 16:27 | T01 | 넣지 않은 것: 표준 출력의 접속 줄(runner 의 JSON) · 대기열이 차서 버린 수의 기록 · 이름 풀이의 시간 제한 · observe 자신의 경고가 전체 무수신 감시에서 "받음"으로 세지는 것 · DB 가 죽었을 때 바퀴마다 되풀이되는 줄 | 명세의 불변식을 깨지 않고 이번 변경이 만든 결함이 아니거나(뒤의 둘은 원래 있던 호출) 앱을 막지 않음 — 사용자에게 알림(12-19) | NEXT 후보 |

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| T01 | 명세 2절 task 01 줄 1 | 줄은 출력에 그대로 · 같은 줄이 스트림 `logs` 에도(규약의 꼴) | alert `bb13cf4` `log/LogStreamAppender.kt` · `logback-spring.xml` / observe `040f904` 같은 두 파일 / claude `cc1d4a6` `runner/server.py` 의 `log_line` · `LogStream` / runner `a316e64` `internal/logstream/logstream.go` · `cmd/runner/main.go` — 가짜 Redis 가 받은 바이트 대조 · 출력 대조 테스트(저장소마다) · 스모크의 `XRANGE`(워커) | 닫음 |
| T01 | 명세 2절 task 01 줄 2 | 로그 보내기의 실패가 앱의 일을 멈추거나 늦추지 않는다 | 네 저장소 모두 대기열 뒤의 일꾼 하나 + 연결 · 쓰기 · 응답 읽기의 기한 + 30초 쉼 — alert `LogStreamAppenderBlockingTest` · observe `LogStreamStuckWriteTest` · claude `QueuedSendingTest` · `RunSlotNotHeldByLogTest` · runner `TestWrite_…` · 고장 내기(타임라인 15:10 · 16:03) | 닫음 |
| T01 | 명세 2절 task 01 줄 3 | `LOG_REDIS_URL` 이 비면 지금과 같다 | 저장소마다 빈 주소의 테스트(연결 시도 0 · 출력 그대로 · 경고 줄 없음) · compose 의 `LOG_REDIS_URL: ${LOG_REDIS_URL:-}` | 닫음 |
| T01 | 명세 2절 task 01 줄 4 | `MAXLEN ~ 10000` | 저장소마다 받은 명령의 바이트 대조 테스트 · 고장 내기(`10000` → `1000` — 워커) | 닫음 |
| T01 | 명세 2절 task 01 줄 5 | observe 는 경고 이상만 · 되먹임이 끝없이 늘지 않는다 | observe `logback-spring.xml` 의 `ThresholdFilter WARN` · `LogStreamConfigurationTest`(INFO · DEBUG 0) · `LogCollectorStreamFeedbackTest`(정상 소비 0 · 실패 20 바퀴에 한 줄) | 닫음 |
| T01 | 명세 2절 task 01 줄 6 | 새 의존성 0 | `git diff origin/main HEAD` 에 alert · observe 의 `build.gradle.kts` · runner 의 `go.mod` · claude 의 `Dockerfile` 변경 0줄(메인이 저장소마다 셈) | 닫음 |
| T01 | 명세 2절 task 01 줄 7 | 비밀값 · 토큰 · 본문을 새로 싣지 않는다 | claude `tests/test_log_stream.py` 의 `test_보내는_줄에_프롬프트_답_토큰_인증_값이_없다` · observe 는 예외의 문구와 스택을 싣지 않음(테스트) · runner · alert 는 출력에 남는 줄만(diff) · 주소 경고 줄에 주소의 글자 없음(테스트) | 닫음 |
| T02 | 명세 2절 task 02 줄 1 | aof-rewrite 의 실패 글을 스트림에도(성공은 넣지 않음) | backend `7b13646` `docker-compose.yml` 의 `report`(실패 줄 다섯) · 검사 L1 · L4 · L8(스트림의 항목과 표준 오류의 보고를 하나씩 맞춤) · L2 · L3(0줄) · T18(자리 다섯) | 닫음 |
| T02 | 명세 2절 task 02 줄 2 | 스트림에 넣기가 실패해도 반복은 멈추지 않는다 | `timeout 5 … &`(뒤에서) · 검사 L6 · L7 · L9 · 고장 내기(타임라인의 backend 마지막 회수 행) | 닫음 |
| T02 | 명세 2절 task 02 줄 3 | 관측 서버의 글자 규칙이 그 줄에 걸려 알림 사건이 된다 | observe `4fc50f2` 의 규칙 테스트 · 운영 `.env` 의 규칙 둘(12-20 01:31) · 운영에서 한 번(12-20 11:35 — `/incidents` 의 `log_pattern:aof_rewrite_failed` · mail) | 닫음 |
| T02 | 명세 2절 task 02 줄 4 | 다시 쓰기의 동작은 그대로 | diff = `echo … >&2` → `report …` 다섯 줄과 `report` · 주석 · 기존 검사 53 이 그대로 통과(PASS 64 가운데) | 닫음 |
| T03 | 명세 2절 task 03 줄 1 | 알림 서버가 자기 앞의 nginx 를 LAN 주소로 감시(`alert-proxy`) | 알림 서버 `.env` 의 `MONITOR_ALERT_PROXY_URL`(12-20 01:41) · 판 6(12-20 11:30) · `/monitors` 에 `alert-proxy` UP | 닫음 |
| T03 | 명세 2절 task 03 줄 2 | 기존 감시 열둘과 내장 감시는 그대로 | `/monitors` 대조 — 재배포 전후 같음(12-20 01:43) · 판 6 뒤 기존 열셋의 이름 그대로(12-20 11:32) | 닫음 |
| T03 | 명세 2절 task 03 줄 3 | nginx 를 멈추면 알림 · 다시 띄우면 복구 알림 | 운영에서 한 번(12-20 11:36 ~ 11:38 — `/incidents` 의 `monitor_down` · `monitor_up` `alert-proxy` · mail) | 닫음 |
| T04 | 명세 2절 task 04 줄 1 | `alert-nginx` 에 헬스 감시가 보인다 | admin `66e7174` `traffic-watch-coverage.ts` 의 `alert-proxy`(`linkOnlyWhenListed`) · `traffic-watch-gaps.test.ts`(목록에 UP · DOWN · UNKNOWN · 없음 · 받지 못함) — 운영에서 보이는 것은 T03 의 판 뒤 | 닫음 |
| T04 | 명세 2절 task 04 줄 2 | `alert-app` 은 엣지 감시자가 본다는 정적 표시 | admin `66e7174` `EDGE_WATCHED_CONTAINERS` · 갈래 `edge_watchdog`(글자 엣 · 결 neutral) · 테스트(감시 목록 네 경우에 같은 칩 · 상태 낱말 없음) · 쉬는 자리는 "활"(ledger X-6) | 닫음 |
| T04 | 명세 2절 task 04 줄 3 | 새로 로그를 보내는 넷과 aof-rewrite 가 "로그 보냄" | admin `66e7174` `LOG_SENDING_CONTAINERS` 의 다섯 줄 · `sendsOnly` · 갈래 `rare_quiet` · 테스트(갈래 여덟) | 닫음 |
| T04 | 명세 2절 task 04 줄 4 | 구성 요소로 보는 컨테이너는 "구성 요소로 직접" | admin `66e7174` 표의 `components` · 갈래 `component`(글자 구) · 테스트(여섯 컨테이너 · 까닭의 꼴 18가지) | 닫음 |
| T04 | 명세 2절 task 04 줄 5 | 운영 지도의 "자원뿐" 목록을 log 에 | 타임라인의 운영 지도 행(12-21) — 칩 31 가운데 자원뿐 0 | 닫음 |
| T04 | 명세 2절 task 04 줄 6 | 지도의 다른 표시는 바뀌지 않는다 | diff = `traffic-map/` 의 표 · 해석 · 범례 한 줄 · 테스트뿐 · 기존 테스트 8779 가 그대로 통과(8809 가운데) · 스크린숏 01 | 닫음 |
| T05 | 명세 2절 task 05 줄 1 | 엣지 감시자의 알림 주소가 들어 있는지 여부만 읽는다 | 넘김 → `NEXT.md` 의 "12-19 ~ 12-21 의 후보 · 확인하지 않은 것"(엣지 접속 정보가 없어 하지 못함 · 사용자 합의 12-21 10:53 "진행하자") | 닫음 |
| T05 | 명세 2절 task 05 줄 2 | 엣지에서 아무것도 바꾸지 않는다 | 엣지에 접속한 적 없음(바꾼 것 0) — 확인은 줄 1 과 함께 넘김(같은 합의) | 닫음 |

## 고장 내기 (테스트 코드가 있는 작업 — `playbooks/testing.md` §2)

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

| id | task | loop | source | 근거 | repro | impact | need | disposition | status |
|---|---|---|---|---|---|---|---|---|---|
| C1 | T01 | 1 | opus(runner F2 · observe O-1) | runner `internal/logstream/logstream.go:164 ~ :172` · observe `LogStreamAppender.kt:51` · `:94 ~ :103` — 주소가 스킴 없는 꼴 · 인증 · `rediss` · DB 번호면 말없이 꺼지거나 끝없이 실패 | 리뷰어의 글(꼴마다 `New`/`configure` 뒤 출력이 비어 있음) — 메인은 코드로 확인 | 가용성 | 반드시 필요 | 채택 — 네 저장소 공통: 쓸 수 없는 꼴이면 보내지 않고 뜰 때 출력에 한 줄(값은 싣지 않음) | fixed(loop 1) |
| C2 | T01 | 1 | opus(alert F4) | alert `LogStreamAppender.kt:115` — 첫 바이트가 `-` 가 아니면 성공 | 가짜 서버가 `HTTP/1.1 400` 으로 답하면 연결 수 6(기대 1) — 리뷰어의 글 | 데이터 | 하면 좋다 | 채택 — 공통: `$` 로 시작하는 응답만 성공 | fixed(loop 1) |
| R-1 | T01 | 1 | opus(runner F1) | runner `cmd/runner/main.go:76 ~ :82` — `http.Server` 에 `ErrorLog` 없음 | 핸들러 패닉 뒤 스트림에 `http: panic serving` 줄 없음 — 리뷰어의 글 | 계약 | 반드시 필요 | 채택 | fixed(loop 1) |
| R-2 | T01 | 1 | opus(runner F3) · 테스트 워커 | runner `logstream.go:42` · `:112 ~ :116` — 추적 ID 81 ~ 128자 | 테스트의 81 · 128자 경우가 `unknown` 을 기대값으로 둠 | 계약 | 하면 좋다 | 채택 — 80자를 넘으면 `-` · 원래 ID 는 내용에 | fixed(loop 1) |
| R-3 | T01 | 1 | codex(runner R5) · opus(runner F5) | runner `logstream_test.go:22` 와 쓰는 곳들 — 20ms · 기한 + 40ms 의 절대 문턱 | 실행하지 않음(부하에서 흔들림 — 추정) | 검증 | 반드시 필요(ci-cd 에서 겪은 종류) | 채택 | fixed(loop 1) |
| R-4 | T01 | 1 | opus(runner F4b) | `TestMain` 이 운영 값을 덮어써 30초 · 300ms 를 보는 단언이 없음 | 값을 바꿔도 통과 — 리뷰어의 글 | 검증 | 하면 좋다 | 채택 | fixed(loop 1) |
| R-5 | T01 | 1 | opus(runner F6) | runner `README.md:120` · `:141` · `main.go:25 ~ :43` | 글 대조 | 문서 | 하면 좋다 | 채택 | fixed(loop 1) |
| A-1 | T01 | 1 | opus(alert F1) | alert `LogStreamAppender.kt:48` — `neverBlock` 을 지워도 전부 통과 | 리뷰어의 글(`replyDelayMillis = 250` · 1100줄) | 검증 | 반드시 필요 | 채택 | fixed(loop 1) |
| A-2 | T01 | 1 | codex(alert R3) · opus(alert F7) | alert `LogStreamAppenderTest.kt:190 ~ :197` · `:226 ~ :250` | 실행하지 않음(시점에 기댐) | 검증 | 반드시 필요 | 채택 | fixed(loop 1) |
| A-3 | T01 | 1 | opus(alert F3 · F5) | alert `README.md:133` · `.env.example:9` | 글 대조 | 문서 | 하면 좋다 | 채택 | fixed(loop 1) |
| O-1 | T01 | 1 | opus(observe O-3) | 줄바꿈 · 긴 줄의 정상 경로 테스트 없음 | — | 검증 | 하면 좋다 | 채택 | fixed(loop 1) |
| O-2 | T01 | 1 | opus(observe O-4 · O-6) | observe `README.md:3` · `:6` · `:29` | 글 대조 | 문서 | 하면 좋다 | 채택 | fixed(loop 1) |
| X-1 | T01 | 1 | codex(runner R1) | runner `cmd/runner/main.go:78` — 표준 출력의 접속 줄(JSON)은 스트림에 가지 않음 | — | 데이터 | 있으면 좋다 | 기각 — 명세 2절 줄 1 의 "규약의 꼴" 줄이 아니고 본보기 ci-cd 도 보내지 않음 · README 가 밝힘(사용자에게 알림) | — |
| X-2 | T01 | 1 | codex(runner R2 · alert R1 · observe R1) | 대기열이 차면 줄을 버림 | — | 데이터 | — | 기각 — 명세 2절 줄 2(앱을 늦추지 않는다)가 먼저 · 버린 수를 남기는 것은 후보 B | — |
| X-3 | T01 | 1 | codex(observe R3) | 테스트가 서비스 이름 `front` 를 기대 | — | 검증 | — | 기각 — observe `build.gradle.kts:48` 이 테스트 환경에 준다(packet 에 그 파일이 없었음) | — |
| X-4 | T01 | 1 | codex(runner R4) | 보내는 고루틴을 닫는 길 없음 | — | 가용성 | — | 기각 — `cmd/runner/main.go` 에서 프로세스에 하나 | — |
| K-1 | T01 | 1 | codex(claude C3) | claude `runner/server.py:70` — `redis://host:0` 이 6379 로 바뀜 | `redis_address("redis://redis-host:0")` 가 `(redis-host, 6379)` — 리뷰어의 글 | 계약 | 하면 좋다 | 채택 — 공통 C1 에 넣음 | fixed(loop 1) |
| K-2 | T01 | 1 | opus(claude — 확인하지 못한 것) → main-synthesis | claude `runner/server.py` 의 일꾼 스레드가 모듈을 읽을 때(권한을 내려놓기 전) 뜬다 | 메인은 `privileges.py` 를 읽지 않음 — 구현 워커가 읽고 결론(file:line) · 필요하면 고침 | 보안 | 반드시 필요 | 채택(확인 → 어긋나면 고침) | fixed(loop 1) |
| K-3 | T01 | 1 | opus(claude C3) · codex(claude C5) | claude `tests/test_log_stream.py:277 ~ :347` · `:481 ~ :515` — 보내는 쪽의 시간 제한 값을 붙잡지 않음 · 50ms 여유 · 줄바꿈 줄의 정상 경로 없음 | `timeout=4` 로 바꿔도 통과 — 리뷰어의 글 | 검증 | 하면 좋다 | 채택 | fixed(loop 1) |
| K-4 | T01 | 1 | opus(claude C4) | claude `.env.example:18` ↔ `docker-compose.yml:17` | `docker compose config` — 리뷰어의 글 | 문서 | 하면 좋다 | 채택 | fixed(loop 1) |
| N-7 | T01 | 1 | opus(claude C2) | 응답 읽기의 시간 초과(느리지만 성공한 XADD)에도 30초 쉼 — 본보기 ci-cd 는 응답 읽기의 실패를 무시 | 리뷰어의 글(`before_reply` 0.5초) | 데이터 | 있으면 좋다 | 후보 B — 네 저장소가 같은 규칙(답하지 않는 상대에 줄마다 붙잡히지 않게) · AOF 다시 쓰기 중의 지연에서 30초를 잃을 수 있음 | — |
| P-1 | T01 | post-fix | codex(runner R1 · alert A1 · observe OBS-1) | runner `logstream.go:219` · alert `LogStreamAppender.kt:146 ~ :147` · `:58` · observe `:122` — 포트 0 · 범위 밖을 쓸 수 없는 꼴로 가르지 않음 | 리뷰어의 글 — 고친 뒤 표의 `:0` · `:65536` 줄이 봄 | 계약 | 하면 좋다 | 채택 | fixed(post-fix) |
| X-5 | T01 | post-fix | codex(claude R1) | claude `runner/server.py:82` — `redis://host:`(빈 포트)가 6379 로 | — | 계약 | — | 기각 — 포트가 없는 것과 같게 다룸(observe 도 같음 · 다른 곳으로 가지 않음) | — |
| N-8 | T01 | post-fix | codex(runner R2 · claude R2) | runner `logstream_test.go:329`(2초 넘게 멈추면) · claude `tests/test_log_stream.py:370`(`listen(0)` 의 둘째 연결이 시간 초과된다는 가정) | 실행하지 않음 | 검증 | 있으면 좋다 | 후보 B — 로컬과 `docker build --target test` 에서 통과 | — |
| V-1 | T04 | 1 | codex(W04-1) · opus(W1) | admin `traffic-watch-coverage.ts:357 ~ :358` · `:368` · `:289` — 감시 목록을 받지 못했을 때 alert-nginx 칩이 "헬스 감시 없음"(자세히 보기는 "모름") | 리뷰어의 글(`monitorsFailed` → tone `neutral`) — 테스트 `traffic-watch-gaps.test.ts:105 ~ :125` 가 반대를 단언(메인의 테스트 브리핑이 그렇게 적음) | 데이터 | 반드시 필요 | 채택 | fixed(loop 1) |
| V-2 | T04 | 1 | codex(W04-2) | admin `:306` · `:339 ~ :341` — 전체 무소식 감시의 `firing` 이 null 이거나 `judging: false` 일 때 "드" | 리뷰어의 글 | 데이터 | 반드시 필요 | 채택 | fixed(loop 1) |
| V-3 | T04 | 1 | opus(W3) | admin `:274` · `:339 ~ :341` · `TrafficMapBody.tsx:381` — "드"의 글이 "조용한 것이 정상"이라 단정(끊긴 것과 가르지 못함) | 리뷰어의 글 | 데이터 | 하면 좋다 | 채택 — 글에서 "정상"을 뺌 | fixed(loop 1) |
| V-4 | T04 | 1 | opus(W2) | admin `:586 ~ :587` · `:370 ~ :376` — 구성 요소로 가른 장애에 감시 전체의 시작 시각 | 리뷰어의 글 | 데이터 | 하면 좋다 | 채택 | fixed(loop 1) |
| X-6 | T04 | 1 | opus(W4) | admin `:368` — 쉬는 자리 alert-app-blue 의 칩이 "활"(엣지 줄은 자세히 보기에만) | — | 계약 | — | 기각 — 다른 블루/그린의 쉬는 자리와 같은 뜻(활성 자리만 감시) · 명세 2절 task 04 줄 2 의 "정적 표시"는 자세히 보기의 줄로 지켜짐(사용자에게 알림) | — |
| V-5 | T04 | post-fix | codex | admin `TrafficMapBody.tsx:381`(범례가 "발화 아님일 때만" — 설정되지 않은 경우가 빠짐) · `traffic-watch-gaps.test.ts:242`("보내는 줄"의 글을 보는 단언 없음) | 리뷰어의 글 | 문서 · 검증 | 하면 좋다 | 채택 | fixed(post-fix `24d9e2e`) |
| B-1 | T02 | 1 | codex(V1) · opus(F1) | backend `docker-compose.yml:182` · `:194` / `scripts/redis-persistence-check.sh:825 ~ :957` — rewrite-error 두 자리의 스트림 넣기를 보는 검사 없음 | 그 줄의 `report` 를 `echo` 로 되돌려도 통과 — 리뷰어의 글 · 워커의 고장 내기로 확인 | 검증 | 반드시 필요 | 채택 | fixed(loop 1 `7b13646` — T18 · L8) |
| B-2 | T02 | 1 | opus(F2) | backend `README.md:319` · `docker-compose.yml:162` — 디스크가 가득 차 쓰기를 거부하는 때도 스트림에 못 들어가는데 문서는 한 경우만 | 글 대조 | 문서 | 반드시 필요 | 채택 | fixed(loop 1 `50ecc5d`) |
| B-3 | T02 | 1 | opus(F3) | backend `docker-compose.yml:165` / 검사 `:936 ~ :955` — `timeout 5` 를 빼도 통과 | 리뷰어의 글 · 워커의 고장 내기 | 검증 | 하면 좋다 | 채택 | fixed(loop 1 `7b13646` — L9) |
| N-9 | T02 | 1 | codex(V2) · opus(원래 있던 것) | backend 검사 L6 이 이름 풀이의 약 20초 지연에 기댐 · 되풀이 안의 앞쪽 `redis-cli`(INFO · BGREWRITEAOF)에는 시간 제한이 없음(원래 있던 것) | — | 검증 · 가용성 | 있으면 좋다 | 후보 B | — |
| N-1 | T01 | 1 | codex(alert R2 · observe R2) · opus(alert F3 · observe O-4) | 이름 풀이에 시간 제한 없음(일꾼 안) | — | 가용성 | 있으면 좋다 | 후보 B — 앱은 막지 않음 · 운영 주소는 서버 설정에서 정함 | — |
| N-2 | T01 | 1 | opus(runner F4a · alert F2 · observe O-2) | 연결 시간 제한을 빼도 떨어지는 테스트 없음 | 리뷰어의 글 | 검증 | 하면 좋다 | 후보 A | — |
| N-3 | T01 | 1 | opus(observe O-5) | observe 자신의 주기적 경고가 전체 무수신 감시(`log_silent_all`)에서 "받음"으로 세짐 | 운영 조합 — 글로만 | 계약 | 하면 좋다 | 후보 A — 사용자에게 알림 | — |
| N-4 | T01 | 1 | opus(alert F6) | alert `LogStreamAppender.kt:62 ~ :65` — 내려갈 때 쓰기 중인 소켓이 남을 수 있음 | 시점에 기댐 | 가용성 | 있으면 좋다 | 후보 B | — |
| N-5 | T01 | 1 | opus(runner F4c) · codex(runner R3) | 끝나기 전 Flush 의 테스트 · `SERVER_NAME` 의 꼴 검사 | — | 검증 | 있으면 좋다 | 후보 B | — |
| N-6 | T01 | 1 | 테스트 워커(observe) | DB 가 오래 죽으면 `threshold/ThresholdRound.kt:118` · `:86` 이 30초마다 같은 줄(하루 약 8,640줄) | 워커의 스모크 | 데이터 | 하면 좋다 | 후보 A — 사용자에게 알림 | — |
| N-10 | T01 | 배포 뒤 | main(운영 읽기) | observe 가 내려갈 때 수집기 넷이 닫힌 연결에서 error 를 한 줄씩 남김(`collect failed — will retry`) — 이제 스트림에 들어옴 | 12-20 재배포의 `log_entry` 여덟 줄 | 데이터 | 하면 좋다 | 후보 A — 내려가는 중의 실패를 error 로 남기지 않게(원래 있던 호출) | — |

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

## 완료 요약 (12-21 08:3x · 마감 문서 워커가 위 타임라인 · 결정 · 요구 대조 · ledger 와 각 저장소 `origin/main` 을 읽고 씀)

### 무엇이 됐나

- 통신 지도가 "감시가 비었다"고 보이던 컨테이너마다 문제가 나면 알림이 가는 길이 하나씩 생겼고, 지도가 그 길을 그대로 보인다. 운영 지도(12-21 08:26 — 로그인해 읽음): 칩 31 가운데 **자원뿐 0**.
- PR 일곱 병합 · 배포(12-19 18:43): admin #22 `c8a701d` · observe #16 `7bc2fbf` · observe #15 `ccb4c20` · alert #16 `2b757ae` · claude #7 `f26acd2` · runner #6 `974b79e` · backend #79 `e970133`.
  - T01 로그 보내기 넷(alert · observe · claude · runner): 출력의 줄은 그대로 · 같은 줄을 Redis Stream `logs` 에 `XADD … MAXLEN ~ 10000`. 넷 모두 대기열 뒤 일꾼 하나 · 연결 · 쓰기 · 응답 읽기에 기한(300ms) · 실패하면 30초 쉼 · 새 의존성 0 · observe 는 경고 이상만.
  - T02 aof-rewrite: 실패 줄 다섯을 `report` 로 — 표준 오류 + 스트림(뒤에서 `timeout 5`). observe 의 글자 규칙 테스트(#16 — 운영 코드 0줄).
  - T04 지도: `alert-nginx` 헬스 **직**(`alert-proxy`) · `alert-app` **엣**(엣지 감시자 — 상태를 받지 않는 정적 표시) · 새로 보내는 앱 **조** / 드물게 보내는 둘 **드** · 의존 컨테이너 여섯 **구**(구성 요소로 직접).
- 서버 쪽(12-20): 관측 서버 글자 규칙 둘 · 알림 서버 감시 주소 한 줄 · 판 6(`alert-proxy`) · aof-rewrite 컨테이너만 다시 만듦.
- 운영에서 울리는 것까지 한 번씩(12-20 11:40): 글자 규칙 → `log_pattern:aof_rewrite_failed` 사건 · mail(넣은 뒤 49초) / `alert-nginx` 2분 16초 멈춤 → `monitor_down` · `monitor_up` `alert-proxy` · mail.
- 테스트 수(메인이 마지막에 다시 돌린 것): runner PASS 268 · blackbox 313 / alert 423 / observe 634(+ #16 의 614) / claude Ran 433 / admin 8,809 / backend 검사 PASS 64 — 모두 실패 0 · 건너뜀 0.
- 열린 줄: T05 둘(엣지 감시자의 알림 주소 확인 — 엣지 접속 정보가 작업 자리에 없음 · 12-19 14:12).

### 핵심 diff (각 저장소 `origin/main` 에서 복사)

**alert** — 전: `src/main/resources/logback-spring.xml` · `log/LogStreamAppender.kt` 없음(`583b6f1` — Spring Boot 기본 출력만). 후: `logback-spring.xml:6-14`

```xml
	<appender name="STREAM" class="xyz.junproject.alert.log.LogStreamAppender">
		<redisUrl>${LOG_REDIS_URL:-}</redisUrl>
		<stream>${LOG_STREAM:-logs}</stream>
		<serverName>${SERVER_NAME:-alert}</serverName>
	</appender>
	<root level="INFO">
		<appender-ref ref="CONSOLE"/>
		<appender-ref ref="STREAM"/>
	</root>
```

`src/main/kotlin/xyz/junproject/alert/log/LogStreamAppender.kt:46-49` · `:113-128` — 대기열(`neverBlock`) 뒤 일꾼이 보내고, 쓰기 · 응답 읽기는 기한 뒤 소켓을 닫아 푼다(12-19 14:49 의 막힘 결함을 고친 꼴)

```kotlin
    init {
        queueSize = QUEUE_SIZE
        isNeverBlock = true
    }
```

```kotlin
    private fun send(host: String, level: String, line: String): Boolean {
        val command = respArray("XADD", stream.ifBlank { "logs" }, "MAXLEN", "~", "10000", "*", "level", level, "line", line)
        Socket().use { socket ->
            socket.connect(InetSocketAddress(host, redisPort), timeoutMillis)
            socket.soTimeout = timeoutMillis
            val deadline = deadlines!!.schedule({ runCatching { socket.close() } }, timeoutMillis.toLong(), TimeUnit.MILLISECONDS)
            try {
                val output = socket.getOutputStream()
                output.write(command)
                output.flush()
                return socket.getInputStream().read() == '$'.code   // XADD 의 정상 응답은 bulk string(항목 ID) 뿐이다
            } finally {
                deadline.cancel(false)
            }
        }
    }
```

**observe** — 전: `logback-spring.xml` 없음(`0cae631`). 후: `src/main/resources/logback-spring.xml:18-29`

```xml
	<appender name="LOG_STREAM" class="ch.qos.logback.classic.AsyncAppender">
		<filter class="ch.qos.logback.classic.filter.ThresholdFilter">
			<level>WARN</level>
		</filter>
		<neverBlock>true</neverBlock>
		<appender-ref ref="LOG_STREAM_SENDER"/>
	</appender>

	<root level="INFO">
		<appender-ref ref="CONSOLE"/>
		<appender-ref ref="LOG_STREAM"/>
	</root>
```

**claude** — 전: `runner/server.py:78`(`2095f55`)

```python
    print(f"{request_id}:{SERVER_NAME}:run {' '.join(fields)}", flush=True)
```

후: `runner/server.py:176-180` · `:200`(print 11곳이 `log_line` 하나로 · 보내기는 `LogStream` 의 대기열 뒤 데몬 스레드 — `:96` ~)

```python
def log_line(request_id, message, level="info"):
    """로그 한 줄 — 표준 출력에 `요청ID:SERVER_NAME:내용` 그대로, 같은 줄을 로그 스트림의 대기열에도. level: info · warning · error."""
    line = f"{request_id}:{SERVER_NAME}:{message}"
    print(line, flush=True)
    log_stream.enqueue(level, line)
```

```python
    log_line(request_id, f"run {' '.join(fields)}", "info" if result == "succeeded" else "warning")
```

**runner** — 전: `cmd/runner/main.go:32`(`6fb74f2`)

```go
	logger := log.New(os.Stderr, "", log.LstdFlags|log.Lmicroseconds)
```

후: `cmd/runner/main.go:39-40` · `internal/logstream/logstream.go:115-127`(출력에 쓰고 채널에 넣기만 — 차면 버림)

```go
	logOutput := logstream.New(os.Stderr, os.Getenv)
	logger := log.New(logOutput, "", log.LstdFlags|log.Lmicroseconds)
```

```go
func (writer *Writer) write(chunk []byte, unleveledLevel string) (int, error) {
	written, err := writer.output.Write(chunk)
	if writer.entries != nil {
		entry := writer.streamEntryOf(string(chunk), unleveledLevel)
		writer.pending.Add(1)
		select {
		case writer.entries <- entry:
		default:
			writer.pending.Add(-1)
		}
	}
	return written, err
}
```

**backend** — 전: `docker-compose.yml:191`(`948c07e`)

```sh
              echo "redis-aof-rewrite: FAILED rewrite-timeout — 다시 쓰기가 $${interval}초 안에 끝나지 않았다. 끝날 때까지 지운 방문의 원문이 디스크에 남아 있다" >&2
```

후: `docker-compose.yml:166-169` · `:201`(실패 줄 다섯이 같은 꼴로 바뀜)

```sh
        report() {
          echo "$$1" >&2
          timeout 5 redis-cli -h redis XADD logs MAXLEN '~' 10000 '*' level error line "-:redis-aof-rewrite:$$(printf '%s' "$$1" | tr '\r\n' '  ')" >/dev/null 2>&1 &
        }
```

```sh
              report "redis-aof-rewrite: FAILED rewrite-timeout — 다시 쓰기가 $${interval}초 안에 끝나지 않았다. 끝날 때까지 지운 방문의 원문이 디스크에 남아 있다"
```

**admin** — 전: `src/features/traffic-map/lib/traffic-watch-coverage.ts:41` · `:43` · `:57`(`6956dd6`)

```ts
    indirect: [{ container: "backend-nginx" }, { container: "backend-postgres" }, { container: "backend-redis" }, { container: "backend-es" }, { container: "backend-embedding" }],
```

```ts
  llm: { direct: [{ slots: "llm-wrapper" }], indirect: [{ container: "llm-nginx" }, { container: "llm-ollama" }] },
```

```ts
 * 이 밖(observe · alert · claude-runner · runner-app · nginx · DB …)은 관측 서버로 로그를 보내지 않는다. */
```

후: 같은 파일 `:61-65` · `:67` · `:81` · `:89` · `:104` · `:108`

```ts
    components: [
      { container: "backend-postgres", component: "postgres" }, { container: "backend-redis", component: "redis" },
      { container: "backend-es", component: "elasticsearch" }, { container: "backend-embedding", component: "embedding" },
    ],
    indirect: [{ container: "backend-nginx" }],
```

```ts
  llm: { direct: [{ slots: "llm-wrapper" }], components: [{ container: "llm-ollama", component: null }], indirect: [{ container: "llm-nginx" }] },
```

```ts
  "alert-proxy": { direct: [{ container: "alert-nginx" }], indirect: [], linkOnlyWhenListed: true },
```

```ts
export const EDGE_WATCHED_CONTAINERS: readonly WatchContainerTarget[] = [{ slots: "alert-app" }];
```

```ts
  { target: { slots: "observe-app" }, service: "observe", sendsOnly: "경고 이상의 줄만" },
```

```ts
  { target: { container: "backend-redis-aof-rewrite" }, service: "redis-aof-rewrite", sendsOnly: "다시 쓰기가 실패하거나 주기 설정이 틀린 때의 한 줄만" },
```

### 서버에서 바꾼 것과 되돌리는 법

`.158` 관측 서버 `.env` 의 `LOG_ALERT_PATTERNS` 끝에 규칙 둘(`aof_rewrite_failed` critical · `aof_rewrite_bad_interval` warning — 규칙 넷 → 여섯 · 백업 `~/env-backups/observe.env.20261219-163116`) → 마지막 배포 실행 50470306021 을 다시 돌려 observe 를 다시 띄움 · `.158` backend 폴더에서 `redis-aof-rewrite` 컨테이너 하나만 다시 만듦(`docker compose up -d --no-deps --force-recreate redis-aof-rewrite` — Redis 본체와 다른 컨테이너는 그대로) · `.9` 알림 서버 `.env` 끝에 `MONITOR_ALERT_PROXY_URL` 한 줄(백업 `~/env-backups/alert.env.20261219-164105`) → 마지막 배포 실행 50470552660 을 다시 돌림 · 알림 서버의 판 5 → 6(`alert-proxy` · `requested_by` `ops·watch-gaps`). 서버 `.env` 에 `LOG_REDIS_URL` 은 넣지 않았다(배포 에이전트가 넘겨 이미 들어 있었음 — 12-19 18:43). **되돌리기**: `.env` 는 백업을 제자리로 복사한 뒤 **손으로 compose 를 돌리지 말고** 그 서비스의 마지막 배포 실행을 다시 돌린다(손으로 돌리면 배포 에이전트가 넘기던 `LOG_REDIS_URL` 과 이미지 태그가 빠짐 — 12-20 01:37) · 판은 화면이나 `POST /settings/revisions/5/restore` · aof-rewrite 는 backend 를 되돌리는 PR 을 배포한 뒤 같은 명령으로 그 컨테이너만 다시 만든다 · 코드는 저장소마다 되돌리는 PR.

### 배운 것

- **부른 스레드에서 보내는 꼴은 명세의 눈으로 시험하면 깨진다**: 처음 넷 가운데 alert · claude 가 부른 스레드에서 보냈고, 구현자와 다른 테스트 워커가 명세에서 쓴 테스트가 둘 다 막힘을 재현함(alert 로그 호출 15초+ · claude `429 busy` — 12-19 14:49 · 15:10) → 넷 모두 대기열 뒤로. NEXT "방법"의 "요청의 길 위에 새 바깥 호출을 두지 않는다"를 다시 확인.
- **소켓의 읽기 시간 제한은 쓰기를 막지 않는다**: alert · observe(JVM)는 `soTimeout` 만으로는 읽지 않는 상대 + 큰 줄에서 일꾼이 멈춤 → 기한 뒤 `socket.close()` 를 예약해 푼다(12-19 15:10 · 15:30).
- **설정 파일만 보고 컨테이너의 환경을 말하지 않는다**: 서버 `.env` 에 키가 없어 "보내지 않는다"고 사용자와 PR 본문에 말했으나, 배포 에이전트가 자기 환경을 compose 에 넘겨 이미 보내고 있었음(12-19 18:43). 같은 까닭으로 손으로 compose 를 돌리면 그 값이 빠짐(12-20 01:37).
- **`docker compose -p <다른 이름> down -v` 는 고정 이름(`name:`)의 볼륨도 지운다**(12-19 16:39 — 이 개발 머신의 `backend-redis-data`). 워커 브리핑에 컨테이너 이름만이 아니라 고정 이름 볼륨을 짚는다.
- **ssh 로 넘긴 스크립트에 `docker exec -i` 를 쓰면 입력을 삼킨다**(12-20 11:32 — 첫 판 추가가 아무것도 보내지 않음) → 스크립트를 파일로 올려 돌림.
- **도커를 쓰는 워커를 겹쳐 띄우면 볼륨 검사가 서로의 것을 잡는다**(runner blackbox 패키지 FAIL — 12-19 14:41 · 16:34) → 도커를 쓰는 워커가 없을 때 다시 돌려 `ok`(18:14).

### 남은 빚 / 이월

- 생략한 검증(DEBT) 없음 — 긴급 경로가 아님.
- T05 두 줄 `열림`: 엣지 접속 정보가 작업 자리에 없어 하지 못함(12-19 14:12) — 메인이 처리.
- 안전선 ② 를 하지 못한 것은 없음. 다만 메인이 다시 돌리지 않고 워커의 수로만 받은 것: observe 엔진 테스트 343 · 워커들의 20번 되풀이와 나머지 고장 내기 · admin 의 `tsc --noEmit` · `docker build --target test`(12-19 16:03 · 16:46 의 미회수 칸).

### 확인하지 않은 것과 알아야 할 위험

- 엣지 감시자의 알림 주소가 들어 있는지(T05) — 비어 있으면 `alert-app` 이 죽었을 때 엣지는 로그만 남기고 아무에게도 알리지 않는다(`edge/watchdog.sh` 의 `send_discord` — 12-19 13:38). 지도의 **엣**은 이 채널의 상태를 받지 않는다.
- 메일이 실제로 받은편지함에 닿았는지(`delivered_by` mail 로만 봄 · 12-20 11:40) · `alert-nginx` 를 멈춘 2분 16초 동안 다른 서버가 보낸 사건이 있었는지(같은 행).
- 어드민 화면의 감시 추가가 저장까지 가지 않은 까닭(12-20 11:32 — 화면에서 무엇이 있었는지 못 봄 · 판은 API 로 더함).
- 배포 에이전트가 `LOG_REDIS_URL` 을 compose 에 넘긴다는 것은 값의 해시로 본 **추정**(12-19 18:43).
- observe 가 내려갈 때마다 수집기 넷이 error 1줄씩(재배포마다 error 4 · warning 4 — 12-20 01:37 · N-10).
- `.164` 칩 다섯의 "상태 모름 · 자원 지표 오래됨 · 통신 수집이 밀림"(헬스는 정상 — 이 작업 밖 · 까닭 안 봄 · 12-21 08:26).
- 이 개발 머신의 도커 볼륨 `backend-redis-data` 가 지워짐(워커의 스모크가 만든 것으로 보임 — 추정 · 12-19 16:39) · 이름 없는 볼륨이 73개(12-19 14:41 — 지우지 않음).
- `wg-observe` 작업 트리의 `build/` 에 root 소유 파일(`scripts/engine-test.sh` — 지울 때 sudo · 12-19 15:10).
- 첫 실제 다시 쓰기 차례의 결과는 보지 않음(30분 주기 · 12-20 01:37) · 배포 뒤 하루의 줄 수(명세 2절 "기본으로 정한 것")는 적지 않음 — 운영 DB 에서 12-19 09:00 UTC 뒤 `alert` 16 · `claude-runner` 1 · `practice-runner` 1 · `observe` 8 까지만 셈(12-20 01:37).
- 메인의 잘못 둘: 위 "말이 틀렸던 것"(12-19 18:43) · 계정 자리를 찾던 `grep` 의 가림이 맞지 않아 `docs/secrets.md` 의 값 몇 개가 이 세션의 도구 출력에 나옴(12-21 08:26 — 바깥으로 나가지 않음 · 교체할지는 사용자 결정).

### 뺀 것과 다시 더할 조건

- 로그 무수신 감시(`LOG_ALERT_SERVICES`)에 새 넷을 넣지 않음(인터뷰 12-19) — 지도에서 **조**(평소 보내는 셋)가 자주 보이거나 앱이 죽지 않은 채 말이 없어진 일이 생기면.
- 표준 출력의 접속 줄(runner 의 JSON — X-1) · 대기열이 차서 버린 줄의 수(X-2) · 이름 풀이의 시간 제한(N-1) · observe 자신의 경고가 전체 무수신 감시에서 "받음"으로 세지는 것(N-3) · DB 가 죽었을 때 바퀴마다 되풀이되는 줄(N-6) — 진행 중 결정 12-19 16:27. 다시 더할 조건: 버린 줄 · 밀린 줄이 실제로 관측되거나(X-2 · N-6), 운영 주소를 이름으로 바꿀 때(N-1), 관측 서버가 오래 조용한데 무수신 감시가 울리지 않은 일이 생기면(N-3).
- DB · Redis · 검색 · 임베딩의 내부 지표(⑯-4) · 컨테이너 상태 규칙 · 알림 채널 늘리기 — 명세 1절 "대상이 아닌 것".

### 더 나은 대안

- 같은 RESP 보내기가 이제 다섯 벌(ci-cd Go · runner Go · alert · observe Kotlin · claude Python — alert 와 observe 는 같은 언어에 따로) — NEXT ⑮ 공통 라이브러리의 후보(같은 표본을 함께 쓰는 꼴 · 주소 꼴의 판정이 넷에 따로 있어 P-1 을 세 저장소에서 따로 고침 — 12-19 16:03).

### 이번 변경의 `단순화:` 주석

- runner `internal/logstream/logstream.go:28` — `단순화: 보내지 못한 줄을 1024 줄까지만 쌓는다, 넘으면 그 줄은 스트림에 넣지 않는다(출력에는 남는다) — 채점 한 번이 남기는 줄이 늘어 모자라면 늘린다.` 나머지 다섯 저장소의 diff(기준 SHA..`origin/main`)에는 없음.
