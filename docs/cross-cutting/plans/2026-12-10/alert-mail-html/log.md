# log — 알림의 메일을 HTML 로(레이아웃이 있는 메일) · 알림 본문의 꼴

> 명세: `requirement-spec.md`(인터뷰 뒤) · 저장소: alert(`notify/` — 메일 · 웹훅 채널) · 나란히 도는 작업: `../alert-settings-edit/`(같은 저장소 — A1 은 `settings/` · `monitor/` · `incident/` 를 만지고 `notify/` 는 쓰는 길만) · `../history-update/`

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-10 12:4x | 사용자(어드민 스크린샷을 본 뒤): "이대로 하고, 그 알림이랑 우리 메일보내는쪽도 단순문자열이 아니라 메일도 html로 레이아웃 꾸며줄 수 있잖아? 이부분 부탁해." → 새 요구라 새 작업 폴더로 연다(알림 설정 작업에 섞지 않는다) | 지금 코드(메인이 직접 확인 — alert `origin/main`): 메일은 `notify/MailChannel.kt:14` 의 `SimpleMailMessage`(글자만) · 디스코드는 `WebhookChannels.kt:63` 의 `content` 한 줄(1,900자) · 슬랙은 `:70` 의 `text` 한 줄(3,000자) — 셋 다 `notification.asText()` 한 덩어리. 묻는 것: 범위(메일만 / 디스코드 · 슬랙도) · 때(알림 설정 A1 과 같은 저장소) |
| 12-10 12:45 | 선택 질문 셋 → 답 → 명세 작성(합의 전) | 범위 = "메일 + 디스코드·슬랙" · 종류 = "전부" · 때 = "지금 나란히". 메인이 읽은 것: 알림 = 제목 · 본문 · 심각도(`Notification.kt`) · 알림을 만드는 곳 일곱 · 메일 부품(`spring-boot-starter-mail`)은 이미 있음 → 만드는 곳은 고치지 않고 채널 쪽에서 꾸민다(가정 1) · stakes 중간 |
| 12-10 12:52 | 사용자: "합의하고 auto로, 병합도 하고 순서대로 진행하자"(12:46) → **SPEC=1 · MODE=auto** → alert worktree `feat/pretty-notifications`(기준 `25d4067`) → M1 테스트 워커 시작(Opus · 구현을 쓰지 않음 · 채널의 한도는 공식 문서를 열어 확인하게 함) | 설계 선검증은 하지 않는다 — 새 동작 불변식 하나("꾸밈이 거절되면 글자로 다시")는 채널 안의 재시도로 닫히고 기존 강제 위치는 `notify/WebhookChannels.kt:63,70`(본문을 만드는 한 곳) · `FallbackNotifier`(채널의 차례 — 고치지 않음). stakes 중간 = 테스트는 다른 워커 · 듀얼 1패스 |
| 12-10 13:06 | M1 테스트 회수(Opus · 13:04 · alert `3d4d4f4` — 테스트 파일 6 · 새 41: 실패 36 전부 구현 없음 · 지킴 5 통과 · 기존 146 그대로) → 메인의 판정 → 테스트 워커에게 반영 | 공식 문서를 열어 확인한 한도(디스코드 임베드: 제목 256 · 설명 4,096 · 칸 25 · 합 6,000 · `allowed_mentions.parse = []` / 슬랙: header 150 · section 3,000 · 블록 50 · mrkdwn 은 `& < >` 만 무력화 · 최상위 `text` 가 미리보기와 화면 낭독기의 글 — 출처 주소는 워커 보고에). 워커가 찾은 그린 위장 하나(발송기의 채널당 3회 재시도가 구현 없이 통과시킴 → 1회로)와 읽는 도구의 결함 하나를 스스로 고침 · 사본의 고장 내기 셋. **구현 전에 정할 것 셋 — 메인의 판정**: ① 메일이 MIME 이 되면 기존 가짜 발신기(`SettingsFakes` — 글자 메일만 기록)에 기대는 시험 발송 · 설정 테스트들이 깨짐 → 가짜를 MIME 도 기록하게 고친다(계약의 변경) ② 디스코드 `content` 가 본문 전체이기를 기대하는 기존 테스트 ↔ 임베드 → `content` 는 표시와 제목 한 줄 · 본문은 임베드에만(같은 글이 두 번 보이지 않게) → 기존 테스트는 임베드를 읽게 ③ 429 도 4xx → 재전송을 **400 일 때만**으로 좁힘(명세 2절 첫 줄 고침). 메일의 HTML 부품을 바꿔 끼울 자리(생성자의 마지막 인자)를 계약에 적어 "만들다 실패하면 글자 메일"의 테스트를 쓸 수 있게 함 |
| 12-10 13:16 | M1 테스트 고침 회수(`12b4f6c` · 13:14) → 구현 워커 시작(다른 Opus) | 192 실행 · 47 실패(기존 가운데 디스코드 본문을 임베드에서 읽게 고친 9 + 새 38 — 전부 구현 없음) · 지킴 8 통과 · `MailHtmlRenderFailureTest.kt.pending` 3 은 생성자의 새 인자가 생긴 뒤 되돌림. 테스트 워커가 사본에 최소 구현을 넣어 "계약대로 만들면 통과할 수 있다"를 확인(고친 기존 테스트 48 통과 · pending 3 통과) · 고장 내기(4xx 에 무엇이든 다시 보내게) → 401 · 403 · 404 · 429 테스트 넷 실패. 알아 둘 것: 워커의 한 실행이 다른 작업의 컨테이너(`a1-impl-fixv`)가 떠 있는데 기다리지 않고 돌았다고 스스로 밝힘(같은 gradle 캐시) — 그쪽 실행이 흔들렸으면 이 때문일 수 있다 |
| 12-10 13:54 | M1 구현 회수(Opus · 13:50 · alert `1be34c6` · `b39660d` · `81192e1` — 구현 파일 셋 + README) → 메인의 회수 → 메일 견본을 사용자에게 보임(확인 대기) → 리뷰 첫째 시작(Opus — codex 대체) | **메인의 전체 재실행**(worktree): 195 · 실패 0 · 오류 0 · 건너뜀 0. **고장 내기(메인 · 사본)**: 메일 HTML 무력화에서 `<` 를 그대로 두게 → 15 가운데 3 실패(태그 · 속성이 풀리지 않는다 · 바깥 것을 부르지 않는다 · 알림 일곱 가지 꼴의 무력화). 범위: 구현 파일 `notify/` 셋 + README · 커밋의 AI 표기 0. 워커의 고장 내기 여섯(사본 — 모두 잡힘) · 견본 `scratchpad/m1-shots/`(메일 HTML 일곱 + 좁은 화면 · 어두운 바탕 · 디스코드 · 슬랙의 본문 JSON) — 메인이 메일 셋을 직접 봄. 가정 1 의 결과: 알림을 만드는 곳을 고치지 않고 표와 문단으로 그려짐 · 하루 요약은 명세의 세 칸이 아니라 두 칸(상태와 횟수가 한 칸) · 디스코드에서 섞인 본문은 문단이 칸 위로(차례가 바뀜 — `단순화:`). 워커가 밝힌 위험: `renderHtml` 밖에서 MIME 을 만들다 나는 예외는 글자 메일로 바꾸지 않음(리뷰어에게 계약 첫 줄과 견주어 보게 함) · 슬랙 header 의 plain_text 무력화 미확인 · 실제 웹훅 · 실제 메일 앱에서는 보지 않음. 뺀 것: 슬랙의 색 띠(블록에 색 칸이 없음) · 어두운 모드 전용 스타일 · 디스코드 마크다운 전체 무력화 |
| 12-10 14:08 | 리뷰 첫째 회수(Opus a · 14:03 · 전문 `scratchpad/review/m1/opus-a.md` — 공식 문서 넷을 엶) → 고침을 구현 · 테스트 워커에게 / 사용자: "흠 화면 디자인이 많이 아쉬운데" → 선택 질문 → "알림 메일" · "시안 세 가지를 보고 고르기" → 디자인 시안 워커 시작(Opus — 정적 HTML 과 스크린샷 · 코드는 고치지 않음) | 리뷰: 막음 0 · 고쳐야 2 · 낮음 4. **고쳐야 F1**: 슬랙 블록의 mrkdwn 글 객체에 `verbatim` 이 없어 바깥 글의 맨 `@here` · `@channel` 이 실제 멘션이 될 수 있음(슬랙 공식 문서 — 기본은 자동으로 풂) · 바꾸기 전에는 최상위 `text` 만 보내 풀리지 않았으므로 **이번 변경이 들인 회귀** · 테스트는 글자가 남았는지만 봐서 통과 → 모든 mrkdwn 객체에 `verbatim: true` + 그것을 보는 테스트. **고쳐야 F2**: 메일 주소 설정이 틀리면(깨진 From · 받는 이 둘) 시험 발송의 사유가 `mail_failed` → `failed` 로 바뀜(재현 — MIME 조립의 예외가 메일 예외가 아닌 채 나감) → 예전 길과 같은 갈래로 감쌈. 낮음: 디스코드 합계 6,000 의 계산을 보는 테스트 없음(돌연변이에서 70 통과) → 테스트 · 디스코드의 남은 꾸밈 문법(상대 시각 · 알약 · 스포일러 — 핑은 나가지 않음) → 문서에 적음 · 메일 표의 이름 칸이 좁은 화면에서 넘침 → 디자인을 다시 잡으므로 그때 · 따옴표 무력화를 지워도 통과 → 테스트. 리뷰어의 판단: `renderHtml` 밖의 MIME 예외를 글자 메일로 바꾸지 않는 것은 계약 첫 줄에 어긋나지 않음(같은 주소는 글자 메일로도 실패). **디자인**: 사용자가 메일 견본의 모양에 불만 → 서로 다른 방향의 시안 셋(대시보드형 · 문서형 · 워커의 제안)을 같은 내용 네 가지로 만들어 나란히 보임. 제약은 그대로(인라인 스타일만 · 바깥 자원 없음 · 알림의 내용은 제목 · 본문 · 심각도뿐 — 시안이 본문에서 더 읽어 내야 하는 것을 시안마다 적게 함). 둘째 리뷰어는 디자인이 정해져 메일 HTML 이 바뀐 뒤에 넣는다(같은 코드를 두 번 보지 않게) |
| 12-10 14:26 | 리뷰 지적의 구현 고침 회수(`b680edb` · `baef43e` · 14:13) · 테스트 넷 회수(`d38ab2a` · 14:18) / **디자인 시안 셋 회수**(Opus · 14:20 — `scratchpad/m1-design/` · 저장소는 고치지 않음) → 사용자에게 보임(고르기 대기) | 고침: 슬랙의 모든 mrkdwn 객체에 `verbatim: true` · 메일 조립의 예외를 예전 길과 같은 갈래로 · README 에 디스코드에서 그대로 그려지는 꾸밈. 테스트: 고침 앞 코드(사본)에서 슬랙 verbatim 3 실패 · 메일 사유 2 실패 → 지금 통과 · 리뷰어의 돌연변이 둘(임베드 합계 · 따옴표)을 새 테스트가 잡음 · 전체 201 통과(워커 둘 다 보고 — 메인의 재실행은 디자인이 반영된 뒤 한꺼번에). 테스트 워커가 알림: 명세에 그 두 줄이 없었다 — 메인이 명세 고침을 커밋하기 전에 워커가 읽은 것(지금은 2절 표에 있다 — `verbatim` · `mail_failed`). **시안**: A 대시보드형(큰 심각도 배지 · 대상마다 상태 점과 칩 · 장애 지속 시간 굵게 · 하루 요약은 숫자 카드 넷 — 구현 중간) · B 문서형(얇은 심각도 선 · 번호 목록 · 무채색에 "장애" 낱말만 빨강 — 구현 가벼움) · C 관제 콘솔형(어두운 바탕 · 고정폭 · 줄마다 상태 기호 — 구현 중간 · 바탕을 지우거나 색을 뒤집는 메일 앱에서 위험). 워커의 권고 = A(조건: 본문 줄을 읽어 내지 못하면 원래 줄을 그대로 보이게). 제약 확인(워커): 금지 패턴 grep 0 · 대비 28짝 모두 4.5 이상 · 390px 에서 긴 값이 넘치지 않음 · 본문에 없는 정보는 그리지 않음. 메인이 하루 요약 셋을 직접 봄. 확인하지 않은 것: 실제 메일 앱 · 시안의 읽기 규칙이 서버가 만드는 문구 전체와 맞는지(워커는 견본 넷만 봄) |
| 12-10 14:49 | 사용자: "순서대로 진행하자 A로 하면 될 꺼 같아." → 명세에 디자인 A 의 계약을 적음 → 테스트 워커에게(구현은 테스트가 온 뒤) | 시안 A(대시보드형) 확정. 계약의 핵심 = "읽어 내지 못하면 원래 줄을 그대로 — 본문의 어떤 줄도 사라지지 않는다 · 못 읽은 숫자 카드는 그리지 않는다"(알림을 만드는 쪽은 고치지 않으므로 본문의 글에서 상태 · 지속 시간 · 수를 읽어 낸다 — 문구가 바뀌어도 알림이 비어 보이지 않게). 사용자의 말에 글 PR #18 의 병합은 들어 있지 않음 — 병합하지 않고 다시 묻는다 |
| 12-10 15:34 | 디자인 A 구현 회수(메인이 직접): 전체 재실행 · 범위 대조 · 고장 내기 한 건(사본) · 스크린샷 열람 → 사용자에게 보임 · 둘째 리뷰어 시작 | 커밋 `310215d`(테스트 `6b69e86`). 재실행 213 통과 · 실패 0 · 건너뜀 0 · 바뀐 파일 = `MailChannel.kt` · `MailHtml.kt` · `Notification.kt` · AI 표기 0. 고장 내기(DOWN 카드의 수를 0 으로 고정): "하루 요약의 숫자 카드는 본문의 그 줄의 수와 같다" 1 실패. 스크린샷: 하루 요약 · 장애 묶음 · 못 읽는 줄이 섞인 390px — 시안대로 · 넘침 없음 · 사라진 줄 없음(못 읽은 목록 줄의 `- ` · `* ` 표시는 그대로 보임) |
| 12-10 15:58 | 둘째 리뷰(디자인 A 중심) 도착 → 메인 판정 → 명세에 「리뷰 뒤에 더한 계약」 → 테스트 워커에게 | 실제 감시가 만드는 일곱 꼴에서는 사라지는 줄 · 뜻이 바뀌는 곳 없음. 확정(사본에서 재현): `대상 N개:` 줄이 두 번이면 둘째 줄의 수가 사라짐 · 고장 내기 7 가운데 2 통과(복구 카드의 이름 · 꼬리의 보낸 시각) · 바깥 사건 본문이 감시의 카드 · 칩으로 그려짐 · 장애 묶음의 사유에 줄바꿈이 들면 없는 대상이 생김 · 설명 나눔이 사유를 쪼갬 · 대상 이름에 방향 가둠 없음. **지금 고친다**: 표의 다섯 + 테스트 빈 곳 셋. 메인이 정한 것(근거): 감시의 꾸밈은 스스로 만든 알림에만 — 바깥 서버가 감시 요약처럼 보이는 메일을 만들 수 있으면 받는 사람이 출처를 오해한다 · 글은 그대로 남으므로 잃는 것이 없고 뒤에 풀기 쉽다. 무력화 · 조건부 주석 · 지어내지 않음 · 실패 길 · 식의 역추적은 "보았고 없음" |
| 12-10 16:41 | 고침 회수(메인 재실행) · 재점검(둘째 리뷰어) 도착 → 새 지적 둘을 지금 고침(명세 · 테스트 워커에게) | 커밋 `9127430`(테스트 `7044bf6`) · 재실행 222 통과 · 실패 0 · 건너뜀 0 · 바뀐 파일 `MailHtml.kt` 하나. 재점검: 앞 지적 여섯 모두 고쳐짐(같은 입력의 출력) · 고장 내기 넷 잡힘. **새 지적**: B1[병합 전 고칠 것 · 재현] 제목에 줄바꿈(또는 U+2028)이 든 바깥 사건은 출처 판정(`.+` 가 줄바꿈과 맞지 않음)을 비켜 가 카드 · 칩이 다시 그려지고 출처 칩까지 사라짐 — 접수가 제목 가운데의 줄바꿈을 그대로 둠 · B2[낮음 · 재현] 장애 알림의 사유에 `- x: 정상` 꼴의 이어진 줄이 있으면 없는 대상에 초록 칩 → 둘 다 지금 고침. 후보: 둘째 대상 수 줄이 표를 가름. 내부 알림의 제목이 `[` 로 시작하는 경우 없음 · 바깥 사건이 출처 없이 들어오는 길 없음(B1 제외) 확인됨 |
| 12-10 17:42 | 마지막 고침 회수(메인 재실행) → push 검사 → push → **alert PR #12** | 커밋 `44f2db5`(테스트 `c6721d5`) · 재실행 225 통과 · 실패 0 · 건너뜀 0 · 걸린 것 0. 워커의 고장 내기 가운데 하나(출처 판정 함수만 옛 식으로)는 살아남음 — 감시의 꾸밈이 이제 "하루 요약 —" · "응답 없음: 대상 N개" · "복구:" 로 시작하는 제목에서만 일어나 그 함수가 둘째 방어선이 됨(첫째는 테스트가 지킴 · 출처 칩의 줄바꿈 식은 테스트가 잡음). 워커가 정한 것: 숫자 카드도 하루 요약에서만. 병합은 #11 · 백업 뒤(같은 저장소 — 충돌은 그때 본다) |
| 12-10 19:52 | main(판 기능 + 백업) 병합 뒤 전체 6 실패 → 테스트 워커 진단 · 고침 → 메인 최종 재실행 → push → **alert PR #12 병합 · 배포**(`a1bb0090` · 19:44 병합 · 19:49 성공) | 여섯 모두 테스트 받침 `RevisionLab.discordTexts()` 가 `content` 만 읽던 탓(본문은 임베드로 옮겨짐) — 실제 결함 없음(발송 수 · 트랜잭션 단언은 통과). 고침 `fa0acf6`: `content` + 임베드의 글을 합쳐 읽음(단언은 그대로 · 비밀 누출 · 예외 문구 검사가 임베드까지 보게 되어 세짐) + 설정 변경 · 백업 실패 알림의 메일 사례 하나. 워커 두 번 · 메인 한 번 모두 333 통과 · 실패 0 · 건너뜀 0 · 걸린 것 0. 운영: 새 자리 이미지 `a1bb0090` · ERROR 0 · `watching 12 monitors (revision 1)`. **확인하지 않은 것**: 디스코드 · 슬랙이 임베드 · 블록을 받아 주는지와 실제 메일 앱의 모습(시험 발송 — 사용자 확인 뒤) |
| 12-10 21:14 | 마감 초안 회수(Opus 조사 워커 — 저장소를 고치지 않음 · `origin/main` 에서 읽음) → 메인이 표본을 맞춰 본 뒤 요구 대조 · 완료 요약에 옮김 | 요구 줄 49(닫음 45 · 열림 4). 열린 넷: 웹훅의 꾸민 본문 실패 → 글자 길만 보는 테스트 없음 · 390px 넘침과 대비 4.5 를 구현된 색으로 다시 잰 기록 없음 · 구현 뒤 스크린샷의 사용자 확인 발언을 log 에서 찾지 못함 · 운영의 실제 모습(메일은 21:01 에 다섯 건이 나갔으나 메일 앱에서의 모습은 사용자의 메일함에서만 · 디스코드와 슬랙은 운영에 채널이 없음). 메인의 표본: `단순화:` 주석 둘(`MailHtml.kt:113` · `WebhookChannels.kt:106`)을 `origin/main` 에서 grep 해 같음. 워커가 테스트를 돌리지 않았고 테스트 본문을 거의 읽지 않음. 열린 줄이 닫힐 때까지 작업은 닫지 않는다 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| TM1 | 명세 1 · 9 M1 결과 | 메일은 HTML 레이아웃(+ 글자 본문)으로 나간다 | `main/notify/MailChannel.kt:46-59`(multipart/alternative) · `main/notify/MailHtml.kt:274-313`(`mailHtml`) — 테스트 `MailHtmlLayoutTest`(:28 multipart · 글자가 앞) | 닫음 |
| TM1 | 명세 1 · 9 M1 결과 | 디스코드는 임베드(색 띠 · 제목 · 본문 칸)로 나간다 | `main/notify/WebhookChannels.kt:97-128`(`DiscordChannel.payload`) · 색 `main/notify/Notification.kt:16-20` — 테스트 `DiscordEmbedTest`(:29 · :39 · :49) | 닫음 |
| TM1 | 명세 1 · 9 M1 결과 | 슬랙은 블록(머리 · 본문 칸)으로 나간다 | `main/notify/WebhookChannels.kt:157-187`(`SlackChannel.payload`) — 테스트 `SlackBlocksTest`(:29 · :38 · :47) | 닫음 |
| TM1 | 명세 2 표 1행 | 메일: HTML 을 만들다 실패하면 글자 메일로 보낸다 | `main/notify/MailChannel.kt:29-43` — 테스트 `MailHtmlRenderFailureTest`(:24) | 닫음 |
| TM1 | 명세 2 표 1행 | 웹훅: 꾸민 본문을 만들다 실패하면 글자 본문으로 보낸다 | 코드 `main/notify/WebhookChannels.kt:39-49` · 이 길만 보는 테스트는 찾지 못함(`PrettyFallbackTest` 의 이름 · 본문에 `payload` 예외의 경우 없음) | 열림 |
| TM1 | 명세 2 표 1행 | 400 거절이면 같은 채널에 글자 본문으로 한 번 다시 보내고, 그것도 실패하면 실패로 친다 | `main/notify/WebhookChannels.kt:45-50` — 테스트 `PrettyFallbackTest`(:37 · :48 · :58 · :70 · :88) | 닫음 |
| TM1 | 명세 2 표 1행 | 401 · 403 · 404 · 429 · 5xx · 시간 제한 · 끊김에는 다시 보내지 않는다 | `main/notify/WebhookChannels.kt:46`(400 일 때만) · `:59-67`(닿지 못함은 예외로 끝) — 테스트 `PrettyFallbackTest`(:109 · :112 · :115 · :118 · :123 · :135 · :149) | 닫음 |
| TM1 | 명세 2 표 2행 | 채널의 차례 · 다음 채널 · 미발송 되살리기 · 시간 제한은 그대로 | `main/notify/FallbackNotifier.kt` 는 이번 병합의 diff 에 없음(`git diff ed9f45c a1bb009 --stat`) · 시간 제한 `main/notify/WebhookChannels.kt:20,55,61` — 테스트 `FallbackNotifierTest` · `WebhookChannelsTest`(:61 · :70) · 전체 333 통과(log 19:52) | 닫음 |
| TM1 | 명세 2 표 2행 · log 14:08 F2 | 메일 주소 설정이 틀리면 시험 발송의 사유가 `mail_failed` 로 그대로다 | `main/notify/MailChannel.kt:44-58`(조립의 `MessagingException` → `MailParseException`) — 테스트 `test/settings/TestSendMailAddressReasonTest.kt`(:26 · :33 · :40) | 닫음 |
| TM1 | 명세 2 표 3행 | 메일 HTML 에 바깥 글이 태그 · 속성 · 주소로 풀리지 않는다 | `main/notify/MailHtml.kt:31-43`(`html` · `outside`) — 테스트 `MailHtmlLayoutTest`(:94 · :125 · :145) · `MailDashboardLayoutTest`(:305) | 닫음 |
| TM1 | 명세 2 표 3행 | 디스코드: 멘션과 링크로 풀리지 않는다 | `main/notify/WebhookChannels.kt:84-89`(`discordEscape`) · `:126`·`:139`(`allowed_mentions.parse = []`) — 테스트 `DiscordEmbedTest`(:82) | 닫음 |
| TM1 | 명세 2 표 3행 | 슬랙: `<!channel>` 류와 맨 글자 `@here` · `@channel` 이 풀리지 않는다(모든 mrkdwn 에 `verbatim: true`) | `main/notify/WebhookChannels.kt:144-149`(`slackEscape`) · `:199`(`mrkdwn` 의 `verbatim`) — 테스트 `SlackBlocksTest`(:57 · :73) | 닫음 |
| TM1 | 명세 2 표 3행 | 알림 일곱 가지의 실제 꼴에 바깥 글을 넣어도 세 채널 모두 무력화된다 | 위 세 줄의 자리 — 테스트 `NotificationKindsNeutralizedTest`(:105 · :114) | 닫음 |
| TM1 | 명세 2 표 4행 | 메일은 글자 본문(지금의 `asText`)을 함께 싣는다 | `main/notify/MailChannel.kt:54` — 테스트 `MailHtmlLayoutTest`(:28 · :38) · `MailHtmlRenderFailureTest`(:36) | 닫음 |
| TM1 | 명세 2 표 4행 | 메일 제목 줄은 지금과 같다(표시 포함 · 200자) | `main/notify/MailChannel.kt:28` — 테스트 `MailHtmlLayoutTest`(:45) · `MailDashboardLayoutTest`(:351 안의 단언) | 닫음 |
| TM1 | 명세 2 표 5행 | 메일 HTML 은 바깥 이미지 · 글꼴 · 스크립트 · 스타일 파일을 부르지 않는다(인라인 스타일만) | `main/notify/MailHtml.kt:274-313`(바깥 주소 없음 · 조건부 주석 :285 · :311) — 테스트 `MailHtmlLayoutTest`(:102) · `MailDashboardLayoutTest`(:337) | 닫음 |
| TM1 | 명세 2 표 6행 | 디스코드 한도(제목 256 · 설명 4096 · 칸 25 · 합 6000 · content 2000)를 넘으면 자르고 잘렸음을 드러낸다 | `main/notify/WebhookChannels.kt:99-140` · `fit` `main/notify/Notification.kt:67-71` — 테스트 `DiscordEmbedTest`(:66 · :99 · :108 · :118 · :130 · :141) | 닫음 |
| TM1 | 명세 2 표 6행 | 슬랙 한도(블록 50 · header 150 · section 3000 · 칸 10 · 칸 2000 · text 4000)를 넘으면 자르고 잘렸음을 드러낸다 | `main/notify/WebhookChannels.kt:159-212` — 테스트 `SlackBlocksTest`(:93 · :102 · :112 · :122) | 닫음 |
| TM1 | 명세 2 표 6행 | 메일 제목의 길이 한도 | `main/notify/MailChannel.kt:28`(`take(200)` — 지금과 같음) — 테스트 `MailHtmlLayoutTest`(:45 · 300자 제목) | 닫음 |
| TM1 | 명세 2 표 7행 | 비밀값 · 웹훅 주소 · IP 가 본문 · 로그에 실리지 않는다 | `main/notify/WebhookChannels.kt:24,42,47,50,66`(고정 문구 · 예외 이름만) · `main/notify/MailChannel.kt:32`(예외 이름만) — 테스트 `PrettyFallbackTest`(:165) · `WebhookChannelsTest`(:55 · :61 · :90 · :97) | 닫음 |
| TM1 | 명세 기본 · log 13:06 ② | 디스코드 `content` 는 표시와 제목 한 줄, 본문은 임베드에만 | `main/notify/WebhookChannels.kt:123-127` — 테스트 `DiscordEmbedTest`(:56 · :66) · `WebhookChannelsTest`(:43) | 닫음 |
| TM1 | 명세 기본 | 슬랙 최상위 `text` 는 지금의 글 전체 | `main/notify/WebhookChannels.kt:186,191` — 테스트 `SlackBlocksTest`(:29) | 닫음 |
| TM1 | 명세 기본 · log 13:06 ① | 메일 채널은 HTML 부품을 생성자의 마지막 인자로 받는다(기본값 = 정해진 레이아웃) | `main/notify/MailChannel.kt:22` — 테스트 `MailHtmlRenderFailureTest`(:36 · :45) | 닫음 |
| TM1 | 명세 기본 · log 13:06 ① | 테스트의 가짜 메일 발신기가 MIME 메일도 기록한다 | `test/settings/SettingsFakes.kt:123-137`(`send(vararg MimeMessage)`) | 닫음 |
| TM1 | 명세 기본 | 심각도의 색은 세 채널이 같은 값을 쓴다 | `main/notify/Notification.kt:16-20`(`severityColor`) — 메일 `main/notify/MailHtml.kt:275` · 디스코드 `main/notify/WebhookChannels.kt:105` · 슬랙은 색 칸이 없어 머리의 표시 글(`:155` 주석 · `:179`) — 테스트 `MailHtmlLayoutTest`(:114) · `DiscordEmbedTest`(:49) · `SlackBlocksTest`(:38) | 닫음 |
| TM1 | 명세 디자인 A 「그리는 것」 | 흰 카드 · 맨 위 심각도 색 선 · 심각도 배지(기호 + 낱말) · "study-note" · 큰 제목 · 꼬리(보낸 시각 · 알림 서버) | `main/notify/MailHtml.kt:286-309` · 배지 `:50-54` — 테스트 `MailDashboardLayoutTest`(:293 · :471) | 닫음 |
| TM1 | 명세 디자인 A 「그리는 것」 | 대상의 줄: 상태 점 · 이름 · 상태 칩 · 굵은 지속 시간 · 설명은 아래 줄 | `main/notify/MailHtml.kt:173-193` · 읽기 `:103-121` — 테스트 `MailDashboardLayoutTest`(:255 · :269 · :286) | 닫음 |
| TM1 | 명세 디자인 A 「그리는 것」 | 하루 요약의 숫자 카드(정상 · 장애 · 확인 전 · 24시간 DOWN) | `main/notify/MailHtml.kt:138-171` — 테스트 `MailDashboardLayoutTest`(:193) | 닫음 |
| TM1 | 명세 디자인 A 「그리는 것」 | 그 밖의 `이름: 값` 줄은 두 칸 줄, 문장은 문단(강조 상자) | `main/notify/MailHtml.kt:122-128,196-219,240-243` — 테스트 `MailHtmlLayoutTest`(:84) | 닫음 |
| TM1 | 명세 디자인 A 「지킬 것」 1행 | 읽어 내지 못하면 원래 줄을 그대로 — 본문의 어떤 줄도 사라지지 않는다 | `main/notify/MailHtml.kt:103-129`(못 읽으면 `Sentence`) · `:224-268` — 테스트 `MailDashboardLayoutTest`(:122 · :139) | 닫음 |
| TM1 | 명세 디자인 A 「지킬 것」 1행 | 숫자 카드는 그 줄에서 읽은 수일 때만 · 못 읽으면 카드 없음 | `main/notify/MailHtml.kt:141-148` — 테스트 `MailDashboardLayoutTest`(:193 · :207) | 닫음 |
| TM1 | 명세 디자인 A 「지킬 것」 2행 | 본문에 없는 정보(그래프 · 가동률 · 지어낸 수)를 그리지 않는다 | `main/notify/MailHtml.kt:138-158`(카드는 본문 · 제목에서 읽은 글만) — 테스트 `MailDashboardLayoutTest`(:207 · :223) | 닫음 |
| TM1 | 명세 디자인 A 「지킬 것」 3행 | 읽어 낸 조각마다 무력화 | `main/notify/MailHtml.kt:180,185,202-203,206,217,297,302` — 테스트 `MailDashboardLayoutTest`(:305) | 닫음 |
| TM1 | 명세 디자인 A 「지킬 것」 4행 | 심각도를 색만으로 말하지 않는다(배지의 낱말) | `main/notify/MailHtml.kt:50-54,292` — 테스트 `MailDashboardLayoutTest`(:293) | 닫음 |
| TM1 | 명세 디자인 A 「지킬 것」 4행 | 좁은 화면(390px)에서 긴 이름 · 값이 넘치지 않는다 · 대비 4.5 이상 | `main/notify/MailHtml.kt:22`(`WRAP`) · 색 `:25-28,57-61` — 테스트 없음(명세가 스크린샷으로 지킴) · 스크린샷 확인 log 15:34(390px 넘침 없음) · 대비는 시안 워커의 28짝 확인(log 14:26) — 구현된 색으로 다시 잰 기록은 찾지 못함 | 열림 |
| TM1 | 명세 리뷰 뒤 계약 1행 | 감시의 꾸밈은 알림 서버가 스스로 만든 알림에만(다른 서버의 사건은 이름-값 줄과 문장으로만) | `main/notify/MailHtml.kt:91,140,233` — 테스트 `MailDashboardLayoutTest`(:362 · :377 · :389) | 닫음 |
| TM1 | 명세 리뷰 뒤 계약 2행 | `대상 N개:` 줄이 둘 이상이면 첫 줄만 이름표, 나머지는 원래 글 | `main/notify/MailHtml.kt:104,235-236` — 테스트 `MailDashboardLayoutTest`(:397) | 닫음 |
| TM1 | 명세 리뷰 뒤 계약 3행 | 장애 묶음의 `- 이름:` 줄 수가 제목의 N 과 다르면 묶음의 꾸밈 없이 원래 줄로 | `main/notify/MailHtml.kt:232-234` — 테스트 `MailDashboardLayoutTest`(:409) | 닫음 |
| TM1 | 명세 리뷰 뒤 계약 4행 | 대상 이름도 방향을 가둔다 | `main/notify/MailHtml.kt:180`(`outside(row.name)`) — 테스트 `MailDashboardLayoutTest`(:427) | 닫음 |
| TM1 | 명세 리뷰 뒤 계약 5행 | 숫자 카드의 수가 0 이면 흐린 색 | `main/notify/MailHtml.kt:166` — 테스트 `MailDashboardLayoutTest`(:450) | 닫음 |
| TM1 | 명세 리뷰 뒤 「테스트의 빈 곳」 | 복구 카드의 이름 칸 = 제목에서 `복구: ` 를 뗀 이름 | `main/notify/MailHtml.kt:150-153` — 테스트 `MailDashboardLayoutTest`(:463) | 닫음 |
| TM1 | 명세 리뷰 뒤 「테스트의 빈 곳」 | 꼬리에 보낸 시각(한국 시각) | `main/notify/MailHtml.kt:17,309` — 테스트 `MailDashboardLayoutTest`(:471) | 닫음 |
| TM1 | 명세 리뷰 뒤 「테스트의 빈 곳」 | 같은 낱말이 다른 곳에 있어도 줄이 사라지면 잡는다(차례대로 찾기) | 테스트 `MailDashboardLayoutTest`(:139 — 문구를 조금씩 바꾼 본문) · 차례대로 찾는 받침 함수의 줄은 확인하지 않음 | 닫음 |
| TM1 | 명세 재점검 뒤 계약 1행 | 출처 판정은 제목 안의 줄바꿈(`\n` · `\r` · U+2028 · U+2029 · U+0085)에 속지 않는다 · 출처 칩은 남는다 | `main/notify/MailHtml.kt:82,91` — 테스트 `MailDashboardLayoutTest`(:517 · :529) | 닫음 |
| TM1 | 명세 재점검 뒤 계약 2행 | 대상 줄로 읽는 것은 하루 요약과 (줄 수가 맞는) 장애 묶음뿐 | `main/notify/MailHtml.kt:94,237-239` — 테스트 `MailDashboardLayoutTest`(:540 · :409) | 닫음 |
| TM1 | 명세 1 · 9 M1 다음 task 영향 | 설정 변경 알림(A1)도 같은 틀로 그린다 — 줄 꼴만 확인 | 테스트 `MailDashboardLayoutTest`(:553 — 설정 변경 · 백업 실패) · 디스코드 받침 `test/settings/RevisionLab.kt`(`discordTexts` — `fa0acf6`) | 닫음 |
| TM1 | 명세 9 M1 끝났을 때의 모습 | alert PR 하나 | alert PR #12 — 19:44 병합(`a1bb009`) · 19:49 배포 성공(log 19:52) | 닫음 |
| TM1 | 명세 9 M1 끝났을 때의 모습 · 명세 5 「눈으로」 | 알림의 종류마다 메일 스크린샷 · 디스코드 · 슬랙의 본문 견본을 보이고 확인을 받은 뒤 병합 | 견본 `scratchpad/m1-shots/`(log 13:54) · 디자인 A 의 스크린샷(log 15:34) · 사용자 확인: 디자인 A 선택(14:49) — 구현 뒤 일곱 가지 스크린샷에 대한 사용자의 확인 발언은 log 에서 찾지 못함 | 열림 |
| TM1 | 명세 5 「배포 뒤」 · 가정 2 | 시험 발송으로 세 채널에 한 번 | 메일: 12-10 21:01 시험 발송 1건 · 설정 변경 알림 4건이 `delivered_by = mail` 로 나감(알림 서버의 기록) — 받은 메일의 모습은 메인이 확인하지 못함(사용자의 메일함) · 디스코드 · 슬랙: 운영에 채널이 없어("설정 안 됨") 확인할 수 없음 | 열림 |

