# log — PR 검사와 main 보호 (pr-check-main-protection)

> 사용자의 순서 5번(⑫ 문제 분석의 남은 것 12-7 ~ 12-9)의 **바탕**. 사용자(12-13): "바탕부터: PR 검사 + main 보호". 12-7 이후("Claude 가 고쳐 PR → 검사가 통과하면 사람이 승인해 병합 · 재배포")가 기댈 "PR 의 검사"와 "보호된 main"이 지금 어느 저장소에도 없다.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-13 13:57 | ⑫ 현황 조사 워커(Opus · 읽기만) 회수 | 12-1 ~ 12-6 은 11-28 에 병합 · 운영 · 12-7 ~ 12-9 는 어느 저장소에도 코드 없음(시작 전) · **PR 검사가 어느 저장소에도 없다**(워크플로는 `deploy.yml` — `push: main` 하나 · ci-cd 는 워크플로 없음 · 테스트는 병합 뒤 서버의 `ci_test` 에서만) · **`main` 이 보호되어 있지 않다** · 분석 기능(12-4)을 운영에서 돌린 기록이 없다(QA 칸이 모두 빔). 12-7 이후의 열린 분기: 검사를 무엇으로 · 쓰기 토큰을 둘 곳 · 격리의 방식(Claude 는 파일 도구만 + 테스트는 네트워크 없는 컨테이너 / 제한된 샌드박스) · 어느 저장소부터 · 상한 · 자동 시작의 범위 — 이 바탕이 선 뒤에 묻는다. 리뷰에서 남은 후보 다섯(가림 목록이 두 곳 · Go · TS 두 벌의 구멍 넷 · `CaptureOutput` 의 4배 힙 · 깊게 겹친 문서의 `RecursionError` · 프롬프트 조립 16.8초)은 모두 남음 |
| 12-13 15:22 | 설계 조사 워커(Opus · 읽기만 · `gh api` 는 GET 만) 회수 | 저장소 아홉 모두: 공개 · fork 0 · rulesets 0 · `protected=false` · Actions 의 기본 권한 read · merge · squash · rebase 모두 켜짐 · auto-merge 꺼짐. 배포 때의 테스트는 `docker build --target test <경로>` 하나(ci-cd `internal/agent/pipeline.go:103`) — **PR 검사에서 같은 명령을 그대로 쓸 수 있다**(비밀값 불필요). `main` 에 직접 push 하는 자동화는 없다(`deploy.yml` 은 master API 만 부름 · 에이전트는 `fetch` · `reset --hard` 만). 첫 저장소의 후보: **llm**(테스트 파일 12 · 바깥 의존 없음 · 흔들린 기록 0 · 배포 중앙값 19초 · 테스트 경로가 `wrapper` · 변경은 드묾 — 마지막 11-28) / alert(변경이 잦음 · `MonitorRoundTest` 가 300ms 예산에 1회 흔들린 기록 · gradle 몇 분). GitHub 의 "승인 리뷰 필수"는 쓸 수 없다(사람과 이 도구가 같은 계정 — 작성자는 자기 PR 을 승인할 수 없다). 필수 검사에 `paths` 필터를 걸면 건너뛴 검사가 "기다리는 중"으로 남아 병합이 막힌다 → 걸지 않는다 · 규칙보다 워크플로를 먼저 병합해 검사가 한 번 보고되게 한다. **확인 필요로 남은 것**(문서로 확인하지 않음): 개인 계정의 공개 저장소에서 rulesets 의 범위 · bypass 의 동작 · `gh pr merge` 가 거절될 때의 꼴 |
| 12-13 17:24 | 사용자의 답(`decisions.md`): ⑫ 시작 = **바탕부터: PR 검사 + main 보호** · 첫 저장소와 강도 = **이대로**(llm · PR 을 거쳐야만 + 검사가 통과해야 병합 · 승인 리뷰 필수는 끔 · 관리자 우회 가능) → 작업 폴더를 열고 명세를 씀 | 사람의 승인은 절차로 지킨다(병합 전 확인 — 지금과 같다) |
| 12-13 18:52 | 사용자: "진행하자"(세 명세 — 통신 지도의 다시 쓴 판 · AI 게이트 마무리 · PR 검사와 main 보호) → `set-state`(SPEC=1 · auto) · 작업 트리 · 구현 워커 시작 | 셋을 나란히(저장소가 겹치지 않음: observe · admin = 통신 지도 / backend · front = AI 게이트 / llm = PR 검사) |
| 12-13 20:37 | **task 01**: 구현 워커(Opus · ~ 18:57 — `.github/workflows/pr-check.yml` 22줄 + README 한 줄 · 로컬 `docker build --target test wrapper` 203 통과 · 25초(캐시)) 회수 → 메인이 워크플로를 읽음 → 커밋 `b937ef1` → push 전 검사(파일 2 · 걸린 것 0) → push → **llm PR #30** → 검사가 도는 것을 확인(run `49104577882` — 20:35 시작) → Opus ∥ codex 시작 | 명령은 ci-cd `pipeline.go:103` + `DEPLOY_TEST_CONTEXT_LLM=wrapper` 와 글자로 같다 · checkout 은 `@v4`(study-note 의 `notes-check.yml` 과 같은 꼴) · `permissions: contents: read` · `paths` 필터 없음 · 같은 PR 의 새 push 가 앞선 실행을 취소. 곁가지: README 의 "테스트 28건"은 낡은 수(실제 203 — 범위 밖 · 후보) · 이 PC 의 도커에는 buildx 가 없다 |
| 12-13 20:39 | task 01 듀얼 리뷰 종합(Opus — 실제 실행의 로그를 읽음 · codex — 내용을 붙인 방식) → 반영 워커 시작 | **실제 실행**(run `49104577882`): 검사 이름 `test`(워크플로 `pr-check`) · SUCCESS · job 35초 · `203 passed` · 러너에서 캐시 없이 — **가정 1 성립**. 코드 결함 0. **채택 4**: E1 PR 의 대상 브랜치를 나중에 `main` 으로 바꾸면 검사가 돌지 않아 병합이 까닭 없이 막힘(Opus F3 · codex PR-01) → `types` 에 `edited` / E2 PR 이 자기 워크플로를 바꿔 초록을 만들 수 있음(Opus F1 · codex PR-02 — `pull_request` 는 PR 의 워크플로로 돈다 · 병합 뒤 서버의 테스트가 배포는 막는다) → 막을 수는 없고 README 에 한계를 적음 · **⑫ 12-7 의 승인 조건에 "워크플로를 건드린 PR 은 초록으로 치지 않는다"를 넣는다(NEXT)** / E3 명령은 같아도 의존성은 러너에서 새로 받음(Opus F4) → README 한 줄 / E4 README 의 테스트 수 28건은 낡음(실제 203). **task 02 에 반영 1**: E5 필수 검사를 이름으로만 걸면 다른 출처의 `test` 도 조건을 채움(Opus F2) → ruleset 에서 검사의 출처를 GitHub Actions 로 고정. **후보 1**: E6 `actions/checkout@v4` 의 Node 20 지원 종료 경고 · 태그 고정(codex PR-03 · Opus F5 — 프로젝트의 관례는 `@v4` · 토큰이 읽기뿐이고 비밀값이 없어 잃을 것이 적다 · 새 판의 번호와 sha 는 확인이 필요) → 다른 저장소로 넓힐 때 판을 확인해 함께 |
| 12-13 22:03 | task 01: 반영 워커(20:38 ~ 20:40 — `types` 에 `edited` · README 에 한계 둘 · 낡은 테스트 수를 뺌) → 메인이 주석 · README 의 낡은 서술 둘을 맞춤(`f78cc0c`) → codex 재점검: 워크플로는 새 지적 없음 · README 의 단정 둘("깨진 코드가 배포되지는 않는다" · "다시 돌려도 같다")을 지적 → 메인이 문구를 고침(`b0ee10a`) → push → 검사 초록(run `49106615211` — 앞선 `f78cc0c` 의 실행은 새 push 로 **취소됨**: concurrency 가 뜻대로 돎) → **버림 PR #31**(draft · 일부러 실패하는 테스트 하나) → 검사 `test=FAILURE`(`1 failed, 203 passed` · `docker build` 가 exit 1) → 닫고 원격 · 로컬 브랜치와 작업 트리를 지움 | task 01 의 확인 표: PR 자신의 초록 ✔ · 버림 PR 의 빨강 ✔ · 같은 PR 의 새 push 가 앞선 실행을 취소 ✔ · 명령이 배포 때와 같음 ✔(리뷰어가 글자로 대조 — 다만 서버의 실제 `DEPLOY_TEST_CONTEXT_LLM` 은 읽지 않음: 저장소 뿌리에 Dockerfile 이 없는데 배포가 성공해 온 것이 간접 근거). **llm PR #30**: MERGEABLE · `test=SUCCESS` — 병합 확인을 기다림. 병합 뒤 task 02(`main` 의 ruleset — 명령을 보이고 확인받은 뒤) |
| 12-14 23:13 | 사용자의 답(12-14 23:2x): llm PR #30 병합 승인 → 사이트 200 을 기다려 병합 · 배포 지켜보기 시작 | 병합 뒤 task 02(`main` 의 ruleset) — 명령을 보이고 확인받는다 |
| 12-15 00:09 | **llm PR #30 병합 · 배포(12-14 23:13 — `4de1a89` · run `49306160567` 성공)** → task 02 준비(읽기만): `GET repos/…/rulesets` → `[]`(쓸 수 있음 · 걸린 규칙 없음) · `main` `protected=false` · 검사 `test` 의 앱 = `github-actions`(id 15368) → 켤 명령을 사용자에게 보임 → **확인을 기다림** | task 01 닫음. 규칙의 꼴: PR 필수(승인 0) + 필수 검사 `test`(출처를 Actions 로 묶음) · strict 끔 · 저장소 관리자 우회. 켠 뒤의 확인은 병합을 시도하지 않고 버림 PR 의 병합 가능 상태(`mergeStateStatus`)가 막힘으로 읽히는지로(빨강 PR 이 실수로 병합되지 않게) |
| 12-16 19:50 | 사용자의 답(12-16 19:5x — `decisions.md`): **보호 규칙을 켬**(보여 드린 명령 그대로) → `gh api -X POST repos/…-llm/rulesets` → ruleset `main 보호`(id `29685299` · active) → `GET` 으로 다시 읽어 대조: 대상 `~DEFAULT_BRANCH` · 규칙 `pull_request`(승인 0) + `required_status_checks`(`test` · integration 15368 · strict 끔) · 우회 `RepositoryRole:5:always` — 2절의 표와 같음 → README 에 규칙과 끄는 법을 적는 PR 을 실제 PR 한 건으로 삼음(작업 트리 `llm-protection` · 가지 `docs/main-protection` — 워커가 세 줄을 넣는 중) | 확인할 것(이 PR 로): 검사가 도는 중일 때 병합 가능 상태가 막힘으로 읽히는가(병합을 시도하지 않고 `mergeStateStatus` 로) · 초록이 된 뒤 풀리는가 · 병합 → 배포(사용자 확인 뒤). 끄는 명령: `gh api -X DELETE repos/junhyeong9812/study-note-deploy-system-llm/rulesets/29685299` |
| 12-16 20:06 | task 02: README 워커(Opus — `baf491e` · 세 줄) → push 전 검사(파일 1 · 걸린 것 0) → push → **llm PR #32**(`docs: main 의 보호 규칙과 끄는 법`) → 병합을 시도하지 않고 상태를 읽음: 20:03:01 ~ 20:03:37 `mergeStateStatus=BLOCKED`(검사 `test` 가 도는 동안) → 20:03:46 `test=SUCCESS` 와 함께 `CLEAN` → `GET repos/…/rules/branches/main` = `pull_request,required_status_checks` | 2절의 표: PR 을 거쳐야 함 ✔(설정) · 검사가 통과하지 않은 PR 은 병합되지 않음 ✔(도는 중 BLOCKED — 빨강인 PR 은 12-13 의 버림 PR 로 검사가 빨강이 되는 것까지 보았고, 규칙 아래에서의 빨강은 다시 만들지 않음: 필수 검사가 성공이 아니면 같은 BLOCKED) · 승인 0 · strict 끔 ✔ · 관리자 우회 ✔(설정 — 시도하지 않음) · 끄는 명령 ✔(README · 이 log). 남은 것: 초록인 실제 PR 한 건의 병합 → 배포(#32 — 사용자 확인 뒤) · task 03(NEXT) |
| 12-16 21:12 | 사용자: "진행하자"(#32 · admin #18 의 병합을 물은 데 대한 답 · 12-16 21:0x) → **llm PR #32 병합**(병합 전 상태 `CLEAN` — 규칙 아래에서 초록인 PR 이 `gh pr merge --merge` 로 그대로 병합됨 · `36e58a4`) → 배포 run `49792843300` 성공(21:08) | task 02 닫음 — 2절의 표의 마지막 줄("검사가 통과한 PR 은 지금처럼 병합되고 병합이 배포를 부른다") ✔. 남은 것: task 03(다른 저장소로 넓히기 전의 관찰 · NEXT) |
| 12-17 09:06 | 마감 정리 | 완료 요약(Opus 워커의 초안 — 워크플로 스니펫을 `origin/main` 의 파일과 대조해 글자로 같음 · ruleset 을 다시 읽어 active · 승인 0 · strict false 확인)을 아래에 붙임 · ledger E5 를 fixed 로 · task 03(다음 실제 PR 의 관찰 · 다른 저장소로 넓히기 · 12-7 이후의 분기)은 NEXT 로 · ruleset 응답의 `require_extra_approval_for_unattributed_changes: true` 는 만들 때 넣지 않은 값(기본값으로 보임 — 뜻은 확인하지 못함 · #32 병합은 막히지 않음) · CS 이슈 0건 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

- review packet PRC-01: base `8f5d92e` / 리뷰한 `b937ef1` / PR #30 의 실제 실행 `49104577882`

| id | task | first_seen_loop | source | 근거(file:line) | repro | impact | need | disposition | status | fixed_in_loop |
|----|------|-----------------|--------|-----------------|-------|--------|------|-------------|--------|---------------|
| E1 | PRC-01 | 1 | opus(F3) · codex(PR-01) | `pr-check.yml:4-5` | 문서화된 동작(기본 types 에 `edited` 없음) — 실행 안 함 | 가용성 | 있으면 좋다 | 채택 | fixed | 1 |
| E2 | PRC-01 | 1 | opus(F1) · codex(PR-02) | `pr-check.yml:3-4,13,23` | 문서화된 동작 — 실행 안 함 | 보안 | 하면 좋다 | 채택(문서 — 막을 수 없음) · ⑫ 로 넘김 | fixed | 1 |
| E3 | PRC-01 | 1 | opus(F4) | `pr-check.yml:20-23` · `wrapper/requirements*.txt` | 읽어 판단 | 검증 | 하면 좋다 | 채택(문서) | fixed | 1 |
| E4 | PRC-01 | 1 | opus(참고) | `README.md:100` | 실제 실행 `203 passed` | 문서 | 있으면 좋다 | 채택 | fixed | 1 |
| E5 | PRC-02 | 1 | opus(F2) | `pr-check.yml:13` | — | 계약 | 있으면 좋다 | task 02 에서(검사의 출처 고정) | fixed(12-16 — ruleset 의 `integration_id` 15368) | |
| E6 | PRC-01 | 1 | codex(PR-03) · opus(F5) | `pr-check.yml:17` | 실제 실행의 경고 한 줄 | 가용성 | 있으면 좋다 | 후보 | open | |

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]

## 완료 요약 (마감 시)

> 출처: 이 폴더의 `requirement-spec.md` · `log.md`(12-16 21:12 행까지) · llm 저장소 `origin/main`(fetch 뒤 `36e58a4`) · `gh pr view 30/32` · ruleset `29685299` 의 GET 응답(12-17 읽음).

### 무엇이 됐나

- **task 01 — PR 검사 워크플로(닫음)**: llm 저장소에 `.github/workflows/pr-check.yml` 을 더해, `main` 을 향한 PR 에서 배포 때 서버의 `ci_test` 와 글자로 같은 명령(`docker build --target test wrapper`)을 job `test` 로 돈다. PR #30 자신에서 초록(job 35초 · `203 passed` · 러너에서 캐시 없이 — 가정 1 성립), 버림 PR #31 에서 빨강(`1 failed, 203 passed`), 같은 PR 의 새 push 가 앞선 실행을 취소하는 것까지 보았다. 듀얼 리뷰의 채택 4건(E1 `edited` · E2/E3 README 의 한계 · E4 낡은 테스트 수)을 반영한 뒤 12-14 23:13 병합(`4de1a89`) · 배포 run `49306160567` 성공.
- **task 02 — `main` 의 보호(닫음)**: 사용자 확인(12-16 19:5x) 뒤 ruleset `main 보호`(id `29685299` · active)를 켰다 — PR 필수(승인 0) + 필수 검사 `test`(출처를 GitHub Actions 로 묶음 · strict 끔) + 저장소 관리자 우회. README 에 규칙과 끄는 법을 적은 PR #32 를 "실제 PR 한 건"으로 삼아, 검사가 도는 동안 `mergeStateStatus=BLOCKED` → `test=SUCCESS` 와 함께 `CLEAN` 으로 풀리는 것을 병합을 시도하지 않고 읽었고, 12-16 21:0x 사용자 확인 뒤 `gh pr merge --merge` 로 병합(`36e58a4`) · 배포 run `49792843300` 성공.
- **task 03 — 하지 않음(넘김)**: "다음 실제 PR 이 새 흐름으로 도는 것을 한 번 보고 기록 · 다른 저장소로 넓힐 차례와 ⑫ 12-7 이후의 분기를 NEXT 에"는 log 마지막 행에서 "남은 것"으로 남아 있다.

### 핵심 diff before/after

**1) 워크플로** — 저장소 `study-note-deploy-system-llm` · 파일 `.github/workflows/pr-check.yml` · PR #30 병합 커밋 `4de1a8928959af7409dc24b1afad73b5c06121b8` (`git diff 4de1a89^1 4de1a89 -- .github/workflows/pr-check.yml` 에서 복사 · before = 파일 없음)

