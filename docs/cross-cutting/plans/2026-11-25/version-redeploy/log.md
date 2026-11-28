# log — ⑥ 버전 목록 + 재배포

> **시각의 정정(2026-11-27 09:30 KST — `date` 로 확인)**: 이 log 의 `시각` 칸은 메인이 시계를 확인하지 않고 어림으로 이어 적어 **실제보다 앞서 있다**(이 묶음의 log 들은 마지막 줄이 "11-30"까지 가 있었으나 실제는 11-27 아침이다 · 완료 요약을 쓰던 워커가 커밋의 시각과 대조해 찾았다). **차례는 맞다.** 실제 시각은 그 줄에 적힌 커밋의 시각(`git log`)으로 본다. 명세의 절 제목에 적힌 날짜(11-28 ~ 11-30)도 같다. 이 정정 뒤의 줄부터는 `date` 로 확인한 시각을 적는다.

설계: `../version-redeploy-design/{findings,design,interview-questions}.md`

| 시각 | 사건 | 결과 |
|---|---|---|
| 11-25 13:5x | 사용자 "질문들 전부 처리해서 구현시작하자" → 선택 질문 다섯 | 범위: 목록 + 확인을 거친 재배포 · 고를 수 있는 버전: 배포에 성공한 적 있는 것만 · "누가": 배포 이력에 칸 하나(master) · 데이터 꼴: 커밋 목록을 보이고 사람이 판단 · 알림: 접수 때 한 건 · 비밀번호 재확인: 묻는다(앞선 결정 "위험한 동작에만 재확인") · 명세 합의 방식: "방금 답한 내용으로 명세 확정, 전부 자율 실행" |
| 11-25 14:0x | 6-1(admin) · 6-2(ci-cd) 테스트 워커 시작 → 6-1 테스트(Opus 283k) 회수 → 커밋 `6ea19ce` → 6-1 구현 워커(다른 Opus) 시작 | 브랜치 `feat/version-redeploy`(admin · ci-cd, 병합 뒤의 main 에서) · 6-1 테스트 회수(메인 재실행): 2,872 중 실패 99(전부 새 계약 — 워커 보고와 일치) · tsc 통과 · 워커: 참조 사본 2,872 초록 + 고장 내기 14건 잡힘 · **확인된 사실: 배포 이력 조회에 커밋 제목이 없다(마스터가 저장하지 않음)** → 제목은 배포 상세가 이미 쓰는 git 조회 중계에서 많아야 두 번, 못 얻으면 "제목 없음"(메인 수용 — 한계: 서버의 얕은 이력 50 · 범위 100커밋 · 옛 커밋을 다시 올린 경우) · 기존 배포 이력 화면은 모르는 칸을 받아들인다(6-2 의 새 칸에 깨지지 않음 — 테스트로 고정) · 공용 파일: 인증 경계 테스트 한 줄 · `screen-data-imports.test.ts` 두 곳(⑬ T3 과 병합 때 겹칠 수 있음) · 후보: 기존 `protected-routes.test.ts` 의 "유효한 세션" 사례가 어떤 오류에도 통과함(이번 변경이 기대는 테스트 아님) |
| 11-25 14:2x | 6-2 테스트(Opus 182k) 회수 → 커밋 `c1f9e19`(ci-cd) → 6-2 구현 워커(다른 Opus) 시작 · 6-1 구현(Opus 192k) 회수 → 커밋 `4dd6401`(admin) → 6-3 테스트(6-1 의 테스트 워커 재개) 시작 | 6-2 테스트 회수(메인 재실행): 최상위 통과 246 · 실패 20 · 건너뜀 0 · vet 깨끗 — 보고와 일치 · 특성 테스트 다섯(지금의 접수 · 재접수 · 거절 응답을 글자까지)은 지금 초록 · 계약: 허용 `^[A-Za-z0-9._@:-]{1,128}$` · 조회 응답 셋의 각 줄 맨 끝에 `requested_by` · 칸은 `ALTER TABLE … ADD COLUMN` 으로 · 접수 알림 `kind deploy_requested` · `key deploy-requested:<request_id>` · 알아 둘 것: 어드민 계정 이름에 허용 밖 글자가 있으면 접수가 거절됨(6-4 에서 안내) · `requested_by` 는 비밀값을 가진 쪽이 스스로 적는 값(증명 아님) · 6-1 구현 회수(메인 재실행): 2,872 통과 · tsc 통과 · 변경 8파일(+313/−32) 테스트 파일 0 · 고장 내기 재실행 1건(실패한 배포의 커밋을 목록에 넣음 → 9건 실패) 되돌림 확인 · 워커: 도커 빌드(묶음 검사) 통과 · 고장 내기 8건 · 공용 파일: `admin-screens.ts` 두 줄 · `DeployHistoryScreen.tsx` 두 줄 |
| 11-25 14:5x | 6-2 구현(Opus 150k) 회수 → 커밋 `e78699a` → **리뷰 루프 1**(Opus 148k ∥ codex) 종합 · 6-3 테스트(366k 누적) 회수 → 커밋 `cf33ac4` → 6-3 구현(6-1 의 구현 워커 재개) 시작 | 6-2 구현 회수(메인 재실행): 최상위 266 통과 · 0 실패 · 0 건너뜀 · vet 깨끗 · 변경 3파일(+64/−9) 테스트 파일 0 · 고장 내기 재실행 1건(GitHub 접수에도 알림 → 4건 실패) 되돌림 확인 · 워커: race 5회 · 도커 빌드 통과 · 옛 DB 스모크(main 의 코드로 만든 파일에 새 코드 → 칸 더해짐 · 옛 줄 `github` · 알림 한 건) · **되돌리기 확인: 칸이 더해진 DB 에 옛 코드가 뜨고 접수됨 — 단 옛 코드는 `requested_by` 를 조용히 무시** · 리뷰: **병합을 막을 결함 0** — codex 4(코드만) · Opus 3(낮음 — 둘 실행 재현) + 질문 5 · 재현된 것: 마스터 둘이 동시에 뜨면 늦은 쪽이 기동 실패(10/10 — 다시 뜨면 회복) · `admin:@everyone` 이 알림 제목에 실림 · 판정: 지금 고친다 3 · 기각 3 · 후보 3 → 명세 §10 · 6-3 테스트 회수(메인 재실행): 3,021 중 실패 109(전부 새 계약) · tsc 통과 · 워커: 참조 사본 3,021 초록 + 고장 내기 18건 · 6-1 의 기존 테스트는 고친 줄 없음 |
| 11-25 15:1x | 6-3 구현(6-1 의 구현 워커 재개 265k 누적) 회수 → 커밋 `c33e1c0` → 6-4(접수 — 높음) 테스트 워커 시작 · 6-2 리뷰 반영 테스트 워커 진행 중 | 6-3 구현 회수(메인 재실행): 3,021 통과 · tsc 통과 · 변경 7파일(+331/−34) 테스트 파일 0 · 고장 내기 재실행 1건(되돌리기와 앞으로를 뒤바꿈 → 11건 실패) 되돌림 확인 · 워커: 도커 빌드(묶음 검사) 통과 · 고장 내기 9건 · 방향 판정: `(고른 → 지금)` 을 먼저, `not_ancestor` 일 때만 반대쪽 · 뺀 것: 얕은 경계에서 반대쪽을 묻지 않음 · 앞으로 올릴 때의 데이터 꼴 안내 · 미리보기에서 볼 수 있는 것: 되돌리기 · 같은 버전 · 진행 중 / 없는 것: 앞으로 · 갈라진 이력 · 100개 상한 |
| 11-25 16:2x | 6-2 리뷰 반영: 테스트(213k 누적) 회수 → 커밋 `7471c11` → 구현(172k 누적) 회수 → 커밋 `2f2c3c9` → **리뷰 루프 2**(Opus 174k 누적 ∥ codex) → **6-2 리뷰 닫음** · 6-4 테스트(512k 누적) 회수 → 공용 검사 한 곳을 테스트 워커에게 | 반영 테스트 회수(메인 재실행): 통과 265 · 실패 2(새 계약 둘) · 구현 회수(메인 재실행): 267 통과 · 0 실패 · 0 건너뜀 · vet 깨끗 · 변경 3파일(+20/−8) · 고장 내기 재실행 1건(경합 때 다시 보지 않음 → 새 경합 테스트 실패) 되돌림 확인 · 워커: 실제 바이너리 둘을 옛 DB 에 동시에 — 10라운드 실패 0(고치기 전 판은 10/10 실패) · 고장 내기 넷 가운데 "다시 보기 자체가 실패해도 뜸"은 테스트가 못 잡음(그 갈래를 만들 길이 없음 — 코드는 기동 실패를 돌려줌: 리뷰어가 코드로 확인) · 루프 2: **새 결함 0** — codex 1(이름만 같고 꼴이 다른 칸) · Opus 0 + 질문 1(같은 것 — 실행 재현, 이번 변경 밖 · 손으로 칸을 더했을 때만) → 후보, 명세 §11 · 6-4 테스트 회수(메인 재실행): 3,158 중 실패 131(전부 새 계약) · tsc 통과 · 워커: 참조 사본 3,158 초록 + 고장 내기 22건 · **확인된 사실: 어드민에 스크립트 없는 POST 폼이 지금 하나도 없다 — 폼의 POST 가 `Origin` 을 싣는다는 가정을 받쳐 주는 기존 근거가 없음** · 세션은 계정을 싣지 않음 · 메인이 정한 것 → 명세 §12 |
| 11-25 17:0x | 6-4 구현 회수 → 커밋 `337d7c7` → 어드민 쪽 리뷰 루프 1(Opus ∥ codex — 범위 `018e8a6..337d7c7`: 6-1 · 6-3 · 6-4) | 메인 재실행: vitest 82파일 3,167 통과 · 건너뜀 0 · tsc 0 · `src/features/auth` 변경 0 · 고장 내기(출처 검사를 뺌) → 6건 실패 · 확인하지 못한 것: 실제 브라우저의 스크립트 없는 폼 POST 가 `Origin` 을 싣는가(사용자가 미리보기에서 확인) |
| 11-25 17:5x | 어드민 쪽 리뷰 루프 1 종합 → 명세 §13 → 테스트 워커 | Opus(실행: 빌드한 서버 + 가짜 서버 셋) F1~F4 · codex 2건 · **둘이 함께 짚은 것**: 보낸 뒤 끊긴 연결을 "접수되지 않았습니다"로 단정(가짜 마스터가 기록 뒤 소켓을 끊음 → 502 · 같은 확인 값 재전송에 duplicate — 실행 재현) → 지금 고침 여섯(§13) · 기각 셋 · Opus 확인: 비밀값 · 세션 토큰의 노출 0 · 끝난 배포에도 마스터는 duplicate · 공용 검사는 약해지지 않음(고장 3건 잡힘) |
| 11-25 18:2x | 리뷰 반영 테스트 회수 → 커밋 `147ad00` → 구현 워커(다른 Opus) | 메인 재실행: 83파일 · 3,220 중 실패 21(전부 §13 의 새 계약 — 클라이언트 9 · route 12) · 건너뜀 0 · main 코드 변경은 `export` 두 낱말 · 워커: 참조 사본 3,220 통과 · 고장 내기 10건 잡힘 · undici 의 실제 오류 꼴을 Node 20 에서 확인 |
| 11-25 18:4x | 리뷰 반영 구현 회수 → 커밋 `d7a3b09` → 리뷰 루프 2 | 메인 재실행: 83파일 · 3,220 통과 · 실패 0 · 건너뜀 0 · tsc 0 · diff 범위 = 접수 클라이언트 · 접수 서버 · README · 고장 내기(content-type 을 접두 일치로) → 3건 실패 · 원복 · 워커의 고장 내기 8건 중 **2건은 어느 테스트도 못 잡음**(cause 가 평범한 객체인 경우 · 기한이 끊었는데 연결 실패 코드가 실린 경우 — 둘 다 "모름" 쪽으로 닫는 방어 줄, 루프 2 에서 테스트를 더할지 판정) · 그대로 둔 것: 로그인 본문의 같은 접두 일치(`application/json` — auth 범위) |
| 11-25 19:2x | 어드민 쪽 리뷰 루프 2(Opus 실행 ∥ codex — 반영분만) → **새 결함 0 · 리뷰 닫음** | Opus: 실제 undici 로 갈래 여섯 실측(거부 · DNS 실패 → 접수되지 않음 / 보낸 뒤 끊김 · 본문 끊김 · 블랙홀 → 모름) · 띄워 확인: 기록 뒤 소켓 끊기 → 504 + 다시 보내기 폼 → 다시 보내면 303 `duplicate`(같은 번호) · 접수 한 번의 바깥 호출 3(git 0) — 최악 약 20초 · 기각: codex "다시 보내기 폼이 5분 뒤 410"(루프 1 과 같은 기존 동작 · 504 문구가 이력에서 먼저 확인하라고 안내 — 후보) · 살아남은 고장 내기 2건의 테스트(실측상 생길 수 없는 꼴 — 방어 줄) · 참고: 연결 기한 코드는 신호 기한과 같은 10초라 대개 "모름"으로 간다(닫힌 쪽) · 남은 것: 미리보기에서 사용자의 브라우저 확인(Origin) → PR(ci-cd 먼저, 그다음 admin) → 6-5 |
| 11-25 19:5x | 사용자 지시: "우선 전체 다 진행하고 한번에 배포해놓고 QA진행하도록 하자. 그리고 지금과 같이 확인해야되는 체크포인트는 QA문서형태로 작성하고" | 화면 확인을 기다리지 않고 다음 조각으로 간다(메인의 이해 — 단계별 화면 확인은 이 묶음에서는 QA 로 모은다) · 점검 항목은 `../qa-checklist.md` 에 더한다 · push · PR · 병합 · 서버 조작은 전체가 끝난 뒤 묶어 확인을 받는다 |
| 11-27 11:33 | 사용자: "4번 7진행하고, 방문기록 5번 진행 … 6번도 금방 마무리 되겠구나." + 선택 "push + PR, 병합도 맡김" → push · PR · 병합 | 올리기 전 확인: main 바로 위 · 파일 범위가 말한 것과 같음 · 커밋 메시지에 금지 표기 0 · ci-cd **PR #28 병합**(11:31 — `2f2c3c9`) · admin **PR #2 열림**(병합 가능 · 본문의 설정 절을 한 번 고침: 새 설정값이 있다고 틀리게 적었다 → "없다") · **admin #2 는 아직 병합하지 않음**: 병합하면 어드민이 곧 배포되는데 ci-cd 저장소에는 병합으로 도는 배포가 없다(워크플로 없음) — 마스터가 서버에서 새 판으로 바뀐 뒤에 병합한다(6-5 · 사용자) |

