# log — PR 검사와 main 보호를 나머지 저장소로 (pr-check-rollout)

> 사용자(12-17): 이어 갈 구현 넷을 고름 — PR 검사 넓히기 → 감시의 빈틈 메우기 → 헬스 확인의 통신 분류 → ⑫ 문제 분석 12-7 이후. 이 폴더는 첫째. 본보기 = `2026-12-13/pr-check-main-protection/`(llm — 워크플로 `pr-check.yml` · ruleset `main 보호`).

## 타임라인

| 시각 | 사건 | 결과 |
|---|---|---|
| 12-17 20:30 | 조사(메인 · 읽기만 — 12-17 오전) → 인터뷰 → 명세 → 합의 → 구현 워커 시작 | 조사: 여덟 저장소 모두 뿌리 `Dockerfile` 에 `test` 단계 · ruleset 0 · PR 워크플로 0 · ci-cd 는 워크플로 0 · 배포 때 명령 `docker build --target test <경로>`(ci-cd `pipeline.go:103` · 경로 기본 `.` — `agent.go:27,81`). 인터뷰의 답: 여덟 모두 · main 보호 함께 켬. 합의: "합의 — auto" → `set-state` spec-approved · mode auto. 워커 PRR-01(Opus): 저장소마다 따로 만든 작업 트리 `prr-<이름>` · 브랜치 `ci/pr-check` · 커밋까지 |
| 12-17 22:44 | PRR-01 회수(메인) → push · PR 여덟 → 검사 결과 → 버림 PR 워커 · 리뷰 둘 시작 | 워커 packet(20:30 ~ 20:33): 저장소마다 커밋 하나 · 두 파일. **메인이 다시 본 것**: 여덟 모두 기준 = `origin/main` · 바뀐 파일 = `pr-check.yml` + `README.md` · 작업 트리 깨끗 · llm 파일과의 차이 = timeout · 주석 · 경로(ci-cd 만 주석 두 줄 — 워커가 알린 "배포 때 서버의 ci_test 와 같은 명령"은 ci-cd 에서 사실이 아니어서 메인의 판정으로 고침 → `ce213f7`) · 커밋 메시지에 AI 표기 없음. push 전 검사 여덟 모두 "확인 필요 0"(읽은 뒤 따로 push). **PR**: backend #77 · front #82 · admin #20 · observe #14 · alert #15 · claude #6 · runner #5(21:21) · ci-cd #37(22:42). **검사 `test`(GitHub 러너)**: backend 통과 6분 28초 · front 3분 · admin 1분 36초 · observe 2분 37초 · alert 4분 19초 · claude 6분 · runner 39초 → 가정 1 · 2 가 일곱 저장소에서 섬(ci-cd 는 도는 중). 워커가 알린 위험: front 의 `.dockerignore` 가 `.env` 를 빼지 않음(서버의 빌드에는 들어갈 수 있고 러너에는 없다 — 테스트가 읽는지 미확인 → 리뷰어에게 넘김). 시작: 버림 PR 워커(backend · admin · ci-cd — `ci/pr-check` 에서 가른 `ci/pr-check-red`) · 리뷰 Opus ∥ codex(medium — 여덟 diff + Dockerfile 을 붙인 글 · 공개 저장소의 내용뿐) |
| 12-17 22:59 | 리뷰 둘 회수 → 종합 → 반영 → 다시 push · 버림 PR 회수 | **codex(medium)**: 반드시 고칠 것 0 · 지적 넷 — `[skip ci]` 커밋이면 필수 검사가 보고되지 않음(후보 — 아홉 저장소 README 에 한 줄 · 우리는 그 표시를 쓰지 않음) · front 의 `.env`(아래) · ruleset 문구는 설정을 확인하라(기각 — llm 과 같은 꼴 · 관리자 우회 `always` 로 켠다) · 병합 큐를 켜면 `merge_group` 이 필요(후보 — 쓰지 않음). **Opus**: 워크플로 · 권한 · 트리거 · 동시성 결함 없음 · 금지영역 위반 없음 · 일곱 저장소 모두 로그에서 테스트가 실제로 돎(front 2,791 · admin 8,779 · claude 408 통과 · JVM 셋은 gradle 이 수를 내지 않아 `:test` 가 수십 초 ~ 수 분 걸린 것으로 갈음) · claude 의 6분은 테스트 자체(단계 342초 — `claude-install` 은 빌드되지 않음) · front 의 `.env` 는 영향 없음으로 판정(테스트가 읽는 파일이 모두 `src/` 아래 · `VITE_` 키 0 — 코드로만) · **지적 1(높음): ci-cd #37 의 검사가 빨강** — `internal/agent/traffic_health_test.go` 의 `TestPanicAndStallDoNotStopCyclesOrDeployments` 가 `TempDir RemoveAll cleanup: … directory not empty`(시험이 `collector.Run` 의 끝을 기다리지 않아 임시 폴더 정리와 cursor 쓰기가 겹친다는 진단 — 원래 있던 결함 · 재현은 러너의 실행 둘) · 지적 2(낮음): ci-cd README 의 새 줄이 profile 없이는 아무것도 올리지 않는 명령을 적음 → **지금 고침** · timeout 을 잰 시간의 세 배쯤으로 → **지금 고침**(명세 2절): backend 20 · alert 15 · observe 10 · claude 20 · front 10 · admin 5 · ci-cd 5 · runner 5. 반영: 저장소마다 새 커밋(backend `c96d7ce` · front `1f7468f` · admin `9e947a7` · observe `b41cb92` · alert `5ce6e00` · ci-cd `69eafdf` · claude `7617496` · runner `c65308b`) · 메인이 범위(두 파일) · 값 · push 전 검사(여덟 모두 0)를 본 뒤 push(22:51). **다시 돈 검사**: front 3분 12초 · admin 1분 14초 · observe 2분 30초 · alert 4분 · runner 42초 통과 · **ci-cd 다시 빨강(같은 테스트 · 같은 글 — 둘에 둘)** → 명세 4절대로 ci-cd 는 멈춤(병합하지 않음 · 규칙을 켜지 않음) · 사용자에게 물음(이 작업에서 그 테스트 하나를 고칠지 · 따로 작업으로 미룰지). **버림 PR(워커 22:44 ~ 22:58 · 메인이 닫힘과 브랜치 삭제를 다시 읽음)**: backend #78 — `1704 tests completed, 1 failed, 1 skipped` · 버림 테스트 하나만 실패 · 6분 37초 / admin #21 — `Tests 1 failed \| 8779 passed (8780)` · 53초 / ci-cd #38 — 버림 테스트 `TestThrowawayRed` 가 `cmd/server` 를 FAIL 로 만듦(go 에서도 실패가 빨강이 됨) + 위의 원래 있던 테스트도 실패 · 셋 다 병합하지 않고 닫음 · 원격 브랜치 0 |
| 12-18 10:09 | 사용자 "진행하자 · ci쪽 테스트는 분리해서 진행하자"(12-18) → 일곱 PR 병합(하나씩 · merge commit) → 배포 → main 보호 | 병합 전: 사이트 200 · 일곱 모두 `MERGEABLE` · `test=SUCCESS` · backend 로그에 인덱싱 줄 없음. **병합 커밋 · `deploy` 실행(모두 success)**: backend #77 `948c07e` · 50196379615 / observe #14 `0cae631` · 50196610670 / alert #15 `583b6f1` · 50196782789 / claude #6 `2095f55` · 50196899144 / runner #5 `6fb74f2` · 50197100202 / front #82 `2cf8de8` · 50197188538 / admin #20 `6956dd6` · 50197955375. **병합 뒤**: 저장소마다 사이트 200 · 두 서버의 컨테이너 일곱이 새 커밋의 이미지로 `healthy`(backend-app-blue · observe-app-green · alert-app-blue · claude-runner · runner-app · front-app-green · admin-app-green) · backend 의 새 컨테이너 ERROR 줄 0. **ruleset `main 보호`**(llm 29685299 의 name · target · enforcement · conditions · rules · bypass_actors 를 그대로 보내고 `GET` 한 것을 여섯 칸 견줌 — 일곱 모두 같음): backend 29864040 · observe 29864138 · alert 29864198 · claude 29864275 · runner 29864288 · front 29864560 · admin 29864698(모두 active). 끄는 법: `gh api -X PUT repos/junhyeong9812/study-note-deploy-system-<이름>/rulesets/<번호> -f enforcement=disabled`(지우기는 `-X DELETE`). **ci-cd**: PR #37 은 열어 둠 · ruleset 없음 — 흔들리는 테스트(`internal/agent/traffic_health_test.go:164`)는 따로 떼어 새 작업으로(사용자). **확인하지 않은 것**: 규칙 아래에서 여는 첫 실제 PR 의 흐름(다음 PR 때 봄) · 각 서비스의 기능(헬스와 사이트 200 만 봄 — 바뀐 것은 워크플로와 README 뿐). |
| 12-19 02:19 | 마감: 요구 대조 표 채움 · 완료 요약(Opus 워커의 초안 — 메인이 backend `pr-check.yml` 의 16 ~ 19 · 23 ~ 26줄과 병합 커밋 `948c07e` 를 실파일과 맞춰 봄 · 같음) · NEXT · 측정 기록 | CS 이슈 0건(새로 배운 원리 없음 — 흔들리는 테스트는 `2026-12-18/ci-cd-traffic-test-cleanup/` 에서 원인을 확인한 뒤 그 폴더가 판단). 워커가 알린 것 둘을 NEXT 로: README 의 끄는 명령(`-X DELETE`)과 log 의 명령(`PUT … enforcement=disabled`)이 다름(둘 다 돌려 보지 않음) · ci-cd #37 의 README 는 규칙이 걸려 있다고 적으므로 병합과 규칙 켜기를 붙여서 함 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 근거 | 영향 |
|---|---|---|---|---|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| 01 | 명세 2절 task 01 줄 1 | 워크플로가 llm 의 것과 같은 꼴(경로 · 주석 · 시간 제한만 다름) | 여덟 저장소 `.github/workflows/pr-check.yml` — 일곱은 `origin/main`(병합 `948c07e` · `2cf8de8` · `6956dd6` · `0cae631` · `583b6f1` · `2095f55` · `6fb74f2`) · ci-cd 는 PR #37(`69eafdf`) · llm 파일과의 대조 = 타임라인 12-17 22:44 | 닫음 |
| 01 | 명세 2절 task 01 줄 2 | job `test` · 종류 넷 · `branches: [main]` · `paths` 없음 · 읽기 권한 · 비밀값 없음 · 같은 PR 의 앞선 실행 취소 | 위와 같은 파일 · 타임라인 12-17 22:59(결함 없음) | 닫음 |
| 01 | 명세 2절 task 01 줄 3 | 명령이 배포 때와 글자로 같음 | 위와 같은 파일의 `docker build --target test .` · 기준 ci-cd `internal/agent/pipeline.go:103` | 닫음 |
| 01 | 명세 2절 task 01 줄 4 | 그 PR 자신에서 초록 | 일곱: 타임라인 12-17 22:44 · 22:59(걸린 시간) · **ci-cd 는 빨강** — 넘김: 따로 작업 `2026-12-18/ci-cd-traffic-test-cleanup/`(사용자 12-18 "ci쪽 테스트는 분리해서 진행하자") | 닫음 |
| 01 | 명세 2절 task 01 줄 5 | 테스트가 실패하면 빨강 | 버림 PR backend #78 · admin #21 · ci-cd #38(닫음 · 브랜치 삭제) — 타임라인 12-17 22:59 | 닫음 |
| 01 | 명세 2절 task 01 줄 6 | `deploy.yml` 과 배포는 그대로 | diff 에 그 파일 없음(두 파일뿐) · 병합 뒤 `deploy` 일곱 success — 타임라인 12-18 10:09 | 닫음 |
| 01 | 명세 2절 시간 제한 | 잰 시간의 세 배쯤으로 한 번 고침 | 저장소마다 둘째 커밋(`c96d7ce` · `1f7468f` · `9e947a7` · `b41cb92` · `5ce6e00` · `69eafdf` · `7617496` · `c65308b`) | 닫음 |
| 02 | 명세 2절 task 02 줄 1 | ruleset 이 llm 의 것과 같은 꼴 | 일곱 저장소의 ruleset 29864040 · 29864560 · 29864698 · 29864138 · 29864198 · 29864275 · 29864288 — `GET` 여섯 칸 대조 같음(타임라인 12-18 10:09) · ci-cd 는 넘김: `2026-12-18/ci-cd-traffic-test-cleanup/`(사용자 12-18) | 닫음 |
| 02 | 명세 2절 task 02 줄 2 | 워크플로가 병합되고 `test` 가 보고된 저장소에만 켬 | 켜기 전 일곱 PR 의 `test=SUCCESS` 를 읽음 · ci-cd 는 켜지 않음 — 타임라인 12-18 10:09 | 닫음 |
| 02 | 명세 2절 task 02 줄 3 | 규칙을 켠 뒤에도 초록인 PR 은 병합되고 배포를 부름 | 넘김(명세에 적힌 넘김): 저장소마다 다음 실제 PR — NEXT "다음에 확인할 것" | 닫음 |
| 02 | 명세 2절 task 02 줄 4 | 끄는 것은 명령 한 줄 | 저장소마다 README 의 main 보호 줄 · 타임라인 12-18 10:09 의 명령 | 닫음 |

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

