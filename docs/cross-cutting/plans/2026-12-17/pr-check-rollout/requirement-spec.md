# 요구사항 명세서 — PR 검사와 main 보호를 나머지 저장소로 (pr-check-rollout)

## 0. 요구사항 원문 (인터뷰 기록)

- 사용자(12-17): 이어 갈 구현의 첫째로 "PR 검사 넓히기"를 고름. 본보기는 llm 에서 끝난 `2026-12-13/pr-check-main-protection/`(워크플로 `pr-check.yml` · ruleset `main 보호`).
- 인터뷰의 답(12-17 — `decisions.md`): 범위 = **여덟 모두**(backend · front · admin · observe · alert · ci-cd · claude · runner) · main 보호 = **함께 켬**(llm 과 같은 꼴).
- 조사(12-17 — `log.md`): 여덟 저장소 모두 뿌리의 `Dockerfile` 에 `test` 단계가 있고 ruleset 은 0개 · PR 에서 도는 워크플로는 없다 · ci-cd 에는 워크플로가 하나도 없다 · 배포 때의 테스트 명령은 `docker build --target test <경로>` 이고 경로는 llm 만 `wrapper`, 나머지는 `.`.

## 1. 목표·대상 (필수)

여덟 저장소에서 **`main` 을 향한 PR 을 올리면 배포 때와 같은 테스트가 돌고, 그 검사가 통과한 PR 만 `main` 에 병합된다** — llm 과 같은 꼴로.

- 대상: 저장소마다 `.github/workflows/pr-check.yml`(새 파일 하나) · README 의 몇 줄(PR 검사 · main 보호 · 끄는 법) · 그 저장소의 **GitHub 설정**(ruleset `main 보호` 하나).
- 대상이 아닌 것: `deploy.yml` · 서버의 배포 · ci-cd 의 코드 · 각 저장소의 코드와 테스트 · 승인 리뷰를 GitHub 로 강제하는 일 · auto-merge · ⑫ 12-7 이후(Claude 의 수정 · 승인 단추) · llm(이미 끝남) · 글 저장소 · 문서 저장소.

## 2. 경계·불변식 (필수)

### task 01 — 저장소마다 PR 검사 워크플로

| 불변식 | 확인하는 법 |
|---|---|
| 워크플로는 llm `origin/main` 의 `pr-check.yml` 과 **같은 꼴**이다 — 다른 곳은 테스트 경로(`wrapper` → `.`) · 그 경로를 말하는 주석 · 시간 제한뿐 | 저장소마다 llm 의 파일과 `diff` 해 다른 줄을 센다 |
| job 의 이름은 `test`(필수 검사의 이름) · 종류는 `opened, synchronize, reopened, edited` · `branches: [main]` · `paths` 필터 없음 · `permissions: contents: read` · `pull_request_target` 을 쓰지 않음 · 비밀값을 쓰지 않음 · 같은 PR 의 새 push 가 앞선 실행을 취소 | 파일을 읽어 확인(위 `diff` 가 곧 이것) |
| 명령은 배포 때와 글자로 같다 — `docker build --target test .` | ci-cd `internal/agent/pipeline.go:103` · `agent.go:27,81`(경로의 기본값 `.`)과 대조 |
| 그 PR 자신에서 검사가 돌고 초록이다(GitHub 러너에서 테스트 단계가 통과한다) | PR 여덟의 검사 결과 · 걸린 시간을 적는다 |
| 테스트가 실패하면 검사가 빨강이다 | 테스트 도구의 갈래마다 **버림 PR** 하나씩(gradle = backend · node = admin · go = ci-cd — python 은 llm 에서 봄)에서 빨강을 보고 닫는다(병합하지 않고 브랜치를 지운다) |
| `deploy.yml` 과 배포의 동작은 그대로다 | diff 에 그 파일이 없음 · 병합 뒤 배포가 평소처럼 성공(ci-cd 는 워크플로 배포가 없어 해당 없음) |