## 리뷰 ledger

### 6-2 (마스터의 requested_by — stakes 높음)

| 회차 | 리뷰한 SHA | 리뷰어 | 판정 요지 | 반영 |
|---|---|---|---|---|
| 1 | `e78699a` | Opus ∥ codex | 병합을 막을 결함 0 · 지금 고친다 3(동시 기동 — 실행 재현 10/10 · `@` 가 알림 제목에 · 거절 코드 하나로) · 기각 3 · 후보 3 → §10 | 테스트 `7471c11` · 구현 `2f2c3c9` |
| 2 | `2f2c3c9` | Opus ∥ codex | 새 결함 0 · 후보 1(이름만 같고 꼴이 다른 칸 — 이번 변경 밖) → §11 | — |

남긴 것(알고 남김 — §10 · §11): `requested_by` 는 증명이 아니다(`github` 를 적으면 접수 알림이 가지 않는다) · 접수 직후 마스터가 죽으면 알림이 빠진다 · 마스터를 옛 판으로 되돌리면 어드민의 접수가 조용히 `github` 로 기록된다(서버 절차에) · 알림 서버가 Discord 로 보낼 때 멘션을 끄지 않는다(알림 서버의 별도 작업) · 손으로 더한 꼴이 다른 칸. 회차별 종합표: 스크래치 `review-redeploy62-{1,2}/`(세션 한정).
| 어드민 1 | 6-1 · 6-3 · 6-4 (`018e8a6..337d7c7`) | Opus ∥ codex | 접수 갈래(중간 — 실행 재현) · 차례의 서술(낮음) · 재확인의 git 조회(낮음) · 이스케이프 테스트 빈 곳(낮음) · content-type 접두 일치(낮음) · 돌려받은 요청 번호 꼴(참고) | 지금 고침 6 · 기각 3 |
| 어드민 2 | 반영분(`337d7c7..d7a3b09`) | Opus ∥ codex | 새 결함 0 · codex: 다시 보내기 폼의 5분 만료(기존 동작 — 후보) · 방어 줄의 테스트(기각) | 닫음 |

