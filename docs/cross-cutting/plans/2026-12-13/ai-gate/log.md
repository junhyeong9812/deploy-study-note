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

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]