- 시간 제한: llm 은 10분. JVM 저장소(backend · observe · alert)는 러너에서 의존성을 새로 받아 오래 걸릴 수 있어 **30분**, 나머지는 **15분**으로 시작하고, PR 자신에서 잰 시간의 세 배쯤이 되게 한 번 고친다.

### task 02 — 저장소마다 `main` 의 보호 (GitHub 설정 — 12-17 인터뷰에서 확인받음)

| 불변식 | 확인하는 법 |
|---|---|
| ruleset 은 llm 의 것(id `29685299`)과 **같은 꼴**이다 — 기본 브랜치 대상 · PR 필수(승인 0) · 필수 검사 `test`(출처 GitHub Actions `integration_id` 15368) · "브랜치가 최신이어야 함" 끔 · 저장소 관리자 우회 `always` | 만든 뒤 `GET` 으로 읽어 llm 의 응답과 칸마다 대조(id · 시각 · 저장소 이름만 다름) |
| **워크플로가 `main` 에 병합돼 검사 `test` 가 한 번 보고된 저장소에만** 규칙을 켠다(검사 이름이 없는 채 켜면 모든 PR 이 막힌다) | 켜기 전에 그 저장소의 병합된 PR 에서 `test=SUCCESS` 를 읽는다 |
| 규칙을 켠 뒤에도 초록인 PR 은 지금처럼 `gh pr merge --merge` 로 병합되고 병합이 배포를 부른다 | 규칙을 켠 뒤 그 저장소의 **다음 실제 PR** 에서 본다(이 작업에서 일부러 만들지 않는다 — 저장소마다 배포를 한 번 더 돌리지 않으려고). 첫 실제 PR 이 나올 때 log 에 적는다 |
| 끄는 것은 저장소마다 명령 한 줄이다 | README 와 log 에 명령을 적는다 |

- 기본으로 정한 것(바꾸기 쉬움):
  - README 의 "main 의 보호" 글은 워크플로와 **같은 PR** 에 넣는다(llm 은 따로 PR 을 냈다 — 여기서는 저장소마다 배포를 한 번만 돌리려고). 그래서 병합 직후부터 규칙을 켤 때까지의 짧은 동안 README 가 규칙보다 앞선다.
  - 규칙 아래에서 빨강인 PR 이 막히는 것과 관리자 우회는 llm 에서처럼 **설정으로만** 확인한다(시도하지 않는다).
  - ci-cd 에는 `deploy.yml` 이 없다 — PR 검사만 더한다.
  - `actions/checkout` 은 llm 과 같은 `@v4`(판과 sha 고정은 후보로 남긴다 — 아홉 저장소를 한 번에 올리는 따로 작업).

## 3. 기준소스 (필수)

- llm `origin/main`(`36e58a4`): `.github/workflows/pr-check.yml`(26줄) · README 의 PR 검사 · main 보호 줄 · ruleset `29685299` 의 `GET` 응답.
- ci-cd `origin/main`: `internal/agent/pipeline.go:103` · `internal/agent/agent.go:27,81` · `.env.example:20,74`.
- 여덟 저장소 `origin/main` 의 `Dockerfile`(test 단계) · `.github/workflows/deploy.yml` · README.
- 앞선 작업의 기록: `2026-12-13/pr-check-main-protection/log.md`(리뷰에서 채택한 넷 — `edited` · PR 이 자기 워크플로를 바꿀 수 있다는 한계 · 의존성 차이 · 출처 고정).

## 4. 금지영역 (필수)

- 승인 리뷰 필수 · 관리자에게도 적용 · auto-merge 를 켜지 않는다.
- `pull_request_target` · 저장소 쓰기 권한 · 비밀값을 PR 검사에 쓰지 않는다.
- `deploy.yml` · 서버 · 각 저장소의 코드와 테스트를 바꾸지 않는다(버림 PR 의 일부러 실패하는 테스트는 병합하지 않는다).
- 검사가 러너에서 떨어지는 저장소의 테스트를 통과하게 고치지 않는다 — 멈추고 알린다(가정 1).
- 병합은 묶음마다 사용자 확인 뒤에만. 배포는 한 번에 하나씩 돈다 — backend 는 색인이 도는 동안 병합하지 않는다.