## 완료 요약

> 출처: 이 폴더의 `requirement-spec.md` · `log.md`(12-18 10:09 행까지) · 서비스 저장소 일곱의 `origin/main`(12-18 fetch 뒤 — 병합 커밋의 첫 부모와 비교) · ci-cd `origin/ci/pr-check`(`69eafdf`) · llm `origin/main`(`36e58a4`). 이 초안을 쓰면서 ruleset 의 `GET` 응답과 PR · 배포 실행의 상태는 다시 읽지 않았다. 그 값은 log 에서 옮겼다.

### 무엇이 됐나

일곱 저장소(backend · front · admin · observe · alert · claude · runner)에서 이제 `main` 을 향한 PR 을 올리면 배포 때와 글자로 같은 테스트(`docker build --target test .`)가 GitHub 러너에서 job `test` 로 돈다. 저장소마다 ruleset `main 보호`가 켜져 있어 그 검사가 통과한 PR 만 `main` 에 병합된다. 꼴은 llm 과 같다: PR 필수, 승인 0, 필수 검사 `test` 의 출처는 GitHub Actions, "브랜치가 최신이어야 함"은 끔, 저장소 관리자는 우회할 수 있다. 저장소마다 새 파일 `.github/workflows/pr-check.yml` 하나와 README 여섯 ~ 일곱 줄을 한 PR 에 담았다. 일곱 PR 은 12-18 사용자 확인 뒤 하나씩 merge commit 으로 병합했고 일곱 배포가 모두 성공했다. 여덟째 ci-cd 는 멈췄다. PR #37 의 검사가 원래 있던 흔들리는 테스트(`internal/agent/traffic_health_test.go` 의 `TestPanicAndStallDoNotStopCyclesOrDeployments`) 때문에 두 번 돌려 두 번 모두 빨강이었다. 그래서 명세 4절에 따라 병합하지 않았고 ruleset 도 켜지 않았다. 그 테스트는 사용자의 결정(12-18 "ci쪽 테스트는 분리해서 진행하자")에 따라 새 작업으로 뗐다.

