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
| 12-19 12:06 | 마감 — 완료 요약 · CS 이슈 · NEXT · 측정 기록 · 작업 트리 정리 | 완료 요약: Opus 워커의 초안(12:01 ~ 12:05)을 메인이 실파일과 대조(`609097c` 의 `traffic_health_test.go:164 ~ :189` · `:207 ~ :220` · `traffic.go:341 ~ :371` — 글자로 같음)한 뒤 아래에 붙임. 워커가 알린 것: 12-18 10:10 행의 `startCycle` `:356` 은 정의 `:357` · 부르는 곳 `:352` 가 맞다(그 행은 고치지 않고 여기 적는다). **CS 이슈 1건** — 아카이브: `issue/cross-cutting/testing/test-isolation-and-determinism/` ⓒ(기존 카드에 방안 비교를 덧붙임 · `3-answer.md` +178) `b43f95d` · 브랜치 `archive/2026-12-17`(push 하지 않음 — 사용자 답 대기) · 노출 검사에서 걸린 것 1 = `testing.go:1617`(Go 표준 라이브러리 파일 이름 — 오탐) · 메인이 다시 본 것: 커밋 하나 · 파일 하나 · 메시지에 AI 표기 없음 · 더한 줄에 IP · 저장소 이름 · 금지 낱말 0. NEXT 에 후보 줄과 완료 이력 · `measurement-log.md` 한 줄. 작업 트리 `prr-ci-cd` · `cicd-test-cleanup` 을 지움(둘 다 `origin/main` 에 들어 있고 깨끗한 것을 보고). 워커 토큰: 구현 약 12만 · 완료 요약과 이슈 약 14만(opus) |
| 12-19 13:26 | 사용자 "진행하자" → push 둘 | 문서 저장소 `efcfa16..16f13b0`(검사: 파일 3 · 걸린 것 0 · 확인 필요 0) · study-note 의 `archive/2026-12-17` 새 브랜치(커밋 `00c203e6` · `b43f95d2` · 검사: 파일 7 · 걸린 것 0 · 확인 필요 0 — 읽은 뒤 따로 push). study-note `main` 으로의 PR 은 만들지 않음(사용자 답 대기) |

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

## 완료 요약