## 생략한 검증

## 진행 중 결정

## 완료 요약

(2026-11-27 09:3x 작성 — 조사 · 작성은 Opus 워커 · 스니펫은 `git show` 의 출력에서 복사 · 메인이 병합 커밋과 빠진 커밋 하나를 git 으로 교차 확인)

**무엇이 됐나**: 어드민의 "버전 목록" 화면(`/deploys/versions`)에서 서비스마다 지금 떠 있는 버전과 배포에 성공한 적 있는 버전들을 최신순으로 볼 수 있다. 커밋 제목은 얻을 수 있는 만큼 붙는다. 버전 하나를 고르면 확인 화면(`/deploys/redeploy`)이 보인다. 확인 화면은 지금 → 고른 버전, 방향(되돌리기 · 앞으로 · 같은 버전), 그 사이 커밋을 보이고 아무것도 바꾸지 않는다. 그 화면의 폼에 비밀번호를 다시 넣어 내면 차례대로 검사한다(출처 · 세션 · 속도 제한 · 확인 값 · 로그인과 같은 잠금 판정 · 성공 이력 재확인). 검사를 통과해야 배포 마스터에 한 번 접수되고 배포 이력의 그 배포로 넘어간다. 보낸 뒤 답을 못 받으면 "접수됐는지 확인하지 못했습니다"(504)와 같은 접수 번호로 다시 보내는 폼이 나온다. 두 번 배포되지 않는다.