- **task 01 — PR 검사 워크플로**: 일곱 저장소는 닫음, ci-cd 는 멈춤(PR #37 열림).
- **task 02 — `main` 의 보호**: 일곱 저장소는 닫음, ci-cd 는 하지 않음(워크플로가 병합되지 않아 켤 조건이 서지 않았다).

### 핵심 diff before/after

**1) 워크플로 전문**: 저장소 `study-note-deploy-system-backend` · 파일 `.github/workflows/pr-check.yml` · PR #77 병합 커밋 `948c07e20661b291f7f99fe2eafefcaeecf6d592`. before 는 파일 없음이다(`git diff --stat origin/main~1 origin/main` 에서 `26 ++++` 새 파일). 아래는 `git show origin/main:.github/workflows/pr-check.yml` 에서 복사했다.

```yaml
name: pr-check
# main 을 향한 PR 에서 배포 때와 같은 테스트를 돈다 — 실패하면 빨간불
on:
  pull_request:          # 열림 · 새 push · 다시 열림 · 고침 (pull_request_target 은 쓰지 않는다 — fork 의 PR 에 비밀값 · 쓰기 토큰을 주지 않는다)
    # edited: PR 의 대상 브랜치를 나중에 main 으로 바꾼 때에도 돈다(기본 종류에는 없어 필수 검사가 보고되지 않는다).
    # 제목 · 본문을 고칠 때에도 다시 돌지만 같은 PR 의 앞선 실행을 취소하므로 결과는 같다
    types: [opened, synchronize, reopened, edited]
    branches: [main]
    # paths 필터를 걸지 않는다 — 필수 검사가 건너뛰어지면 그 PR 의 병합이 영원히 기다린다
permissions:
  contents: read
concurrency:
  group: pr-check-${{ github.event.pull_request.number }}   # 같은 PR 의 새 push 가 앞선 실행을 취소한다
  cancel-in-progress: true
jobs:
  test:                  # 이 이름이 main 보호 규칙의 필수 검사 이름이다 · 바꾸면 규칙도 함께 바꾼다
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      # 배포 때 서버의 ci_test 와 글자 그대로 같은 명령이다
      # (ci-cd internal/agent/pipeline.go 의 `docker build --target test <testContext>` · 이 저장소의 testContext = 기본값 .)
      - name: docker build --target test .
        run: docker build --target test .
```