> 출처: 이 폴더의 `requirement-spec.md` · `log.md`(12-19 12:00 행까지) · ci-cd 작업 트리 `cicd-test-cleanup` 의 커밋 `2ca8adc`(기준 · `origin/main`) · `8bd34bf`(첫 수정) · `609097c`(최종 — PR #39 로 병합 `0a9aa36`). 스니펫은 `git show <커밋>:<파일>` 에 줄 번호를 붙여 복사했다. 이 초안을 쓰면서 테스트를 다시 돌리지 않았고, PR · 실행 · ruleset 의 상태도 다시 읽지 않았다. 수와 상태는 log 에서 옮겼다.

### 무엇이 됐나

ci-cd 의 테스트 `TestPanicAndStallDoNotStopCyclesOrDeployments`(`internal/agent/traffic_health_test.go:164`)가 러너에서 `TempDir RemoveAll cleanup: … directory not empty` 로 가끔 떨어지던 것을 **테스트 파일만** 고쳐 없앴다. 운영 코드의 diff 는 0줄이다(`git diff --stat 2ca8adc 609097c` = `traffic_health_test.go` 하나, +29 −2).

원인은 둘이었다.

1. **테스트가 돌아올 때 수집 주기의 고루틴이 남아 있었다.** `TrafficCollector.Run`(`traffic.go:343`)은 주기를 `startCycle` 안의 고루틴으로 돌리고 그 고루틴을 기다리지 않는다. 테스트는 2초 붙잡히는 주기를 시작한 뒤 0.16초쯤에 끝났고, `defer cancel()` 로 풀린 그 주기가 `t.TempDir()` 아래의 읽은 자리 파일(`traffic-cursor.json`)을 쓰는 동안 임시 폴더 지우기가 돌아 실패했다. 첫 수정(`8bd34bf` — 정리 차례에서 `cancel()` 뒤 `inFlight` 가 풀리기를 기다림)만으로는 모자랐다. `Run` 이 이미 받은 tick 의 주기를 정리 차례가 `inFlight` 를 본 **뒤에** 시작하는 차례가 있었다. 그래서 정리 차례가 `Run` 이 돌아온 것을 먼저 기다리고, 그다음 `inFlight` 를 기다린다.
2. **센 값과 로그를 따로 기다려야 했다.** `startCycle` 은 건너뜀을 뮤텍스 안에서 센 뒤 뮤텍스 밖에서 로그를 적는다(`traffic.go:360 ~ :366`). 테스트는 센 값(`SkippedCycles == 1`)만 기다리고 곧바로 로그를 읽어, 건너뜀 로그가 아직 없는 차례에 로그 글의 단언(`8bd34bf` 의 `:203 ~ :205` · 최종본의 `:222 ~ :224`)이 떨어졌다. 이 경합은 둘째 회수에서 남은 실패 셋을 가르다 나왔고, 같은 PR 에서 고쳤다(log "진행 중 결정" 12-19 09:37).

이어서 task 02 로 수정 PR #39 를 병합(`0a9aa36`)하고, PR #37(`ci/pr-check`)에 `main` 을 병합해 넣은 뒤(`ab5a349`) 러너의 검사 `test` 가 두 번 초록인 것을 보고 PR #37 을 병합했다(`26d3671`). 곧바로 ci-cd 에 ruleset `main 보호`(29961826 · active)를 켰다. 이로써 아홉 저장소가 모두 같은 꼴의 PR 검사와 `main` 보호를 갖는다.

- **task 01 — 테스트가 남은 주기를 기다린 뒤 끝난다**: 닫음.
- **task 02 — ci-cd 의 PR 검사와 `main` 보호**: 닫음.

### 핵심 diff before/after

**1) 테스트의 시작과 정리 차례** — `internal/agent/traffic_health_test.go`

before: `git show 2ca8adc:internal/agent/traffic_health_test.go` 164 ~ 171줄

```go
   164	func TestPanicAndStallDoNotStopCyclesOrDeployments(t *testing.T) {
   165		defer failOnPanic(t)
   166		harness := startedHarness(t, nginx)
   167		harness.collector.readDeadline = 2 * time.Second
   168		ctx, cancel := context.WithCancel(context.Background())
   169		defer cancel()
   170		ticks := make(chan time.Time)
   171		go harness.collector.Run(ctx, ticks)
```

after: `git show 609097c:internal/agent/traffic_health_test.go` 164 ~ 189줄

```go
   164	func TestPanicAndStallDoNotStopCyclesOrDeployments(t *testing.T) {
   165		defer failOnPanic(t)
   166		harness := startedHarness(t, nginx)
   167		harness.collector.readDeadline = 2 * time.Second
   168		ctx, cancel := context.WithCancel(context.Background())
   169		ticks := make(chan time.Time)
   170		runDone := make(chan struct{})
   171		// Run 은 주기를 기다리지 않는다 — 붙잡힌 주기를 끊고 그 주기가 읽은 자리 파일을 다 쓴 뒤에 임시 폴더를 지우게 한다
   172		t.Cleanup(func() {
   173			cancel()
   174			// 받은 tick 의 주기를 아직 시작하지 않았을 수 있다 — Run 이 돌아온 뒤에는 새 주기가 시작되지 않는다
   175			select {
   176			case <-runDone:
   177			case <-time.After(5 * time.Second):
   178				t.Fatal("Run 이 돌아오지 않는다")
   179			}
   180			waitFor(t, func() bool {
   181				harness.collector.mutex.Lock()
   182				defer harness.collector.mutex.Unlock()
   183				return !harness.collector.inFlight
   184			})
   185		})
   186		go func() {
   187			defer close(runDone)
   188			harness.collector.Run(ctx, ticks)
   189		}()
```