## 고장 내기

## 리뷰 ledger

## 생략한 검증

## 완료 요약

### 무엇이 됐나

알림 서버의 모든 알림이 채널마다 그 채널의 꼴로 나간다 — 메일은 시안 A(대시보드형)의 HTML 과 글자 본문을 함께(multipart/alternative), 디스코드는 임베드(`content` 는 표시와 제목 한 줄), 슬랙은 블록(+ 최상위 `text` 에 글 전체). 꾸민 본문을 만들지 못하거나 웹훅이 400 으로 거절하면 글자로 나간다. alert PR #12 로 19:44 병합 · 19:49 배포(`a1bb009`) · 전체 333 통과 · 실패 0 · 건너뜀 0(log 19:52). 운영에서는 12-10 21:01 에 시험 발송 1건과 설정 변경 알림 4건이 mail 로 나갔다(`delivered_by = mail`).

### 핵심 diff — before(`ed9f45c`) / after(`origin/main` = `a1bb009`)

**메일 채널 — `notify/MailChannel.kt`**

before:
```kotlin
    override val name = "mail"
    override fun send(notification: Notification) {
        sender.send(SimpleMailMessage().apply {
            from = this@MailChannel.from
            setTo(this@MailChannel.to)
            subject = "${marker(notification)} ${notification.title}".take(200)
            text = notification.asText()
        })
    }
```