배포 마스터(ci-cd)는 접수 본문의 `requested_by`(선택 — 없으면 `github`)를 이력에 남기고 조회 응답 셋에 싣는다. `github` 가 아닌 접수는 알림 서버에 "배포 접수" 한 건을 보낸다. 기존 GitHub 워크플로의 접수는 그대로 통한다. 옛 이력 파일에는 뜰 때 칸을 한 번 더한다.

- admin `study-note-deploy-system-admin` · `feat/version-redeploy`: 기준 `018e8a6`(main) → `d7a3b09`, 커밋 8개(테스트 4 · 구현 4), 37 파일 +4939 −6.
- ci-cd `study-note-deploy-system-ci-cd` · `feat/version-redeploy`: 기준 `5314245`(main) → `2f2c3c9`, 커밋 4개(테스트 2 · 구현 2), 6 파일 +1029 −10.
- 두 브랜치 모두 원격에 없다(`git branch -r` 에 없음). admin 의 `preview/admin-combined` 브랜치가 이 브랜치를 담고 있다(`git branch --contains d7a3b09`).

### 1. 핵심 diff

**마스터의 접수 — `requested_by` 검사 · 기록 · 사람이 일으킨 접수의 알림** (before = `5314245`, after = `2f2c3c9` — 둘 다 ci-cd `internal/master/master.go` 에서 복사)

before (`5314245` master.go:118-122 · :153-163):
```go
	if !shared.ValidCommitSha(deploy.CommitSha) { // 접수 전에 거절 — 로그 주입·비정상 202 차단
		shared.WriteFail(writer, http.StatusUnprocessableEntity, "invalid_sha", "")
		return
	}
	agentURL, allowed := master.agents[deploy.Service]
```
```go
	deployment := Deployment{RequestID: requestID, Service: deploy.Service, CommitSha: deploy.CommitSha,
		State: StateAccepted, AcceptedAt: now()}
	if err := master.store.Insert(deployment); err != nil { // 기록 못 하는 배포는 받지 않는다
		master.logger.Log(requestID, "deploy rejected: store write "+err.Error(), "error")
		shared.WriteFail(writer, http.StatusInternalServerError, StageStore, "")
		return
	}
	master.inFlight[deploy.Service] = true
	master.logger.Log(requestID, fmt.Sprintf("deploy accepted %s sha=%s", deploy.Service, deploy.CommitSha), "info")

	go master.advance(deployment, agentURL) // 접수 즉시 202 — 결과는 GET /deploys/{request_id}
```

after (`2f2c3c9` master.go:44-48 · :127-139 · :170-187):
```go
const requestedByGithub = "github"

// 이력·알림에 그대로 실리는 값이라 닫힌 글자 집합만 받는다(줄바꿈·제어 문자·공백·ASCII 밖 글자 차단). 128바이트까지.
// '@' 도 받지 않는다 — 값이 알림 제목에 실리고 알림 서버가 메신저로 그대로 보내므로 @everyone 같은 전체 호출이 될 수 있다.
var validRequestedBy = regexp.MustCompile(`^[A-Za-z0-9._:-]{1,128}$`)
```
```go
	if !shared.ValidCommitSha(deploy.CommitSha) { // 접수 전에 거절 — 로그 주입·비정상 202 차단
		shared.WriteFail(writer, http.StatusUnprocessableEntity, "invalid_sha", "")
		return
	}
	requestedBy := deploy.RequestedBy
	if requestedBy == "" {
		requestedBy = requestedByGithub
	}
	if !validRequestedBy.MatchString(requestedBy) { // 접수 전에 거절 — 이력·알림에 남지 않는다
		shared.WriteFail(writer, http.StatusUnprocessableEntity, "invalid_requested_by", "")
		return
	}
	agentURL, allowed := master.agents[deploy.Service]
```
```go
	deployment := Deployment{RequestID: requestID, Service: deploy.Service, CommitSha: deploy.CommitSha,
		State: StateAccepted, AcceptedAt: now(), RequestedBy: requestedBy}
	if err := master.store.Insert(deployment); err != nil { // 기록 못 하는 배포는 받지 않는다
		master.logger.Log(requestID, "deploy rejected: store write "+err.Error(), "error")
		shared.WriteFail(writer, http.StatusInternalServerError, StageStore, "")
		return
	}
	master.inFlight[deploy.Service] = true
	master.logger.Log(requestID, fmt.Sprintf("deploy accepted %s sha=%s", deploy.Service, deploy.CommitSha), "info")
	if requestedBy != requestedByGithub {
		// 사람이 일으킨 배포는 접수 때 알린다(새로 기록된 건만 — 재접수·거절은 여기에 오지 않는다).
		// Send 는 따로 돌아 접수 응답을 기다리게 하지 않고, 실패해도 로그만 남긴다.
		master.alerts.Send(requestID, "deploy_requested", "info", "deploy-requested:"+requestID,
			fmt.Sprintf("배포 접수 %s — %s", deploy.Service, requestedBy),
			fmt.Sprintf("커밋 %s", deploy.CommitSha))
	}

	go master.advance(deployment, agentURL) // 접수 즉시 202 — 결과는 GET /deploys/{request_id}
```

**옛 이력 파일에 칸을 더하기 — 두 마스터가 함께 떠도 뜬다** (before = `5314245` store.go:71-73, after = `2f2c3c9` store.go:74-79 · :87-111 — ci-cd `internal/master/store.go` 에서 복사)

before:
```go
		cd_ms        INTEGER NOT NULL DEFAULT 0
	);
	CREATE INDEX IF NOT EXISTS deployments_service_accepted ON deployments(service, accepted_at);`)
