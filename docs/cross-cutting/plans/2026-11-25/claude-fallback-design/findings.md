# ⑪ LLM 이 꺼졌을 때 Claude 로 답변 — 조사 결과

조사일 2026-11-25. 코드는 이 PC 의 작업 트리를 읽었고, 서버에는 접속하지 않았다. Claude Code 의 동작은 공식 문서로 확인했다(끝의 출처).

## 먼저 알아야 할 것 셋

1. **Claude 로 묻는 통로는 이미 있다. 다만 `.158` 이 아니라 이 PC 에서 돈다.** 화면의 "더 정확한 답변 (Claude)" 버튼 → backend → `.158` 의 중계 컨테이너 → 역방향 SSH 터널 → 이 PC 의 `claude -p`. PC 가 꺼져 있거나 터널이 끊기면 답하지 못한다. `.158` 의 `claude-bridge-relay` 컨테이너는 Claude 를 돌리는 것이 아니라 포트를 이어 주는 `socat` 하나다.
2. **지금 통로의 "도구 전면 차단"은 문서 기준으로는 차단이 아니다.** 브리지는 `--allowedTools ""` 를 쓰는데, 공식 문서에서 이 옵션은 "묻지 않고 실행할 도구"의 목록이고 도구를 없애는 옵션은 `--tools ""` 다. 문서는 `-p` 실행에서 "승인이 필요 없는 호출(작업 폴더 안의 파일 읽기, 읽기 전용 명령)은 목록에 없어도 실행된다"고 적는다. 실제로 읽히는지는 돌려 보지 않았다(아래 "확인하지 못한 것").
3. **구독 로그인으로 다른 사람의 질문에 답하는 것은 약관 문서의 문구와 부딪힌다.** Claude Code 의 법적 고지는 구독 로그인(OAuth)을 "구독을 산 사람의 평소 사용"을 위한 것이라 적고, "Free · Pro · Max · Ultra 플랜의 자격으로 자기 서비스의 사용자들을 대신해 요청을 보내는 것"을 허용하지 않는다고 적는다. 스터디 노트 사이트는 로그인 없이 누구나 질문할 수 있다. 이것은 내가 문서를 읽은 해석이고 법적 판단이 아니다 — 설계의 첫 갈림길로 올린다.

## 지금의 질문 흐름

```
브라우저(ChatPanel)
  │ POST /api/chat  (Accept: text/event-stream)
  ▼
front (.9)  ── 그대로 넘김 ──▶  backend (.158)  ChatController → ChatService
                                   │  문서 원문(12,000자까지) + 최근 대화 10개 + 질문
                                   ▼
                                llm (.164)  nginx → wrapper(blue|green) → ollama(qwen3:8b)
                                   대기열(동시 2 · 대기 8 · 60초) · 이벤트 줄(queued/start/token/error/done)
```

- 질문은 **보고 있는 문서 한 편**에 대한 것이다. backend 가 그 문서의 원문과 최근 대화를 붙여 보낸다. 저장소 전체를 검색해 답하는 흐름은 채팅에 없다(검색 화면은 따로 있다).
  - `study-note-deploy-system-backend/src/main/kotlin/xyz/junproject/backend/chat/usecase/ChatService.kt:44-56` (문서 + 이력 + 질문), `:24-28` (상수)
- 대화 기록은 Redis 에 세션 쿠키와 문서 경로별로 7일 남는다. 답이 끝까지 온 경우에만 남긴다.
  - 같은 파일 `:30-42`, `:76-83`
- 세션 쿠키는 로그인 없이 누구에게나 발급된다(`chat_session`, 30일).
  - `.../chat/api/ChatController.kt:47-55`

### LLM 이 "꺼졌다"는 것을 지금 어디서 아는가