**2) llm 의 본보기와 다른 줄**: `diff <llm origin/main 의 pr-check.yml> <backend origin/main 의 pr-check.yml>` 의 실제 출력이다(llm `36e58a4` 와 backend `948c07e`).

```diff
18c18
<     timeout-minutes: 10
---
>     timeout-minutes: 20
24,26c24,26
<       # (ci-cd internal/agent/pipeline.go 의 `docker build --target test <testContext>` · llm 의 testContext = wrapper)
<       - name: docker build --target test wrapper
<         run: docker build --target test wrapper
---
>       # (ci-cd internal/agent/pipeline.go 의 `docker build --target test <testContext>` · 이 저장소의 testContext = 기본값 .)
>       - name: docker build --target test .
>         run: docker build --target test .
```

나머지 저장소도 같은 `diff` 로 보았다. 다른 곳은 모두 명세 2절이 허락한 세 가지(시간 제한 · 경로를 말하는 주석 · 경로)뿐이다.
- admin · alert · claude · runner: 위와 같은 꼴이고 `timeout-minutes` 값만 다르다(5 · 15 · 20 · 5).
- front · observe: 시간 제한이 llm 과 같은 10이라 `24,26c24,26` 덩어리 하나만 나온다.
- ci-cd(`origin/ci/pr-check` · `69eafdf`, 병합 안 됨): `timeout-minutes: 5` 에 더해 23번 줄의 주석도 다르다. llm 의 "배포 때 서버의 ci_test 와 글자 그대로 같은 명령이다"가 ci-cd 에서는 "agent 가 다른 저장소를 배포할 때 도는 ci_test 와 같은 꼴의 명령이다"로 바뀌었다. log 12-17 22:44 에 따르면 ci-cd 자신은 agent 로 배포하지 않아 원래 문장이 사실이 아니어서, 메인의 판정으로 고친 것이다(`ce213f7`). 그래서 다른 줄이 `23,26c23,26` 네 줄이다.