```diff
--- /dev/null
+++ b/.github/workflows/pr-check.yml
@@ -0,0 +1,26 @@
+name: pr-check
+# main 을 향한 PR 에서 배포 때와 같은 테스트를 돈다 — 실패하면 빨간불
+on:
+  pull_request:          # 열림 · 새 push · 다시 열림 · 고침 (pull_request_target 은 쓰지 않는다 — fork 의 PR 에 비밀값 · 쓰기 토큰을 주지 않는다)
+    # edited: PR 의 대상 브랜치를 나중에 main 으로 바꾼 때에도 돈다(기본 종류에는 없어 필수 검사가 보고되지 않는다).
+    # 제목 · 본문을 고칠 때에도 다시 돌지만 같은 PR 의 앞선 실행을 취소하므로 결과는 같다
+    types: [opened, synchronize, reopened, edited]
+    branches: [main]
+    # paths 필터를 걸지 않는다 — 필수 검사가 건너뛰어지면 그 PR 의 병합이 영원히 기다린다
+permissions:
+  contents: read
+concurrency:
+  group: pr-check-${{ github.event.pull_request.number }}   # 같은 PR 의 새 push 가 앞선 실행을 취소한다
+  cancel-in-progress: true
+jobs:
+  test:                  # 이 이름이 main 보호 규칙의 필수 검사 이름이다 · 바꾸면 규칙도 함께 바꾼다
+    runs-on: ubuntu-latest
+    timeout-minutes: 10
+    steps:
+      - uses: actions/checkout@v4
+        with:
+          persist-credentials: false
+      # 배포 때 서버의 ci_test 와 글자 그대로 같은 명령이다
+      # (ci-cd internal/agent/pipeline.go 의 `docker build --target test <testContext>` · llm 의 testContext = wrapper)
+      - name: docker build --target test wrapper
+        run: docker build --target test wrapper
```