```

after:
```go
		requested_by TEXT NOT NULL DEFAULT 'github'
	);
	CREATE INDEX IF NOT EXISTS deployments_service_accepted ON deployments(service, accepted_at);`)
	if err == nil {
		err = addRequestedByColumn(database)
	}
```
```go
// addRequestedByColumn — requested_by 이전에 만든 이력 파일에 칸을 한 번 더한다(있으면 건너뜀). 옛 줄은 기본값 github 로 읽힌다.
// 더하지 못하면 뜨지 않는다 — 칸 없는 표로 뜨면 모든 접수의 기록이 실패한다.
func addRequestedByColumn(database *sql.DB) error {
	present, err := hasRequestedByColumn(database)
	if err != nil {
		return fmt.Errorf("requested_by 칸 확인 실패: %w", err)
	}
	if present {
		return nil
	}
	if _, alterErr := database.Exec(`ALTER TABLE deployments ADD COLUMN requested_by TEXT NOT NULL DEFAULT 'github'`); alterErr != nil {
		// 두 master 가 함께 떠 다른 쪽이 방금 칸을 더했을 수 있다 — 칸이 있으면 정상이다. 오류 글로 갈래를 나누지 않는다.
		if presentAfterFailure, recheckErr := hasRequestedByColumn(database); recheckErr == nil && presentAfterFailure {
			return nil
		}
		return fmt.Errorf("requested_by 칸 더하기 실패: %w", alterErr)
	}
	return nil
}

func hasRequestedByColumn(database *sql.DB) (bool, error) {
	var columns int
	err := database.QueryRow(`SELECT count(*) FROM pragma_table_info('deployments') WHERE name = 'requested_by'`).Scan(&columns)
	return columns > 0, err
}
```

**어드민의 접수 — 검사의 차례, 확인 값이 틀리면 비밀번호를 보지 않는다** (새 파일 — after 만. `d7a3b09` admin `src/features/deploy-redeploy/server/redeploy-accept.ts` 에서 복사. 1-10행 설명과 230-237행을 옮겼고, 그 사이의 본문 읽기 · HTML · 다른 단계는 덜어냈다)

redeploy-accept.ts:1-10:
```ts
/** 재배포 접수의 서버 쪽 진입(POST /api/deploys/redeploy) — 어드민에서 운영을 바꾸는 유일한 경로.
 * route 안의 순서(앞 단계가 거절하면 뒤 단계의 호출이 없다 — 배포된 서버에서는 세션이 없으면 middleware 가 이보다 먼저 401):
 *   출처(로그인과 같은 isAllowedOrigin — 403 JSON) → 세션(requireApiSession — 401 JSON) → 속도 제한(계정당 60초에 5번 — 세션을 통과한 POST 마다)
 *   → 입력의 꼴(urlencoded · 4KB · 칸마다 하나) → 계정 이름(requested_by 로 쓸 수 있는가) → 확인 값(서명 · 5분)
 *   → 비밀번호(로그인 흐름 — 잠금 판정 · 시도 기록 · 관측 서버 장애 때의 임시 제한이 로그인과 같다. 세션 쿠키는 놓지 않는다)
 *   → 이력 재확인(그 서비스의 성공한 버전인가 — 배포 이력만 읽는다, git 조회 없음) → master 접수 한 번(다시 보내지 않는다).
 * 확인 값이 틀리면 비밀번호를 확인하지 않는다 — 잠금 횟수가 늘지 않는다.
 * 응답: 접수됨(새 · duplicate) 303 → 배포 이력의 그 배포 상세 / 그 밖의 실패는 HTML(no-store — 스크립트 없음).
 * 접수 여부를 모르면(10초 기한 · 보낸 뒤 끊김 등) 504 와 같은 확인 값의 다시 보내기 폼 — 새 요청 ID 를 만들지 않는다(master 의 멱등 접수가 같은 배포로 답한다).
 * 로그: 접수 한 건에 한 줄 `redeploy:<결과> service=… commit=<7자> account=…` — 비밀번호 · 확인 값 · 비밀값 · 해시는 로그 · 응답 · 주소 어디에도 없다. */
```

redeploy-accept.ts:230-237:
```ts
  // 6 확인 값 — 틀리면 비밀번호를 확인하지 않는다
  const check = verifyRedeployConfirmation(form.confirmation, sessionSigningKey(),
    { service: form.query.service, commitSha: form.query.commitSha, account: config.adminUser }, Date.now());
  if (!check.ok) {
    logOutcome(subject, `confirmation_${check.reason}`);
    if (check.reason === "expired") return failurePage(410, "확인 화면을 다시 열어 주세요", "확인 화면은 연 뒤 5분 동안만 쓸 수 있습니다.", form.query);
    return failurePage(400, "확인 값이 맞지 않습니다", "확인 화면에서 고른 서비스 · 커밋과 다르거나 값이 바뀌었습니다. 확인 화면을 다시 열어 주세요.", form.query);
  }
```

확인 값의 꼴과 서명(`rc1.<요청 ID>.<만든 시각>.<서명>`)은 `d7a3b09` `src/features/deploy-redeploy/lib/redeploy-confirmation.ts:1-6` · `:44-50` · `:60-76` 에 있다. 용도 줄이 서명에 들어 있어 세션 토큰과 바꿔 끼울 수 없다.

**리뷰가 잡은 것 — 보낸 뒤 끊긴 접수를 "접수되지 않음"으로 단정하던 갈래** (before = `337d7c7`, after = `d7a3b09` — 둘 다 admin `src/features/deploy-redeploy/lib/redeploy-accept-client.ts` 에서 복사)

before (`337d7c7` :52-56 · :103-112):
```ts
/** 기한이 끊은 실패인가 — 요청이 이미 나갔을 수 있다(접수 여부 모름). */
function isAbort(error: unknown, signal: AbortSignal): boolean {
  if (signal.aborted) return true;
  return error instanceof Error && (error.name === "AbortError" || error.name === "TimeoutError");
}
```
```ts
      } catch (error) {
        return isAbort(error, signal) ? { kind: "unknown" } : { kind: "not_accepted" };
      }
      let json: unknown = null;
      try {
        json = await readJson(response);
      } catch {
        // 상태는 받았다(master 가 답했다) — 본문 없이 상태로 가른다
      }
      return resultForStatus(response.status, json, request.requestId);
```