**3) README 에 더한 줄**: 저장소 `study-note-deploy-system-backend` · 파일 `README.md` · PR #77 병합 커밋 `948c07e`. `git diff origin/main~1 origin/main -- README.md` 에서 더한 줄만 복사했다. 덩어리 머리와 앞뒤 문맥 줄은 서버 주소가 들어 있어 뺐다.

```diff
+- PR 검사: `main` 을 향한 PR 을 열거나 새로 push 하거나 PR 의 대상 브랜치를 `main` 으로 바꾸면 `.github/workflows/pr-check.yml` 이 `docker build --target test .` 를 돈다 — 배포 때 ci-cd agent 가 도는 테스트와 같은 명령이다. 모든 PR 에서 돌고(경로 필터 없음), 같은 PR 의 새 push 는 앞선 실행을 취소한다. job 이름 `test` 가 `main` 보호 규칙의 필수 검사 이름이 되므로 바꾸면 규칙도 함께 바꾼다. 검사가 흔들려 빨강이면 그 실행의 "Re-run failed jobs" 로 다시 돌린다.
+  - 한계: `pull_request` 는 PR 이 가져온 워크플로 파일로 돈다 — PR 이 `.github/workflows/` 를 바꿨으면 초록을 그대로 믿지 말고 그 변경을 사람이 읽는다(그 PR 이 검사 자체를 바꿨을 수 있다). 병합 뒤 서버의 배포도 같은 테스트를 다시 돌고 실패하면 배포하지 않는다 — 그 테스트가 잡는 결함은 `main` 에 들어가도 운영으로는 가지 않는다.
+  - 명령은 배포 때와 같지만 의존성은 러너에서 매번 새로 받는다(서버는 이미지 층의 캐시를 쓴다) — 그래서 코드가 그대로인데 검사만 빨강일 수 있다. 다시 돌려도 빨강이면 테스트 출력에서 의존성의 판이 바뀌었는지부터 본다.
+- `main` 의 보호: 저장소의 ruleset `main 보호`가 걸려 있다 — `main` 에는 PR 을 거쳐야 들어가고, 검사 `test`(GitHub Actions 가 낸 것)가 통과해야 병합된다. 승인 리뷰는 요구하지 않고 "브랜치가 최신이어야 함"도 끈다. 검사가 도는 중이거나 빨강인 PR 은 `gh pr merge` 가 거절한다.
+  - 저장소 관리자는 우회할 수 있다(`gh pr merge --admin` · 관리자의 직접 push 는 경고만 뜨고 들어간다) — 급할 때의 출구이지 평소의 길이 아니다.
+  - 보기: `gh api repos/<owner>/<repo>/rulesets` · 끄기: `gh api -X DELETE repos/<owner>/<repo>/rulesets/<id>`(다시 켜려면 같은 꼴로 새로 만든다). 워크플로 파일을 지울 때는 **규칙을 먼저 끈다** — 반대로 하면 필수 검사가 보고되지 않아 병합이 막힌다.
```

