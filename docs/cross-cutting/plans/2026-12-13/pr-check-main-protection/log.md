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
| E5 | PRC-02 | 1 | opus(F2) | `pr-check.yml:13` | — | 계약 | 있으면 좋다 | task 02 에서(검사의 출처 고정) | open | |
| E6 | PRC-01 | 1 | codex(PR-03) · opus(F5) | `pr-check.yml:17` | 실제 실행의 경고 한 줄 | 가용성 | 있으면 좋다 | 후보 | open | |

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]