(`origin/main` 의 지금 파일도 위와 같다 — `git show origin/main:.github/workflows/pr-check.yml` 26줄로 대조.)

**2) README** — 저장소 `study-note-deploy-system-llm` · 파일 `README.md` · PR #32 병합 커밋 `36e58a431c68fb2f288bc14dab67f517c707b96a` (`git diff 36e58a4^1 36e58a4 -- README.md` 에서 복사)

```diff
@@ -101,6 +101,9 @@ curl -s localhost:8000/health                  # {"status":"ok",...} 이면 준
 - PR 검사: `main` 을 향한 PR 을 열거나 새로 push 하거나 PR 의 대상 브랜치를 `main` 으로 바꾸면 `.github/workflows/pr-check.yml` 이 `docker build --target test wrapper` 를 돈다 — 배포 때 ci-cd agent 가 도는 테스트와 같은 명령이다. 모든 PR 에서 돌고(경로 필터 없음), 같은 PR 의 새 push 는 앞선 실행을 취소한다. job 이름 `test` 가 `main` 보호 규칙의 필수 검사 이름이 되므로 바꾸면 규칙도 함께 바꾼다. 검사가 흔들려 빨강이면 그 실행의 "Re-run failed jobs" 로 다시 돌린다.
   - 한계: `pull_request` 는 PR 이 가져온 워크플로 파일로 돈다 — PR 이 `.github/workflows/` 를 바꿨으면 초록을 그대로 믿지 말고 그 변경을 사람이 읽는다(그 PR 이 검사 자체를 바꿨을 수 있다). 병합 뒤 서버의 배포도 같은 테스트를 다시 돌고 실패하면 배포하지 않는다 — 그 테스트가 잡는 결함은 `main` 에 들어가도 운영으로는 가지 않는다.
   - 명령은 배포 때와 같지만 의존성은 러너에서 매번 새로 받는다(서버는 이미지 층의 캐시를 쓴다) — 그래서 코드가 그대로인데 검사만 빨강일 수 있다. 다시 돌려도 빨강이면 테스트 출력에서 의존성의 판이 바뀌었는지부터 본다.
+- `main` 의 보호: 저장소의 ruleset `main 보호`가 걸려 있다 — `main` 에는 PR 을 거쳐야 들어가고, 검사 `test`(GitHub Actions 가 낸 것)가 통과해야 병합된다. 승인 리뷰는 요구하지 않고 "브랜치가 최신이어야 함"도 끈다. 검사가 도는 중이거나 빨강인 PR 은 `gh pr merge` 가 거절한다.
+  - 저장소 관리자는 우회할 수 있다(`gh pr merge --admin` · 관리자의 직접 push 는 경고만 뜨고 들어간다) — 급할 때의 출구이지 평소의 길이 아니다.
+  - 보기: `gh api repos/<owner>/<repo>/rulesets` · 끄기: `gh api -X DELETE repos/<owner>/<repo>/rulesets/<id>`(다시 켜려면 같은 꼴로 새로 만든다). 워크플로 파일을 지울 때는 **규칙을 먼저 끈다** — 반대로 하면 필수 검사가 보고되지 않아 병합이 막힌다.
 - 설계 결정: `docs/design/wrapper-api.md` (D1~D9) · 검증 이연 항목: `docs/design/implementation-verification.md`
 - 트러블슈팅: `docs/troubleshooting/qwen3-thinking-runaway.md` — thinking 폭주로 전 요청 타임아웃 났던 건
```