after:
```kotlin
    private val renderHtml: (Notification) -> String = { mailHtml(it, Instant.now()) },
) : NotificationChannel {
    override val name = "mail"
    private val log = LoggerFactory.getLogger("alert")

    override fun send(notification: Notification) {
        val subject = "${marker(notification)} ${notification.title}".take(200)
        val html = try {
            renderHtml(notification)
        } catch (error: Exception) {
            log.warn("alert:alert:mail html failed ({}) — sending plain text", error.javaClass.simpleName)
            null
        }
        if (html == null) {
            sender.send(SimpleMailMessage().apply {
                from = this@MailChannel.from
                setTo(this@MailChannel.to)
                this.subject = subject
                text = notification.asText()
            })
            return
        }
        // 조립의 실패(틀린 주소 설정 등)는 글자 메일 길(SimpleMailMessage → MimeMailMessage)과 같은 MailParseException 으로 —
        // 시험 발송의 사유(mail_failed)가 길에 따라 바뀌지 않게
        val message = try {
            sender.createMimeMessage().also { message ->
                MimeMessageHelper(message, Charsets.UTF_8.name()).apply {
                    setFrom(from)
                    setTo(to)
                    setSubject(subject)
                }
                // 글자가 앞 · HTML 이 뒤 — alternative 에서는 뒤의 것을 더 낫다고 보고 그릴 수 있는 앱은 HTML 을 그린다
                message.setContent(MimeMultipart("alternative", textPart(notification.asText(), "plain"), textPart(html, "html")))
            }
        } catch (error: MessagingException) {
            throw MailParseException(error)
        }
        sender.send(message)
    }
```