저장소마다 더한 줄을 견주었다. front · admin · observe 는 위와 글자로 같다(해시가 같음). alert 는 같은 여섯 줄 뒤에 빈 줄 하나를 더했다. claude 와 runner 는 셋째 줄이 그 저장소에 맞게 바뀌었다. claude 는 "기반 이미지(`python:3.12-slim`) … 테스트 단계는 꾸러미를 받지 않는다(표준 라이브러리의 `unittest`)", runner 는 "기반 이미지(`golang:1.23-alpine`) … 외부 모듈이 없어 받는 꾸러미가 없다"이고, runner 는 빈 줄도 하나 더했다.

### 저장소별 결과

| 저장소 | PR | 병합 커밋 | 검사에 걸린 시간(첫 실행 → 고친 뒤 다시) | timeout(분) | ruleset |
|---|---|---|---|---|---|
| backend | #77 | `948c07e` | 6분 28초 → log 에 없음 | 20 | 29864040 |
| front | #82 | `2cf8de8` | 3분 → 3분 12초 | 10 | 29864560 |
| admin | #20 | `6956dd6` | 1분 36초 → 1분 14초 | 5 | 29864698 |
| observe | #14 | `0cae631` | 2분 37초 → 2분 30초 | 10 | 29864138 |
| alert | #15 | `583b6f1` | 4분 19초 → 4분 | 15 | 29864198 |
| claude | #6 | `2095f55` | 6분 → log 에 없음 | 20 | 29864275 |
| runner | #5 | `6fb74f2` | 39초 → 42초 | 5 | 29864288 |
| ci-cd | #37(열림) | 병합 안 함 | 빨강 두 번(같은 테스트 · 같은 글) | 5 | 없음 |

- 대조: PR · 병합 커밋 · 시간 · ruleset 번호는 log 12-17 22:44 · 22:59 · 12-18 10:09 행과 한 번 더 견주었고 모두 같다. 병합 커밋은 저장소마다 `git log -1 origin/main` 의 값과도 같다. timeout 은 log 22:59 행의 값과 실제 파일(`origin/main` · ci-cd 는 `origin/ci/pr-check`)이 모두 같다.
- 배포 실행 번호(log 10:09, 모두 success): backend 50196379615 · observe 50196610670 · alert 50196782789 · claude 50196899144 · runner 50197100202 · front 50197188538 · admin 50197955375.
- 끄는 법(log 10:09): `gh api -X PUT repos/<owner>/study-note-deploy-system-<이름>/rulesets/<번호> -f enforcement=disabled`. 지우려면 `-X DELETE` 를 쓴다.

### 검증한 것

- **초록**: 일곱 저장소의 PR 자신에서 검사 `test` 가 GitHub 러너에서 통과했다. 그래서 가정 1(러너에서도 서버와 같이 통과한다)과 가정 2(JVM 저장소가 30분 안에 끝난다)가 일곱 저장소에서 섰다. 가장 오래 걸린 것은 backend 의 6분 28초다.
  - Opus 리뷰어가 실행 로그에서 테스트가 실제로 돈 것을 확인했다: front 2,791 · admin 8,779 · claude 408 통과. JVM 셋은 gradle 이 수를 내지 않아 `:test` 단계가 수십 초 ~ 수 분 걸린 것으로 갈음했다. claude 의 6분은 테스트 단계 자체(342초)다.