이 `t.Cleanup` 은 `startedHarness`(`traffic_reading_test.go:48`) → `newTrafficHarness` 안에서 `t.TempDir()`(`traffic_fixture_test.go:442`)이 등록된 **뒤에** 등록되므로 먼저 돈다(나중에 등록한 정리가 먼저). 그래서 임시 폴더를 지우기 전에 `Run` 의 반환과 주기의 끝을 모두 기다린다.

중간 단계였던 첫 수정 `8bd34bf` 는 `defer cancel()` 자리에 `cancel()` → `inFlight` 기다림만 두었다(`runDone` · `Run` 반환 기다림 없음, `go harness.collector.Run(ctx, ticks)` 그대로). `git diff 2ca8adc 8bd34bf` 의 +9 −1 이다.

**2) 건너뜀 로그를 기다리는 줄** — 같은 파일

before: `git show 2ca8adc:internal/agent/traffic_health_test.go` 189 ~ 193줄

```go
   189		waitFor(t, func() bool { return harness.collector.Health().SkippedCycles == 1 })
   190		messages := []string{}
   191		for _, line := range harness.logs.snapshot() {
   192			messages = append(messages, line.message)
   193		}
```

after: `git show 609097c:internal/agent/traffic_health_test.go` 207 ~ 220줄

```go
   207		waitFor(t, func() bool { return harness.collector.Health().SkippedCycles == 1 })
   208		// 건너뜀은 센 뒤 뮤텍스 밖에서 로그를 적는다 — 그 로그가 적힐 때까지 기다린다(글은 아래에서 본다)
   209		waitFor(t, func() bool {
   210			for _, line := range harness.logs.snapshot() {
   211				if strings.HasPrefix(line.message, "traffic cycle skipped:") {
   212					return true
   213				}
   214			}
   215			return false
   216		})
   217		messages := []string{}
   218		for _, line := range harness.logs.snapshot() {
   219			messages = append(messages, line.message)
   220		}
```

단언 줄은 그대로다 — before 194 ~ 198줄과 after 221 ~ 225줄이 글자로 같다(`"traffic cycle panic: string"` · `"traffic cycle skipped: previous cycle has not finished (skipped 1)"` · `"가짜 통신 스트림 패닉"` 이 없음). 기한(`readDeadline = 2 * time.Second` · `waitFor` 의 5초)도 그대로다.

**3) 바꾸지 않은 운영 코드 — 원인이 있는 곳** — `git show 609097c:internal/agent/traffic.go` 341 ~ 371줄(`2ca8adc` 와 같다 — `git diff --quiet 2ca8adc 609097c -- internal/agent/traffic.go` 가 0)

```go
   341	// Run — ticks 마다 주기 하나(앞 주기가 끝나지 않았으면 건너뛰고 센다). ctx 가 끝나거나 ticks 가 닫히면 돌아온다.
   342	// 주기 자체는 따로 돌아 Run 을 붙잡지 않는다.
   343	func (collector *TrafficCollector) Run(ctx context.Context, ticks <-chan time.Time) {
   344		for {
   345			select {
   346			case <-ctx.Done():
   347				return
   348			case _, open := <-ticks:
   349				if !open {
   350					return
   351				}
   352				collector.startCycle(ctx)
   353			}
   354		}
   355	}
   356	
   357	func (collector *TrafficCollector) startCycle(ctx context.Context) {
   358		collector.mutex.Lock()
   359		if collector.inFlight {
   360			collector.health.SkippedCycles++
   361			firstSkip := !collector.skipping
   362			collector.skipping = true
   363			skipped := collector.health.SkippedCycles
   364			collector.mutex.Unlock()
   365			if firstSkip {
   366				collector.logf(fmt.Sprintf("traffic cycle skipped: previous cycle has not finished (skipped %d)", skipped), "warning")
   367			}
   368			return
   369		}
   370		collector.inFlight, collector.skipping = true, false
   371		collector.mutex.Unlock()
```

`:360` 의 셈과 `:366` 의 로그 사이에 뮤텍스가 풀린다(원인 2). `:372` 부터 주기를 `go func()` 로 띄우고 `Run` 은 그것을 기다리지 않는다(원인 1).