| 어디서 | 무엇을 보고 | 결과 |
|---|---|---|
| backend, 질문마다 | llm 에 연결이 안 됨(3초) · 응답 머리가 30초 안에 안 옴 · 연결 직후 끊김 | `LlmUnreachable` → 화면에 `llm_unreachable` 이벤트 |
| backend, 질문마다 | 줄이 꽉 참 · 60초 넘게 기다림 | llm 이 `queue_full` · `queue_timeout` 이벤트 |
| backend, 질문마다 | 답 도중 끊김 · 150초 동안 한 줄도 안 옴 · 200 이 아닌 응답 | `upstream` 이벤트 |
| 알림 서버(.9) | `llm` 의 `/health` 를 30초마다, 3번 연속 실패 | DOWN 알림(약 1분 30초 뒤) |

- `.../shared/infra/LlmChatStreamClient.kt:87-102` (연결 실패 → `LlmUnreachable`), `:104-141` (도중 끊김 → `upstream`), `:33-35` (유휴 150초)
- `.../chat/api/ChatController.kt:125-129` (`llm_unreachable` 과 `internal` 을 가름)
- `study-note-deploy-system-alert/src/main/resources/monitors.yml:8`, 알림 서버 README 14행(3번 연속)
- llm 의 `/health` 는 Ollama 에 닿는지와 모델이 있는지를 본다: `study-note-deploy-system-llm/wrapper/src/app/api.py:179-196`

무중단 배포로 llm 이 교체될 때는 "꺼짐"이 아니다. 래퍼가 `retry` 줄을 보내고 backend 가 같은 질문을 다시 보낸다(질문당 2번까지): `LlmChatStreamClient.kt:64-74`.

화면은 `llm_unreachable` 을 받으면 **"로컬 모델 서버가 꺼져 있어요. 아래 Claude 버튼으로 물어볼 수 있어요."** 라고 보인다. 넘기지는 않는다 — 사람이 버튼을 눌러야 한다.
- `study-note-deploy-system-front/src/features/chat/lib/chatStream.ts:53-62`

## 이미 있는 Claude 통로

```
ChatPanel "더 정확한 답변 (Claude)" 버튼
  │ POST /api/chat/escalate
  ▼
front → backend  ChatService.escalateAnswer  (문서 전체 + 대화 10개 + 질문을 한 프롬프트로)
  │ POST {CLAUDE_BRIDGE_URL}/ask   X-Bridge-Secret
  ▼
.158  claude-bridge-relay (socat: 15100 → 127.0.0.1:15101)
  ▼  역방향 SSH 터널
이 PC  tools/claude-bridge/server.py (127.0.0.1:15100)
  ▼
/home/jun/.local/bin/claude -p <프롬프트> --output-format text --allowedTools ""
```

| 항목 | 지금 | 근거 |
|---|---|---|
| 누가 `claude` 를 부르나 | 이 PC 의 파이썬 서버(76줄 본체) | `tools/claude-bridge/server.py:50-53` |
| 인증 | 이 PC 사용자 계정의 Claude 로그인(구독). API 키 없음 | 같은 파일 `:15`(사용자 홈의 실행 파일), 키를 넘기는 곳 없음 |
| 통로의 인증 | 공유 비밀값 헤더(상수 시간 비교) | `:30-32` |
| 동시 처리 | 1건. 겹치면 503 `busy` | `:23`, `:41-42` |
| 크기 상한 | 프롬프트 60,000자 · 답 20,000자 | `:17-18`, `:47`, `:56` |
| 시간 상한 | 150초(backend 는 3분을 기다림) | `:16`, `ClaudeBridgeClient.kt:21` |
| 도구 | `--allowedTools ""` — 위 "먼저 알아야 할 것 2" | `:21` |
| 작업 폴더 | 서버를 띄운 폴더 그대로(따로 정하지 않음) | `:50-53` 에 `cwd` 없음 |
| 설정 · 훅 | 이 PC 사용자의 Claude 설정 · 훅 · CLAUDE.md 가 그대로 실린다(`--bare` 아님) | 같은 줄 |
| 프롬프트 전달 | 명령줄 인자로(프로세스 목록에 보인다) | `:51` |
| 사용량 상한 | 없음. 버튼을 누르는 만큼 구독 한도를 쓴다 | 코드에 세는 곳 없음 |
| 한도에 걸리면 | `claude` 가 0 이 아닌 코드로 끝나면 502, 150초를 넘기면 504. 화면은 "Claude 응답에 실패했습니다" | `:54-58`, `ChatPanel.tsx:104-106` |
| 스트림 | 없음. 답이 다 만들어진 뒤 한 번에 온다 | `:50-56` |
| 누가 쓸 수 있나 | 사이트에 온 누구나(로그인 없음) | `ChatController.kt:176-199` |
| 로그 | backend 가 성공 · 실패 한 줄. 브리지는 로그를 남기지 않는다 | `ChatService.kt:100`, `server.py:72-73` |

