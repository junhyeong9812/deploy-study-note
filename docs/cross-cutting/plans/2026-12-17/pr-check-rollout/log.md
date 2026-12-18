# log — PR 검사와 main 보호를 나머지 저장소로 (pr-check-rollout)

> 사용자(12-17): 이어 갈 구현 넷을 고름 — PR 검사 넓히기 → 감시의 빈틈 메우기 → 헬스 확인의 통신 분류 → ⑫ 문제 분석 12-7 이후. 이 폴더는 첫째. 본보기 = `2026-12-13/pr-check-main-protection/`(llm — 워크플로 `pr-check.yml` · ruleset `main 보호`).

## 타임라인

| 시각 | 사건 | 결과 |
|---|---|---|
| 12-17 20:30 | 조사(메인 · 읽기만 — 12-17 오전) → 인터뷰 → 명세 → 합의 → 구현 워커 시작 | 조사: 여덟 저장소 모두 뿌리 `Dockerfile` 에 `test` 단계 · ruleset 0 · PR 워크플로 0 · ci-cd 는 워크플로 0 · 배포 때 명령 `docker build --target test <경로>`(ci-cd `pipeline.go:103` · 경로 기본 `.` — `agent.go:27,81`). 인터뷰의 답: 여덟 모두 · main 보호 함께 켬. 합의: "합의 — auto" → `set-state` spec-approved · mode auto. 워커 PRR-01(Opus): 저장소마다 따로 만든 작업 트리 `prr-<이름>` · 브랜치 `ci/pr-check` · 커밋까지 |
| 12-17 22:44 | PRR-01 회수(메인) → push · PR 여덟 → 검사 결과 → 버림 PR 워커 · 리뷰 둘 시작 | 워커 packet(20:30 ~ 20:33): 저장소마다 커밋 하나 · 두 파일. **메인이 다시 본 것**: 여덟 모두 기준 = `origin/main` · 바뀐 파일 = `pr-check.yml` + `README.md` · 작업 트리 깨끗 · llm 파일과의 차이 = timeout · 주석 · 경로(ci-cd 만 주석 두 줄 — 워커가 알린 "배포 때 서버의 ci_test 와 같은 명령"은 ci-cd 에서 사실이 아니어서 메인의 판정으로 고침 → `ce213f7`) · 커밋 메시지에 AI 표기 없음. push 전 검사 여덟 모두 "확인 필요 0"(읽은 뒤 따로 push). **PR**: backend #77 · front #82 · admin #20 · observe #14 · alert #15 · claude #6 · runner #5(21:21) · ci-cd #37(22:42). **검사 `test`(GitHub 러너)**: backend 통과 6분 28초 · front 3분 · admin 1분 36초 · observe 2분 37초 · alert 4분 19초 · claude 6분 · runner 39초 → 가정 1 · 2 가 일곱 저장소에서 섬(ci-cd 는 도는 중). 워커가 알린 위험: front 의 `.dockerignore` 가 `.env` 를 빼지 않음(서버의 빌드에는 들어갈 수 있고 러너에는 없다 — 테스트가 읽는지 미확인 → 리뷰어에게 넘김). 시작: 버림 PR 워커(backend · admin · ci-cd — `ci/pr-check` 에서 가른 `ci/pr-check-red`) · 리뷰 Opus ∥ codex(medium — 여덟 diff + Dockerfile 을 붙인 글 · 공개 저장소의 내용뿐) |
| 12-17 22:59 | 리뷰 둘 회수 → 종합 → 반영 → 다시 push · 버림 PR 회수 | **codex(medium)**: 반드시 고칠 것 0 · 지적 넷 — `[skip ci]` 커밋이면 필수 검사가 보고되지 않음(후보 — 아홉 저장소 README 에 한 줄 · 우리는 그 표시를 쓰지 않음) · front 의 `.env`(아래) · ruleset 문구는 설정을 확인하라(기각 — llm 과 같은 꼴 · 관리자 우회 `always` 로 켠다) · 병합 큐를 켜면 `merge_group` 이 필요(후보 — 쓰지 않음). **Opus**: 워크플로 · 권한 · 트리거 · 동시성 결함 없음 · 금지영역 위반 없음 · 일곱 저장소 모두 로그에서 테스트가 실제로 돎(front 2,791 · admin 8,779 · claude 408 통과 · JVM 셋은 gradle 이 수를 내지 않아 `:test` 가 수십 초 ~ 수 분 걸린 것으로 갈음) · claude 의 6분은 테스트 자체(단계 342초 — `claude-install` 은 빌드되지 않음) · front 의 `.env` 는 영향 없음으로 판정(테스트가 읽는 파일이 모두 `src/` 아래 · `VITE_` 키 0 — 코드로만) · **지적 1(높음): ci-cd #37 의 검사가 빨강** — `internal/agent/traffic_health_test.go` 의 `TestPanicAndStallDoNotStopCyclesOrDeployments` 가 `TempDir RemoveAll cleanup: … directory not empty`(시험이 `collector.Run` 의 끝을 기다리지 않아 임시 폴더 정리와 cursor 쓰기가 겹친다는 진단 — 원래 있던 결함 · 재현은 러너의 실행 둘) · 지적 2(낮음): ci-cd README 의 새 줄이 profile 없이는 아무것도 올리지 않는 명령을 적음 → **지금 고침** · timeout 을 잰 시간의 세 배쯤으로 → **지금 고침**(명세 2절): backend 20 · alert 15 · observe 10 · claude 20 · front 10 · admin 5 · ci-cd 5 · runner 5. 반영: 저장소마다 새 커밋(backend `c96d7ce` · front `1f7468f` · admin `9e947a7` · observe `b41cb92` · alert `5ce6e00` · ci-cd `69eafdf` · claude `7617496` · runner `c65308b`) · 메인이 범위(두 파일) · 값 · push 전 검사(여덟 모두 0)를 본 뒤 push(22:51). **다시 돈 검사**: front 3분 12초 · admin 1분 14초 · observe 2분 30초 · alert 4분 · runner 42초 통과 · **ci-cd 다시 빨강(같은 테스트 · 같은 글 — 둘에 둘)** → 명세 4절대로 ci-cd 는 멈춤(병합하지 않음 · 규칙을 켜지 않음) · 사용자에게 물음(이 작업에서 그 테스트 하나를 고칠지 · 따로 작업으로 미룰지). **버림 PR(워커 22:44 ~ 22:58 · 메인이 닫힘과 브랜치 삭제를 다시 읽음)**: backend #78 — `1704 tests completed, 1 failed, 1 skipped` · 버림 테스트 하나만 실패 · 6분 37초 / admin #21 — `Tests 1 failed \| 8779 passed (8780)` · 53초 / ci-cd #38 — 버림 테스트 `TestThrowawayRed` 가 `cmd/server` 를 FAIL 로 만듦(go 에서도 실패가 빨강이 됨) + 위의 원래 있던 테스트도 실패 · 셋 다 병합하지 않고 닫음 · 원격 브랜치 0 |
| 12-18 10:09 | 사용자 "진행하자 · ci쪽 테스트는 분리해서 진행하자"(12-18) → 일곱 PR 병합(하나씩 · merge commit) → 배포 → main 보호 | 병합 전: 사이트 200 · 일곱 모두 `MERGEABLE` · `test=SUCCESS` · backend 로그에 인덱싱 줄 없음. **병합 커밋 · `deploy` 실행(모두 success)**: backend #77 `948c07e` · 50196379615 / observe #14 `0cae631` · 50196610670 / alert #15 `583b6f1` · 50196782789 / claude #6 `2095f55` · 50196899144 / runner #5 `6fb74f2` · 50197100202 / front #82 `2cf8de8` · 50197188538 / admin #20 `6956dd6` · 50197955375. **병합 뒤**: 저장소마다 사이트 200 · 두 서버의 컨테이너 일곱이 새 커밋의 이미지로 `healthy`(backend-app-blue · observe-app-green · alert-app-blue · claude-runner · runner-app · front-app-green · admin-app-green) · backend 의 새 컨테이너 ERROR 줄 0. **ruleset `main 보호`**(llm 29685299 의 name · target · enforcement · conditions · rules · bypass_actors 를 그대로 보내고 `GET` 한 것을 여섯 칸 견줌 — 일곱 모두 같음): backend 29864040 · observe 29864138 · alert 29864198 · claude 29864275 · runner 29864288 · front 29864560 · admin 29864698(모두 active). 끄는 법: `gh api -X PUT repos/junhyeong9812/study-note-deploy-system-<이름>/rulesets/<번호> -f enforcement=disabled`(지우기는 `-X DELETE`). **ci-cd**: PR #37 은 열어 둠 · ruleset 없음 — 흔들리는 테스트(`internal/agent/traffic_health_test.go:164`)는 따로 떼어 새 작업으로(사용자). **확인하지 않은 것**: 규칙 아래에서 여는 첫 실제 PR 의 흐름(다음 PR 때 봄) · 각 서비스의 기능(헬스와 사이트 200 만 봄 — 바뀐 것은 워크플로와 README 뿐). |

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
