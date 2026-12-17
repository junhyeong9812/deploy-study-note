# log — AI 게이트 마무리 (ai-gate)

> 사용자의 순서 6번. 초안 `2026-12-02/ai-gate-draft.md` 의 남은 것을 끝까지: 옛 통로 삭제 · 넘김의 판정을 한 곳으로 · LLM 서버(`.164`)의 상태에 따른 실시간 길 고르기.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-13 13:57 | 현황 조사 워커(Opus · 읽기만) 회수 | 초안의 넷 가운데 "방문자도 Claude 로"만 운영(backend #56 · front #62 — 실행 자리의 새 용도가 아니라 backend Redis 계수 하루 20 · 주소당 5) · 옛 통로 `ClaudeBridgeClient.kt`(51줄)는 `origin/main` 에 남아 있으나 운영에서는 고르지 않는 갈래(`EscalateConfiguration.kt:28` — 실행 자리가 있으면 실행 자리 · 기동 로그 `runner (auto=true)`) · front `ChatPanel.tsx:42` 의 "Claude 브리지 오프라인" 문구는 살아 있는 길(`escalate_unavailable`)의 글 · 판정이 흩어진 곳: `EscalateConfiguration.kt:19-37` · `ChatService.kt:466-489,528,542-552` · `ChatController.kt:232-270` · `VisitorQuotaConfiguration.kt:32-37` · `StudyConfiguration.kt:37-39` · 스위치는 어느 저장소에도 코드 없음 |
| 12-13 15:22 | 설계 조사 워커(Opus · 읽기만) 회수 | **`.164` 가 꺼져 있는 동안**: 검색의 질의 다듬기가 검색 앞에서 동기로 불려 **모든 검색이 약 2초 늦다**(`LlmClient.kt:23` 연결 2초) · 채팅 · 채점 의견은 연결 3초(`LlmChatStreamClient.kt:39`) 뒤 Claude 로 넘어감 · 옛 계약 글자 흐름과 "wrapper 는 살아 있고 Ollama 만 죽음"(`start` 뒤 `error upstream`)은 넘기지 않음 · 채점 제안은 늘 Claude(로컬과 무관). Claude 쪽에서 먼저 바닥나는 것: 실행 자리의 동시 1건(`claude runner/server.py:287-289` — 줄 서지 않고 429) → 용도 `chat` 의 시간당 10(주인 · 방문자 · 채점 의견 합). 12-13 운영 로그의 `rewrite fallback: ServiceUnavailable` 은 wrapper 의 503(켜져 있었고 바빴음). llm 의 헬스: `GET /health` → 200 `ok` / 503 `ollama_unreachable` / 503 `model_missing`. **llm 의 상태를 `/api/health/dependencies` 에 넣으면 안 된다**(alert 의 `backend-deps` 감시가 전부 UP 이어야 정상으로 봄 — 매일 꺼질 때마다 알림). 특성 테스트가 없는 곳 넷: 질의 다듬기의 물러남 · Ollama 만 죽었을 때 넘기지 않음 · 넘기기까지의 시간 · 옛 계약 길은 넘기지 않음 |
| 12-13 17:24 | 사용자의 말과 답(`decisions.md`): "이건 3번까지 해야 마무리하는 거 아니야? 그렇게 서버 상태 확인해서 이를 바탕으로 요청 라우팅을 실시간화하면 되는 거잖아? 그리고 main 에도 다 적용해야 되는 거 아니야?" → 상태 확인 = **"1번으로 하고 이때 메모리에 164 의 상태를 실시간으로 상태를 메모리에 보존하면 되지 않을까"**(= 백엔드가 주기적으로 확인해 메모리에 간직) · 범위 = **셋으로, 스위치는 없이** · main = **게이트 작업을 main 까지 병합** → 작업 폴더를 열고 명세를 씀 | 사람이 켜는 스위치는 만들지 않는다(듀얼 부팅의 "윈도우로 쓰는 중" = 꺼짐 — 상태 확인이 덮는다) · 꺼진 동안 알림을 잠재우는 일은 알림 서버 쪽의 별개 숙제(NEXT) |
| 12-13 18:52 | 사용자: "진행하자"(세 명세 — 통신 지도의 다시 쓴 판 · AI 게이트 마무리 · PR 검사와 main 보호) → `set-state`(SPEC=1 · auto) · 작업 트리 · 구현 워커 시작 | 셋을 나란히(저장소가 겹치지 않음: observe · admin = 통신 지도 / backend · front = AI 게이트 / llm = PR 검사) |
| 12-13 20:37 | **task 01(특성 테스트)**: 테스트 워커(Opus · 18:54 ~ 19:24 — 새 테스트 8 · 고장 내기 8줄) 회수 → 메인 회수 시작(고장 내기 한 건 + git 이 있는 환경에서 전체) | 넘김 조건의 조합 표: 위키 채팅은 거의 덮여 있었고 **학습 채팅과 채점 의견의 표(각 48칸) · 연결 뒤의 실패(실제 HTTP) · 옛 계약의 흐름 · 질의 다듬기의 물러남 · 채점 의견의 넘김이 실패해도 계수를 되돌리지 않음**이 비어 있었다 → 더함. 전체 1,631 · 실패 0 · 건너뜀 1(워커). **명세의 서술과 다른 지금의 동작 다섯**(테스트는 실제 동작으로 고정): ① 질의 다듬기의 "검색이 실패하지 않음"은 `SearchService` 가 아니라 `LlmClient` 의 catch 하나가 지킨다 — task 04 에서 다듬기를 건너뛰게 할 때 이 물러남을 옮겨야 한다 ② 읽기 시간 초과(7초)도 같은 물러남 ③ **채점 의견에서 넘기지 못하면 코드는 `unavailable`**(채팅의 `llm_unreachable` 이 아니다 — 명세 task 04 의 "`llm_unreachable` 류"를 용도마다의 코드로 읽는다) ④ 옛 계약 길은 주인 판정 · 방문자 주소를 아예 읽지 않는다 ⑤ `ChatEscalateOwnerTest` 의 머리 주석이 옛 통로를 가리킴(task 02 대상). **고정하지 못한 것**: 연결 시간 제한의 값(채팅 3초 · 다듬기 2초)은 private 필드 안이라 값으로 고정하지 않음(시간을 재는 테스트를 쓰지 않음) |
| 12-13 22:03 | task 01: 메인 회수(고장 내기: `ChatService.kt:489` 의 `>=` 를 `>` 로 → `ChatAutoEscalateTest` 22 가운데 2 실패 → 사본으로 되돌림 · `cmp` 같음 · `git diff -- src/main` 비어 있음 / git 이 있는 환경에서 전체 1,631 · 실패 0 · 건너뜀 1 다시 셈) → 커밋 `7525674` → push 전 검사(파일 6 · 걸린 것 0) → push → **backend PR #73**(병합 전). task 02: 작업 트리 둘(backend `refactor/remove-claude-bridge` — 01 의 가지 위에 · front `fix/escalate-unavailable-wording`) → 구현 워커 둘(Opus) 회수 → 메인 회수 시작 | **02 backend**(워커 · 21:11 ~ 21:28): `ClaudeBridgeClient.kt` 51줄 삭제 · `EscalateConfiguration` 이 늘 실행 자리를 돌려줌(설정이 빈 실행 자리가 곧 "넘김 없음" — `available=false` · `ask` 는 네트워크에 닿지 않고 UNAVAILABLE: 새 클래스를 만들지 않음) · compose 의 두 줄 · README · `.env.example` · 기동 로그는 `runner` / `none` 둘 · 옛 통로 자체를 시험하던 테스트 둘은 지우거나 "옛 설정이 남아도 실행 자리를 쓴다"로 바꿈 · `available=true, autoEscalation=false` 의 칸은 남김(이름표만 "단추만" — 두 속성을 따로 읽는 곳이 있어 task 03 에서 섞으면 이 칸이 잡는다) · 새 테스트 넷 · 전체 1,633 · 실패 0(워커). **02 front**(워커 · ~ 21:13): 문구 "지금은 로컬 답변만 가능합니다 (Claude 브리지 오프라인)." → **"지금은 Claude에게 물을 수 없어 로컬 답변만 가능합니다."** · 그 글을 고정한 테스트 둘 · 채팅 밖의 실패 1 스위트(`@codemirror/*` 가 원래 저장소의 `node_modules` 에 없어서 — 이 변경과 무관 · 메인이 채팅 쪽만 다시 돌림) |
| 12-13 22:23 | task 02: 메인 회수(고장 내기: 기동 로그의 `none` 갈래를 없앰 → `EscalateWiring*` 6 가운데 1 실패 → 사본으로 되돌림 · `cmp` 같음 / 전체 1,633 · 실패 0 · 건너뜀 1 다시 셈 · main · compose · README · `.env.example` 에 옛 이름 0건 / front 채팅 170 통과) → 커밋(backend `4750bf9` · `5cb7166` / front `aa1ee21`) → Opus(~ 22:22) ∥ codex 종합 → 반영 워커(Opus) 시작 | **반드시 필요 0건**. 설정 조합의 전후 표(Opus): 달라지는 곳은 "실행 자리가 완전하지 않으면서 옛 통로의 주소가 설정된 환경" 셋뿐 — 단추의 답이 `escalate_failed` 에서 `escalate_unavailable` 로 · 운영은 그 칸이 아니다(기동 로그 `runner (auto=true)`). 판정: **C1**(codex — 주소는 있고 비밀값만 빈 경우의 배선 시험 없음 · 검증 · 낮음) → **기각**: 그 조건은 `ClaudeRunnerClientTest.kt:313-323` 이 단위에서 `available=false` 로 고정한다 / **R1**(`TESTING-visitor-escalation.md:90` 이 지운 변수를 가리킴 · 문서 · 낮음) → 지금 고친다 / **R2**(front 테스트 이름 "문구는 지금 그대로"가 사실과 반대 · 낮음) → 지금 고친다 / **R3**(`EscalateWiringTest.kt:80-83` 의 주석이 테스트가 하는 일과 다름 · 낮음) → 지금 고친다. Opus 가 실행으로 본 것: 고장 내기 둘(`autoEscalation=true` → 2/2 실패 / `ChatService.kt:528` 의 `check` 제거 → `escalate_failed` 로 1/2 실패) · front 옛 문구로 되돌리면 2 실패. 남기는 것(이번 diff 가 만든 것이 아님): 실행 자리의 설정이 반만 비면 기동 로그가 어느 쪽이 비었는지 말하지 않는다 → NEXT 후보 |
| 12-13 23:10 | task 02: 반영 워커(Opus · ~ 22:25 — backend `d5004d7` · front `031cece`) 회수 → 메인 회수(backend 바뀐 파일 둘 · `src/main` 없음 · compose 에 옛 이름 0건을 직접 확인 / front 바뀐 줄은 이름과 주석뿐 · 채팅 170 통과 다시 셈) → codex 재점검: 새 지적 없음 → push 전 검사 둘 → push → PR 둘 | R1 · R2 · R3 fixed(루프 1). backend PR 은 #73 위에 얹은 가지 — #73 먼저. 병합 확인을 기다림. 확인하지 않은 것(워커): front 의 다른 "지금 그대로" 이름 · 주석(`ChatPanelOwner.test.tsx:160` · `:196`)은 그 문구들이 실제로 바뀌지 않아 사실이다 — 손대지 않음 |
| 12-13 23:10 | task 03 착수(높음 · 리팩토링): 가정 2 확인(`origin/main` 은 `851e58c` 그대로 · 열린 backend PR 은 #73 · #74 뿐 — 다른 작업 없음) → 작업 트리 `backend-aig03`(가지 `refactor/escalation-decision` — 02 의 `d5004d7` 위) → 설계 선검증: **새 동작 불변식 없음**(동작 무변경 — 지킬 것은 task 01 · 기존 테스트가 강제한다) → 판정 자리의 꼴(입력 · 결과의 타입과 부르는 곳)을 먼저 고정하려고 읽기 전용 설계 워커(Opus) 시작 | 차례(`refactoring.md`): ① 지킬 동작 = 명세 2절 task 03 의 표 ② 특성 테스트 초록 = task 01(1,633 가운데) ③ 묶는 법 = 명세의 "한 자리"(합의됨 — 이름 · 파일은 메인이 정함) ④ 작은 단위마다 초록 ⑤ 기존 테스트를 고치지 않은 채 전건 초록 + 바깥 계약 diff 0. 꼴을 고정한 뒤 구현 워커와 `판정의 표` 테스트 워커(구현 diff 를 보지 않음)를 나란히 |
| 12-13 23:20 | task 03: 설계 워커(Opus · 읽기 전용 · 23:11 ~ 23:17) 회수 → 메인이 핵심 근거를 실코드로 대조(`ChatService.kt:466-473` · `:487-504` · `:528` · `:540-546` · `QuizOpinionService.kt:377` · `:393` — 보고와 같음 · 테스트가 `canAutoEscalate` · `visitorQuotaAllows` 를 직접 부르는 곳 0건 · 새 이름이 겹치지 않음) → 꼴을 고정(스크래치 `aig/aig03-contract.md` — 파일 `chat/usecase/EscalationDecision.kt` · `autoEscalation(facts)` 는 재료를 `copy` 로 채워 다시 넣는 꼴: 조건 셋 → `AskCaller` → `CountVisitor` → `Escalate` / `NotEscalate(까닭)` · `escalateButton(runnerAvailable)`) → 구현 워커(Opus) 시작 — 단위 다섯(자리를 더함 → 채팅 → 채점 의견 → 단추 → 옛 판정 삭제) · 기존 테스트는 고치지 않는다 | 판정은 세 갈래(자동 넘김 · 단추 · 검색 — 검색에는 지금 고르는 것이 없다). **판정 자리에 넣지 않는 것**: 채점 의견의 "답을 내기 시작한 뒤 닿지 못함"(옮기면 로그의 `length=` 가 바뀐다) · 의견의 모델 마감 · 단추의 주인 판정(검증 · 쿠키보다 먼저라는 자리가 계약). **옛 글자 흐름**이 넘기지 않는 것은 규칙이 아니라 주소가 없어서다 — `no_address` 로그 한 줄을 그대로 남긴다(지름길 금지). **명세와 다른 점(사용자에게 물음)**: 명세는 03 에서 검색도 판정 자리를 부른다고 적었으나 지금 검색에는 고를 것이 없다(부르게 하면 늘 같은 값을 돌려주는 함수) → 04 에서 상태 입력과 함께 잇는 것을 권장 · 답이 올 때까지 검색은 손대지 않음. 범위 밖으로 눈에 띈 것(NEXT 후보): 의견의 모델 마감이 주입된 시계가 아닌 `Instant.now()` · 옛 흐름의 `no_address` 로그가 헷갈림 · `escalateElsewhere` 는 끊겨도 `abandoned` 줄이 없음 · `ChatController.kt:253` 이 어떤 `IllegalStateException` 이든 `escalate_unavailable` 로 바꿈 |
| 12-13 23:57 | task 03: 구현 워커(Opus · ~ 23:47 — 단위 다섯 `640b607` · `40de4d8` · `994e78c` · `99c571b` · `7d7d049`) 회수 → 메인이 diff 를 읽음(`src/main` 둘뿐 · `src/test` diff 0 · 차례와 로그의 낱말 · 수준이 옛 그대로) → 메인 회수(사본 `aig/recover03` 에서 고장 내기: 20초 비교를 `<=` 로 → 넘김 · 의견 묶음 122 가운데 2 실패 → `git checkout` 으로 되돌림 · status 0 / 전체 1,633 · 실패 0 · 건너뜀 1 다시 셈) → `판정의 표` 테스트 워커(다른 Opus · 계약에서 출발 · 구현의 몸을 읽지 않음) 진행 중 → 리뷰 루프 1(Opus ∥ codex) 시작 | 워커의 고장 내기 셋: 20초 경계 → 2 실패 / 주인이 계수를 타게 → 30 실패 / 조건 셋보다 주인을 먼저 → 2 실패. **옛 코드와 달라진 평가**: 재료를 만들 때 `clock.instant()` 와 `escalate.autoEscalation` 을 늘 읽는다(옛 코드는 `&&` 단락으로 연결된 뒤의 실패에서는 읽지 않았다) — 값만 읽는 것이라 바깥에서 보이지 않는다고 봄 · 리뷰어 둘에게 반증하게 함. 판정을 부르는 꼴은 루프가 아니라 차례대로 최대 세 번 — 예상 밖의 단계는 넘기지 않는 쪽으로 닫힌다 |
| 12-14 00:08 | task 03 리뷰 루프 1 종합(Opus ~ 12-14 00:07 ∥ codex): **바깥에서 보이는 동작이 바뀐 칸 0 · 계약 표면 diff 0 · 반드시 필요 0건** | 판정: **C-R1 · C-R2**(codex — 새 코드가 `escalate.autoEscalation` · `clock.instant()` 를 옛 코드보다 한 번 더 읽어, 그것이 예외를 던지면 결과가 달라진다 · 계약 · 중간) → **기각(잠재)**: 리뷰한 코드에서 재현되지 않는다 — 운영의 getter 는 `isNotBlank` 둘(`ClaudeRunnerClient.kt:39-41`) · 시계는 `Clock.systemUTC` · `ChatService` 에 들어가는 가짜 시계 둘은 부를 때마다 값이 바뀌지 않는다(Opus 의 D1 · D2 가 실코드로 확인) / **F1**(조건 셋이 맞지 않을 때 `no_address` 줄이 **없음**을 지키는 테스트가 없다 — 사본에서 고장 내도 전체 초록 · 검증 · 낮음) → 지금 고친다(테스트를 더함) / **F2**(`escalateElsewhere` 의 "계수 → 프롬프트 검사" 차례와 조건 실패의 null 을 지키는 테스트가 없다 — 고장이 살아남음 · 검증 · 낮음) → 지금 고친다(테스트를 더함) / **F3**(data class 의 자동 `toString` 이 주소를 싣는다 — 지금 로그 · 예외에 닿는 길 없음 · 보안 · 낮음 · 잠재) → 후보(NEXT — 채점 의견 길에도 "주소가 로그에 없다"를 지키는 테스트를 두는 것과 함께). Opus 가 실행으로 본 것: 사본에 고장 셋을 넣고 전체 → 1,633 가운데 3 실패(모두 단추의 `check` 를 지운 것) · 나머지 둘(F1 · F2)이 살아남음. `판정의 표` 워커가 끝나면 F1 · F2 의 테스트를 더하게 한다 |
| 12-14 01:31 | task 03: `판정의 표` 테스트 워커(다른 Opus · ~ 00:12 — `fb55fd6` · 13 테스트 · 조합 400 · 고장 내기 일곱 모두 잡음 · 규칙과 구현이 어긋난 곳 없음) → 빈틈 테스트 워커(Opus · ~ 00:24 — `d9b62b1` · F1 · F2 를 테스트 8로 고정 · 고장 셋 모두 잡음) → 메인 회수(사본에서 주소 없는 방문자의 갈래를 `AskCaller` 로 고장 → 52 가운데 6 실패 → 되돌림 · status 0 / 전체 **1,654** · 실패 0 · 건너뜀 1 · `src/main` 은 여전히 둘) → 리뷰 루프 2(Opus 00:26 ~ 01:29 ∥ codex — 새 테스트가 대상) 종합 → 보강 워커(Opus) 시작 | F1 · F2 fixed(루프 1 — Opus 가 그 고장을 다시 넣어 새 테스트의 실패를 확인). **루프 2: 반드시 필요 0건 · 새 테스트에 그린 위장 없음**(기존 줄의 `-` 0 · 조합 400 과 결과별 수의 산수 맞음 · 기대값이 구현을 부르지 않음). Opus 의 고장 13 가운데 살아남은 넷. 판정: **R2-1 = C-T2**(계수를 센 뒤 남은 시간을 다시 재도 초록 — 운영에서는 한도만 쓰고 답을 못 받게 되는 회귀 · 검증 · 낮음) → 지금 고친다(세는 동안 시계를 옮기는 테스트) / **C-T1**(채점 의견의 넘김이 보내는 프롬프트의 내용을 지키는 테스트 — `ChatAutoEscalateTest.kt:356` 은 표지를 넣지만 견주지 않음 · 이번 diff 가 바꾼 줄은 아님) → 지금 고친다(이미 지키는 테스트가 있으면 더하지 않음) / **R2-2**(계수의 `catch` 를 `RuntimeException` 으로 좁혀도 초록 — 운영의 계수가 스스로 잡아 닿는 길 없음 · 잠재) → 후보 / **R2-3 = C-T4**("줄이 없다"만 단언하는 새 테스트 둘에 로그 장치의 표지가 없다 — F1 고장에서 실제로 실패함을 확인) → 후보 / **C-T3**(UTF-8 로 바꿀 수 없는 프롬프트로는 차례를 보지 않음 — 그런 입력을 만들기 어렵다) → 후보 / 살아남은 나머지 둘(다시 던지는 예외를 같은 값의 새 객체로 · 단추의 예외 글)은 바깥에서 같은 동작이라 지적 아님. 첫째 루프의 기각(C-R1 · C-R2)과 F3 후보는 Opus 가 다시 보고 동의 |
| 12-14 07:50 | task 03: 보강 워커(Opus · ~ 01:38 — `3f26c66` · 테스트 3: 계수를 세는 동안 · 주인을 묻는 동안 시계가 10초 흘러도 넘긴다 — 채팅 · 채점 의견) 회수 → 메인 회수(사본에서 계수 뒤 `remaining` 을 다시 재게 고장 → `VisitorEscalationTest` 31 가운데 2 실패 → 되돌림 · status 0 / 전체 **1,657** · 실패 0 · 건너뜀 1 · 더한 줄 54 · 지운 줄 0) → codex 재점검(루프 3 — 더한 테스트): 새 지적 없음 → push 전 검사 → push → PR | R2-1 fixed(루프 2). C-T1 → **기각(이미 지킴)**: `QuizOpinionApiTest.kt:487-488` 이 보낸 프롬프트의 표지를 본다 — 빈 프롬프트를 보내게 고장 내면 실패함을 워커가 확인(한계: 주인의 길 · `contains` 만 — 방문자의 채점 의견이 보내는 프롬프트를 직접 보는 테스트는 없다 → NEXT 후보). **종료 증명**(`refactoring.md` ⑤): 기존 테스트 1,633 을 고치지 않은 채 전건 초록 + 공개 시그니처 diff 0(`src/main` 은 `EscalationDecision.kt` · `ChatService.kt` 둘 · 지운 공개 상수 `ChatService.AUTO_ESCALATION_MINIMUM` 을 쓰는 곳 0건). 리뷰 루프 3에서 멈춤(새 실결함 0 — 루프 1 · 2 의 채택은 모두 테스트 보강). 남은 것: **검색을 판정 자리에 잇는 일**(명세의 task 03 줄 — 사용자에게 04 로 넘길지 물음 · 답 전) · 병합 확인(#73 → #74 → 이 PR) |
| 12-14 07:50 | task 03: **backend PR #75**(병합 전 — #73 → #74 → #75). task 04 착수(중간): 작업 트리 `backend-aig04`(가지 `feat/llm-server-state` — 03 의 `3f26c66` 위 · `origin/main` 은 `851e58c` 그대로) → 구현 워커(Opus) 시작 | 04 는 검색에 대한 답과 무관하게 시작할 수 있다 — 검색이 판정 자리를 부르는 것은 04 에서 상태 입력과 함께 생기고(03 에서 미리 이어도 04 뒤의 결과는 같다). 차례: 구현(가정 1 의 스모크 — 닿지 않는 주소로의 확인이 2초 안에 실패로 끝나는가 — 를 맨 먼저) → 다른 워커의 테스트(명세에서) → 메인 회수 → 듀얼 1패스 |
| 12-14 08:10 | task 04: 구현 워커(Opus · 07:51 ~ 08:08 — `fcb914e` 상태를 간직 · `d6f6190` 채팅 · 의견 · `d35c315` 검색) 회수 → 테스트 워커(다른 Opus · 명세의 표에서) 시작 | **가정 1 성립**(워커의 스모크 — 확인 한 번에 걸린 시간): 거절되는 포트 6 ~ 441ms · 답이 없는 주소 둘 2,004 ~ 2,009ms · 풀리지 않는 이름 3 ~ 32ms · 연결은 받고 답하지 않는 소켓 2,359ms · 503 은 실패 · 200 은 성공. 꼴: `LlmServerStateKeeper`(메모리 · `AtomicReference` 하나 — 요청은 읽기만 · 나중에 적힌 것이 이긴다) · `LlmHealthPort` · `EscalationDecision.beforeLocal(용도, 상태)` 를 채팅 · 의견 · 검색 셋이 부른다 · 꺼짐이면 `LlmUnreachable.localNotTried()`(연결 단계 실패와 같은 값)를 기존 catch 로 던져 넘김의 판정 · 계수 · 로그 · 코드가 지금의 길을 그대로 탄다(판정의 표를 넓히지 않음) · 연결 실패를 적는 곳은 두 클라이언트(`LlmChatStreamClient` · `LlmClient`). 워커가 정한 것: `LLM_URL` 이 없으면 확인하지 않고 연결 실패도 적지 않는다(돌아올 길이 없는 영구 꺼짐을 막음) · 주기는 `fixedDelay`(앞 확인이 끝난 뒤 10초) · 상태 로그는 info · 기동 로그 `llm server state: watching /health every 10s`. 전체 1,657 그대로(워커) · `src/test` diff 0. **알아야 할 위험**: `LlmClient`(질의 다듬기)의 연결 시간 초과는 JDK 의 글 `Connect timed out` 으로 가른다(JDK 가 글을 바꾸면 놓친다 — 놓쳐도 넘기지 않는 쪽 · 주기 확인이 받친다) · 헬스 요청이 10초마다 llm 쪽 통신 지도와 로그에 찍힌다(인스턴스 둘이면 5초마다) · 실제 `.164` 가 꺼졌을 때의 시간은 운영 로그로만 |
| 12-14 22:58 | **재부팅(12-14 14:42)으로 `/tmp` 의 스크래치가 지워짐** — task 04 의 테스트 워커가 쓰던 파일 일곱(커밋 전 · 고장 내기 13 가운데 12번째를 돌리던 중)이 사라짐. 커밋된 가지(`feat/llm-server-state` `d35c315` · 01 ~ 03 의 가지 · PR #73 ~ #75)는 저장소에 남아 무사 → 저장소마다 `git worktree prune` → 작업 트리를 `~/.cache/claude-worktrees/deploy-study-note/backend-aig04` 에 다시 만듦 → 테스트 워커(Opus)를 다시 시작(파일마다 곧바로 커밋하게) | 함께 사라진 것: 꼴의 계약 `aig03-contract.md`(03 은 끝나 다시 쓸 일 없음 · 내용은 `EscalationDecision.kt` 와 이 log 에) · 돌리는 스크립트들(브리핑에 명령을 직접 적음) · 서버 주소를 적어 둔 파일(운영 스모크 때 다시 받는다). 앞으로 작업 트리와 지켜야 할 임시 파일은 `/tmp` 밖에 둔다 |
| 12-14 23:13 | 사용자의 답(12-14 23:2x — `decisions.md`): **PR 여섯을 모두 병합** · **검색이 판정 자리를 부르는 일은 04 에서**(명세 2절 task 03 의 줄 "채팅 · 채점 의견 · 단추 · 검색이 그것을 부른다" 가운데 검색을 task 04 로 넘김 — 합의 시각 이 행) → 병합 전 확인(글 동기화 워크플로의 마지막 실행은 12-11 — 색인이 돌고 있지 않음 · PR 여섯 모두 MERGEABLE · 사이트는 504 구간이라 200 을 기다림) → 병합과 배포 지켜보기 시작(llm #30 → observe #12 → front #81 → backend #73 → #74 → #75 — 저장소의 배포는 한 번에 하나라 backend 는 앞 배포가 끝난 뒤 다음을 병합) | 스모크는 배포가 끝난 뒤: backend 의 기동 로그(`claude escalation: runner (auto=true)`) · 사이트 · 채팅의 넘김(`.164` 의 상태에 따라) — 서버 주소 파일이 재부팅으로 사라져 SSH 스모크 전에 다시 받는다 |
| 12-15 00:09 | **병합 · 배포(12-14 23:20 ~ 23:38)**: backend #73(`2be2937` · 배포 run `49307609141` 성공) → #74(`e342385` · `49308769118` 성공) → #75(`49bc257` · `49310003165` 성공) · front #81(`8523a79` · `49306808326` 성공) — 병합마다 사이트 200 을 본 뒤 · 배포가 끝난 뒤 다음 병합. 운영 스모크(읽기만 — `.158`): `backend-app-blue` healthy · 기동 로그 `claude escalation: runner (auto=true)` · `visitor escalation quota: on (total=20 per_address=5)` · 로그에 옛 통로의 낱말 0건 · 45분 사이 ERROR 1건(`AsyncRequestNotUsableException … Broken pipe` — 클라이언트가 끊은 것 · 이번 변경과 무관) · 사이트 200. task 04: 테스트 워커(다시 · Opus · ~ 23:32 — 커밋 일곱 `ab2f7fc` … `df270ad` · 새 테스트 43 · 전체 1,700 · 실패 0 · 건너뜀 1 · 고장 14 모두 잡음 · `src/main` 0) 회수 → 메인 회수 시작(사본에서 `FAILURES_TO_DOWN` 을 3 으로 → 되돌림 → 전체) | task 01 ~ 03 닫음(운영에서 넘김의 동작 — `.164` 가 꺼진 때 채팅이 넘어가는지 — 는 04 의 배포 뒤 스모크에서 함께 본다). **테스트 워커가 찾은 틈 둘**(규칙과 어긋난 것은 아님): ① LLM 주소를 읽는 곳이 둘 — 상태를 간직하는 쪽은 스프링 속성 `${LLM_URL:}`, 두 클라이언트는 `System.getenv("LLM_URL") ?: "http://llm:8000"` → 환경 변수가 없으면 클라이언트는 기본 주소를 부르는데 확인은 꺼진다(운영 compose 는 `LLM_URL` 을 필수로 줘서 같다) ② 기본 스케줄러의 스레드 하나를 04:30 의 보존 cron 과 함께 쓴다(cron 이 오래 돌면 그동안 상태가 묵는다 — 요청은 막히지 않음) → 둘 다 리뷰어에게 따지게 한다. **메인의 실수**: 서버 주소를 다시 찾으려 `docs/secrets.md` 를 걸러 읽다가 가림이 빠져 비밀값 둘(`SYNC_SECRET` · 지운 옛 통로의 `BRIDGE_SECRET`)이 도구 출력에 찍혔다(이 PC 의 세션 기록 안 — 저장소 · 문서 · 외부로 나가지 않음) → 사용자에게 알림 |
| 12-15 00:45 | task 04: 메인 회수(사본에서 `FAILURES_TO_DOWN` 을 3 으로 → 새 테스트 41 가운데 9 실패 → 되돌림 · status 0 / 전체 **1,700** · 실패 0 · 건너뜀 1 · 테스트 커밋들의 `src/main` 0) → 리뷰(Opus 12-15 ~ 00:43 ∥ codex) 종합 → 반영 워커(Opus) 시작 | **실행으로 재현된 결함 둘**. 판정: **F1 = C-R1 의 실체**(헬스 확인이 응답의 몸에서 멈추면 끝나지 않는다 — JDK `HttpRequest.timeout` 은 머리글까지만 · `fixedDelay` 라 그 뒤 확인이 한 번도 돌지 않고, 요청의 연결 실패가 DOWN 을 적으면 재시작 전까지 모든 채팅이 Claude 로 · Opus 재현: 머리글 뒤 멈춘 서버에 8초 뒤에도 끝나지 않음 · `state=DOWN completedChecks=0` · 가용성 · 높음) → **지금 고친다**(확인 전체에 시간 제한 + 그 경우의 테스트) / **F2 = C-R3**(LLM 주소를 읽는 곳이 둘 — 스프링 속성 ↔ `System.getenv` · 어긋나면 DOWN 에 갇힘 · 운영 compose 에서는 같은 값이라 잠재 · 재현: 배선 테스트가 이미 어긋난 채로 돎) → 지금 고친다(한 곳에서 읽음) / **F3**(새 채점 의견 테스트가 3번에 1번 실패 — 기존 도우미의 `finished()` 가 `event:error` 글자만 보고 끝으로 봄 · Dockerfile 의 test 단계가 전체를 돌리므로 배포를 막을 수 있다) → 지금 고친다(새 테스트 쪽에서 블록이 닫힐 때까지 기다림 — 기존 도우미는 그대로) / **F4**(10초마다의 헬스 확인이 llm 쪽 접속 기록에서 보통 요청으로 세인다 — 규약 3.6 은 부른 쪽이 `alert` · `ci-agent` 이거나 loopback 일 때만 health · 인스턴스 하나에 하루 약 8,640건 · llm-wrapper 의 응답 시간 분포에 섞임 · Ollama 가 죽은 동안 wrapper 가 10초마다 warning) → **사용자에게 물음**(고칠 곳이 ci-cd 의 분류라 이 명세의 금지영역) / C-R2(늦게 온 확인의 성공이 방금의 연결 실패를 덮음) → 기각: 켜짐 쪽으로만 덮고 다음 요청이 실패하면 다시 꺼짐 — 갇히지 않는다(Opus 가 길을 따짐) / C-R4(연결 시간 초과를 JDK 예외의 글로 가름) → 기각: Opus 가 이 JDK(21.0.13) · 이 HTTP 구현에서 실행으로 확인(연결 시간 초과 `Connect timed out` → DOWN · 읽기 시간 초과 `Read timed out` → 그대로 · 거절 · 이름 못 풂) — JDK 가 글을 바꾸면 놓친다는 한계는 주석과 테스트(`LlmServerStateClientTest`)가 지킨다 / C-R5(다시 보낸 요청의 연결 실패는 DOWN 으로 적지 않음) → 후보: 주기 확인이 20초 안에 알아챈다 / C-R6(전이 로그의 순서가 뒤집힐 수 있음) → 후보(로그만). 테스트 워커의 틈 ②(스케줄러 스레드 공유)는 **해당 없음**: 가상 스레드가 켜져 있어 `SimpleAsyncTaskScheduler` — cron 은 새 가상 스레드 · Opus 가 3초 막는 작업 동안 fixed-delay 15번 도는 것을 실행으로 봄 |
| 12-15 08:31 | task 04: 반영 워커(Opus · 12-15 00:45 ~ 01:57 — `f18302f` 헬스 확인 전체에 시간 제한(`sendAsync` + `get(제한)` + 취소) · `74e6322` LLM 주소를 한 곳 `LlmAddress` 에서 · `cfdbe72` 흔들리던 SSE 테스트 둘) 회수 → 메인 회수(사본에서 `get(제한)` 을 `get()` 으로 → `LlmServerStateClientTest` 9 가운데 2 실패 → 되돌림 · status 0 / 전체 **1,703** · 실패 0 · 건너뜀 1) → codex 재점검 → push 전 검사 → push → PR | F1 · F2 · F3 fixed(루프 1). 워커가 본 것: 고치기 전 코드에서 새 테스트 둘이 "5초가 지나도 헬스 확인이 끝나지 않았다"로 실패 · 흔들리던 두 클래스 다섯 번 모두 통과 · 주소 통합을 `LlmClient` 만 되돌리면 "같은 주소에 닿지 않은 것이 있다"로 실패. 재점검의 판정: **P1**(`LLM_URL` 이 `/` 로 끝나면 헬스의 길이 `//health` · 중간) → 후보: 운영의 값은 슬래시 없이 쓰고 있고 두 클라이언트의 길 잇기도 같은 꼴이라 이번 변경이 만든 차이가 아니다(NEXT — 주소의 끝 슬래시를 한 곳에서 다듬기) / **P2**(주소 조립 테스트가 닿은 길만 보고 답의 해석은 보지 않음 · 낮음) → 기각: 그 테스트가 지키는 것은 주소이고 답의 해석은 기존 클라이언트 테스트의 몫 / 취소가 연결을 곧바로 닫는다는 주석의 단정 → 테스트가 서버 쪽 연결의 닫힘을 값으로 본다(JDK 21 에서) — NEXT 에 "오래 돌렸을 때의 스레드 수"를 확인할 것으로. **동작이 바뀐 경계**: `LLM_URL` 이 빈 글자이면 전에는 빈 주소를 불렀고 이제는 기본 주소를 부른다(운영 compose 는 빈 값을 거부). 남은 것: 병합 확인 · 배포 뒤 스모크(`.164` 가 꺼진 때와 켜진 때 — 상태가 바뀌는 로그 · 검색의 시간 · 채팅의 넘김) · F4(헬스 확인의 통신 분류 — 사용자의 답 전) |
| 12-16 19:50 | 사용자의 답(12-16 19:5x): **backend PR #76 병합** · **헬스 확인의 통신 분류(F4)는 따로 작업으로**(NEXT 후보 — ci-cd 에이전트의 분류 규칙: 부른 쪽이 `backend` 인 `GET /health` 도 health 로) → 병합 전 확인(글 동기화의 마지막 실행은 12-11 — 색인이 돌지 않음) → 병합과 배포 지켜보기 시작(observe #13 → backend #76) | 배포 뒤 스모크: 기동 로그 `llm server state: watching /health every 10s` · 상태가 바뀌는 로그 · `.164` 가 켜진 때 로컬이 답하는가 · 꺼진 때 검색의 시간과 채팅의 넘김(사용자와 함께) · 의존 헬스의 칸 |
| 12-16 20:06 | **backend PR #76 병합 · 배포(12-16 19:52 ~ 19:59 — `23d06b7` · run `49779591073` 성공)** → 운영 스모크(읽기만 — `.158`): `backend-app-green` healthy · 기동 로그 `llm server state: watching /health every 10s` · `claude escalation: runner (auto=true)` · 뜬 지 1초 안에 `llm server state: unknown -> up reason=health_check`(`.164` 가 켜져 있음) · ERROR 0 · `/api/health/dependencies` 의 칸은 넷 그대로(llm 없음) · 사이트 200 | task 04 의 배포까지 끝. **아직 보지 못한 것**(`.164` 가 꺼지는 때에 — 사용자와 함께): `up -> down` 의 로그와 그때까지 걸린 시간(가정 1 의 운영 확인) · 꺼진 동안 검색의 시간 · 채팅이 기다림 없이 넘어가는지 · 다시 켜졌을 때 `down -> up`. 곁에 본 것: `.164` 가 켜진 지금 컨테이너 안에서 잰 검색(`/api/search?q=transaction`)이 5.9초 · 4.5초 — 질의 다듬기(로컬 LLM · 읽기 제한 7초)가 도는 시간으로 보임(이번 변경이 켜짐일 때의 길을 바꾸지 않았다 — 앞선 판의 수치와 견줄 기록이 없다) → NEXT 에 "켜져 있을 때 검색이 느리다"를 확인할 것으로 |
| 12-17 09:06 | 마감 정리 | 완료 요약(Opus 워커의 초안 — `SearchService.kt` 의 스니펫을 `origin/main` 과 대조해 같음)을 아래에 붙임 · NEXT · 측정 기록 갱신 · 요구 대조 표는 쓰지 않은 채 끝남(task 마다의 요구와 만든 곳은 완료 요약 1 · 2절) · 명세 5절의 "로컬 확인(가짜 LLM 으로 켜짐 → 꺼짐 → 켜짐)"은 테스트(`LlmServerStateKeeper` 의 상태 전이 · 실제 HTTP 의 헬스 확인)로 대신했고 운영의 꺼짐은 아직 보지 못함 · CS 이슈: 헬스 확인이 응답의 몸에서 멈추면 끝나지 않던 것(JDK `HttpRequest.timeout` 은 머리글까지) — 아카이브 후보 1건(study-note 쓰기는 사용자에게 물은 뒤) |
| 12-17 09:44 | 아카이브(사용자 12-17 "진행하고") | 아카이브: `issue/java/http-request-timeout-scope/` ⓐ `00c203e6`(글 저장소의 따로 만든 작업 트리 · 브랜치 `archive/2026-12-17` · push 전) — 카드에 나오면 안 되는 원 식별자(저장소 · 도메인 · 클래스 이름 넷 · 서버 이름 · PR 번호 · SHA)를 추가된 226줄에서 다시 세어 0건 · IP 꼴 0건 · 메인이 `3-answer.md` 를 읽음. 확인하지 못한 것(카드에도 적힘): 요청 시간 제한을 본문까지 넓힌 변경이 든 JDK 판 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

> 이 작업은 ledger 를 표로 따로 쓰지 않았다 — 지적마다의 판정은 타임라인의 리뷰 행에 있고, 고친 것 · 후보로 남긴 것은 아래 완료 요약 3 · 4절에 모았다.

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]

## 완료 요약 (마감 시)

> 작업 폴더: `docs/cross-cutting/plans/2026-12-13/ai-gate/`(명세 · log). 구현: backend PR #73 · #74 · #75 · #76, front PR #81 — 모두 main 에 병합 · 배포(배포 run 은 log 12-15 00:09 · 12-16 20:06 행).
> 스니펫은 `origin/main` 의 병합 커밋에서 `git diff <병합>^1 <병합> -- <경로>` 로 뽑아 그대로 옮겼다. 한 파일이나 한 hunk 의 일부만 옮긴 곳은 그렇다고 적었다(옮긴 범위 안에서 줄을 빼지 않았다).

### 1. 무엇이 됐나

| task | 병합 | 한 일 |
|---|---|---|
| 01 특성 테스트 | backend #73 · `2be2937` | 넘김의 지금 동작을 테스트로 고정했다(테스트만 · `src/main` 0). 비어 있던 칸을 채웠다: 학습 채팅 · 채점 의견의 넘김 조합 표(각 48칸) · 연결된 뒤의 실패(실제 HTTP) · 옛 계약의 흐름 · 질의 다듬기의 물러남 · 채점 의견의 넘김이 실패해도 계수를 되돌리지 않음. 명세의 서술과 다른 지금의 동작 다섯을 찾아 실제 동작으로 고정했다(예: 채점 의견에서 넘기지 못하면 코드는 `unavailable`). 전체 1,631 · 실패 0 · 건너뜀 1. |
| 02 옛 통로 삭제 | backend #74 · `e342385` / front #81 · `8523a79` | `ClaudeBridgeClient.kt`(51줄), `CLAUDE_BRIDGE_URL` · `BRIDGE_SECRET` 을 읽는 코드, compose 의 두 줄을 지웠다. `EscalateConfiguration` 은 늘 실행 자리를 돌려주고, 실행 자리가 설정돼 있지 않으면 그 자리가 곧 "넘김 없음"이다(새 클래스를 만들지 않음). front 의 문구 "(Claude 브리지 오프라인)"을 "지금은 Claude에게 물을 수 없어 로컬 답변만 가능합니다."로 바꿨다. 리뷰에서 반드시 고칠 것 0건 · 전체 1,633 · 실패 0. |
| 03 판정을 한 곳으로 | backend #75 · `49bc257` | 흩어져 있던 자동 넘김 · 단추의 판정을 순수 함수 `EscalationDecision`(`chat/usecase/EscalationDecision.kt`) 한 자리로 모았다. 채팅과 채점 의견은 `autoEscalates` 하나로 그 자리를 차례대로(조건 셋 → 누가 → 계수) 부른다. 기존 테스트 1,633 을 고치지 않은 채 전건 초록 · `src/main` 은 두 파일뿐 · 공개 시그니처 diff 0. 리뷰 루프 셋에서 바깥 동작이 바뀐 칸 0 · 받아들인 지적은 모두 테스트 보강(`판정의 표` 13 테스트 · 조합 400 · 전체 1,657). |
| 04 상태에 따른 길 고르기 | backend #76 · `23d06b7` | `LlmServerStateKeeper` 가 LLM 서버(`.164`)의 `/health` 를 앞 확인이 끝난 뒤 10초마다 · 2초 제한으로 확인해 알 수 없음 / 켜짐 / 꺼짐을 메모리에 간직한다. 잇달아 2번 실패하면 꺼짐 · 한 번 성공하면 켜짐 · 요청의 연결 단계 실패를 보면 곧바로 꺼짐. 꺼짐이면 채팅 · 채점 의견은 로컬을 시도하지 않고 곧바로 넘김의 판정으로 가고, 검색은 질의 다듬기를 건너뛴다(`EscalationDecision.beforeLocal`). 리뷰에서 실행으로 재현된 결함 둘(헬스 확인이 응답의 몸에서 멈추면 끝나지 않음 · LLM 주소를 읽는 곳이 둘)을 고친 뒤 병합했다. 전체 1,703 · 실패 0 · 건너뜀 1. 운영 스모크: 기동 로그 `llm server state: watching /health every 10s` · 뜬 지 1초 안에 `unknown -> up reason=health_check`. |

### 2. 핵심 diff (before/after)

#### task 01 — 연결된 뒤의 실패는 넘기지 않는다(새 특성 테스트)

- 저장소 `study-note-deploy-system-backend` · `src/test/kotlin/xyz/junproject/backend/shared/infra/LocalLlmFailureTest.kt`(새 파일 — before 없음) · 병합 `2be2937a2d81b7382666a0e48bc1775867dfe2d1`
- 파일 가운데 한 테스트만 옮김.

```kotlin
+    private val startThenError = "{\"type\":\"start\"}\n{\"type\":\"error\",\"code\":\"upstream\"}\n"
+
+    @Test
+    fun `연결된 뒤의 실패는 넘기지 않는다 - 실제 흐름에서 start 뒤 error upstream 이면 주인도 한도 안의 방문자도 로컬의 이벤트 그대로다`() {
+        val url = fakeLlm("/chat", body = startThenError, contentType = "application/x-ndjson")
+        val now = Instant.now()
+        val wrong = mutableListOf<String>()
+        listOf(true to null, false to ADDRESS).forEach { (owner, address) ->
+            val escalate = FakeEscalate(available = true, autoEscalation = true)
+            val quota = FakeVisitorQuota { VisitorQuotaResult.ALLOWED }
+            val service = ChatService(EscalateFixtures.source(), LlmChatStreamClient(ObjectMapper(), url, Duration.ofSeconds(5)), escalate,
+                EscalateFixtures.FakeRedis().redis, logs.requestLog, EscalateFixtures.objectMapper, MovableClock(now), quota)
+            val events = mutableListOf<ChatEvent>()
+            val thrown = runCatching { service.chat("req-after-connect", EscalateFixtures.SESSION, EscalateFixtures.DOC_PATH, EscalateFixtures.QUESTION,
+                owner, now, address) { events += it } }.exceptionOrNull()
+            val who = if (owner) "주인" else "주소를 아는 방문자"
+            if (thrown != null) wrong += "$who: 던졌다 $thrown"
+            if (events != listOf(ChatEvent.Start, ChatEvent.Error("upstream"))) wrong += "$who: 이벤트 $events"
+            if (escalate.calls.get() != 0) wrong += "$who: Claude 쪽을 ${escalate.calls.get()}번 불렀다"
+            if (quota.calls.get() != 0) wrong += "$who: 계수를 물었다"
+        }
+        assertEquals(emptyList<String>(), wrong)
+    }
```

#### task 02 — 옛 통로를 고르던 갈래를 지운다

- 저장소 `study-note-deploy-system-backend` · `src/main/kotlin/xyz/junproject/backend/shared/infra/EscalateConfiguration.kt` · 병합 `e3423850e9214b74c4550ce5d58fed36d962c146`

```diff
@@ -21,18 +21,10 @@ class EscalateConfiguration {
         objectMapper: ObjectMapper,
         @Value("\${CLAUDE_RUNNER_URL:}") runnerUrl: String,
         @Value("\${CLAUDE_RUNNER_SECRET:}") runnerSecret: String,
-        @Value("\${CLAUDE_BRIDGE_URL:}") bridgeUrl: String,
-        @Value("\${BRIDGE_SECRET:}") bridgeSecret: String,
     ): EscalatePort {
         val runner = ClaudeRunnerClient(runnerUrl, runnerSecret, objectMapper)
-        val chosen: EscalatePort = if (runner.available) runner else ClaudeBridgeClient(objectMapper, bridgeUrl, bridgeSecret)
-        // 어느 쪽인지만 — 주소 · 비밀값은 싣지 않는다
-        val name = when {
-            chosen is ClaudeRunnerClient -> "runner"
-            chosen.available -> "bridge"
-            else -> "none"
-        }
-        logger.info("claude escalation: $name (auto=${chosen.autoEscalation})")
-        return chosen
+        // 쓸 수 있는지만 — 주소 · 비밀값은 싣지 않는다
+        logger.info("claude escalation: ${if (runner.available) "runner" else "none"} (auto=${runner.autoEscalation})")
+        return runner
     }
 }
```

- 저장소 `study-note-deploy-system-front` · `src/features/chat/ui/ChatPanel.tsx` · 병합 `8523a795ca2bff2a774ba849ea9cb374bd1e284b`

```diff
@@ -39,7 +39,7 @@ function escalateMessage(body: { success?: unknown; data?: { answer?: unknown; t
   }
   return {
     role: "assistant", source: "claude",
-    content: code === "escalate_unavailable" ? "지금은 로컬 답변만 가능합니다 (Claude 브리지 오프라인)." : "Claude 응답에 실패했습니다.",
+    content: code === "escalate_unavailable" ? "지금은 Claude에게 물을 수 없어 로컬 답변만 가능합니다." : "Claude 응답에 실패했습니다.",
   };
 }
```

#### task 03 — 채팅의 자동 넘김이 판정 자리를 부른다

- 저장소 `study-note-deploy-system-backend` · `src/main/kotlin/xyz/junproject/backend/chat/usecase/ChatService.kt` · 병합 `49bc2572915bc4100084123343eec1610b3f1411`
- 부르는 곳(hunk 전체):

```diff
@@ -465,9 +463,8 @@ class ChatService(
             } catch (unreachable: LlmUnreachable) {
                 val deadline = (receivedAt ?: clock.instant()).plus(AUTO_ESCALATION_DEADLINE)
-                if (!canAutoEscalate(unreachable, deadline)) throw unreachable
                 // 주인은 계수를 묻지 않는다 · 방문자는 센 뒤에 부른다(명세 불변식 2)
-                if (!owner && !visitorQuotaAllows(requestId, visitorAddress)) throw unreachable
+                if (!autoEscalates(requestId, unreachable, deadline, { owner }, visitorAddress)) throw unreachable
                 escalateInStream(requestId, sessionId, docPath, companionDocPath, question, deadline, progressFragment, foundSectionId, study, historyPath, onEvent)
                 return
             }
```

- 판정의 차례(다음 hunk 의 앞부분 — 이 hunk 의 나머지는 `visitorQuotaAllows` 를 `countVisitor` · `logVisitorWithoutAddress` 로 나눈 줄):

```diff
@@ -483,24 +480,44 @@ class ChatService(
-    /** 주인 · 방문자 공통의 넘김 조건 셋 — 첫 시도의 연결 단계 실패 · 자동 넘김을 할 수 있는 곳(실행 자리) · 마감까지 20초 이상 */
-    private fun canAutoEscalate(unreachable: LlmUnreachable, deadline: java.time.Instant): Boolean =
-        unreachable.neverConnected && escalate.autoEscalation &&
-            Duration.between(clock.instant(), deadline) >= AUTO_ESCALATION_MINIMUM
+    /**
+     * 자동 넘김의 차례 — 재료를 한 번 만들고(남은 시간은 여기서 한 번만 잰다) [EscalationDecision.autoEscalation] 이 묻는 것만 채워 다시 부른다:
+     * 조건 셋 → (맞은 때에만) [owner] 한 번 → 주인이 아니면 계수 한 번(되돌리지 않는다). 넘기면 참 — 방문자면 이미 센 것이다
+     */
+    private fun autoEscalates(requestId: String, unreachable: LlmUnreachable, deadline: java.time.Instant, owner: () -> Boolean,
+                              visitorAddress: String?): Boolean {
+        var facts = AutoEscalationFacts(LocalAttemptFailure.of(unreachable), escalate.autoEscalation, Duration.between(clock.instant(), deadline))
+        var step = EscalationDecision.autoEscalation(facts)
+        if (step == AutoEscalationStep.AskCaller) {
+            facts = facts.copy(caller = EscalationCaller.of(owner(), visitorAddress))
+            step = EscalationDecision.autoEscalation(facts)
+        }
+        if (step is AutoEscalationStep.CountVisitor) {
+            facts = facts.copy(visitorQuota = countVisitor(requestId, step.visitorAddress))
+            step = EscalationDecision.autoEscalation(facts)
+        }
+        if (step == AutoEscalationStep.NotEscalate(NotEscalateReason.VISITOR_WITHOUT_ADDRESS)) logVisitorWithoutAddress(requestId)
+        return step == AutoEscalationStep.Escalate
+    }
```

(hunk 머리 바로 뒤의 맥락 줄 `        }` · `    }` · 빈 줄 셋은 줄 수를 맞추려 뺐다.)

#### task 04 — 꺼짐이면 검색이 질의 다듬기를 기다리지 않는다

- 저장소 `study-note-deploy-system-backend` · `src/main/kotlin/xyz/junproject/backend/search/usecase/SearchService.kt` · 병합 `23d06b7a49da062d7f9bd4d7bf79118346eba821`

```diff
@@ -18,12 +23,18 @@ class SearchService(
     private val llm: QueryRewritePort,
     private val requestLog: RequestLog,
     private val objectMapper: ObjectMapper,
+    /** LLM 서버의 상태 — 꺼짐이면 질의 다듬기를 부르지 않는다. 주지 않으면 늘 알 수 없음(지금의 길 그대로) */
+    private val llmServer: LlmServerStateKeeper = LlmServerStateKeeper.UNWATCHED,
 ) {
     private val defaultKinds = listOf("summary", "answer", "post")   // D3: question·index·readme 제외
 
     fun search(requestId: String, query: String, topic: String?,
                docKinds: List<String>?, size: Int): Map<String, Any?> {
-        val rewrite = llm.rewrite(requestId, query)
+        // 꺼짐이면 꺼진 서버를 기다리지 않는다 — 다듬기가 실패했을 때와 같은 결과(다듬지 않은 질의)
+        val rewrite = if (EscalationDecision.beforeLocal(LocalModelUse.QUERY_REWRITE, llmServer.state) == LocalRoute.SKIP) {
+            requestLog.log(requestId, "rewrite skipped: llm server down")
+            RewriteOutcome(used = false)
+        } else llm.rewrite(requestId, query)
         val bm25Query = if (rewrite.used)
             (listOf(query) + rewrite.keywords + rewrite.expanded).distinct().joinToString(" ")
         else query
```

채팅과 채점 의견은 같은 자리에서 한 줄로 갈린다(`ChatService.kt` · 같은 병합 · hunk `@@ -451,6 +454,8 @@` 의 가운데):

```diff
+                // 꺼짐이면 로컬을 기다리지 않는다 — 첫 시도의 연결 단계 실패와 같은 길(아래 catch)로 자동 넘김의 판정에 간다(넘기지 못하면 지금의 llm_unreachable)
+                if (EscalationDecision.beforeLocal(LocalModelUse.CHAT, llmServer.state) == LocalRoute.SKIP_LOCAL) throw LlmUnreachable.localNotTried()
                 chatStream.stream(requestId, messages) { event ->
```

### 3. 배운 것 (log 의 타임라인 · 리뷰 판정에서)

- **헬스 확인이 응답의 몸에서 멈추면 꺼짐(DOWN)에 갇혔다**(task 04 리뷰 F1 · 가용성 · 높음 — 12-15 00:45 행).
  - 까닭: JDK `HttpRequest.timeout` 은 머리글까지만 잰다. 확인이 끝나지 않으면 `fixedDelay` 라 다음 확인이 한 번도 돌지 않는다. 그사이 요청의 연결 실패가 DOWN 을 적으면 재시작 전까지 모든 채팅이 Claude 로 간다.
  - Opus 재현: 머리글 뒤 멈춘 서버에 8초 뒤에도 끝나지 않음 · `state=DOWN completedChecks=0`.
  - 고친 것: 기다림 전체에 제한을 두고 넘으면 취소한다(커밋 `f18302f4b26d6018c34ffb6fefeb736d4968d229` · PR #76 안 · `shared/infra/LlmHealthClient.kt`):

  ```diff
  +        val response = client.sendAsync(request, HttpResponse.BodyHandlers.discarding())
           return try {
  -            client.send(request, HttpResponse.BodyHandlers.discarding()).statusCode() == 200
  -        } catch (_: IOException) {
  +            response.get(timeout.toMillis(), TimeUnit.MILLISECONDS).statusCode() == 200
  +        } catch (_: TimeoutException) {
  +            false   // 한 번 전체가 시간을 넘었다 — 머리글 뒤 몸에서 멈춤 포함
  +        } catch (_: ExecutionException) {
               false   // 연결 거절 · 연결 · 응답 시간 초과 · 끊김 · 주소를 풀지 못함
  -        } catch (_: UnresolvedAddressException) {
  -            false   // 주소를 풀지 못함이 감싸이지 않고 올라올 때([LlmChatStreamClient] 와 같은 대비)
  +        } finally {
  +            response.cancel(true)   // 끝난 것에는 아무 일도 하지 않는다 · 시간을 넘었거나 끊겼으면 교환을 거둔다
           }
  ```

- **확인하는 주소와 요청하는 주소의 출처가 둘이면 꺼짐에 갇힐 수 있다**(F2). 상태 쪽은 스프링 속성 `${LLM_URL:}` 을, 두 클라이언트는 `System.getenv("LLM_URL") ?: "http://llm:8000"` 을 읽었다. 테스트 워커가 틈으로 찾았고 리뷰가 배선 테스트로 재현했다 → `LlmAddress` 한 곳으로 모았다. 그 대가로 `LLM_URL` 이 빈 글자일 때의 동작이 바뀌었다(전에는 빈 주소 · 이제는 기본 주소 — 운영 compose 는 빈 값을 거부한다).
- **새로 쓴 테스트도 흔들릴 수 있다**(F3). 새 채점 의견 테스트가 3번에 1번 실패했다 — 기존 도우미의 `finished()` 가 `event:error` 글자만 보고 끝으로 봤다. Dockerfile 의 test 단계가 전체를 돌리므로 배포를 막을 수 있었다 → 새 테스트 쪽에서 블록이 닫힐 때까지 기다리게 고쳤다(기존 도우미는 그대로).
- **리팩토링의 "같은 동작"에는 값을 읽는 횟수도 든다**(task 03 리뷰 C-R1 · C-R2). 새 코드는 `escalate.autoEscalation` · `clock.instant()` 를 옛 코드(`&&` 단락)보다 한 번 더 읽는다. 운영의 getter · 시계로는 재현되지 않아 잠재 결함으로 기각했지만, 리뷰어에게 반증할 거리로 주었다.
- **특성 테스트를 쓰자 명세의 서술과 다른 지금의 동작이 다섯 나왔다**(12-13 20:37 행). 예: 검색이 실패하지 않는 것은 `SearchService` 가 아니라 `LlmClient` 의 catch 하나가 지킨다. 그래서 task 04 에서 다듬기를 건너뛸 때 그 물러남과 같은 결과(`RewriteOutcome(used = false)`)를 내게 했다.
- **고장 내기를 견딘 곳이 리뷰가 찾은 실결함이었다**(task 03 루프 1 · 2). 셋 모두 테스트를 더해 고정했다:
  - `no_address` 줄이 "없음"을 지키는 테스트가 없었다(F1).
  - `escalateElsewhere` 의 계수 → 프롬프트 검사 차례를 지키는 테스트가 없었다(F2).
  - 계수를 센 뒤 남은 시간을 다시 재는 회귀를 테스트가 막지 못했다(R2-1 = C-T2).
- **`/tmp` 의 작업 트리는 재부팅에 지워진다**(12-14 22:58 행). task 04 테스트 워커의 커밋 전 파일 일곱을 잃었다 → 작업 트리를 `~/.cache/claude-worktrees/` 로 옮기고 파일마다 곧바로 커밋하게 했다.
- **메인의 실수**(12-15 00:09 행): 서버 주소를 다시 찾으려 비밀값 문서를 걸러 읽다 가림이 빠져 비밀값 둘이 도구 출력에 찍혔다(이 PC 의 세션 기록 안 — 저장소 · 문서 · 외부로 나가지 않음) → 사용자에게 알렸다.

### 4. 남은 것

#### 남은 빚 / 이월
- 생략한 검증(긴급 경로 빚): 없음. log 의 그 절은 빈 칸이고 긴급 경로를 타지 않았다.
- **운영 스모크의 남은 반쪽**(log 12-16 20:06 행): `.164` 가 꺼지는 때의 운영 동작을 아직 보지 못했다.
  - `up -> down` 로그와 그때까지 걸린 시간(가정 1 의 운영 확인).
  - 꺼진 동안 검색이 걸리는 시간.
  - 채팅이 기다림 없이 넘어가는지(쿠키 없는 브라우저 — 사용자와 함께).
  - 다시 켜졌을 때의 `down -> up`.
- **F4 — 헬스 확인의 통신 분류**(사용자 12-16 19:5x: 따로 작업으로).
  - 문제: 10초마다의 헬스 확인이 llm 쪽 접속 기록에서 보통 요청으로 세인다 — 인스턴스 하나에 하루 약 8,640건 · llm-wrapper 의 응답 시간 분포에 섞임 · Ollama 가 죽은 동안 wrapper 가 10초마다 warning.
  - 고칠 곳: ci-cd 에이전트의 분류 규칙(부른 쪽이 `backend` 인 `GET /health` 도 health 로) — 이 명세의 금지영역이다.
- 명세 밖으로 남긴 것(명세 1절 · 따로 묻기로 함): 루트 저장소의 `tools/claude-bridge/`(원본 삭제) · 서버 `.env` 에 남은 옛 키 · 꺼진 동안 알림을 잠재우는 일(alert).
- 범위 조정: 명세 task 03 의 "검색이 판정 자리를 부른다"는 task 04 로 넘겼다(사용자 합의 12-14 23:2x). task 04 에서 `beforeLocal(QUERY_REWRITE, …)` 로 이어졌다.
- log 의 `요구 대조` 표 · `리뷰 ledger` 절 · `진행 중 결정` 표가 비어 있다(리뷰 판정은 타임라인 행에만 있다) — 마감 때 채울지 정할 것.

#### 확인하지 않은 것과 알아야 할 위험
- `.164` 가 꺼졌을 때의 운영 동작(위) — 운영에서 아직 보지 못했다. 명세 5절의 "로컬 확인"(가짜 LLM 으로 켜짐 → 꺼짐 → 켜짐)을 했다는 기록은 log 에서 찾지 못했다 — **확인하지 못함**.
- `LlmClient` 는 연결 시간 초과를 JDK 예외의 글(`Connect timed out`)로 가른다. JDK 21.0.13 · 이 HTTP 구현에서는 실행으로 확인했으나, JDK 가 글을 바꾸면 놓친다(놓쳐도 넘기지 않는 쪽이고 주기 확인이 받친다).
- "취소가 연결을 곧바로 닫는다"는 주석의 단정: 테스트가 서버 쪽 연결의 닫힘을 값으로 보지만(JDK 21), 오래 돌렸을 때의 스레드 수는 보지 않았다(NEXT).
- 켜져 있을 때 검색이 느리다. 운영 컨테이너 안에서 잰 `/api/search?q=transaction` 이 5.9초 · 4.5초였다. 질의 다듬기가 도는 시간으로 보이나 앞선 판의 수치가 없어 견주지 못했다(NEXT).
- 막 켜진 뒤 한 주기(최대 10초) 동안은 Claude 로 간다 — 명세에서 받아들인 것(한도를 조금 더 쓴다).
- 헬스 요청이 10초마다 llm 쪽 통신 지도 · 로그에 찍힌다(인스턴스 둘이면 5초마다) — F4 와 같은 뿌리.
- 연결 시간 제한의 값(채팅 3초 · 다듬기 2초)은 private 필드 안이라 값으로 고정한 테스트가 없다(task 01).

#### 뺀 것과 다시 더할 조건 · 리뷰의 후보(NEXT 로)
- 사람이 켜는 "사용 중" 스위치: 사용자 결정으로 만들지 않았다. 듀얼 부팅의 "윈도우로 쓰는 중"은 꺼짐이라 상태 확인이 덮는다.
- LLM 상태를 `/api/health/dependencies` 에 넣지 않았다 — alert 의 `backend-deps` 감시가 매일 알리게 되므로. 다시 넣을 조건은 log 에 적혀 있지 않다(까닭만 있다) — **확인하지 못함**.
- 새 환경 변수 없이 상수로 두었다(주기 10초 · 제한 2초 · 실패 2번) — 바꾸기 쉬운 기본값.
- `autoEscalation` 속성: 옛 통로를 지운 뒤 늘 `available` 과 같지만 쓰는 곳이 여럿이라 남기고 주석만 고쳤다.
- 리뷰 후보:
  - task 03 의 F3: data class 의 자동 `toString` 이 주소를 싣는다 — 지금 로그 · 예외에 닿는 길은 없다. 채점 의견 길에도 "주소가 로그에 없다"를 지키는 테스트와 함께 볼 것.
  - R2-2: 계수의 `catch` 를 `RuntimeException` 으로 좁혀도 테스트가 초록이다.
  - R2-3 = C-T4: "줄이 없다"만 보는 테스트에 로그 장치의 표지가 없다.
  - C-T3: UTF-8 로 바꿀 수 없는 프롬프트의 차례를 보는 테스트가 없다.
  - C-T1 의 한계: 방문자의 채점 의견이 보내는 프롬프트를 직접 보는 테스트가 없다.
  - C-R5: 다시 보낸 요청의 연결 실패는 DOWN 으로 적지 않는다.
  - C-R6: 전이 로그의 순서가 뒤집힐 수 있다.
  - P1: `LLM_URL` 이 `/` 로 끝나면 `//health` — 끝 슬래시를 한 곳에서 다듬기.
- 범위 밖으로 눈에 띈 것(task 02 · 03):
  - 실행 자리의 설정이 반만 비면 기동 로그가 어느 쪽이 비었는지 말하지 않는다.
  - 의견의 모델 마감이 주입된 시계가 아닌 `Instant.now()` 를 쓴다.
  - 옛 흐름의 `no_address` 로그가 헷갈린다.
  - `escalateElsewhere` 는 끊겨도 `abandoned` 줄이 없다.
  - `ChatController.kt:253` 이 어떤 `IllegalStateException` 이든 `escalate_unavailable` 로 바꾼다.

#### 더 나은 대안
- log · 명세에 대안을 견준 기록은 없다. 명세에 적힌 선택만 있다:
  - 상태를 Redis 가 아니라 인스턴스 메모리에(사용자가 고른 것 — 블루 · 그린이 각자 상태를 가지므로 새 자리는 알 수 없음에서 시작).
  - 사람이 켜는 스위치 대신 주기 확인.
- 그 밖의 대안은 **확인하지 못함**(적힌 것 없음).

#### 이번 변경의 `단순화:` 주석
- 없음. `origin/main` 에서 `단순화:` 를 grep 하면 여섯 줄이 나온다(`StudyProgressService.kt` 둘 · `QuizSplitter.kt` · `QuizOpinionService.kt:284` · `QuizService.kt` · `StudyService.kt`). 그러나 네 병합(`2be2937` · `e342385` · `49bc257` · `23d06b7`)과 front `8523a79` 의 diff 에서 `단순화` 를 담은 줄은 0건이다 — 모두 이 작업 전부터 있던 것.