브리지가 연결돼 있지 않으면 backend 는 `escalate_unavailable`, 화면은 "지금은 로컬 답변만 가능합니다 (Claude 브리지 오프라인)." 을 보인다. 다만 backend 는 주소가 설정돼 있는지만 보고 "쓸 수 있음"으로 친다 — PC 가 꺼져 있어도 주소가 있으면 호출을 시도하고 실패로 끝난다(`ClaudeBridgeClient.kt:15`).

## Claude Code 를 서버에서 사람 없이 부를 때 — 문서로 확인한 사실

| 사실 | 뜻 | 출처 |
|---|---|---|
| `claude -p "<글>"` 가 한 번 답하고 끝난다. 성공이면 종료 코드 0. 표준 입력으로도 넣을 수 있다(10MB 까지) | 프롬프트를 명령줄 인자가 아니라 표준 입력으로 줄 수 있다 | headless |
| `--output-format` 은 `text` · `json` · `stream-json`. `json` 에는 답(`result`) · 세션 ID · 사용량 · 추정 비용이 든다. `stream-json` 에 `--verbose --include-partial-messages` 를 붙이면 글자가 만들어지는 대로 온다 | 지금 화면의 "글자가 흘러나오는" 꼴을 Claude 답에도 낼 수 있다 | headless |
| 도구를 **없애는** 것은 `--tools ""`. `--allowedTools` 는 "묻지 않고 실행"의 목록이다. `--tools` 는 MCP 도구에 닿지 않으므로 그것까지 막으려면 `--disallowedTools "mcp__*"` | 지금 브리지의 인자는 뜻한 바와 다르다 | cli-reference |
| `-p` 실행은 따로 정하지 않으면 Manual 모드로 시작하고, 승인이 필요한 호출은 거절된다. 승인이 필요 없는 호출(작업 폴더 안의 파일 읽기 · 읽기 전용 명령)은 실행된다 | 도구를 없애지 않으면 작업 폴더가 읽힌다 | headless "Auto-approve tools" |
| `--bare` 는 훅 · 스킬 · 플러그인 · MCP · 메모리 · CLAUDE.md 를 건너뛴다. **그러나 구독 로그인과 `CLAUDE_CODE_OAUTH_TOKEN` 을 읽지 않는다 — API 키가 있어야 한다** | "API 키 없이"를 지키려면 `--bare` 를 쓸 수 없다. 설정이 실리지 않게 하는 것은 다른 방법(빈 설정 폴더)으로 한다 | headless · authentication |
| `--restricted`(v2.1.248 이상): 명령을 실행하는 기본 도구와 WebFetch 를 없애고, 파일 도구를 작업 폴더로 가두고, 사용자 · 프로젝트 설정을 읽지 않는다 | 공용 기계에서 돌릴 때 쓰라고 만든 모드 — 우리 용도에 맞아 보인다. 구독 로그인과 함께 되는지는 문서에 없다 | cli-reference |
| `claude setup-token` 이 **1년짜리** 토큰을 만든다. 구독(Pro 이상)이 있어야 하고, 브라우저 로그인을 한 번 거친다. `CLAUDE_CODE_OAUTH_TOKEN` 환경 변수로 준다. 모델 요청만 할 수 있다 | 서버에 브라우저 없이 구독 자격을 둘 수 있다. 1년 뒤 다시 만들어야 한다 | authentication |
| 리눅스에서 로그인 자격은 `~/.claude/.credentials.json`(0600)에 있다. `CLAUDE_CONFIG_DIR` 로 폴더를 바꿀 수 있다 | 전용 사용자 · 전용 폴더로 떼어 둘 수 있다 | authentication |
| `--max-turns` · `--no-session-persistence` · `--disable-slash-commands` · `--strict-mcp-config` · `--system-prompt` · `--model` | 한 번만 답하게 · 대화를 디스크에 남기지 않게 · 기본 지시문을 우리 것으로 | cli-reference |
| SIGTERM 으로 멈추면 종료 코드 143 | 시간 상한에서 끊는 방법 | headless |
| Pro · Max 의 한도는 5시간 창과 주간 한도이고, **Claude 앱과 Claude Code 가 같은 한도를 쓴다**. 한도에 닿으면 기다리거나 추가 과금을 켠다 | 사이트가 쓴 만큼 사용자의 평소 작업 한도가 줄어든다 | support 11145838 |
| 광고된 한도는 "평소의 개인 사용"을 전제로 한다. 구독 로그인은 구독자의 평소 사용을 위한 것이고, 제품을 만드는 개발자는 API 키를 쓰라고 한다. 플랜 자격으로 자기 사용자들의 요청을 대신 보내는 것은 허용하지 않는다 | 위 "먼저 알아야 할 것 3" | legal-and-compliance |