**웹훅의 400 → 글자 재전송 — `notify/WebhookChannels.kt`**

before:
```kotlin
    override fun send(notification: Notification) {
        val request = HttpRequest.newBuilder(uri)
            .timeout(timeout)
            .header("Content-Type", "application/json")
            .POST(HttpRequest.BodyPublishers.ofString(objectMapper.writeValueAsString(payload(notification))))
            .build()
```

after:
```kotlin
    override fun send(notification: Notification) {
        val pretty = try {
            objectMapper.writeValueAsString(payload(notification))
        } catch (error: Exception) {
            log.warn("alert:alert:{} formatted body failed ({}) — sending plain text", name, error.javaClass.simpleName)
            null
        }
        var status = pretty?.let { post(it) }
        if (status == null || status == 400) {
            if (status == 400) log.warn("alert:alert:{} rejected formatted body (status 400) — resending as plain text", name)
            status = post(objectMapper.writeValueAsString(plainPayload(notification)))
        }
        if (status !in 200..299) throw WebhookFailure("$name webhook status $status", "status $status")
    }
```

**디스코드 · 슬랙의 본문 — `notify/WebhookChannels.kt`**

before:
```kotlin
/** 디스코드 웹훅 — content 는 2000자 제한 */
class DiscordChannel(webhookUrl: String, objectMapper: ObjectMapper, timeout: Duration = Duration.ofSeconds(5)) :
    WebhookChannel("discord", webhookUrl, objectMapper, timeout) {
    override fun payload(notification: Notification) =
        mapOf("content" to "${marker(notification)} ${notification.asText()}".take(1900))
}

/** 슬랙 인커밍 웹훅 */
class SlackChannel(webhookUrl: String, objectMapper: ObjectMapper, timeout: Duration = Duration.ofSeconds(5)) :
    WebhookChannel("slack", webhookUrl, objectMapper, timeout) {
    override fun payload(notification: Notification) =
        mapOf("text" to "${marker(notification)} ${notification.asText()}".take(3000))
}
```

