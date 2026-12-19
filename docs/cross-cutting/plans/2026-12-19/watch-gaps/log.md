# log — 감시의 빈틈 메우기 (watch-gaps)

> 사용자(12-17): 이어 갈 구현 넷 — PR 검사 넓히기(끝남 12-19) → **감시의 빈틈 메우기** → 헬스 확인의 통신 분류 → ⑫ 문제 분석 12-7 이후. 사용자(12-19 13:30쯤): "진행하고 다음작업 해볼까?" — 이 폴더는 둘째.
> 출발점 = NEXT 의 통신 지도 줄("메울 감시의 빈틈" — `2026-12-13/traffic-map-flow/` 에서 컨테이너마다의 감시 표시를 그리며 드러난 것): 자원 지표뿐인 `alert-app-blue/green` · `backend-redis-aof-rewrite` · 헬스 감시 없는 `alert-nginx` · 로그를 보내지 않는 앱(observe · alert · claude-runner · runner-app) · 간접뿐인 DB · Redis · 검색 엔진 · 임베딩.

## 타임라인

| 시각 | 사건 | 결과 |
|---|---|---|
| 12-19 13:32 | 작업 폴더를 만듦 → 조사(읽기만 — 각 저장소 `origin/main`)를 맡김 | 조사가 끝나면 인터뷰 |
| 12-19 13:38 | 조사 회수(Opus 워커 · 읽기만 · 약 18만 — 각 저장소 `origin/main`: alert `583b6f1` · admin `6956dd6` · observe `0cae631` · backend `948c07e` · ci-cd `26d3671` · claude `2095f55` · runner `6fb74f2`) | **헬스 감시의 출처** = 알림 서버 DB 의 판(`settings/MonitorRevisions.kt:69 ~ :98` — 판이 없을 때만 `monitors.yml`) · 주소는 환경변수 `MONITOR_*_URL` + 경로 → 감시 하나 더하기 = 서버 `.env` + 다시 띄움 + 어드민 화면(코드 변경 없음). **observe 의 규칙**은 모두 환경변수(`METRICS_ALERT_*` · `LOG_ALERT_SERVICES` · `LOG_ALERT_PATTERNS`) — 컨테이너 단위 규칙은 `restarts` 하나 · 컨테이너 `state` 로 판정하는 규칙 없음. **지도의 표** = admin `src/features/traffic-map/lib/traffic-watch-coverage.ts:31 ~ :84`. 빈틈마다: ① `alert-app` — 지도 표에는 없으나 엣지 감시자(`edge/watchdog.sh`)가 1분마다 봄 · 다만 디스코드로만 알리고 설치 때 주소를 비웠다는 기록뿐(채웠다는 기록 없음 — 서버에서 확인 필요) ② `backend-redis-aof-rewrite` — 상시 컨테이너(30분마다 `BGREWRITEAOF`) · 실패는 stderr 뿐 → `redis-cli XADD logs` 로도 보내고 observe 글자 규칙 ③ `alert-nginx` — 죽으면 사건 접수가 모두 실패하는데 활성 앱은 프록시 실패를 조용히 삼킴(`monitor/ActiveSlot.kt:26 ~ :37`) → 설정만(`MONITOR_ALERT_PROXY_URL` + 화면) 또는 코드(내장 감시) ④ 로그를 안 보내는 넷 — observe 는 Redis 의존이 이미 있음(자기 스트림 되먹임 위험) · runner 는 ci-cd `stream.go` 를 옮기면 새 의존성 없음 · **alert 와 claude-runner 는 새 의존성이거나 RESP 를 직접 써야 함** ⑤ DB · Redis · 검색 · 임베딩 — `backend-deps` 가 구성 요소로 보고 이름을 실어 알림 → 지도 분류만 바꾸거나 NEXT ⑯-4(내부 지표)와 묶음. 알림 채널: 운영은 메일뿐. **메인이 다시 본 것**: admin 표 `:31 ~ :71`(워커의 표와 같음) · `edge/watchdog.sh` 의 `send_discord`(주소가 비면 로그만) · alert `docker-compose.yml:7` `ALERT_SLOT_PROBE_URL: http://nginx:16000/health`. 워커가 알린 것: `docs/` 전체 grep 에 `docs/secrets.md` 의 두 줄(값 없는 글)이 걸림 — 열어 읽지 않음. **확인하지 않은 것**: 서버 `.env` 의 실제 값(엣지 디스코드 · `LOG_ALERT_*`) · 알림 서버 컨테이너에서 `nginx:16000` 으로 감시가 닿는지 · observe 의 로그 빈도 · ci-cd 에이전트가 도커 health 를 수집하는지 → 인터뷰 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|---|---|---|---|---|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

## 고장 내기 (테스트 코드가 있는 작업 — `playbooks/testing.md` §2)

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)
