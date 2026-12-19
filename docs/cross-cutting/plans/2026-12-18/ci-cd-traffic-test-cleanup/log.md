# log — ci-cd 통신 수집 테스트의 임시 폴더 정리 겹침 (ci-cd-traffic-test-cleanup)

> 사용자(12-18): "ci쪽 테스트는 분리해서 진행하자" — `2026-12-17/pr-check-rollout/` 에서 ci-cd 의 PR 검사(#37)가 원래 있던 테스트 하나 때문에 두 번 빨강이었고, 그 테스트를 이 폴더에서 따로 고친다. ci-cd 의 PR 검사 병합과 `main` 보호도 이 폴더가 넘겨받는다.

## 타임라인

| 시각 | 사건 | 결과 |
|---|---|---|
| 12-18 10:10 | 조사(메인 · 읽기만 — ci-cd `origin/main`) | 떨어지는 테스트: `internal/agent/traffic_health_test.go:164` `TestPanicAndStallDoNotStopCyclesOrDeployments` — 러너에서 둘에 둘 `TempDir RemoveAll cleanup: … directory not empty`(PR #37 의 실행 둘 · 버림 PR #38). 읽은 것: 테스트는 읽기 기한을 2초로 두고 붙잡힌 주기를 하나 시작한 뒤(`:181 ~ :183`) 그 주기가 끝나기를 기다리지 않고 돌아온다. `traffic.go:343` `Run` 은 주기를 따로 고루틴으로 돌리고(`startCycle` `:356`) 끝날 때 그 고루틴을 기다리지 않는다. 읽은 자리 파일은 `t.TempDir()` 아래(`traffic_fixture_test.go:442`). **추정(재현하지 않음)**: 테스트가 끝나 임시 폴더를 지우는 동안 남은 주기가 읽은 자리 파일을 써서 지우기가 실패한다. 운영의 호출처는 `traffic.go:296` 하나(`Run(ctx, ticker.C)`) |
| 12-19 08:34 | 인터뷰 → 명세 → 합의 → 구현 워커 시작 | 인터뷰의 답(12-18): 테스트만 · 끝까지(PR #37 병합 · `main` 보호) · auto. 합의(12-19): "합의" → `set-state` spec-approved · mode auto. 작업 트리 `~/.cache/claude-worktrees/…/cicd-test-cleanup`(브랜치 `fix/traffic-test-cleanup` · 기준 `origin/main` `2ca8adc`). 워커 CTC-01(Opus): 재현 → 원인 확인 → 테스트 파일만 수정 → 커밋(push 는 메인) |
| 12-19 08:49 | CTC-01 회수(메인) — **수정본이 아직 떨어짐** → 워커에게 되돌림 | 워커 packet(08:33 ~ 08:46 · 커밋 `8bd34bf` · `traffic_health_test.go` +9 −1): 재현 — 고치기 전 GOMAXPROCS=24 에서 12/200 · 2 에서 10/200 · 1 에서 21/200 실패(글이 러너와 같음) · 원인 = 추정대로(테스트가 0.16초에 끝나 `defer cancel()` 로 풀린 주기가 `saveCursor` 로 임시 폴더에 씀) · 수정 = 정리 차례에서 `cancel()` 뒤 `inFlight` 가 풀리기를 기다림 · 워커의 수: 고친 뒤 0/600. **메인이 다시 본 것**: 범위 = `_test.go` 하나 · 단언 그대로 · 커밋 메시지에 AI 표기 없음. **메인이 다시 돌린 것**(복사본 · Go 1.27.1 · GOMAXPROCS=1 · 200번): 수정본 **PASS 197 · FAIL 3**(같은 글) · 기다림을 뺀 것 FAIL 14 — 워커의 0 과 다름. 메인의 추정: `Run` 이 이미 받은 tick 의 `startCycle` 을 정리 차례가 `inFlight` 를 본 뒤에 불러, 취소된 맥락으로 새 주기가 시작돼 파일을 쓴다. 워커에게: 원인 확인 → `Run` 이 돌아온 것을 먼저 기다리고 그 뒤 `inFlight` 를 기다리게 · 1000번씩 · 고장 내기 둘 |
| 12-19 09:37 | CTC-01 둘째 회수(메인) → push 전 검사 → push · 수정 PR | 워커 packet(08:49 ~ 09:28 · 새 커밋 `609097c` · 합쳐 `traffic_health_test.go` +29 −2): 남은 실패 셋을 가름 — 하나는 `directory not empty`(메인의 추정대로 `Run` 이 받은 tick 의 주기가 기다림 뒤에 시작됨 — 임시 진단에서 `8bd34bf` 6/1000 · 최종본 0/1000) · 둘은 **다른 경합**(건너뜀을 센 뒤 뮤텍스 밖에서 로그를 적는데 `traffic.go:360 ~ :366` 테스트가 센 값만 기다리고 로그를 읽음 — `:205` 의 단언이 떨어짐). 수정: 정리 차례에서 `cancel()` → `Run` 이 돌아옴을 기다림 → `inFlight` 를 기다림 · 건너뜀 로그가 적히기를 기다린 뒤 글을 봄. **메인이 다시 본 것**: diff 를 읽음 — 단언 · 기한 그대로 · `_test.go` 하나 · 작업 트리 깨끗 · 커밋 둘의 메시지에 AI 표기 없음. **메인이 다시 돌린 것**(새 복사본 `609097c` · Go 1.27.1): GOMAXPROCS=1 에서 PASS 1000 · FAIL 0 · 건너뜀 0 / GOMAXPROCS=24 에서 PASS 1000 · FAIL 0 · 건너뜀 0 · **고장 내기**(복사본에서 `inFlight` 기다림만 뺌 · GOMAXPROCS=1 · 500번): FAIL 37 — 모두 `directory not empty`. 워커의 수(메인이 다시 돌리지 않은 것): `-race` 200번 경합 보고 0 · `docker build --target test .` 종료 코드 0 · `Run` 기다림만 뺀 것은 실패로는 드러나지 않음(0/3000 — 진단에서는 기다림 뒤에 시작된 주기 197/1000). 반증: 다른 호출 경로 = `go …Run(` · `startCycle` 을 부르는 테스트는 이것 하나(워커의 전수 grep) · 묶음의 걸린 시간 74.9초 → 75.0초 · 빈 · 오래된 데이터와 권한 없는 입력은 해당 없음(테스트 파일만). push 전 검사: 파일 1 · 걸린 것 0 · 확인 필요 0(읽은 뒤 따로 push). **수정 PR = ci-cd #39**(`fix/traffic-test-cleanup` → `main`). **확인하지 않은 것**: 러너에서의 초록(수정 PR 에는 워크플로가 없어 돌지 않음 — 병합 뒤 PR #37 에서 봄) · 워커가 알린 것 — 셋째 tick 이 둘째 주기와 겹쳐 건너뜀이 되는 차례에서는 "붙잡힌 주기와 겹친 건너뜀"이라는 테스트의 뜻이 흐트러진 채 통과함(후보 — 테스트의 뜻을 바꾸는 일이라 손대지 않음) |
| 12-19 12:00 | 사용자 "진행하자"(11:50) → T02: 수정 PR 병합 → PR #37 에 `main` 병합 → 러너 두 번 초록 → PR #37 병합 → ruleset | 병합 전: #39 `OPEN · MERGEABLE · CLEAN`(파일 하나) · #37 `OPEN · MERGEABLE`. **#39 병합** = `0a9aa36`(병합 커밋 · 뒤따른 워크플로 실행 0 — `main` 에 워크플로가 없던 때). 작업 트리 `prr-ci-cd` 에서 `origin/main` 을 `ci/pr-check` 에 병합(`ab5a349` · rebase 아님 · 충돌 0) → push 전 검사: 파일 2(`pr-check.yml` · `README.md`) · 걸린 것 0 · 확인 필요 0 → push. **러너의 검사**(`pr-check` 실행 50434512031 · 커밋 `ab5a349`): 첫 번 `test` success · 같은 실행을 다시 돌린 둘째 번 success — 로그의 `ok …/internal/agent 39.835s`(둘째 번). **#37 병합** = `26d3671`(병합 직전 `CLEAN` · `test:SUCCESS`) → 곧바로 **ruleset `main 보호` 29961826**(active) — 만든 것을 GET 해 llm 의 것과 여섯 키(`name` · `target` · `enforcement` · `conditions` · `rules` · `bypass_actors`) 비교 = 같음. 병합 뒤: `main` 의 워크플로는 `pr-check.yml` 하나 · 병합이 부른 실행 0(실행 목록의 맨 위가 PR 의 `ab5a349` — `pull_request` 뿐) → 서버 배포 없음. 끄는 명령: `gh api -X PUT repos/junhyeong9812/study-note-deploy-system-ci-cd/rulesets/29961826 -f enforcement=disabled`. 문서 저장소의 커밋 8개 push(`57a577d..efcfa16` — 검사 0 · 0 을 보인 뒤 사용자 "진행하자"). **확인하지 않은 것**: 규칙 아래의 첫 실제 PR(`BLOCKED` → `CLEAN`) · 빨강인 PR 이 막히는 것 · ci-cd 에이전트는 다시 배포하지 않음(명세 — 테스트 파일과 워크플로뿐) |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|---|---|---|---|---|
| 12-19 09:37 | T01 | 같은 테스트의 둘째 경합(건너뜀 로그를 이르게 읽음)도 같은 PR 에서 고침 — 로그가 적힐 때까지 기다리는 줄을 더함 | 명세의 목표(그 테스트가 되풀이해 통과)에 드는 것 · 테스트 파일뿐 · 단언은 그대로 · 빼면 1000번에 몇 번 떨어짐 | T02 의 "두 번 초록"이 이것에 기댄다 |

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| T01 | 명세 2절 task 01 줄 1 | 테스트가 돌아올 때 그 테스트가 시작한 주기의 고루틴이 남아 있지 않다(고치기 전 재현 → 고친 뒤 실패 0) | ci-cd `609097c` `internal/agent/traffic_health_test.go:169 ~ :189` · 재현 21/200 → 0/1000(타임라인 12-19 09:37) | 닫음 |
| T01 | 명세 2절 task 01 줄 2 | 단언은 그대로 — 기다림을 빼면 원래 실패가 다시 나온다 | `609097c` 의 diff(단언 줄 그대로) · 고장 내기 37/500(타임라인 12-19 09:37) | 닫음 |
| T01 | 명세 2절 task 01 줄 3 | 운영 코드의 diff 0줄 | `git diff --stat origin/main` = `traffic_health_test.go` 하나(+29 −2) | 닫음 |
| T01 | 명세 2절 task 01 줄 4 | 테스트 전체 통과 · 러너에서 두 번 초록 | `pr-check` 실행 50434512031 의 첫 번 · 둘째 번 `test` success(커밋 `ab5a349` · 묶음 넷 모두 `ok` — 타임라인 12-19 12:00) | 닫음 |
| T02 | 명세 2절 task 02 줄 1 | PR #37 의 검사 `test` 가 러너에서 초록 | 실행 50434512031 두 번 success · 병합 직전 `CLEAN` · `test:SUCCESS`(타임라인 12-19 12:00) | 닫음 |
| T02 | 명세 2절 task 02 줄 2 | ruleset 이 llm 의 것과 같은 꼴 | ci-cd ruleset 29961826 — GET 한 것과 llm 29685299 의 여섯 키 비교 = 같음 | 닫음 |
| T02 | 명세 2절 task 02 줄 3 | PR #37 의 병합과 규칙 켜기를 붙여서 | 한 번의 호출 안에서 병합(`26d3671`) 바로 뒤 ruleset 만듦 — 사이에 다른 병합 0 | 닫음 |
| T02 | 명세 2절 task 02 줄 4 | 병합이 서버의 배포를 부르지 않는다 | `main` 의 워크플로 = `pr-check.yml` 하나(`pull_request` 뿐) · #39 · #37 병합 뒤 새 실행 0 | 닫음 |

## 고장 내기 (테스트 코드가 있는 작업 — `playbooks/testing.md` §2)

| 불변식 | 테스트 | 고장 낸 곳(file:line · 바꾼 내용) | 실패 메시지 첫 줄 | 되돌린 뒤 통과 |
|---|---|---|---|---|
| 테스트가 돌아올 때 주기의 고루틴이 남아 있지 않다 | `TestPanicAndStallDoNotStopCyclesOrDeployments` | `traffic_health_test.go` 정리 차례의 `inFlight` 기다림 다섯 줄을 뺌(복사본) | `testing.go:1617: TempDir RemoveAll cleanup: unlinkat <임시>: directory not empty`(37/500) | 뺀 것 없이 0/1000 |

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)