- **빨강 — 버림 PR 셋**: 셋 다 병합하지 않고 닫았고 원격 브랜치는 0이다. 메인이 닫힘과 브랜치 삭제를 다시 읽었다.
  - backend #78: `1704 tests completed, 1 failed, 1 skipped` · 6분 37초.
  - admin #21: `Tests 1 failed | 8779 passed (8780)` · 53초.
  - ci-cd #38: `TestThrowawayRed` 가 `cmd/server` 를 FAIL 로 만들었다. 원래 있던 흔들리는 테스트도 함께 실패했다.
  - 이로써 gradle · node · go 모두 테스트가 실패하면 검사가 빨강이 된다(python 은 llm 에서 이미 봄).
- **llm 과 같은 꼴**: 저장소마다 llm 의 파일과 `diff` 했다. 다른 줄은 시간 제한 · 주석 · 경로뿐이다(ci-cd 는 주석 한 줄이 더 다르다 — 위 2번).
- **배포**: 병합 전 사이트가 200이었고, 일곱 저장소 모두 `MERGEABLE` · `test=SUCCESS` 였으며, backend 로그에 인덱싱 줄이 없었다. 병합은 하나씩 했고 배포 일곱이 모두 success 였다. 병합 뒤 사이트는 200이고, 두 서버의 컨테이너 일곱이 새 커밋의 이미지로 `healthy` 다. backend 의 새 컨테이너에는 ERROR 줄이 0이다.
- **`deploy.yml` 은 PR 에서 돌지 않는다**: 일곱 저장소 모두 `origin/main` 의 `deploy.yml` 트리거가 `push: branches: [main]` 뿐이다(이 초안을 쓰며 읽음). 병합된 diff 에 `deploy.yml` 은 없고 바뀐 파일은 두 개뿐이다(`--stat`).
- **ruleset 대조**: llm 29685299 의 name · target · enforcement · conditions · rules · bypass_actors 를 그대로 보내 만들었다. 만든 뒤 `GET` 한 것을 여섯 칸 견주었고 일곱 모두 같았으며 모두 active 다(log 10:09).
- **리뷰**: 듀얼 1패스(Opus ∥ codex medium)를 돌렸다.
  - 지금 고친 것 둘: ci-cd README 의 올리는 명령, 그리고 timeout 을 잰 시간의 세 배쯤으로 맞춘 것. 반영 커밋은 저장소마다 하나이고, 메인이 범위 · 값 · push 전 검사를 본 뒤 push 했다.
  - 기각 하나: ruleset 문구는 설정을 확인하라는 지적. llm 과 같은 꼴로 켜기 때문이다.
  - 후보 둘: 아래 "다음 후보"에.
  - front 의 `.dockerignore` 가 `.env` 를 빼지 않는 점은 영향 없음으로 판정했다(테스트가 읽는 파일이 모두 `src/` 아래이고 `VITE_` 키가 0개).
  - 반영 뒤의 재점검은 다시 돈 검사로 갈음했다. 따로 재점검 리뷰를 돌렸다는 행은 log 에 없다.

### 확인하지 않은 것과 알아야 할 위험

- 규칙 아래에서 여는 **첫 실제 PR** 의 흐름은 아직 보지 않았다(명세 2절이 정한 대로 다음 PR 때 본다). 초록 PR 이 `gh pr merge --merge` 로 병합되고 그 병합이 배포를 부르는지가 남아 있다.
- 규칙 아래에서 빨강인 PR 이 막히는 것, 관리자 우회, 직접 push 의 거절은 시도하지 않고 설정으로만 확인했다(명세 2절 "기본으로 정한 것").
- 각 서비스의 기능은 보지 않았다. 헬스와 사이트 200 만 보았다(바뀐 것은 워크플로와 README 뿐).
- backend 와 claude 는 timeout 을 고친 뒤 다시 돈 검사의 시간이 log 에 없다. 고친 값(둘 다 20분)이 그 실행에서 걸리지 않았는지는 확인하지 못했다. 병합 전 `test=SUCCESS` 였다는 기록으로 미루어 걸리지 않았다고 추측한다.
- timeout 은 한 번 잰 시간의 세 배쯤이다. 러너가 느린 날이나 의존성을 새로 받는 시간이 늘면 시간 제한에 걸려 빨강이 될 수 있다(추측이다. 실제로 일어난 일은 없다).
- README 의 끄는 명령(`gh api -X DELETE …`, 규칙을 지움)과 log 의 끄는 명령(`-X PUT … -f enforcement=disabled`, 규칙을 끔. 지우기는 `-X DELETE`)이 다르다. 둘 다 동작할 것으로 보이지만 어느 쪽도 실제로 돌려 보지 않았다.
- 이 초안을 쓰면서 ruleset 일곱의 `GET` 응답은 다시 읽지 않았다. 값은 log 에서 옮겼다. llm 에서 뜻을 확인하지 못했던 `require_extra_approval_for_unattributed_changes` 도 그대로 복사되었을 것으로 보이지만 확인하지 못했다.
- ci-cd 는 `main` 에 PR 검사도 보호도 없는 채다. 흔들리는 테스트(`internal/agent/traffic_health_test.go:164`)는 원래 있던 결함이고 고치지 않았다. Opus 리뷰어는 시험이 `collector.Run` 의 끝을 기다리지 않아 임시 폴더 정리와 cursor 쓰기가 겹친다고 진단했지만, 이 진단은 아직 재현으로 확인되지 않았다.
- llm 에서 넘겨받은 위험은 그대로다.
  - PR 이 자기 워크플로를 바꿔 초록을 만들 수 있다. 사람이 읽어 막는다.
  - 의존성을 러너에서 매번 새로 받아 코드가 그대로인데 검사만 빨강일 수 있다.

