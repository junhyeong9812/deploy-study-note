# ⑦ 어드민에서 알림 설정 관리 — 조사 (11-25, L0)

읽은 것: 알림 서버 저장소(`study-note-deploy-system-alert`, main `5032095`, 작업 트리 깨끗) · observe(`feat/resource-metrics`)의 임계값 설정 · admin(`feat/resource-metrics`)의 쓰기 경로 · `NEXT.md` · ⑫ 설계의 "어드민의 쓰기 동작". 실행한 것 없음(읽기만). 서버의 실제 `.env` 는 읽지 않았다.

## 1. 지금 설정이 사는 곳

| 설정 | 사는 곳 | 읽는 때 | 근거 |
|---|---|---|---|
| 감시 대상(이름 · 주소 · 정상의 기준) 10개 | 이미지 안의 `monitors.yml` + 주소는 서버 `.env` 의 `MONITOR_*_URL` | **뜰 때 한 번** — `MonitorRound` 가 목록을 생성자로 받는다 | `alert/src/main/resources/monitors.yml:4-14` · `AlertConfiguration.kt:86-98` · `MonitorDefinition.kt:22-48` |
| 채널(디스코드 · 슬랙 · 메일)과 순서 | 서버 `.env`(`DISCORD_WEBHOOK_URL` · `SLACK_WEBHOOK_URL` · `MAIL_*`). 순서는 코드에 고정 | 뜰 때 한 번. **하나도 없으면 뜨지 않는다** | `AlertConfiguration.kt:35-52` · `application.yml:9-25` |
| 규칙(3번 연속 실패 · 1시간마다 다시 알림 · 사건 10분 묶기 · 한 바퀴 30초 · 요약 09:00) | 대부분 **코드의 기본값** — 설정 키가 있는 것은 바퀴 간격과 요약 시각뿐 | 뜰 때 | `MonitorTracker.kt:45-46` · `EventIntake.kt:31` · `AlertSchedule.kt:25,30` |
| 자원 임계값(디스크 85/95 · 메모리 90% 5분 · CPU 90% 10분 · 재시작 3회/10분 · 끊김 3분 …) | **observe** 의 설정(`ResourceThresholds` — 환경 변수), 틀린 값이면 뜰 때 실패 | 뜰 때 | `observe/…/threshold/ThresholdJudge.kt:37-65` · `observe application.yml:31-34` |
| 엣지 감시자(알림 서버를 감시하는 것)의 디스코드 주소 | 엣지의 `/etc/alert-watchdog.env` | — | `alert/edge/watchdog.sh:6,12` |

- 감시 대상 파일의 위치는 이미 바꿀 수 있다(`ALERT_MONITORS_FILE` — `application.yml:27`). 다시 읽는 길은 없다.
- 감시 대상 파일은 **틀리면 뜨지 않는다**(형식 · 없는 환경 변수 · 이름 겹침 · 0개 — `MonitorDefinition.kt:28-47`). 조용히 대상을 빼지 않는다는 기존 결정이다.

## 2. 알림 서버의 저장소 · 두 자리

- SQLite 파일 하나(`./data/alert.db`)를 두 자리(blue · green)가 함께 본다. WAL · busy_timeout. 표는 `incident` · `monitor_state` · `monitor_change`(`IncidentStore.kt:38-55` · `docker-compose.yml:14`). 열지 못하면 **기록 없이 뜬다** — 감시와 발송이 먼저(`AlertConfiguration.kt:57-66`).
- 감시 · 발송은 프록시가 보내는 자리 하나만 한다(`ActiveSlot`). 배포로 이미지가 바뀌어도 `./data` 는 남는다 → 설정을 이 파일에 두면 배포와 무관하게 남고 두 자리가 같은 것을 본다.
- HTTP: `GET /health`(누구나) · `POST /events` · `GET /monitors` · `GET /incidents`(서버 간 비밀값 `X-Alert-Secret`) · `POST /admin/drain`(인증 없음 — nginx 가 `/admin/` 을 404 로 막고 자리의 로컬 포트로만 부른다: `AlertController.kt:112-116` · `deploy/nginx/nginx.conf:24`). **새 설정 경로를 `/admin/…` 아래에 두면 밖에서 닿지 않는다.**

