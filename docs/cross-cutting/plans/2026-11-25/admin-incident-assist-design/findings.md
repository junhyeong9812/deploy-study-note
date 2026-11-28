# 조사 결과 — ⑫ 어드민에서 문제 분석 · 대처

2026-11-25 · 설계 전 조사(읽기만). 저장소는 `feat/resource-metrics` 작업 트리 기준이고, 줄 번호는 그 시점의 것이다.

## 한눈에

- 어드민은 문제의 근거를 **이미 거의 다 모을 수 있다.** 감시 대상 · 알림 기록 · 배포 이력과 커밋 · 로그 · 자원 지표가 화면별로 흩어져 있을 뿐이다. (가) "근거 묶어 보여 주기"는 새 출처 없이 만들 수 있다.
- 어드민에는 **무언가를 바꾸는 동작이 로그인 · 로그아웃 둘뿐**이다. "수정하기"는 어드민이 처음으로 다른 서버를 바꾸는 기능이 된다.
- Claude 를 부르는 통로는 이미 있다 — 다만 **Claude 는 서버가 아니라 사용자의 PC 에서 돈다.** `.158` 의 `claude-bridge-relay` 는 PC 로 가는 터널의 끝일 뿐이다. PC 가 꺼져 있으면 분석도 수정도 안 된다.
- 지금 통로는 "질문하고 글로 답 받기"만 한다. 파일을 고치게 하려면 통로를 새로 설계해야 한다(권한 · 작업 폴더 · 결과 받기).
- 확인이 필요한 결함 하나: 지금 브리지는 도구를 `--allowedTools ""` 로 막았다고 적혀 있는데, 공식 문서로는 그 옵션이 도구를 없애지 않는다(아래 4절).

## 1. 문제 종류별로 지금 모을 수 있는 근거

| 문제 | 근거 | 어디서 | 어드민에 이미 있는 조회 |
|---|---|---|---|
| 감시 대상 DOWN | 대상 이름 · 상태 · 언제부터 · 마지막 이유 | 알림 서버 `GET /monitors`(`AlertController.kt:85-94`) | 상태 화면 `status-overview.ts:208` |
| | 알림 기록(시각 · 종류 · 키 · 제목 · 상세) 최근 200건 | 알림 서버 `GET /incidents`(`AlertController.kt:96-105`) | 로그 추적 `log-trace-view.ts`(1단계 e) |
| | 그 서비스의 그 무렵 로그 | 관측 서버 `GET /logs` | 로그 화면 · 로그 추적 |
| | 그 무렵의 배포 | master `GET /deploys` | 배포 이력 · 로그 추적(1단계 d) |
| | 그 서버 · 컨테이너의 자원 | 관측 서버 `GET /metrics/*` | 서버 자원 화면 · 로그 추적의 자원 칸(`trace-resources.ts`) |
| 배포 실패 | 요청 ID · 서비스 · 커밋 · 상태 · **실패 단계** · 상세(끝 200자) · 걸린 시간 | master `GET /deploys`(`store.go:21-32`) | 배포 이력 |
| | 실패 단계의 종류 | `ci_fetch` · `ci_test` · `ci_build` · `cd_up` · `cd_health` · `cd_switch` + master 쪽(`master.go:28-33`) | 배포 이력 |
| | 앞 성공 배포와의 사이에 든 커밋 · 파일별 변경 | master `GET /deploys/git/commits` · `/commit` | 배포 상세 `deploy-detail-view.ts` |
| | 그 커밋의 PR | GitHub(어드민의 `GITHUB_TOKEN`) | 배포 상세 |
| | 그 배포가 남긴 로그 줄 | 관측 서버 `GET /logs?request_id=` — agent 가 배포마다 요청 ID 로 남긴다 | 로그 화면(요청 ID 로 찾기) |
| 오류 로그 급증 | 서비스별 경고 · 오류 수 | 관측 서버 `GET /logs/stats`(`LogController.kt:124` — 어드민은 아직 쓰지 않는다) 또는 `GET /logs?level=` 의 줄을 세기 | 로그 추적의 "그때 서버 상태"(앞뒤 5분의 경고 · 오류 줄을 받아 센다) |
| | 오류 줄 본문 · 요청 ID 로 묶은 흐름 | `GET /logs` | 로그 추적 |
| 자원 임계값 | 지금 울리는 것(서버 · 규칙 · 대상 · 심각도 · 언제부터) | 관측 서버 `GET /metrics/latest` 의 `firing` | 서버 자원 화면 · 상태 화면 요약 |
| | 그 값의 변화 | `GET /metrics/series` | 서버 자원 화면 |
| 로그인 잠금 | 시도 기록 · 잠금 상태 | 관측 서버 `GET /auth/attempts` · `/auth/lock` | 로그인 시도 화면 |

빠진 것:

- **배포 실패의 전체 출력이 없다.** 이력에는 끝 200자만 남고(`master.go:178`), 테스트 · 빌드의 전체 출력은 어디에도 저장되지 않는다. agent 가 로그 스트림에 남기는 줄도 요약이다. `ci_test` 실패의 원인을 Claude 가 짚으려면 이 출력이 필요하다.
- **감시 대상과 서비스 · 서버를 잇는 표가 없다.** 감시 대상 이름(`admin` · `front` …)에서 "어느 서비스 · 어느 서버"로 가는 대응은 사람이 안다.
- **로그인 잠금을 푸는 경로가 없다.** 관측 서버에는 잠금 조회만 있다(`AuthAttemptController.kt:228`). 15분이 지나면 스스로 풀린다.
- 알림 기록은 "사건"이지 "열린 문제"가 아니다. 지금 열려 있는 문제의 목록은 감시 대상 상태와 임계값 `firing` 에서만 나온다.

## 2. 누가 무엇을 바꿀 수 있나

| 것 | 가진 권한 | 근거 |
|---|---|---|
| ci-cd agent | 호스트의 도커(`docker.sock`) · 저장소 폴더. 서버를 실제로 바꾸는 유일한 프로세스 | `docker-compose.yml:29` |
| ci-cd master | 배포 접수 · 이력. 도커도 저장소도 없다 | `docker-compose.yml:1` |
| 배포를 일으키는 것 | `POST /deploy` 에 `X-Deploy-Secret` — 서비스 · 커밋 · 요청 ID | `master.go:94,102-105` |
| 평소 배포 | GitHub Actions 가 `www` 의 `/api/deploy` 를 부른다(front 가 master 로 넘김) | 각 저장소 `.github/workflows/deploy.yml:14` |
| **어드민** | `DEPLOY_SECRET` 을 **이미 쥐고 있다**(이력 조회용). 같은 값으로 `POST /deploy` 도 통한다 — 읽기용 비밀값과 쓰기용이 나뉘어 있지 않다 | `.env.example` 의 키 목록 |
| 알림 서버 | `POST /admin/drain` 하나(자리 교체 때) | `AlertController.kt:112` |

재배포는 "어드민이 master 에 접수 요청을 보낸다"로 끝난다 — 새 권한이 필요 없다. 반대로 말하면 어드민이 뚫리면 지금도 임의 커밋의 배포를 접수시킬 수 있다(agent 는 그 서비스 저장소에 있는 커밋만 받는다).

## 3. 어드민의 지금 원칙

- **바꾸는 동작**: `POST /api/auth/login` · `POST /api/auth/logout` 둘뿐. 나머지 경로는 전부 GET(`src/app/api/**/route.ts`).
- **출처 검사**: 바꾸는 요청은 `Origin` 머리가 설정값(`ADMIN_ORIGIN`)과 글자까지 같아야 한다(`features/auth/lib/origin.ts`). 로그아웃은 출처 검사 → 세션 확인 순(`api/auth/logout/route.ts:10-14`).
- **세션 쿠키**: `HttpOnly; Secure; SameSite=Strict; Path=/`, 12시간(`features/auth/lib/session.ts:44-48`). 다른 사이트에서 보낸 요청에는 쿠키가 실리지 않는다.
- **브라우저 스크립트**: 로그인 폼과 로그아웃 버튼 둘에만 있다(`"use client"`). 나머지 화면은 서버에서 그린다. 자원 화면의 자동 갱신도 스크립트 없이 `<meta http-equiv="refresh">` 로 한다.
- **기록**: 로그인 시도는 관측 서버에 남는다. "누가 무엇을 눌렀나"를 남기는 곳은 없다(계정이 하나뿐이다).
- 폼으로 POST 를 보내는 화면이 아직 없다 — 로그인 · 로그아웃은 스크립트의 `fetch` 다. 스크립트 없는 `<form method="post">` 가 출처 검사를 통과하는지(브라우저가 `Origin` 을 싣는지)는 실제로 확인해야 한다.

## 4. Claude 를 부르는 통로 — 있는 것

`tools/claude-bridge/`(이 저장소) — README 와 `server.py`(80줄).

- **PC 에서 돈다.** PC 의 `server.py` 가 `127.0.0.1:15100` 에서 듣고, PC 가 `.158` 로 역방향 터널을 건다. `.158` 의 `claude-bridge-relay`(socat 컨테이너)가 그 터널을 backend 에 이어 준다. 서버 쪽에는 Claude 도 로그인 정보도 없다.
- `POST /ask {prompt}` → `claude -p` → `{answer}`. 공유 비밀값, 동시 1건, 입력 60KB · 출력 20KB 상한.
- 쓰는 곳은 backend 의 채팅(LLM 이 못 답할 때 넘기는 길 — ⑪ 의 대상).