(PR #30 은 같은 절에서 `- 테스트: … 미러, 28건` → `… 미러` 로 낡은 테스트 수를 빼고 "PR 검사" 줄과 한계 두 줄을 더했다 — `git diff 4de1a89^1 4de1a89 -- README.md`.)

**3) ruleset `main 보호`** — `GET repos/<owner>/study-note-deploy-system-llm/rulesets/29685299` 의 응답(12-17 읽음)에서

| 항목 | 응답의 값 | 뜻 |
|---|---|---|
| 상태 · 대상 | `enforcement: active` · `target: branch` · `include: ["~DEFAULT_BRANCH"]` | 기본 브랜치(`main`)에 켜져 있다 |
| 규칙 1 `pull_request` | `required_approving_review_count: 0` · 코드 오너 · 마지막 push 승인 · 스레드 해결 모두 `false` · `allowed_merge_methods: merge, squash, rebase` | PR 을 거쳐야 들어가고 승인 리뷰는 요구하지 않는다 |
| 규칙 2 `required_status_checks` | `context: test` · `integration_id: 15368` · `strict_required_status_checks_policy: false` | 검사 `test` 가 GitHub Actions(id 15368)에서 와야 하고, "브랜치가 최신이어야 함"은 끔(E5 반영) |
| 우회 주체 | `RepositoryRole` `actor_id: 5` · `bypass_mode: always` | 저장소 관리자 역할(log 12-16 19:50 의 대조와 같음) |
| 그 밖 | `pull_request.require_extra_approval_for_unattributed_changes: true` | 응답에 있는 값 — log · 명세에는 언급이 없고 뜻과 영향은 확인하지 못함 |
| 만든 시각 | `created_at: 2026-12-16T19:50:01+09:00` | log 12-16 19:50 행과 같다 |