## 3. 비밀값의 지금 모양

- **`ALERT_SECRET` 하나를 여러 서비스가 함께 쓴다**: ci-cd · front(알림 중계) · observe · admin(`alert/.env.example:4` "ci-cd·front 와 같은 값" · `observe/.env.example:20` · `admin/src/shared/config/server-config.ts:42-43`). 설정을 바꾸는 경로를 같은 비밀값으로 열면, 공개 화면을 받는 front 가 뚫렸을 때 **알림을 끄거나 채널을 바꿔치기**할 수 있다. 설정 쓰기에는 따로 비밀값이 필요하다.
- 채널 주소는 로그 · 예외 문구에 안 나오게 돼 있다(`WebhookChannels.kt:13-15,39-41`).
- 감시 대상의 주소에는 LAN IP 가 들어 있다(저장소 · 문서 · 화면 갈무리에 IP 금지 규칙). 지금 `GET /monitors` 는 이름 · 상태 · 사유만 낸다(주소 없음 — `AlertController.kt:85-94`).

## 4. 어드민 쪽

- 어드민은 지금 **읽기 전용**이다. 상태를 바꾸는 요청은 로그인 · 로그아웃 둘뿐(`admin/src/app/api/auth/{login,logout}/route.ts`). 출처 검사(`ADMIN_ORIGIN` 과 글자까지 같음)가 있다(`features/auth/lib/origin.ts:1-6`). DB 는 없다.
- 알림 서버는 이미 부른다(`ALERT_URL` · `ALERT_SECRET` — 상태 화면의 감시 대상 · 사건 기록).
- ⑫ 설계가 어드민의 쓰기 동작의 꼴을 정해 뒀다(POST 만 · 출처 → 세션 → 입력 · 한 번 쓰는 값이 실린 확인 화면 · 기록 · 비밀번호 재확인은 물을 것 — `admin-incident-assist-design/design.md:147-165`). ⑥(재배포) · ⑦ · ⑫ 가 모두 같은 틀을 쓴다. **아직 아무도 만들지 않았다.**
- admin 저장소는 ④ 의 브랜치가 열려 있고 리뷰 전이다.

## 5. 설정이 틀려 감시가 멈추는 길(지금과 바꾼 뒤)

| 길 | 지금 | 화면에서 바꾸게 되면 |
|---|---|---|
| 감시 대상 0개 · 형식 오류 | 뜨지 않는다(배포가 헬스에서 실패 → 옛 자리 유지) | 저장 때 검사해 거절해야 한다 — 도는 중에는 "뜨지 않는다"는 방어가 없다 |
| 주소를 틀리게 적음 | 3번 실패 뒤 "DOWN" 알림(시끄럽지만 드러난다) | 같음 — 저장 전에 한 번 불러 본 결과를 보여 줄 수 있다 |
| 채널이 전부 죽음 | 미발송으로 쌓임(200 상한) · 엣지 감시자는 알림 서버가 죽은 것만 본다 | **화면에서 마지막 채널을 틀린 주소로 바꾸면 모든 알림이 조용히 미발송** — 시험 발송이 성공해야 저장되게 해야 한다 |
| 설정 저장소(DB)를 못 읽음 | 해당 없음 | 마지막으로 읽은 설정으로 계속 돈다 · 뜰 때 못 읽으면 파일의 것으로(비상용) |
| 감시 대상을 지움 | 저장소에 커밋이 남는다 | 누가 · 언제 · 무엇을 지웠는지 남겨야 한다 + 되돌리기 |

## 6. 확인하지 못한 것

- 서버의 실제 `.env` · 채널의 실제 값(지금은 받지 못하는 임시값이라고 `NEXT.md` 에 적혀 있다).
- front 가 `ALERT_SECRET` 을 실제로 갖고 있는지(알림 서버의 `.env.example` 문구로만 봄).
- observe 의 임계값 알림은 아직 병합 · 배포 전이다(④).