after(디스코드의 반환 · 슬랙의 mrkdwn 과 반환 — 일부):
```kotlin
        return mapOf(
            "content" to prefix + title,                                 // 임베드 제목과 같은 한 줄(256자 안) — 2000자 안
            "embeds" to listOf(embed),
            "allowed_mentions" to NO_MENTIONS,
        )
```
```kotlin
        return mapOf("text" to fallbackText(notification), "blocks" to blocks)
    }

    override fun plainPayload(notification: Notification): Map<String, Any> = mapOf("text" to fallbackText(notification))
```
```kotlin
    private fun mrkdwn(text: String) = mapOf("type" to "mrkdwn", "text" to text, "verbatim" to true)
```

**메일의 HTML — `notify/MailHtml.kt`**: before 없음(새 파일, 313줄). after 에서 출처 판정과 대상 줄을 읽는 조건(리뷰 · 재점검 뒤 계약):
```kotlin
// 알림 서버가 스스로 만드는 제목(응답 없음: · 복구: · 아직 응답 없음: · 하루 요약 — · 시험 알림 · 설정 변경: · alert.db 백업 …)은 `[` 로 시작하지 않는다
private fun fromAnotherServer(notification: Notification) = notification.title.startsWith("[")
```
```kotlin
    // 장애 묶음은 대상 줄 수가 제목의 N 과 같을 때만 — 사유에 줄바꿈이 들어 없는 대상이 생기지 않게
    val downGroup = !fromAnotherServer(notification) && DOWN_GROUP_TITLE.matchEntire(notification.title)?.groupValues?.get(1)?.toIntOrNull() ==
        lines.count { it.startsWith("- ") && it.contains(": ") }
    // 대상 수 줄은 카드로 쓴 첫 줄만 이름표로 — 둘째부터는 원래 글 그대로
    val countIndex = if (cards.isNotEmpty()) lines.indexOfFirst { COUNT_LINE.matches(it) } else -1
    // 대상 줄(점 · 칩 · 지속 시간)로 읽는 것은 하루 요약과 줄 수가 맞는 장애 묶음의 본문뿐 — 그 밖의 '- x: 정상' 은 이름-값 줄로
    val readsTargets = isDailySummary(notification) || downGroup
```

그 밖에 바뀐 파일: `notify/Notification.kt`(+61 — 심각도 색 · `bodyLines` · `fit` · `escapedPieces` · `oneLine`) · README 한 줄 · 테스트 8 파일 새로(`notify/`) · `settings/` 테스트 받침 다섯(`SettingsFakes` · `RevisionLab` 외). 합계 19 파일 +2522 −28(`git diff --stat ed9f45c a1bb009`).

### 배운 것

- 슬랙 블록의 mrkdwn 은 기본으로 맨 글자 `@here` · `@channel` 을 멘션으로 푼다 — 최상위 `text` 만 보내던 때는 없던 위험이 블록으로 옮기며 생겼다(log 14:08 F1). 글자가 남았는지만 보는 테스트는 이 회귀를 잡지 못했다.
- 메일을 MIME 으로 바꾸자 주소 설정이 틀렸을 때의 예외 갈래가 바뀌어 시험 발송의 사유가 `mail_failed` → `failed` 로 달라졌다(log 14:08 F2) — 예전 길과 같은 예외로 감싸 고쳤다.
- 본문의 글에서 상태 · 수를 읽어 그리는 꾸밈은 바깥 서버가 감시 요약처럼 보이는 메일을 만들 길을 연다 — 출처 판정을 정규식의 `.`(줄바꿈과 맞지 않음)에 기대면 제목의 줄바꿈으로 비켜 간다(log 15:58 · 16:41 B1).
- 본문의 자리를 옮기면(디스코드 `content` → 임베드) 그 자리만 읽던 다른 테스트 받침이 조용히 빈 글을 읽는다 — 병합 뒤 6 실패의 원인(log 19:52).

### 남은 빚 / 이월

- 긴급 경로가 아니라 "생략한 검증"(빚)은 없다. 안전선 ②를 못 한 사유: log 에 없음.
- 운영 확인이 남았다 — 위 요구 대조의 `열림` 줄.

### 확인하지 않은 것과 알아야 할 위험

- 받은 메일의 실제 모습(메일 앱마다 — Gmail · Outlook · 어두운 모드 · 색 뒤집기) — 사용자의 메일함에서만 볼 수 있어 메인은 보지 못했다. 운영 기록으로 확인된 것은 메일 5건이 mail 로 나갔다는 것까지.
- 디스코드가 임베드를, 슬랙이 블록을 지금의 웹훅 주소에서 받아 주는지 — 운영에 두 채널이 "설정 안 됨"이라 확인할 수 없었다(가정 2). 거절되면 400 → 글자 재전송이 막지만, 그 길 자체도 실제 채널에서 돈 적이 없다.
- 웹훅의 "꾸민 본문을 만들다 실패하면 글자로"(`WebhookChannels.kt:39-44`)를 직접 보는 테스트를 찾지 못했다.
- 슬랙 header 의 `plain_text` 무력화(log 13:54 워커가 밝힌 위험) — 그 뒤 확인한 기록이 log 에 없다.
- 디자인 A 를 구현한 뒤의 대비 4.5 를 구현된 색으로 다시 잰 기록이 없다(시안 단계에서만 28짝 확인).
- 출처 판정 함수 `fromAnotherServer` 만 옛 식으로 되돌리는 고장 내기가 살아남는다 — 감시의 꾸밈이 특정 제목에서만 일어나 그 함수가 둘째 방어선이 됐기 때문(log 17:42). 제목 판정이 넓어지면 이 방어선이 다시 첫째가 된다.
- `renderHtml` 밖(MIME 조립)의 예외는 글자 메일로 바꾸지 않는다 — 리뷰어 판단으로 계약 위반이 아님(같은 주소는 글자 메일로도 실패, log 14:08).

### 뺀 것과 다시 더할 조건

- 슬랙의 색 띠 — 블록에 색 칸이 없다(legacy attachments 를 쓰게 되면).
- 어두운 모드 전용 스타일 — 메일 앱에서 흰 카드가 읽기 어렵다는 보고가 오면.
- 디스코드 마크다운 전체 무력화(상대 시각 · 채널 알약 · 작은 글 · 스포일러는 그대로 그려짐 · 핑은 나가지 않음 — README 에 적음) — 바깥 글이 그 꾸밈으로 오해를 부르는 일이 보이면.
- 메일 꼬리의 어드민 링크 — 주소 설정이 하나 더 든다(사용자가 원하면).
- 알림마다 다른 전용 레이아웃(그래프 · 버튼) · 메일의 수신자별 설정 — 명세가 뒤로 미룸.

### 더 나은 대안

- 알림에 종류 칸(`kind`)을 두는 것 — 지금은 `Notification` 에 종류가 없어 메일이 제목의 꼴(`[` · `하루 요약 —` · `응답 없음: 대상 N개` · `복구:`)로 출처와 종류를 가른다(`MailHtml.kt:88` 주석). 종류를 만드는 쪽이 정해 주면 제목 문구가 바뀌어도 꾸밈이 조용히 꺼지지 않고, 출처 판정이 글의 꼴에 기대지 않는다. (이번에는 명세가 "알림을 만드는 곳을 고치지 않는다"로 막음.)
- 본문을 글이 아니라 구조(대상 목록 · 수)로 넘기는 것 — 지금은 본문의 글을 정규식으로 다시 읽는다(`MailHtml.kt:75-82`).

### 이번 변경의 `단순화:` 주석

- `main/notify/MailHtml.kt:113` — 상태 뒤의 설명을 ` — ` · ` · ` 에서 나눠 한 줄씩 그린다(사유 안의 ` — ` 도 나뉜다) · 다시 볼 조건: 사유의 문장이 나뉘어 읽기 어려운 일이 보이면 첫 나눔에서만 나눈다.
- `main/notify/WebhookChannels.kt:106` — 디스코드에서 문단은 모두 설명에, "이름: 값" 칸은 그 아래에 모은다(섞인 본문은 차례가 바뀐다) · 다시 볼 조건: 차례가 뜻을 갖는 알림이 생기면 그 본문은 칸 없이 설명에 차례대로.

(`git diff ed9f45c a1bb009` 의 더한 줄에서 `단순화:` 는 이 둘뿐.)

### NEXT 로 넘길 후보

| 후보 | 어디서 | 왜 지금 하지 않았나 |
|---|---|---|
| 디스코드 · 슬랙 채널을 둔 뒤 시험 발송으로 임베드 · 블록이 받아들여지는지 확인 | 명세 5 「배포 뒤」 · 가정 2 · log 19:52 | 운영에 두 채널이 "설정 안 됨" |
| 받은 메일의 실제 모습 확인(메일 앱 · 좁은 화면 · 어두운 모드) | 명세 5 · 디자인 A 「기본」 · log 19:52 | 사용자의 메일함에서만 보인다 — 사용자 확인 필요 |
| 하루 요약 설명을 ` — ` · ` · ` 에서 나누는 단순화(사유 안의 기호도 나뉨) | 명세 「리뷰 뒤 계약」 후보 · `MailHtml.kt:113` | 지금 실제 사유에는 영향 없음 |
| 사유가 빈 장애 줄의 꾸밈 | 명세 「리뷰 뒤 계약」 후보 | 리뷰에서 후보로 판정(실제 꼴에 없음) |
| HTML 이 102KB 를 넘을 때 Gmail 의 잘림(사건 본문 1,500자를 짧은 줄로 채운 경우) | 명세 「리뷰 뒤 계약」 후보 | 실제 알림 크기와 멀다 — 후보 판정 |
| 강제로 색을 뒤집는 메일 앱 | 명세 「리뷰 뒤 계약」 후보 · 시안 C 의 위험(log 14:26) | 실제 메일 앱에서의 모습을 본 뒤 |
| `overflow-wrap` 을 지우는 메일 앱 | 명세 「리뷰 뒤 계약」 후보 | 〃 |
| 상태 칩을 꼴로 알아보는 테스트 | 명세 「리뷰 뒤 계약」 후보 | 낱말로 보는 테스트가 있어 후보 판정 |
| 둘째 `대상 N개:` 줄이 대상 표를 둘로 가르는 모양 | 명세 「재점검 뒤 계약」 후보 · log 16:41 | 실제 하루 요약에는 이 줄이 하나뿐 |
| 웹훅의 "꾸민 본문을 만들다 실패하면 글자로" 길을 직접 보는 테스트 | 이 초안의 요구 대조(테스트 찾지 못함) | 마감 조사에서 처음 드러남 |
| 슬랙 header 의 `plain_text` 무력화 확인 | log 13:54(구현 워커가 밝힌 위험) | 그 뒤 확인 기록 없음 |
| 구현된 색으로 대비 4.5 다시 재기 | 명세 디자인 A 「지킬 것」 4행 · log 14:26(시안에서만) | 테스트 없음 · 스크린샷으로 지킴 |
| 출처 판정 함수 `fromAnotherServer` 를 직접 지키는 테스트(살아남은 고장 내기) | log 17:42 | 지금은 둘째 방어선이라 첫째가 테스트로 지켜짐 |
| 알림에 종류 칸을 두어 제목의 꼴로 가르는 판정을 걷기 | `MailHtml.kt:88` 주석 · 위 "더 나은 대안" | 명세가 알림을 만드는 곳을 고치지 않기로 함 |
| 슬랙의 색 띠 · 어두운 모드 전용 스타일 · 디스코드 마크다운 전체 무력화 | log 13:54 "뺀 것" · log 14:08 낮음 | 위 "뺀 것" 의 조건 |
| 메일 꼬리의 어드민 링크 | 명세 「기본으로 정한 것」 | 주소 설정이 하나 더 든다 — 원하면 |
| 알림마다 다른 전용 레이아웃(그래프 · 버튼) · 메일의 수신자별 설정 | 명세 「기본으로 정한 것」 뒤로 미룬 것 | 명세 범위 밖 |
| 다른 작업과 같은 gradle 캐시를 쓰는 동시 실행 | log 13:16(테스트 워커가 밝힘) | 이 작업의 결함이 아님 — 흔들린 실행의 원인 후보로만 기록 |

참고: log 의 「리뷰 ledger」 · 「후보」 표는 비어 있다 — 리뷰의 지적과 후보는 타임라인(14:08 · 15:58 · 16:41 · 17:42)과 명세 「리뷰 뒤 계약」 · 「재점검 뒤 계약」 절에만 있다. 위 목록은 거기서 옮겼다.

### CS 이슈 후보

1. **슬랙 Block Kit 의 mrkdwn 은 기본으로 맨 글자 멘션을 푼다 (`verbatim`)**
   메시지를 최상위 `text` 에서 블록으로 옮기자, 바깥에서 온 글의 맨 글자 `@here` · `@channel` 이 실제 멘션이 될 수 있게 됐다 — 블록의 mrkdwn 글 객체는 `verbatim` 이 기본 false 라 슬랙이 자동으로 풀고, `& < >` 의 엔티티 무력화는 `<!channel>` 꼴만 막는다. 테스트가 "글자가 남았는가"만 봐서 통과했고, 리뷰어가 공식 문서를 열어 찾았다. 모든 mrkdwn 객체에 `verbatim: true` 를 두고 그 값을 단언하는 테스트로 막았다. (근거: log 12-10 14:08 F1 · 14:26)
2. **MIME 메일로 바꾸면 주소 오류의 예외 종류가 바뀐다**
   Spring 의 글자 메일 길(`SimpleMailMessage`)은 틀린 주소를 `MailParseException` 으로 내지만, `MimeMessageHelper` 로 직접 조립하면 `MessagingException`(또는 그 아래)이 그대로 나와 위에서 예외 종류로 사유를 가르던 코드(시험 발송의 `mail_failed`)가 `failed` 로 갈렸다. 조립을 같은 예외로 감싸 갈래를 맞췄다. 전송 방식을 바꿀 때 예외 계약도 함께 바뀐다는 사례. (근거: log 12-10 14:08 F2 · 14:26)
3. **정규식의 `.` 은 줄바꿈(LF · CR · U+2028 · U+2029 · U+0085)과 맞지 않는다 — 보안 판정이 그것에 기대면 우회된다**
   제목이 `[출처] …` 꼴이면 바깥 사건으로 보는 판정이 `^\[(...)\] (.+)$` 에 기대어, 제목 가운데 줄바꿈이 든 사건은 판정을 비켜 가 감시 요약처럼 꾸며지고 출처 칩도 사라졌다. 판정을 접두 검사(`startsWith("[")`)로 바꾸고 그리는 쪽 식은 `(?s)` 로 했다. 입력 정규화가 없는 접수 경로에서 줄 단위 정규식으로 신뢰 경계를 가를 때의 함정. (근거: log 12-10 16:41 B1 · 17:42)
4. **받는 쪽이 본문의 꼴을 거절할 때만 다른 꼴로 재전송한다 — 400 과 429 · 5xx 를 가르는 이유**
   꾸민 본문이 거절되면 글자로 한 번 다시 보내되 400(본문의 꼴이 틀림)일 때만 하고, 429 는 속도 제한을 더 건드리고 5xx · 시간 제한은 같은 알림을 두 번 보낼 수 있어 다시 보내지 않는다. 처음엔 "4xx 면 재전송"이었다가 429 가 4xx 라 좁혔다. 재시도를 상태 코드의 의미별로 가르는 신뢰성 사례. (근거: log 12-10 13:06 ③ · 13:16 고장 내기)
5. **데이터를 옮기면 그 자리만 읽던 테스트 받침이 조용히 빈 값을 읽는다**
   디스코드 본문이 `content` 에서 임베드로 옮겨진 뒤, 다른 기능의 테스트 받침이 `content` 만 읽어 병합 뒤 여섯 테스트가 실패했다 — 실제 결함은 없었고 받침을 `content` + 임베드로 고치자 비밀 누출 검사가 임베드까지 보게 되어 오히려 세졌다. 반대로 받침이 "없으면 통과"였다면 조용히 약해졌을 것. 테스트 신뢰성(그린 위장)의 사례. (근거: log 12-10 19:52)

(아카이브 파일은 쓰지 않았다. 카드로 쓸 때 원 식별자 목록에 넣을 것: 저장소 이름 · `MailChannel` · `MailHtml` · `WebhookChannels` · `RevisionLab` · `EventIntake` 등 — issue-archive §1.)