**확인이 필요한 것**: `server.py:21` 은 `--allowedTools ""` 로 "도구 전면 차단"이라고 적는다. 공식 문서로는 `--allowedTools` 는 "묻지 않고 실행할 도구"의 목록이고, 도구를 없애려면 `--tools ""` 를 쓴다([CLI reference](https://code.claude.com/docs/en/cli-reference)). 묻는 사람이 없는 `-p` 실행에서 승인이 필요한 호출은 거절되지만, **작업 폴더 안의 파일 읽기는 승인 없이 된다**([headless](https://code.claude.com/docs/en/headless)). 브리지가 어느 폴더에서 도는지에 따라 그 폴더의 파일이 프롬프트 주입으로 읽혀 답에 실릴 수 있다. 이번 조사에서 실행해 확인하지는 않았다 — ⑪ 을 맡은 쪽과 맞출 것.

## 5. Claude Code 를 스크립트로 부를 때 — 공식 문서로 확인한 것

출처: [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) · [Permission modes](https://code.claude.com/docs/en/permission-modes) · [CLI reference](https://code.claude.com/docs/en/cli-reference)

| 알고 싶은 것 | 문서가 말하는 것 |
|---|---|
| 스크립트로 부르기 | `claude -p "<프롬프트>"`. 성공 0, 실패는 0 이 아닌 코드. 입력은 표준 입력으로도(10MB 까지) |
| 결과 받기 | `--output-format json` → `result` · `session_id` · 비용 추정. `--json-schema` 를 주면 정해진 꼴의 `structured_output` |
| 도구를 아예 없애기 | `--tools ""`(전부 끔) 또는 `--tools "Read"` 처럼 이름으로 |
| 묻지 않고 허용할 것 | `--allowedTools "Read,Bash(git diff *)"` — 없애는 것이 아니라 미리 승인하는 것 |
| 막을 것 | `--disallowedTools` — 도구 이름이면 없애고, `Bash(rm *)` 같은 꼴이면 그 호출만 막는다 |
| 권한 모드 | `plan`(읽고 계획만 — `-p` 에서도 수정이 막힌다) · `dontAsk`(미리 허용한 것만, 나머지는 거절) · `acceptEdits`(작업 폴더 안의 파일 수정을 묻지 않음) · `bypassPermissions`(전부 — "격리된 컨테이너 · VM 에서만", root 로는 시작을 거부) |
| 물을 사람이 없을 때 | 승인이 필요한 호출은 거절되고 실행은 이어진다. `--permission-prompts none` 으로 분명히 할 수 있다 |
| 한도 | `--max-turns` · `--max-budget-usd`(추정치 기준, 조금 넘을 수 있다) |
| 작업 폴더 격리 | `--worktree`(저장소 안의 별도 작업 폴더) · `--add-dir` |
| 로그인(API 키 없이) | 구독 로그인을 그대로 쓴다. 스크립트용으로는 `claude setup-token` 이 오래가는 토큰을 낸다(구독 필요) |
| `--bare` | 훅 · 스킬 · `CLAUDE.md` 를 읽지 않는 빠른 시작. **구독 로그인을 쓰지 않는다 — API 키가 필요하다.** "API 키 없이"라는 결정과 맞지 않는다 |
| `--bare` 없이 돌리면 | 작업 폴더와 `~/.claude` 의 훅 · `CLAUDE.md` · MCP 를 **대화형 세션처럼 읽는다.** `-p` 는 폴더 신뢰를 묻지 않는다 |
| 프롬프트 주입 | `bypassPermissions` 는 "프롬프트 주입에 대한 보호가 없다" |

이 프로젝트에 닿는 뜻:

- PC 의 `~/.claude` 에는 작업 규칙과 게이트 훅이 깔려 있다. `--bare` 를 쓸 수 없으므로 브리지의 `claude -p` 는 그것들을 읽고 돈다. 분석용 호출이 개발용 규칙에 끌려가지 않게 하려면 설정을 읽는 범위를 좁혀야 한다(`--setting-sources` · 전용 사용자 계정 · 전용 작업 폴더). 실제로 어떻게 도는지는 실행해 봐야 안다 — **구현 때 확인할 것**.
- 고치게 하려면 `acceptEdits` + 좁은 `--allowedTools` 를 **그 저장소의 별도 작업 폴더**에서 주는 것이 문서가 그리는 가장 좁은 꼴이다. 결과는 `git diff` 로 받는다.

## 6. 확인하지 못한 것

- 브리지의 `claude -p` 가 실제로 어느 폴더에서 돌고 무엇을 읽을 수 있는지(4절).
- PC 의 Claude Code 판과 구독 한도에서 하루에 몇 번 부를 수 있는지.
- 스크립트 없는 폼의 POST 가 지금 출처 검사를 통과하는지.
- 감시 대상 10개의 이름과 서비스 · 서버의 대응(알림 서버의 `.env` 에 있어 읽지 않았다).
- 서버(`.9` · `.158` · `.164`)에 `claude` 가 깔려 있는지 — 문서에는 PC 에서만 돈다고 적혀 있다.