끄는 명령(log 12-16 19:50 · README): `gh api -X DELETE repos/<owner>/study-note-deploy-system-llm/rulesets/29685299`.

### 배운 것 (log 의 사실에서)

- 필수 검사에 `paths` 필터를 걸면 건너뛴 검사가 "기다리는 중"으로 남아 병합이 영원히 막힌다 — 그래서 필터를 걸지 않았고, 같은 까닭으로 **워크플로를 먼저 병합해 검사 이름이 한 번 보고된 뒤에** 규칙을 켰다(12-13 15:22 · 명세 2절).
- `pull_request` 의 기본 types 에는 `edited` 가 없어, PR 의 대상 브랜치를 나중에 `main` 으로 바꾸면 검사가 돌지 않아 병합이 까닭 없이 막힌다(E1).
- `pull_request` 는 PR 이 가져온 워크플로 파일로 돈다 — PR 이 자기 워크플로를 바꿔 초록을 만들 수 있고 막을 수는 없다. 병합 뒤 서버의 테스트가 배포는 막는다(E2).
- 필수 검사를 이름으로만 걸면 다른 출처의 `test` 도 조건을 채운다 — 출처(integration 15368)를 묶어야 한다(E5).
- 같은 계정으로 작성 · 병합하는 구조에서는 GitHub 의 "승인 리뷰 필수"를 쓸 수 없다(작성자는 자기 PR 을 승인할 수 없다) — 사람의 승인은 절차(병합 전 확인)로 지킨다(12-13 15:22 · 17:24).
- 규칙 아래에서의 확인은 병합을 시도하지 않고 `mergeStateStatus` 로 할 수 있었다: 검사가 도는 동안 `BLOCKED`(20:03:01 ~ 20:03:37) → `test=SUCCESS` 와 함께 `CLEAN`(20:03:46)(12-16 20:06).
- 개인 계정의 공개 저장소에서 ruleset 을 쓸 수 있었다(`GET …/rulesets` → `[]` 뒤 POST 성공 — 가정 2 성립).
- concurrency 의 취소는 실제로 돌았다: `f78cc0c` 의 실행이 새 push 로 취소됨(12-13 22:03).