## 확인하지 못한 것

- **`--allowedTools ""` 인 지금 브리지에서 Claude 가 실제로 파일을 읽을 수 있는지.** 문서의 문장으로는 읽을 수 있다. 돌려 보지 않았다(설계 단계라 `claude` 를 실행하지 않았다). 착수 때 한 번 재현해 본다 — 브리지를 띄운 폴더의 파일 이름을 물어 답이 나오는지.
- **이 PC 에서 브리지가 지금 어느 폴더에서 떠 있는지, 떠 있기는 한지.** 프로세스를 보지 않았다.
- **`.158` 에 `claude` 가 설치돼 있는지 · 누구 계정으로 로그인돼 있는지.** 서버에 접속하지 않았다. NEXT 문서의 ⑫ 줄은 "서버의 `claude` 명령으로"라고 적지만 설치 여부의 기록은 찾지 못했다.
- **한도에 닿았을 때 `claude -p` 가 기다리는지 곧바로 실패하는지, 무엇을 출력하는지.** 오류 문서에 "세션 한도 · 주간 한도" 문구와 기다림을 조절하는 환경 변수(`CLAUDE_CODE_RETRY_WATCHDOG…`)가 있다는 것까지만 확인했다. 구현 때 시간 상한으로 막고, 실제 꼴은 그때 본다.
- **`-p` 실행이 구독 한도와 따로 계산되는지.** 한 블로그가 2026년 6월부터 `-p` 와 Agent SDK 를 별도의 월 크레딧으로 센다고 적었는데 공식 문서에서 찾지 못했다. 공식 도움말은 "같은 한도"라고만 적는다. 확인 전에는 "같은 한도"로 설계한다.
- **`--restricted` 가 구독 로그인(토큰)과 함께 동작하는지, `--setting-sources` 를 비울 수 있는지.** 문서에 없다. 실측 대상.
- **`.9` 의 front 나 엣지에 질문 횟수 제한이 있는지.** 코드에서 찾지 못했다. 엣지 설정은 읽지 않았다.
- **역방향 터널과 중계 컨테이너가 지금 살아 있는지.** `claude-bridge-relay` 가 `.158` 에서 도는 것은 11-24 의 조사 기록에 있다. 터널은 PC 쪽이라 모른다.

## 출처

- Claude Code — Run Claude Code programmatically(headless): https://code.claude.com/docs/en/headless
- Claude Code — CLI reference: https://code.claude.com/docs/en/cli-reference
- Claude Code — Authentication: https://code.claude.com/docs/en/authentication
- Claude Code — Legal and compliance: https://code.claude.com/docs/en/legal-and-compliance
- Claude Code — Errors: https://code.claude.com/docs/en/errors
- 도움말 — Use Claude Code with your Pro, Max, or Ultra plan: https://support.claude.com/en/articles/11145838
- (공식 아님 · 미확인) `-p` 를 따로 센다는 글: https://dev.to/jovan_chan_9500711396d4e6/claude-code-agentic-api-rate-limits-in-june-2026-what-the-new-credit-separation-means-for-solo-1kal