### 확인한 수 (누가 돌렸는지)

| 무엇 | 조건 | 결과 | 돌린 이 |
|---|---|---|---|
| 고치기 전 재현 | GOMAXPROCS=24 / 2 / 1 · 200번씩 | 실패 12 / 10 / 21(글이 러너와 같음) | 워커 |
| 첫 수정 `8bd34bf` | — · 600번 | 실패 0 | 워커 |
| 첫 수정 `8bd34bf` 다시 | 복사본 · Go 1.27.1 · GOMAXPROCS=1 · 200번 | **PASS 197 · FAIL 3**(같은 글) — 워커의 0 과 다름 → 워커에게 되돌림 | 메인 |
| 기다림을 뺀 것(첫 수정의 고장 내기) | GOMAXPROCS=1 · 200번 | FAIL 14 | 메인 |
| 남은 실패 셋 가르기 | 임시 진단 | 하나 = `directory not empty`(받은 tick 의 주기가 기다림 뒤에 시작 — `8bd34bf` 6/1000 · 최종본 0/1000) · 둘 = 건너뜀 로그를 이르게 읽음(`:205` 의 단언 — 이 줄 번호는 `8bd34bf` 기준) | 워커 |
| 최종본 `609097c` | 새 복사본 · Go 1.27.1 · GOMAXPROCS=1 · 1000번 | PASS 1000 · FAIL 0 · 건너뜀 0 | 메인 |
| 최종본 `609097c` | GOMAXPROCS=24 · 1000번 | PASS 1000 · FAIL 0 · 건너뜀 0 | 메인 |
| 고장 내기 — `inFlight` 기다림만 뺌 | 복사본 · GOMAXPROCS=1 · 500번 | FAIL 37 — 모두 `directory not empty` | 메인 |
| 고장 내기 — `Run` 반환 기다림만 뺌 | 3000번 | 실패로는 드러나지 않음(0/3000) · 진단에서는 기다림 뒤에 시작된 주기 197/1000 | 워커 |
| `-race` | 200번 | 경합 보고 0 | 워커 |
| `docker build --target test .` | — | 종료 코드 0 | 워커 |
| 묶음 전체의 걸린 시간(반증 — 다른 테스트가 느려지지 않나) | — | 74.9초 → 75.0초 | 워커 |
| 러너의 검사(PR #37 · 커밋 `ab5a349`) | `pr-check` 실행 50434512031 · 같은 실행 두 번 | `test` success 두 번 · 둘째 번 로그 `ok …/internal/agent 39.835s` | 러너(메인이 읽음) |

- 메인이 다시 본 것: diff 범위 = `_test.go` 하나 · 단언 · 기한 그대로 · 작업 트리 깨끗 · 커밋 둘의 메시지에 AI 표기 없음.
- 반증: 다른 호출 경로 = `go …Run(` · `startCycle` 을 부르는 테스트는 이것 하나(워커의 전수 grep). 운영의 호출처는 `traffic.go:296` 하나. 빈 · 오래된 데이터와 권한 없는 입력은 해당 없음(테스트 파일만 바뀜).
- 리뷰: stakes 낮음(task 01)이라 셀프체크(메인이 diff 를 읽고 표를 다시 돌림). task 02 는 `pr-check-rollout` 의 듀얼 1패스를 그대로 썼다.
- task 02: 병합 전 #39 `CLEAN`(파일 하나) · #37 병합 직전 `CLEAN` · `test:SUCCESS` · ruleset 을 GET 해 llm 29685299 와 여섯 키 비교 = 같음 · 병합 뒤 `main` 의 워크플로는 `pr-check.yml` 하나(`pull_request` 뿐)이고 두 병합이 부른 실행 0 — 서버 배포 없음.

### 확인하지 않은 것과 알아야 할 위험

- **`Run` 반환 기다림을 지키는 테스트가 없다.** 그 줄을 빼도 3000번에 한 번도 떨어지지 않았다(워커). 진단으로만 그 차례가 실제로 있음(197/1000)을 보였다. 누가 이 기다림을 "쓸모없는 줄"로 보고 지우면 다시 드물게 떨어질 수 있다. 주석(`:174`)이 까닭을 적어 둔 것이 유일한 방어선이다.
- 워커가 알린 것: 셋째 tick 이 둘째 주기와 겹쳐 건너뜀이 되는 차례에서는 "붙잡힌 주기와 겹친 건너뜀"이라는 테스트의 뜻이 흐트러진 채 통과한다. 테스트의 뜻을 바꾸는 일이라 손대지 않았다(후보).
- 메인이 다시 돌리지 않은 워커의 수: `-race` 200번 · `docker build --target test .` · `Run` 기다림만 뺀 0/3000 · 진단의 6/1000 · 197/1000 · 묶음 걸린 시간.
- 규칙 아래의 첫 실제 PR(`BLOCKED` → `CLEAN`)과 빨강인 PR 이 막히는 것은 아직 보지 않았다.
- 서버의 ci-cd 에이전트는 다시 배포하지 않았다(명세 — 테스트 파일과 워크플로뿐). 운영에는 바뀐 것이 없다.
- log 12-18 10:10 행은 `startCycle` 을 `:356` 으로 적었지만 `609097c`(= `2ca8adc`, `traffic.go` 는 같음)에서 정의는 `:357`, 부르는 곳은 `:352` 다. log 의 줄 번호가 하나 어긋난 것으로 보인다(이 초안을 쓰며 읽은 파일에서 나온 것).

### 뺀 것과 다시 더할 조건

- **운영 코드 수정(`Run` 이 주기를 기다리게 하는 것)**: 명세 1 · 4절이 테스트만 고치게 했다. 다시 더할 조건 — 운영에서 에이전트를 멈출 때 주기가 읽은 자리 파일을 쓰는 도중에 끊기는 일이 문제가 되거나, 다른 테스트가 같은 꼴로 떨어질 때(아래 "더 나은 대안").
- **흐트러진 테스트의 뜻(셋째 tick 의 건너뜀)**: 단언이 보는 뜻을 바꾸는 일이라 뺐다. 다시 더할 조건은 log 에 적혀 있지 않다 — 테스트의 뜻을 바꾸는 것을 사용자와 합의할 때.
- **같은 꼴의 다른 테스트 함께 고치기**(명세 2절 "기본으로 정한 것"): 해당 없음 — `Run` · `startCycle` 을 부르는 테스트가 이것 하나뿐이었다(워커의 전수 grep · 이 초안에서 `git grep '\.Run(ctx' 609097c -- internal` 으로 traffic 쪽 호출이 `traffic.go:296` 과 `traffic_health_test.go:188` 뿐인 것을 다시 봄).

### 더 나은 대안

- **운영 코드에서 `Run` 이 돌아오기 전에 자기가 띄운 주기를 기다리게 한다**(예: `sync.WaitGroup` 으로 주기 고루틴을 세고 `Run` 의 끝에서 `Wait`) — 그러면 테스트는 `Run` 의 반환 하나만 기다리면 되고(`inFlight` 를 뮤텍스로 엿보는 테스트 쪽 기다림이 사라진다), 운영에서도 에이전트가 멈출 때 읽은 자리 파일을 쓰는 도중에 프로세스가 끝나는 일이 없어진다. 이번 명세는 테스트만 고치게 해서 하지 않았다. 이 대안은 log 에 적혀 있지 않고 작업을 맡긴 이가 짚은 것이다.
- (이 초안에서 덧붙임 · log 에 없음) 건너뜀 로그를 센 값과 같은 차례에 보이게 하면(예: 로그를 먼저 적고 센 값을 그 뒤에 올리거나, 테스트가 볼 "건너뜀 사건"을 하나로 묶음) 테스트가 두 사건을 따로 기다리지 않아도 된다. 이것도 운영 코드를 바꾸는 일이다.

### 이번 변경의 `단순화:` 주석

- 없음. `git diff 2ca8adc 609097c` 에 `단순화` 낱말이 0개다.