### 남은 빚/이월

- 생략한 검증(긴급 빚): 없음(긴급 경로가 아니었다 — log "생략한 검증" 칸 비어 있음).
- **task 03 이월**: 다음 실제 PR 이 새 흐름으로 도는 것의 관찰 · 다른 여덟 저장소로 넓힐 차례 · ⑫ 12-7 이후의 분기를 NEXT 에(log 12-16 21:12 "남은 것").
- **⑫ 12-7 로 넘김(E2)**: 승인 조건에 "워크플로를 건드린 PR 은 초록으로 치지 않는다"를 넣는다(NEXT — log 12-13 20:39).
- **후보 E6**: `actions/checkout@v4` 의 Node 20 지원 종료 경고 · 태그 고정 — 다른 저장소로 넓힐 때 판의 번호와 sha 를 확인해 함께(ledger `open`).
- 기록 정리: ledger 의 E5 는 `status: open` 으로 남아 있으나 ruleset 응답에 출처 고정(`integration_id: 15368`)이 들어가 있다 — ledger 의 상태를 맞출 것. log 의 "요구 대조" 표와 "진행 중 결정" 표가 비어 있다. 명세의 "승인 상태" 칸 둘이 체크되지 않은 채다(log 12-13 18:52 에는 `set-state`(SPEC=1 · auto) 기록이 있다).

