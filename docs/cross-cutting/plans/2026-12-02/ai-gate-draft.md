# 명세 초안 — AI 게이트를 한 곳으로 (`.158` 의 backend 안)

> 쓴 날: 2026-12-02. **초안이다 — 구현은 시작하지 않았다.** 착수할 때 새 작업 폴더(`requirement-spec.md` · `log.md`)로 옮겨 합의를 받는다(지금 작업 폴더를 열지 않는 까닭: 돌고 있는 다른 작업의 게이트가 리셋된다 — 하네스 NEXT N14).
> 사실의 근거는 12-02 의 사전 탐색(읽기만 · 각 저장소의 `origin/main`) — 파일:줄은 아래 3절.

## 0. 요구사항 원문 · 사용자의 답

- (11-28) "ai쪽도 사실 에이전트가 응답하고 이후에 ai게이트는 158로 통합하는게 더 좋겠네?"
- (11-29) `.164` 사용 중 스위치: "1번 채팅알림은 바로 클로드로 보내도록 하는게 맞을꺼 같고"
- (12-02) "AI 게이트 통합하는거 진행하자."
- (12-02 — 선택 질문의 답)

| 갈림 | 사용자의 답 |
|---|---|
| 채팅의 답을 누가 먼저 | **지금처럼 로컬이 주, Claude 는 보조** |
| 방문자의 채팅도 Claude 로 | **방문자도 Claude, 따로 묶은 상한으로** |
| `.164` 의 llm 서비스 | **둔다 — 켜져 있을 때만 쓴다** |

## 1. 목표 · 대상 (초안)

backend 에서 "어느 AI 로 보낼지"를 정하는 곳이 지금 세 군데다(구현 고르기 `EscalateConfiguration.kt:20-37` · 자동 넘김의 조건 `ChatService.kt:145-147` · 단추 `ChatController.kt:190-225`). 이것을 **한 곳(게이트)** 으로 모은다. 게이트가 보는 것: 로컬 모델의 상태(연결 · `.164` 사용 중 스위치) · 요청한 사람(주인 / 방문자) · Claude 의 상태(바쁨 · 상한). 동작:

1. 로컬 모델을 쓸 수 있으면 로컬이 답한다(지금 그대로 — 글자가 흐르듯).
2. 로컬을 쓸 수 없으면(연결되지 못함 · 스위치가 켜짐) Claude 로 넘긴다 — **주인도 방문자도**. 방문자는 따로 묶은 상한(새 용도)으로.
3. 스위치가 켜져 있으면 로컬을 시도하지 않고 바로 넘긴다(연결 실패를 기다리지 않는다).
4. 옛 통로(`ClaudeBridgeClient` · `CLAUDE_BRIDGE_URL` · `BRIDGE_SECRET`)의 코드를 지운다(⑪ 조각 7 의 남은 것 — 서버 쪽은 11-28 에 철거됨).

닿는 곳: backend(게이트 · 옛 통로 삭제) · claude 실행 자리(방문자용 용도와 상한) · admin(사용량 화면에 새 용도 — 용도가 늘어도 어드민을 함께 배포하지 않게 되어 있다: ⑪-4a) · front(안내 문구 "Claude 브리지 오프라인" 등) · 스위치(`../2026-11-28/server-in-use-switch-draft.md` 의 조각 4 가 이 게이트의 입력이 된다 — **두 일을 하나로 묶을지 따로 할지**는 착수 때).

## 2. 정해야 하는 것 (착수 때 묻는다)

1. **방문자용 상한의 수**: 하루 · 한 시간에 몇 번(지금 전체 하루 30 · 한 시간 10). 사이트가 공개라 봇이 금방 채운다 — 방문자 한 사람(쿠키)마다의 상한도 둘지.
2. **방문자에게 Claude 가 답할 때의 프롬프트**: 주인과 같은 것(문서 4만 자 · 이력)인가 더 좁게인가.
3. **비용**: Claude 실행 자리는 API 키(12월의 서비스 몫 $100) → 구독의 순서로 쓴다 — 방문자의 호출이 그 몫을 쓴다. 방문자는 구독으로만 보내는 길을 둘지.
4. **검색어 다듬기(rewrite)**: 지금처럼 로컬에만(꺼지면 생략) — 메인의 기본. 바꾸려면 말해 달라.
5. **스위치와 한 작업으로 묶는가**: 묶으면 게이트의 입력(스위치)과 알림 잠재우기가 함께 나온다(크다). 따로면 게이트 먼저(스위치 없이 연결 실패만 본다) → 스위치.
6. `autoEscalation` 속성(옛 통로와 실행 자리를 가르려던 것)과 그 시험(`ChatAutoEscalateTest` 의 `bridgeOnly`)의 뜻 — 옛 통로를 지우면 늘 참이다: 속성을 없애는가.

## 3. 사실 (탐색 — 착수 때 실코드로 다시 읽는다)

- backend 의 AI 포트 넷: `ChatStreamPort`(`LlmChatStreamClient` — `LLM_URL` 의 `/chat` · ndjson 스트림) · `EscalatePort`(`ClaudeRunnerClient` — `/runs` · 용도 `chat` · 값으로 거절) · `QueryRewritePort`(`LlmClient` — `/rewrite` · 실패하면 생략) · `QueryEncoder`/`TextEncoder`(`EmbeddingClient` — **임베딩은 `.164` 가 아니라 `.158` 의 `backend-embedding`**).
- 자동 넘김의 조건(지금): 주인 · 로컬에 연결되지 못함 · 실행 자리가 설정됨 · 마감까지 20초 이상(`ChatService.kt:145-147`). 방문자는 `llm_unreachable`.
- Claude 실행 자리: 동시에 한 건(용도를 넘어 하나) · 용도 `chat`(120초) · `analysis`(240초) · 상한은 전체와 용도별로 하루 · 한 시간 · 답은 한 번에 온다(스트림 없음) · 요청은 용도 이름만 고른다.
- 퀴즈의 채점은 AI 를 부르지 않는다(방문자가 고른 값을 적을 뿐).
- 옛 통로의 흔적: backend `ClaudeBridgeClient.kt`(51줄) · `EscalateConfiguration.kt:11-13,24-25,28,32` · `ports.kt:68` · `docker-compose.yml:10-11` · `README.md:81` · 테스트 넷(`EscalateWiringTest` · `ChatEscalateOwnerTest` 의 이름 · `ChatAutoEscalateTest:47` · `CallerServiceHeaderTest:192-194`) · front `ChatPanel.tsx:42` 의 문구와 그 시험 둘 · admin · ci-cd · observe 의 시험 자료 속 컨테이너 이름(`claude-bridge-relay`) · 루트의 `tools/claude-bridge/`. **`BRIDGE_SECRET` 은 옛 통로 말고 쓰이는 곳이 없다.**
- llm(`.164`)에 기대는 곳: alert 의 감시 둘(`llm` · `deploy-agent-llm`) · ci-cd 의 서비스 목록과 GPU 지표(`llm-ollama`) · admin 의 통신 지도(`llm-wrapper` 마디 · 의존 선) · 요청 추적의 차례 설명 · observe 의 글자 규칙(`claude_escalated` — 넘김이 잦아지면 알림이 는다).

## 4. stakes (초안)

**높음**: 방문자의 요청이 과금되는 AI(Claude)에 닿는 길이 처음 열린다(상한 · 남용 · 비용) · 공개 사이트.
