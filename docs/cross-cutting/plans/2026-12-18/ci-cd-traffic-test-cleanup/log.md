# log — ci-cd 통신 수집 테스트의 임시 폴더 정리 겹침 (ci-cd-traffic-test-cleanup)

> 사용자(12-18): "ci쪽 테스트는 분리해서 진행하자" — `2026-12-17/pr-check-rollout/` 에서 ci-cd 의 PR 검사(#37)가 원래 있던 테스트 하나 때문에 두 번 빨강이었고, 그 테스트를 이 폴더에서 따로 고친다. ci-cd 의 PR 검사 병합과 `main` 보호도 이 폴더가 넘겨받는다.

## 타임라인

| 시각 | 사건 | 결과 |
|---|---|---|
| 12-18 10:10 | 조사(메인 · 읽기만 — ci-cd `origin/main`) | 떨어지는 테스트: `internal/agent/traffic_health_test.go:164` `TestPanicAndStallDoNotStopCyclesOrDeployments` — 러너에서 둘에 둘 `TempDir RemoveAll cleanup: … directory not empty`(PR #37 의 실행 둘 · 버림 PR #38). 읽은 것: 테스트는 읽기 기한을 2초로 두고 붙잡힌 주기를 하나 시작한 뒤(`:181 ~ :183`) 그 주기가 끝나기를 기다리지 않고 돌아온다. `traffic.go:343` `Run` 은 주기를 따로 고루틴으로 돌리고(`startCycle` `:356`) 끝날 때 그 고루틴을 기다리지 않는다. 읽은 자리 파일은 `t.TempDir()` 아래(`traffic_fixture_test.go:442`). **추정(재현하지 않음)**: 테스트가 끝나 임시 폴더를 지우는 동안 남은 주기가 읽은 자리 파일을 써서 지우기가 실패한다. 운영의 호출처는 `traffic.go:296` 하나(`Run(ctx, ticker.C)`) |
| 12-19 08:34 | 인터뷰 → 명세 → 합의 → 구현 워커 시작 | 인터뷰의 답(12-18): 테스트만 · 끝까지(PR #37 병합 · `main` 보호) · auto. 합의(12-19): "합의" → `set-state` spec-approved · mode auto. 작업 트리 `~/.cache/claude-worktrees/…/cicd-test-cleanup`(브랜치 `fix/traffic-test-cleanup` · 기준 `origin/main` `2ca8adc`). 워커 CTC-01(Opus): 재현 → 원인 확인 → 테스트 파일만 수정 → 커밋(push 는 메인) |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|---|---|---|---|---|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| T01 | 명세 2절 task 01 줄 1 | 테스트가 돌아올 때 그 테스트가 시작한 주기의 고루틴이 남아 있지 않다(고치기 전 재현 → 고친 뒤 실패 0) | | 열림 |
| T01 | 명세 2절 task 01 줄 2 | 단언은 그대로 — 기다림을 빼면 원래 실패가 다시 나온다 | | 열림 |
| T01 | 명세 2절 task 01 줄 3 | 운영 코드의 diff 0줄 | | 열림 |
| T01 | 명세 2절 task 01 줄 4 | 테스트 전체 통과 · 러너에서 두 번 초록 | | 열림 |
| T02 | 명세 2절 task 02 줄 1 | PR #37 의 검사 `test` 가 러너에서 초록 | | 열림 |
| T02 | 명세 2절 task 02 줄 2 | ruleset 이 llm 의 것과 같은 꼴 | | 열림 |
| T02 | 명세 2절 task 02 줄 3 | PR #37 의 병합과 규칙 켜기를 붙여서 | | 열림 |
| T02 | 명세 2절 task 02 줄 4 | 병합이 서버의 배포를 부르지 않는다 | | 열림 |

## 고장 내기 (테스트 코드가 있는 작업 — `playbooks/testing.md` §2)

| 불변식 | 테스트 | 고장 낸 곳(file:line · 바꾼 내용) | 실패 메시지 첫 줄 | 되돌린 뒤 통과 |
|---|---|---|---|---|

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)