### 확인하지 않은 것과 알아야 할 위험

- 서버의 실제 `DEPLOY_TEST_CONTEXT_LLM` 값은 읽지 않았다 — 명령이 배포 때와 같다는 것은 ci-cd 코드 · `.env.example` 과의 글자 대조와 "저장소 뿌리에 Dockerfile 이 없는데 배포가 성공해 온 것"이라는 간접 근거뿐이다(12-13 22:03).
- 규칙이 켜진 뒤의 **빨강인 PR** 에서 병합이 막히는 것은 다시 만들지 않았다(규칙 전 버림 PR 로 빨강이 되는 것만 보았고, 규칙 아래에서는 도는 중의 `BLOCKED` 만 봄).
- 관리자 우회(직접 push · `--admin` 병합)는 시도하지 않고 설정으로만 확인했다 — README 의 "관리자의 직접 push 는 경고만 뜨고 들어간다"는 실제로 본 동작이 아니다.
- 직접 push 가 거절되는 것도 시도하지 않고 설정으로만 확인했다(명세 2절이 정한 대로).
- `gh pr merge` 가 거절될 때의 꼴은 보지 않았다(병합을 시도하지 않음).
- 의존성은 러너에서 매번 새로 받는다 — 코드가 그대로인데 검사만 빨강일 수 있다(E3 · README).
- PR 이 자기 워크플로를 바꿔 초록을 만들 수 있다(E2) — ⑫ 12-7 의 승인 조건이 들어가기 전까지는 사람이 읽어 막는다.
- ruleset 응답의 `require_extra_approval_for_unattributed_changes: true` 가 무엇을 뜻하고 병합에 영향을 주는지 확인하지 못함(log 에 언급 없음 · #32 의 병합은 막히지 않았다).
- 이 PC 의 도커에는 buildx 가 없다(12-13 20:37 곁가지) — 영향은 적혀 있지 않음.

### 뺀 것과 다시 더할 조건

- 다른 여덟 저장소로 넓히기 — 이 작업(task 03 의 관찰)이 끝난 뒤(명세 1절 · 후보).
- 승인 리뷰를 GitHub 로 강제 — 둘째 계정이나 GitHub App 이 생기면(12-7 의 설계에서 — 명세 1절).
- auto-merge · 관리자에게도 적용 — 끈 채로 둔다(켜면 병합하지 못하거나 사람의 확인 없이 병합될 수 있다 — 명세 4절). 다시 더할 조건은 적혀 있지 않음.
- 워크플로의 캐시 — 첫 판에 두지 않음(명세 2절 "기본으로 정한 것"). 다시 더할 조건은 적혀 있지 않음.
- "브랜치가 최신이어야 함"(strict) — 끔(명세 2절). 다시 더할 조건은 적혀 있지 않음.

### 더 나은 대안

- 없음(log · 명세에 적힌 것 없음).

### 이번 변경의 `단순화:` 주석

- 없음(`git diff 4de1a89^1 36e58a4` 에 `단순화` 낱말 없음).