after (`d7a3b09` :54-62 · :110-120):
```ts
/** 연결을 맺지 못한 쪽의 code(Node fetch — undici 가 TypeError 의 cause 에 싣는다). 이 밖은 요청이 나갔을 수 있다. */
const CONNECT_FAILURE_CODES: readonly string[] = ["ECONNREFUSED", "ENOTFOUND", "EHOSTUNREACH", "ENETUNREACH", "UND_ERR_CONNECT_TIMEOUT"];

/** 요청이 나가지 않았다고 말할 수 있는 실패인가 — 기한이 끊었으면 아니다. */
function isConnectFailure(error: unknown, signal: AbortSignal): boolean {
  if (signal.aborted || !(error instanceof Error) || !(error.cause instanceof Error)) return false;
  const code = (error.cause as Error & { code?: unknown }).code;
  return typeof code === "string" && CONNECT_FAILURE_CODES.includes(code);
}
```
```ts
      } catch (error) {
        return isConnectFailure(error, signal) ? { kind: "not_accepted" } : { kind: "unknown" };
      }
      let json: unknown = null;
      try {
        json = await readJson(response);
      } catch {
        // 상태는 받았다. 2xx · 409 는 본문이 있어야 가를 수 있어 모름, 그 밖의 4xx · 5xx 는 상태로 이미 접수되지 않음이다
        if ((response.status >= 200 && response.status < 300) || response.status === 409) return { kind: "unknown" };
      }
      return resultForStatus(response.status, json, request.requestId);
```

이 밖의 admin 변경:
- 버전 목록 조립 — `src/features/deploy-versions/lib/deploy-versions-view.ts`. 성공한 배포의 커밋만 넣고, 커밋 제목은 git 조회를 많아야 두 번 부른다.
- 확인 화면 — `deploy-redeploy/server/redeploy-preview.ts` · `ui/RedeployPreviewScreen.tsx`
- 홈 메뉴의 "버전 목록" 한 줄 — `admin-screens.ts`
- 배포 이력 화면의 링크 한 줄 — `DeployHistoryScreen.tsx`
- README "재배포 접수" 절 — 올리는 순서 포함

ci-cd 는 README 에 "누가 일으켰나 — `requested_by`" 절과 알림 한 줄을 더했다.

### 2. 조각과 커밋

| 명세 task | 결과 | 저장소 · 브랜치 | 커밋(git 으로 확인) | 리뷰가 닫힌 근거 |
|---|---|---|---|---|
| 6-1 (중간) | 버전 목록 화면 | admin · `feat/version-redeploy` | `6ea19ce`(테스트) · `4dd6401`(구현) | 어드민 쪽 리뷰 루프 2 "새 결함 0 · 리뷰 닫음"(log 17행 · ledger 31행 — 6-1 · 6-3 · 6-4 를 함께 리뷰) |
| 6-2 (높음) | 마스터가 `requested_by` 를 받아 남기고 조회에 싣고, 사람이 일으킨 접수를 알림 | ci-cd · `feat/version-redeploy` | `c1f9e19`(테스트) · `e78699a`(구현) · `7471c11`(리뷰 반영 테스트) · `2f2c3c9`(리뷰 반영 구현) | 루프 2 "새 결함 0 → **6-2 리뷰 닫음**"(log 12행 · ledger 27행 · 명세 §11) |
| 6-3 (중간) | 재배포 확인 화면(읽기 전용) | admin · 같은 브랜치 | `cf33ac4`(테스트) · `c33e1c0`(구현) | 6-1 과 같음(log 17행) |
| 6-4 (높음) | 비밀번호 재확인과 검사를 거쳐 마스터에 한 번 접수 | admin · 같은 브랜치 | `c98b42f`(테스트 — log 에 SHA 없음) · `337d7c7`(구현) · `147ad00`(리뷰 반영 테스트) · `d7a3b09`(리뷰 반영 구현) | 어드민 쪽 루프 2 "새 결함 0 · 리뷰 닫음"(log 17행 · ledger 31행) |
| 6-5 | 서버에서 한 서비스를 앞 버전으로 되돌렸다 다시 올림 · 마감 | — | — | 남음(아래 8) |

### 3. 검증

- **테스트**(log 에 적힌 수 — 다시 돌리지 않음):
  - ci-cd: 마지막 메인 재실행에서 267 통과 · 0 실패 · 0 건너뜀 · vet 깨끗(log 12행). 중간값은 테스트 회수 때 246 통과 · 20 실패 → 구현 뒤 266 → 반영 테스트 265 통과 · 2 실패 → 267(log 9 · 10 · 12행).
  - admin: 마지막 메인 재실행에서 vitest 83파일 3,220 통과 · 실패 0 · 건너뜀 0 · tsc 0(log 16행). 중간값은 2,872(6-1) → 3,021(6-3) → 3,158(6-4 테스트) → 3,167(6-4 구현) → 3,220(log 8 · 9 · 10 · 12 · 13 · 15 · 16행).
  - 회차마다 테스트를 먼저 커밋했고, 빨강은 전부 새 계약이었다(예: 6-4 테스트 3,158 중 131 실패 — log 12행).
- **특성 테스트**(ci-cd): 지금의 접수 · 재접수 · 거절 응답을 글자까지 본다. 다섯 개 모두 6-2 전에도 초록이었다(log 9행).
- **옛 DB 스모크 · 되돌리기 확인**(ci-cd 워커 — log 10행):
  - main 의 코드로 만든 파일에 새 코드를 띄우면 칸이 더해지고, 옛 줄은 `github` 로 읽히고, 알림이 한 건 간다.
  - 칸이 더해진 DB 에 옛 코드를 띄워도 접수는 된다. 단 옛 코드는 `requested_by` 를 조용히 무시한다.
- **동시 기동**: 리뷰에서 마스터 둘이 동시에 뜨면 늦은 쪽이 기동 실패했다(10/10 재현). 고친 뒤 실제 바이너리 둘을 옛 DB 에 동시에 띄워 10라운드 실패 0 을 봤다(log 12행). 리뷰어 Opus 는 바이너리 넷 × 10라운드로 0/40 실패를 봤다. 고치기 전 코드에 새 테스트를 넣으면 20/20 실패한다(명세 §11).
- **고장 내기**(메인 재실행 — 회차마다 1건):
  - 실패한 배포의 커밋을 목록에 넣음 → 9건 실패(log 9행)
  - GitHub 접수에도 알림 → 4건 실패(log 10행)
  - 되돌리기와 앞으로를 뒤바꿈 → 11건 실패(log 11행)
  - 경합 때 다시 보지 않음 → 경합 테스트 실패(log 12행)
  - 출처 검사를 뺌 → 6건 실패(log 13행)
  - content-type 을 접두 일치로 → 3건 실패(log 16행)
  - 워커 쪽은 6-1 14건 · 6-3 18건 · 6-4 22건 · 반영 10건이 잡혔다(log 8 · 10 · 12 · 15행).
