# log — AI 게이트 마무리 (ai-gate)

> 사용자의 순서 6번. 초안 `2026-12-02/ai-gate-draft.md` 의 남은 것을 끝까지: 옛 통로 삭제 · 넘김의 판정을 한 곳으로 · LLM 서버(`.164`)의 상태에 따른 실시간 길 고르기.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-13 13:57 | 현황 조사 워커(Opus · 읽기만) 회수 | 초안의 넷 가운데 "방문자도 Claude 로"만 운영(backend #56 · front #62 — 실행 자리의 새 용도가 아니라 backend Redis 계수 하루 20 · 주소당 5) · 옛 통로 `ClaudeBridgeClient.kt`(51줄)는 `origin/main` 에 남아 있으나 운영에서는 고르지 않는 갈래(`EscalateConfiguration.kt:28` — 실행 자리가 있으면 실행 자리 · 기동 로그 `runner (auto=true)`) · front `ChatPanel.tsx:42` 의 "Claude 브리지 오프라인" 문구는 살아 있는 길(`escalate_unavailable`)의 글 · 판정이 흩어진 곳: `EscalateConfiguration.kt:19-37` · `ChatService.kt:466-489,528,542-552` · `ChatController.kt:232-270` · `VisitorQuotaConfiguration.kt:32-37` · `StudyConfiguration.kt:37-39` · 스위치는 어느 저장소에도 코드 없음 |
| 12-13 15:22 | 설계 조사 워커(Opus · 읽기만) 회수 | **`.164` 가 꺼져 있는 동안**: 검색의 질의 다듬기가 검색 앞에서 동기로 불려 **모든 검색이 약 2초 늦다**(`LlmClient.kt:23` 연결 2초) · 채팅 · 채점 의견은 연결 3초(`LlmChatStreamClient.kt:39`) 뒤 Claude 로 넘어감 · 옛 계약 글자 흐름과 "wrapper 는 살아 있고 Ollama 만 죽음"(`start` 뒤 `error upstream`)은 넘기지 않음 · 채점 제안은 늘 Claude(로컬과 무관). Claude 쪽에서 먼저 바닥나는 것: 실행 자리의 동시 1건(`claude runner/server.py:287-289` — 줄 서지 않고 429) → 용도 `chat` 의 시간당 10(주인 · 방문자 · 채점 의견 합). 12-13 운영 로그의 `rewrite fallback: ServiceUnavailable` 은 wrapper 의 503(켜져 있었고 바빴음). llm 의 헬스: `GET /health` → 200 `ok` / 503 `ollama_unreachable` / 503 `model_missing`. **llm 의 상태를 `/api/health/dependencies` 에 넣으면 안 된다**(alert 의 `backend-deps` 감시가 전부 UP 이어야 정상으로 봄 — 매일 꺼질 때마다 알림). 특성 테스트가 없는 곳 넷: 질의 다듬기의 물러남 · Ollama 만 죽었을 때 넘기지 않음 · 넘기기까지의 시간 · 옛 계약 길은 넘기지 않음 |
| 12-13 17:24 | 사용자의 말과 답(`decisions.md`): "이건 3번까지 해야 마무리하는 거 아니야? 그렇게 서버 상태 확인해서 이를 바탕으로 요청 라우팅을 실시간화하면 되는 거잖아? 그리고 main 에도 다 적용해야 되는 거 아니야?" → 상태 확인 = **"1번으로 하고 이때 메모리에 164 의 상태를 실시간으로 상태를 메모리에 보존하면 되지 않을까"**(= 백엔드가 주기적으로 확인해 메모리에 간직) · 범위 = **셋으로, 스위치는 없이** · main = **게이트 작업을 main 까지 병합** → 작업 폴더를 열고 명세를 씀 | 사람이 켜는 스위치는 만들지 않는다(듀얼 부팅의 "윈도우로 쓰는 중" = 꺼짐 — 상태 확인이 덮는다) · 꺼진 동안 알림을 잠재우는 일은 알림 서버 쪽의 별개 숙제(NEXT) |
| 12-13 18:52 | 사용자: "진행하자"(세 명세 — 통신 지도의 다시 쓴 판 · AI 게이트 마무리 · PR 검사와 main 보호) → `set-state`(SPEC=1 · auto) · 작업 트리 · 구현 워커 시작 | 셋을 나란히(저장소가 겹치지 않음: observe · admin = 통신 지도 / backend · front = AI 게이트 / llm = PR 검사) |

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