## 5. 검증 방법 (필수)

- task 01: 저장소마다 llm 파일과의 `diff`(다른 줄 = 경로 · 주석 · 시간 제한) · PR 자신의 초록과 걸린 시간 · 버림 PR 셋의 빨강 · 병합 뒤 배포 성공(일곱) · 사이트 200.
- task 02: 저장소마다 켜기 전 `test=SUCCESS` · 만든 뒤 `GET` 응답을 llm 의 것과 칸마다 대조 · 끄는 명령을 log 에.
- 반증: 러너에서만 떨어지는 테스트(가정 1) · 검사가 시간 제한에 걸리는 저장소 · `deploy.yml` 이 PR 에서 돌지 않는지(트리거가 `push: main` 뿐인지 읽음) · 규칙을 켠 뒤 문서 저장소 · 글 저장소의 흐름에 영향이 없는지(대상이 아님을 `GET` 으로 확인).
- 되돌리기: 저장소마다 ruleset 을 끄는 명령 한 줄 → 워크플로를 지우는 PR(이 차례로).

## 6. stakes (필수)

| task | stakes | 까닭 |
|---|---|---|
| 01 워크플로 | 낮음 ~ 중간 | llm 에서 리뷰를 거친 파일을 경로만 바꿔 옮긴다 · 배포 경로를 건드리지 않는다 — 다만 그 검사가 병합의 관문이 된다 |
| 02 main 의 보호 | 중간 | 저장소 밖의 설정 여덟 · 잘못 걸면 그 저장소의 병합이 막힌다 — 명령 한 줄로 되돌린다 |

- 리뷰: **듀얼 1패스(Opus ∥ codex) 한 번** — 여덟 diff 를 한 묶음으로(파일이 llm 의 것과 같은 꼴인지 · 저장소마다 다른 Dockerfile 의 test 단계가 러너에서 바깥 의존 · 비밀값을 필요로 하지 않는지 · README 의 글이 사실과 맞는지) + 반영 뒤 재점검 1회.
- 테스트 설계: 코드가 없다 — 2절의 확인 표가 검증이다.

## 7. 자율성 (모드 — stakes와 별개 축)

**auto** — 브랜치의 커밋 · push · PR 생성 · 버림 PR 을 만들고 닫는 것까지. 병합은 묶음마다 확인 뒤. ruleset 을 켜는 것은 12-17 인터뷰의 답("함께 켬")으로 확인받았다 — 2절 task 02 의 조건(워크플로 병합 · `test` 보고)이 선 저장소마다 켜고 결과를 알린다.

## 8. load-bearing 가정 (1~2개)

1. GitHub 가 주는 러너(`ubuntu-latest`)에서 여덟 저장소의 `docker build --target test .` 가 서버에서와 같이 통과한다(바깥 서비스 · 비밀값 · 서버에만 있는 캐시에 기대지 않는다) — PR 자신이 실증이다. 떨어지는 저장소가 있으면 그 저장소는 멈추고 무엇이 다른지 알린다(나머지는 계속).
2. JVM 저장소의 테스트가 러너에서 30분 안에 끝난다 — backend 의 PR 을 가장 먼저 올려 잰다.

## 9. task 분해

01(워크플로 + README → PR 여덟 → 초록 · 버림 PR 셋의 빨강 → 리뷰 → **병합 확인** → 하나씩 병합 · 배포) → 02(병합된 저장소마다 `test` 보고 확인 → ruleset 켬 → `GET` 대조) → 마감(NEXT: 첫 실제 PR 의 관찰 · `actions/checkout` 고정).

### 분기의 답

| 분기 | 답 | 받은 시각 |
|------|----|-----------|
| 범위 | 여덟 모두 | 12-17 |
| main 보호 | 함께 켬(llm 과 같은 꼴) | 12-17 |

---

## 승인 상태

- [x] 필수 6칸 전부 기입 (빈 칸 없음)
- [ ] 사용자 합의 → SPEC=1 (훅 기록 — Claude 직접 편집 금지)
- [ ] 자율성 선택 → MODE 기록