- **리뷰**(Opus ∥ codex — ledger 22-31행):
  - 6-2 루프 1(`e78699a`): 병합을 막을 결함 0 · 지금 고침 3(동시 기동 · `@` 가 알림 제목에 · 거절 코드 하나로) · 기각 3 · 후보 3.
  - 6-2 루프 2(`2f2c3c9`): 새 결함 0 · 후보 1.
  - 어드민 루프 1(`018e8a6..337d7c7`): 둘이 함께 짚은 "보낸 뒤 끊긴 연결을 '접수되지 않았습니다'로 단정"을 실행으로 재현했다. 가짜 마스터가 기록 뒤 소켓을 끊으면 502 가 나고, 같은 확인 값으로 다시 보내면 duplicate 가 왔다. 지금 고침 6 · 기각 3(log 14행 · 명세 §13). 비밀값 · 세션 토큰의 노출은 0 이었다(log 14행).
  - 어드민 루프 2(`337d7c7..d7a3b09`): 새 결함 0. 실제 undici 로 갈래 여섯을 실측했다(거부 · DNS 실패 → 접수되지 않음 / 보낸 뒤 끊김 · 본문 끊김 · 블랙홀 → 모름). 띄워서 본 흐름: 기록 뒤 소켓 끊기 → 504 + 다시 보내기 폼 → 다시 보내면 303 `duplicate`. 접수 한 번의 바깥 호출은 3번(git 0), 최악 약 20초(log 17행).

### 4. 확인하지 않은 것

- **실제 브라우저의 스크립트 없는 폼 POST 가 `Origin` 을 싣는가** — 이 묶음의 load-bearing 가정 1(명세 §9). 어드민에는 원래 스크립트 없는 POST 폼이 하나도 없어 기존 근거가 없다(log 12행 · 명세 §12). 메인 회수 때 "확인하지 못한 것"으로 적혔다(log 13행). 엣지가 그대로 넘기는지 · 확장이 벗기는지도 사용자가 실제 브라우저로 확인한다(명세 §13). 싣지 않으면 모든 접수가 403 이다.
- **서버의 저장소에 배포된 적 있는 커밋이 남아 있어 되돌릴 수 있는가** — load-bearing 가정 2(명세 §9, 6-5 에서 확인).
- 미리보기에서 볼 수 없는 갈래: 앞으로 올리기 · 갈라진 이력 · 100개 상한(log 11행). 볼 수 있는 것은 되돌리기 · 같은 버전 · 진행 중이다.
- 커밋 제목의 한계: 서버의 얕은 이력 50 · 범위 100커밋 · 옛 커밋을 다시 올린 경우에는 "제목 없음"이 될 수 있다(log 8행 — 메인 수용).
- 테스트가 잡지 못한 고장:
  - "칸 다시 보기 자체가 실패해도 뜸"(ci-cd) — 그 갈래를 만들 길이 없다. 코드는 기동 실패를 돌려준다는 것을 리뷰어가 코드로 확인했다(log 12행).
  - 어드민 접수 클라이언트의 방어 줄 2건 — cause 가 평범한 객체인 경우, 기한이 끊었는데 연결 실패 코드가 실린 경우(log 16행). 루프 2 에서 "실측상 생길 수 없는 꼴"이라 테스트를 더하지 않기로 했다(log 17행).
- 동시 기동을 고친 뒤 실제 운영 마스터에 대한 접수는 하지 않았다. 6-5 에서만 한다(명세 ④).

### 5. 뺀 것과 다시 더할 조건 · 받아들인 한계 · 후보

- **뺀 것**
  - 빠른 되돌리기(확인 없는 한 번 누름) — 사용자가 "뒤로" 미뤘다(명세 §1).
  - 실패한 배포(`failed` 이력의 커밋)를 다시 돌리기 — ⑫ 로 미뤘다(명세 §7).
  - 확인 화면 방향 판정의 두 가지 — 얕은 경계에서 반대쪽을 묻지 않음 · 앞으로 올릴 때의 데이터 꼴 안내(log 11행). 다시 더할 조건은 log 에 없다.
- **받아들인 한계**(ledger 29행 · 명세 §10 · §11 · §12)
  - `requested_by` 는 접수 비밀값을 가진 쪽이 스스로 적는 값이다(증명이 아니다). `github` 를 적으면 접수 알림이 가지 않는다.
  - 접수 직후 마스터가 죽으면 그 접수의 알림이 빠진다(다시 보내지 않는다).
  - 마스터를 옛 판으로 되돌리면 어드민의 접수가 조용히 `github` 로 기록된다. 서버 절차로 막는다(아래 8).
  - 알림 서버가 Discord 로 보낼 때 멘션을 끄지 않는다(알림 서버의 별도 작업 — 기존 알림 전부에 해당).
  - 이름만 같고 꼴이 다른 `requested_by` 칸이 이미 있으면 그대로 뜬다. 손으로 칸을 더했을 때만이고, `NOT NULL` 없는 칸이면 옛 줄의 조회가 500 이다(재현). 고칠 방향은 형 · `NOT NULL` · 기본값도 보고 다르면 기동 실패(명세 §11).
  - 속도 제한은 자리(프로세스)마다 따로 센다(명세 §12 — 아래 7 의 `단순화:`).
  - 세션이 끝난 사용자가 폼을 내면 JSON 401 을 본다(명세 §12).
  - 연결 기한 코드는 신호 기한과 같은 10초라 대개 "모름"으로 간다 — 닫힌 쪽(log 17행).
  - 그대로 둔 것: 로그인 본문의 같은 접두 일치(`application/json` — auth 범위, log 16행).