### 뺀 것과 다시 더할 조건

- **ci-cd 의 병합과 ruleset**: 흔들리는 테스트를 고치는 따로 작업이 끝나 PR #37 의 검사가 초록이 되면 병합하고, `test` 가 한 번 보고된 뒤 같은 꼴로 켠다(사용자 12-18).
- **버림 PR 을 front · observe · alert · claude · runner 에서 만드는 것**: 테스트 도구의 갈래마다 하나씩만 만들었다(gradle = backend · node = admin · go = ci-cd · python = llm). 다시 더할 조건은 적혀 있지 않다.
- **규칙을 켠 뒤 일부러 PR 을 만들어 병합해 보는 것**: 저장소마다 배포를 한 번 더 돌리지 않으려고 뺐다. 첫 실제 PR 이 나올 때 log 에 적는다(명세 2절).
- **`actions/checkout` 의 판 · sha 고정**: llm 과 같은 `@v4` 로 두었다. 아홉 저장소를 한 번에 올리는 따로 작업으로 남겼다(명세 2절).
- **승인 리뷰 필수 · 관리자에게도 적용 · auto-merge**: 켜지 않는다(명세 1 · 4절). 승인 리뷰는 둘째 계정이나 GitHub App 이 생기면 다시 본다(llm 작업의 기록). 나머지 둘의 다시 더할 조건은 적혀 있지 않다.

### 더 나은 대안

- 없음(log · 명세에 적힌 것 없음).

### 이번 변경의 `단순화:` 주석

- 없음. 일곱 저장소의 `git diff origin/main~1 origin/main` 과 ci-cd 의 `git diff origin/main origin/ci/pr-check` 에 `단순화` 낱말이 없다.

### 다음 후보 (log 의 리뷰 줄에서)

- **`[skip ci]` README 한 줄**: 커밋에 `[skip ci]` 를 쓰면 필수 검사가 보고되지 않아 병합이 막힌다. 아홉 저장소 README 에 한 줄을 더하는 후보다(codex, 우리는 그 표시를 쓰지 않음).
- **병합 큐**: 켜면 워크플로에 `merge_group` 트리거가 필요하다. 지금은 쓰지 않는다(codex 후보).
- **`actions/checkout` 고정**: 판 번호와 sha 를 확인해 아홉 저장소를 함께 올린다(llm ledger E6 · 명세 2절).
- **규칙 아래 첫 실제 PR**: 저장소마다 처음 나오는 실제 PR 에서 `BLOCKED` → `CLEAN` → 병합 → 배포를 보고 log 에 적는다.
- **ci-cd 테스트**: `TestPanicAndStallDoNotStopCyclesOrDeployments` 의 흔들림을 고치는 따로 작업. 끝나면 PR #37 병합과 ruleset 을 켠다.
- **ci-cd README**: PR #37 의 README 는 "ruleset `main 보호`가 걸려 있다"고 적는다. 규칙을 켜기 전에 병합하면 README 가 사실보다 앞선다. 병합과 규칙 켜기를 붙여서 하거나 글을 맞춘다. 이 항목은 이 초안을 쓰며 읽은 파일에서 나온 것이고, log 의 리뷰 줄에서 ci-cd README 에 대해 지금 고친 것은 profile 명령뿐이다.