- **기각**(명세 §13 · log 17행)
  - 확인 값의 앞자리 0 변형이 통과하는 것(무해).
  - 실패 HTML 에 `nosniff` 없음(무해).
  - 본문 상한을 끊을 때 Next 가 찍는 한 줄(기존 동작).
  - 방어 줄의 테스트(위 4).
- **후보**
  - "접수 여부 모름" 화면의 다시 보내기 폼은 5분이 지나면 410 이다(codex — 기존 동작. 504 문구가 이력에서 먼저 확인하라고 안내한다, log 17행 · ledger 31행).
  - 기존 `protected-routes.test.ts` 의 "유효한 세션" 사례가 어떤 오류에도 통과한다(이번 변경이 기대는 테스트 아님, log 8행).
  - 접수 로그 줄에 누가 일으켰는지 싣기(명세 §10).
  - 공용 파일 `screen-data-imports.test.ts` 두 곳이 ⑬ T3 과 병합 때 겹칠 수 있다(log 8행).

### 6. 더 나은 대안

log 에 근거 없음. 참고로 코드의 `단순화:` 주석 둘이 각자 다시 더할 길을 적고 있다(아래 7).
- 버전마다 제목이 필요해지면 master 에 SHA 여러 개를 한 번에 묻는 조회를 더한다.
- 자리 사이에 같은 상한이 필요해지면 한곳에서 세는 저장소로 옮긴다.

명세 §9 에는 가정 1 이 틀렸을 때의 대안이 적혀 있다 — "접수 단추만 작은 스크립트".

### 7. 이번 변경의 `단순화:` 주석

admin 3건(`git diff 018e8a6 d7a3b09 | grep -E '^\+.*(단순화|ponytail):'`) · ci-cd 0건(`git diff 5314245 2f2c3c9` 같은 grep).

- `src/features/deploy-redeploy/server/redeploy-accept.ts:43`
  `// 단순화: 속도 제한은 이 프로세스의 메모리에서 센다 — 두 자리(blue · green)가 함께 받으면 계정당 상한이 자리 수만큼 늘고, 다시 뜨면 0 부터다.`
  (다음 줄 :44 `// 자리 사이에 같은 상한이 필요해지면 관측 서버처럼 한곳에서 세는 저장소로 옮긴다.`)
- `src/features/deploy-redeploy/server/redeploy-accept.ts:70`
  ` * 단순화: 읽기의 시간 기한은 두지 않는다 — 앞의 nginx 가 본문을 받아 넘긴다. 어드민을 nginx 없이 열게 되면 로그인 본문처럼 기한을 둔다. */`
- `src/features/deploy-versions/lib/deploy-versions-view.ts:89`
  ` * 단순화: 범위 밖의 버전(갈라진 이력 · from 보다 오래된 커밋 · not_ancestor)은 제목이 null 로 남는다 — 버전 줄마다 부르지 않는다는 상한을 지키는 값. 버전마다 제목이 필요해지면 master 에 SHA 여러 개를 한 번에 묻는 조회를 더한다. */`

### 8. 남은 일

- **push · PR** — 두 브랜치 모두 로컬에만 있다. 순서는 **ci-cd 먼저, 그다음 admin**(log 17행 · admin README "올리는 순서"). 사용자 지시(log 18행)에 따라 push · PR · 병합 · 서버 조작은 전체가 끝난 뒤 묶어 확인받는다.
- **배포 순서**: QA 점검표 **0-10** — ci-cd(마스터 · 에이전트)가 먼저, admin 은 뒤. 옛 마스터는 `requested_by` 를 조용히 무시해 `github` 로 기록하고 알림도 보내지 않는다. **마스터를 되돌릴 때는 어드민의 접수도 함께 내린다**(명세 §10 · ledger 29행 · QA 0-10).
- **배포 전 확인**: QA **0-9** — 어드민 계정 이름에 `@` 가 있는가. 있으면 확인 화면이 폼 대신 안내를 보이고 접수는 422 다(명세 §10 · §12).
- **QA**: **6-1 ~ 6-9**(QA 1절).
  - 6-3 — 실제 브라우저의 스크립트 없는 폼 POST 가 `Origin` 을 싣는가. 이 묶음의 유일한 미확인 가정이다. 403 이면 출처 검사를 다시 설계한다.
  - 6-8 = 명세 task 6-5 — 실제로 한 서비스를 앞 버전으로 되돌렸다 다시 최신으로. 가정 2 도 여기서 확인한다.
  - 6-9 — 미리보기 `https://localhost:8443` 에서 가짜 배포 서버로.
  - QA 10절 — "접수 여부 모름" 폼의 5분 410 을 눈여겨본다.
- 마감: 위 4 · 5 · 6 · 7 을 NEXT "다음에 확인할 것"으로 옮기고 측정 로그에 1행을 적는다.

### log 와 git 의 어긋남

- **admin 커밋 `c98b42f` 가 log 에 없다**: `test(deploy-redeploy): 재배포 접수(구현 전)`, 2026-11-25 15:13 +0900, 13 파일 +1219 −14 — 6-4 의 테스트 커밋이다. log 12행은 "6-4 테스트(512k 누적) 회수 → 공용 검사 한 곳을 테스트 워커에게"까지만 적었고, 13행은 구현 `337d7c7` 부터 적었다. 그래서 log · 브리핑의 admin 커밋 목록은 7개, git 은 8개다.
- **시각**: 앞쪽은 맞다(`6ea19ce` 14:00 ↔ log 14:0x). 뒤로 갈수록 log 가 늦다 — `2f2c3c9` 15:00 ↔ log 16:2x, `337d7c7` 15:46 ↔ log 17:0x, `d7a3b09` 16:21 ↔ log 18:4x.
- 파일 · 줄 수는 맞는다: `4dd6401` 8 파일 +313 −32 · `c33e1c0` 7 파일 +331 −34 · `e78699a` 3 파일 +64 −9 · `2f2c3c9` 3 파일 +20 −8 · `147ad00` 의 main 코드 변경은 `redeploy-accept.ts` 4줄(log 15행 "`export` 두 낱말") · `d7a3b09` 3 파일(README · 접수 클라이언트 · 접수 서버).
- ledger 의 어드민 루프 1 범위 `018e8a6..337d7c7` 에는 `c98b42f` 가 든다(git 으로 확인).
