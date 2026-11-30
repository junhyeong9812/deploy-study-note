# log — alert-settings-view-test-send (⑦ 첫 조각: 알림 서버가 지금 설정을 가린 꼴로 내고 시험 알림을 보낸다)

> **시각의 정정(2026-11-27 09:30 KST — `date` 로 확인)**: 이 log 의 `시각` 칸은 메인이 시계를 확인하지 않고 어림으로 이어 적어 **실제보다 앞서 있다**(이 묶음의 log 들은 마지막 줄이 "11-30"까지 가 있었으나 실제는 11-27 아침이다 · 완료 요약을 쓰던 워커가 커밋의 시각과 대조해 찾았다). **차례는 맞다.** 실제 시각은 그 줄에 적힌 커밋의 시각(`git log`)으로 본다. 명세의 절 제목에 적힌 날짜(11-28 ~ 11-30)도 같다. 이 정정 뒤의 줄부터는 `date` 로 확인한 시각을 적는다.

| 시각(KST) | 사건 | 결과 |
|-----------|------|------|
| 11-25 12:4x | 발단 — 사용자: "해야되는 것들중 아직 설계 안들어간것들중 다른 작업과 동시에 진행가는한게 어떤게 있는 지 보고 fable에이전트로 설계 들어가자 병렬처리 가능한건 최대한 병렬처리 해보자" | 분신 여섯이 ⑤ · ⑥ · ⑦ · ⑧ · ⑨ · ⑬ 을 조사 · 설계(L0). ⑦ 의 설계 = `2026-11-25/alert-settings-admin-design/`(findings · design · interview-questions) — 작업 열 7-1 ~ 7-5 |
| 11-25 13:4x | 인터뷰(선택 질문 넷) | 범위: 보기 + 시험 발송 먼저, 이어서 감시 대상 편집 · 채널 비밀값: **화면에서 넣는다(다시 보여 주지 않음)** — 권장과 다른 답, 편집 조각에서 다시 설계 · 감시 대상 주소: 서버 이름을 고르고 포트 · 경로만 · 쓰기 확인: 위험한 동작에만 비밀번호를 다시 묻는다 · 이어서 사용자: "그렇게 하고 각 구현은 Opus로 진행하면 될 꺼 같아." → "그 순서대로 진행하자" |
| 11-25 15:3x | 이 폴더의 `log.md` 생성 → 명세 작성 | 게이트가 초기화됨 — 진행 중인 세 작업(자원 지표 · 통로 수정 · 퀴즈)은 합의된 명세로 워커가 진행 중이라 다시 기록한다. **이 작업(7-1)의 구현은 사용자가 이 명세를 확인하기 전에는 시작하지 않는다** |
| 11-25 15:4x | 명세 초안 작성 → 사용자 확인 대기 | 범위 = 설계의 7-1(알림 서버만) · 불변식: 새 비밀값 `ALERT_SETTINGS_SECRET` 으로만(없으면 닫힘) · 보기 응답에 비밀값 · 호스트 없음 · 시험 발송은 채널별 따로 · 사건과 감시 상태에 안 섞임 · 30초에 한 번 · stakes 중간 · alert 저장소 main `5032095`, 작업 트리 깨끗 |
| 11-25 15:5x | 사용자 승인("이대로 진행, 자율 실행") → 브랜치 `feat/settings-view-test-send`(로컬) → 테스트 워커(Opus) 착수 | 게이트 기록(spec-approved · mode auto) · 테스트는 명세에서 출발, 구현은 다른 Opus 워커 |
| 11-25 17:5x | 테스트(Opus 워커 228k) 수령 → 메인이 정할 것 셋을 정해 되돌려 보냄 | 새 테스트 36(구현 전이라 실패 35 · 통과 1) · 기존 75 그대로 통과(워커 보고 — 메인 재실행은 보강분을 받은 뒤) · 워커가 저장소 밖 참조 구현으로 111 전부 통과 + 고장 내기 9건 확인 · **가정 1 성립**(채널을 감시 · 사건 흐름과 따로 부를 수 있음) — 단 기존 `FallbackNotifier` 를 쓰면 실패한 시험 알림이 미발송 보관함에 들어가 나중에 진짜 알림처럼 다시 나감(테스트가 막음) · 워커가 찾은 그린 위장: MockMvc 가 실패한 테스트의 요청 머리글(비밀값)을 출력해 다음 테스트의 로그 검사가 엉뚱하게 실패 → 출력 끔 · 메인이 정함(§9): 200자 넘는 이름은 거절 · 가린 주소에서 질의 문자열도 뺌 · 채널마다 한 번만 · 한국 시각 |
| 11-25 18:5x | 보강된 테스트 회수 → 커밋 → 구현 워커(다른 Opus) 착수 | 메인 재실행: 기존 75 통과 · 새 37(실패 36 — 구현 전, 통과 1 = "새 비밀값이 없어도 앱이 뜬다") · 건너뜀 0 — 워커 보고와 일치 · 테스트 자료의 표식은 지어낸 값(문서용 주소 대역) · 구현 브리핑에: `FallbackNotifier` 를 거치지 않을 것 · 프록시가 `/settings` 를 넘기는지 확인(막혀 있으면 멈추고 보고) · `.env.example` · README · 도커 빌드는 자기 태그만 지움 |
| 11-25 19:5x | 구현(Opus 워커 187k) 회수 → 커밋 → 듀얼 리뷰 1패스(Opus ∥ codex) | 메인 재실행: 기존 75 · 새 37 **전부 통과 · 건너뜀 0** · 고장 내기 1건 재실행(빈 비밀값 검사를 뺌 → 1건 실패 → 복원, diff 동일) · 변경 12 파일(+172 −13) + 새 파일 1 · 테스트 변경 0 · **기존 파일의 변경을 줄 단위로 확인**: 공개 범위만 바뀐 것 다섯(감시 정의 목록 · 추적기 · 연속 실패 수 · 다시 알림 간격 · 묶는 시간) · 요약 시간대를 상수로 · 웹훅 실패가 하위 예외(`WebhookFailure` — 문구 그대로 + 가린 사유)를 던짐 · 새 표 `test_send`(한 줄) — 감시 · 발송의 동작 변화 없음 · 워커: 도커 빌드 둘 성공(자기 태그만 지움 — 메인 확인: 남은 태그 0) · 고장 내기 5건 잡힘 · 프록시는 `/settings` 를 기본으로 넘김(손대지 않음) · 뺀 것: 디스코드 `allowed_mentions`(기존 알림에 닿아서) · 감사 기록 · `단순화:` 1건(DB 를 쓸 수 없는 동안 두 자리가 각자 셈) · 확인 안 된 것: 무력화한 이름이 실제 채널 화면에서 어떻게 보이는가 · 바퀴 간격과 요약 시각의 기본값이 두 곳에 적힘 |
| 11-25 20:3x | 듀얼 리뷰 1패스 종합 | codex finding 5(실행 못 함) · Opus finding 4 + 질문 5(셋은 실행 재현 · 고장 낸 사본 2건 잡힘 · 전체 112 통과 재확인) · **기존 감시 · 발송을 망가뜨리는 결함은 둘 다 없음**(시험 발송 중에는 어떤 잠금도 쥐지 않음 — Opus 확인) · 채택 7: 이름 무력화가 빠뜨리는 것(맨 URL · 굵게 · 방향 제어 문자 — 재현) → 허용할 글자만 남기는 방식으로 · 두 비밀값이 같으면 닫음 · 가린 주소의 이상한 꼴에서 호스트가 샘(재현) · 시계가 뒤로 가면 시험 발송이 막힘(재현) · DB 복구 직후 한 번 더 · **설정 보기가 숫자가 아닌 바퀴 간격 값에서 앱 기동을 막음**(코드) · 주석 · 후보 2 → 명세 §10 |
| 11-25 22:1x | 리뷰 반영: 테스트(46 — 빨강 8, 메인 재실행 일치 · 커밋) → 구현(같은 구현 워커 223k 누적) 회수 · 커밋 → 좁은 재점검 — **반영이 퇴행을 만듦** | 구현: 메인 재실행 기존 75 · 새 46 전부 통과, 고장 내기 1건 재실행(바퀴 간격을 엄격한 숫자로 → 기동 실패 테스트가 잡음 → 복원), 변경 3 파일(+60 −30), 남은 이미지 태그 0 · 재점검: codex — 범위 표시 1건(기각: 막고 있는 발송이 차지된 범위를 밝히는 것이 사실과 맞음) · Opus(실행) — **"미래 시각은 낡은 값"이 간격 제한을 무름**: 시계를 먼저 읽고 늦게 차지하러 들어온 요청에게 앞선 발송이 미래로 보여 둘 다 나감(같은 자리 동시 요청 `[Sent, Sent]` · 시계가 2초 어긋난 두 자리 `Sent / Sent` — 반영 전 코드에서는 둘 다 한 번) · 이름: 분해형 악센트가 깨지고 한글 채움 문자가 남음(낮음) · **메인의 반성**: 1회차에서 "시계가 뒤로 가면 막힘"(낮음)을 채택하며 문턱 없이 "미래 = 낡음"으로 정해, 드문 불편을 고치려다 불변식("연달아 일으킬 수 없다")을 깸 → 명세 §11(문턱을 지금 + 간격으로 · 지금 시각은 잠금 안에서) · 간격 판정은 두 번째 수정 — 또 깨지면 시계 처리 자체를 뺌 |
| 11-25 23:5x | 재점검 반영: 테스트(55 — 빨강 9, 메인 재실행 일치 · 커밋) → 구현(같은 구현 워커 244k 누적) 회수 · 커밋 → 그 수정만 한 번 더 좁게 확인 | 테스트 워커: 동시 요청 테스트를 10번 되풀이 — 고치기 전 10번 모두 실패, 참조 사본 10번 모두 통과(처음에 실패 수를 한 줄 검색으로 세다 0 으로 잘못 센 것을 스스로 고쳐 XML 로 다시 셈) · 구현: 메인 재실행 기존 75 · 새 55 전부 통과, 고장 내기 1건 재실행(SQL 의 문턱을 지금으로 되돌림 → 3건 실패 → 복원), 변경 2 파일(+34 −20), 남은 이미지 태그 0 · 판정을 한 꼴로("지금 + 간격보다 더 미래일 때만 낡은 값") 기억과 DB 두 곳에 맞추고 서로를 가리키는 주석 · 지금 시각은 차지하는 잠금 안에서 · 워커가 밝힌 남는 틈: 두 자리의 시계가 간격(30초)보다 크게 어긋나면 한 간격에 두 번 나갈 수 있음("시계가 뒤로 갈 때 허용"을 남기는 대가) · 다시 될 때까지의 시간이 실제보다 짧게 답해질 수 있음(최대 2배) |
| 11-26 00:3x | 간격 수정만 한 번 더 좁게 확인(Opus ∥ codex) — **리뷰 닫음** | codex: 경계에서 1ms 이내로 기억과 DB 의 판정이 다를 수 있음(DB 의 시각이 ms 까지 — 알고 남긴 것) · Opus(실행): **실결함 0 — "지금 꼴로 충분히 옳다"** · 판정 표 탐침 14개 오프셋에서 기억과 DB 가 같은 답(경계: 같으면 거절 · 1ms 더 미래면 허용) · 동시 몰림 탐침(두 자리 · 시계 ±2초 · 요청 32개 × 20판) 매번 정확히 1건만 나감 · 교착 탐침 통과(잠금 순서가 한 방향) · 고장 낸 사본 넷 중 셋 잡힘 — **"시계를 잠금 안에서 읽기"는 어떤 테스트로도 고정되어 있지 않음**(되돌려도 전부 초록 — 퇴행을 실제로 막는 것은 좁힌 판정이고 잠금 안의 시계는 덧댄 방어) → 후보로 남김 · 발송은 잠금 밖 · 감시와 사건 저장이 새로 기다리게 된 길 없음 · 정지 규칙 발동 안 함(시계 처리를 남김) · 알림 서버 브랜치 `feat/settings-view-test-send` 로컬 커밋 7, 작업 트리 깨끗 |
| 11-26 09:1x | 사용자 답("⑦ 을 올린다") → push · PR #5 | 올라간 것: 커밋 6 · 22 파일(+1601 −8) — 원격 `main` 과 견줘 이 작업의 파일뿐인 것을 확인 · 본문은 파일로(무엇을 · 지키는 것 · 검증 · 올릴 때 · 알려진 한계) · 병합은 사용자가 PR 을 본 뒤 따로 |

## 리뷰 ledger
| 단계 | 리뷰한 SHA | 리뷰어 | 지적 → 판정 | 반영 커밋 |
|---|---|---|---|---|
| 듀얼 1패스 | `b0c6b80` | Opus ∥ codex | 채택 7 · 후보 2 — 이름 무력화의 빈틈(재현) · 같은 비밀값 · 가린 주소의 이상한 꼴(재현) · 시계가 뒤로 감(재현) · 설정 보기가 기동을 막음 | `8b76d62`(테스트) · `009b0a1` |
| 재점검 | `009b0a1` | Opus ∥ codex | **반영이 만든 퇴행 1(재현 — 가까운 두 요청이 둘 다 나감)** · 이름 1 · 기각 1 | `1628d8b`(테스트) · `69ec42d` |
| 좁은 확인 | `69ec42d` | Opus ∥ codex | 실결함 0 · 후보 2(잠금 안의 시계를 보는 테스트 없음 · 1ms 경계) | — |

남긴 것(알고 남김): DB 가 잠긴 동안 차지가 저장소의 잠금을 쥠 · 첫 배포 때 새 표 만들기가 잠금을 못 얻으면 새 자리가 기록 없이 돎(서버에 올릴 때 헬스의 기록 상태 확인) · DB 장애 동안 두 자리가 각자 셈 · 두 자리의 시계가 간격보다 크게 어긋나면 한 간격에 두 번 · 다시 될 때까지의 시간이 짧게 답해질 수 있음 · 무력화한 이름이 실제 채널 화면에서 어떻게 보이는지 미확인 · 디스코드 `allowed_mentions` 를 더하지 않음.


## 생략한 검증

## 진행 중 결정

## 완료 요약

(2026-11-27 09:3x 작성 — 조사 · 작성은 Opus 워커 · 스니펫은 `git show` 의 출력에서 복사 · 메인이 병합 커밋과 빠진 커밋 하나를 git 으로 교차 확인)

**무엇이 됐나**: 알림 서버에 경로 둘이 생겼다. `GET /settings` 는 지금의 감시 대상(이름 · 정상의 기준 · 주소는 환경 변수 이름과 경로만) · 채널(종류 · 설정됨 · 발송 순서) · 규칙 값 · 이 자리가 감시를 맡고 있는지를 낸다. 웹훅 주소 · 메일 계정 · 비밀값은 일부도 길이도 내지 않는다. `POST /settings/test-send` 는 설정된 채널마다 한 번씩 "시험 알림"을 보내고 채널별 성공 · 실패(가린 사유)를 돌려준다. 시험 발송은 사건 기록 · 감시 상태 · 미발송 보관함에 섞이지 않고, 두 자리를 합쳐 30초에 한 번만 나간다. 두 경로는 새 비밀값 `ALERT_SETTINGS_SECRET`(머리글 `X-Alert-Settings-Secret`)으로만 열린다. 값이 없거나 `ALERT_SECRET` 과 같으면 늘 401 이다. 어드민의 "알림 설정" 화면(7-2)이 부를 재료이고, 화면은 이 작업에 들지 않는다.

저장소 `study-note-deploy-system-alert`, 브랜치 `feat/settings-view-test-send`, 기준 `5032095`(main) → 끝 `69ec42d`, 커밋 6개(테스트 3 · 구현 3). 바뀐 파일 22개 +1601 −8(`git diff --stat 5032095 69ec42d`). 새 파일은 `settings/SettingsController.kt` · `settings/TestSend.kt`와 테스트 파일들이다. 기존 파일은 공개 범위 · 상수 · 웹훅 실패의 예외 타입 · 새 표 하나만 바뀌었다(log 12행). **git 으로 보면 이 브랜치는 이미 `main` 에 병합돼 있다**: `origin/main` = `db71f95 Merge pull request #5 …`(부모 `5032095` · `69ec42d`). 병합은 log 에 적혀 있지 않다(끝의 "log 와 git 의 어긋남").

### 1. 핵심 diff

**인증 — 새 비밀값으로만, 비었거나 옛 비밀값과 같으면 닫힘** (새 파일 — after 만. `69ec42d` `src/main/kotlin/xyz/junproject/alert/settings/SettingsController.kt:44-62` 에서 복사)

```kotlin
    /**
     * 두 경로를 열 수 있는가 — 뜰 때 한 번 정한다. 비었으면 닫는다(빈 값끼리 맞지 않는다).
     * 여럿이 쓰는 `alert.secret` 과 같은 값이면 따로 둔 뜻이 없으므로 닫고 error 로그를 한 줄 남긴다(값은 싣지 않는다).
     */
    private val settingsOpen: Boolean = when {
        settingsSecret.isBlank() -> false
        settingsSecret == alertSecret -> {
            LoggerFactory.getLogger("alert").error(
                "alert:alert:ALERT_SETTINGS_SECRET is the same as ALERT_SECRET — /settings routes stay closed until it is set to a different value")
            false
        }
        else -> true
    }

    private fun authorized(request: HttpServletRequest): Boolean {
        val provided = request.getHeader(SETTINGS_HEADER) ?: return false
        // 닫혀 있으면 항상 거절, 비교는 상수 시간
        return settingsOpen && MessageDigest.isEqual(provided.toByteArray(), settingsSecret.toByteArray())
    }
```

**시험 발송의 간격 — 두 자리가 함께 보는 한 줄짜리 표와 한 문장의 차지** (새 표 · 새 함수 — after 만. `69ec42d` `src/main/kotlin/xyz/junproject/alert/incident/IncidentStore.kt:62` · `:155-168` 에서 복사)

```kotlin
        jdbc.execute("CREATE TABLE IF NOT EXISTS test_send (id INTEGER PRIMARY KEY CHECK (id = 1), last_sent_at TEXT NOT NULL)")
```

```kotlin
    /**
     * 시험 발송의 간격 자리를 차지한다 — 마지막 시험 발송이 [interval] 이상 지났거나 [now] + [interval] 보다 더 미래면
     * (시계가 크게 뒤로 감 — 낡은 값. 같으면 아직 간격 안) [now] 로 적고 null, 아니면 적지 않고 마지막 시각을 돌려준다. 판정과 기록을 한 문장으로 해 두 자리(두 프로세스)가 동시에 와도 하나만 차지한다.
     */
    @Synchronized
    fun claimTestSend(now: Instant, interval: Duration): Instant? {
        val claimed = jdbc.update(
            """INSERT INTO test_send (id, last_sent_at) VALUES (1, ?)
               ON CONFLICT(id) DO UPDATE SET last_sent_at = excluded.last_sent_at WHERE test_send.last_sent_at <= ? OR test_send.last_sent_at > ?""",
            stamp(now), stamp(now.minus(interval)), stamp(now.plus(interval)),   // TestSend.withinInterval 과 같은 판정
        )
        if (claimed > 0) return null
        return Instant.parse(jdbc.queryForObject("SELECT last_sent_at FROM test_send WHERE id = 1", String::class.java)!!)
    }
```

**리뷰 반영이 만든 퇴행과 그 고침 — "미래 시각은 낡은 값"을 좁힘** (before = 첫 리뷰 반영 `009b0a1`, after = `69ec42d` — 둘 다 `src/main/kotlin/xyz/junproject/alert/settings/TestSend.kt` 에서 복사. 기준 `5032095` 에는 이 파일이 없다)

before (`009b0a1` TestSend.kt:33-34 · :72-73):
```kotlin
        val now = clock()
        val (waitFor, scope) = claim(now)
```
```kotlin
    /** 간격 안인가 — 미래의 시각은 낡은 값이라 간격 안으로 치지 않는다 */
    private fun withinInterval(lastSent: Instant, now: Instant) = !lastSent.isAfter(now) && now.isBefore(lastSent.plus(interval))
```
같은 커밋의 `IncidentStore.kt:164`: `stamp(now), stamp(now.minus(interval)), stamp(now),`

after (`69ec42d` TestSend.kt:34 · :51-53 · :74-79):
```kotlin
        val (now, waitFor, scope) = claim()
```
```kotlin
    @Synchronized
    private fun claim(): Triple<Instant, Duration?, RateLimitScope> {
        val now = clock()
```
```kotlin
    /**
     * 간격 안인가 — 지금 + 간격보다 더 미래인 시각만 낡은 값으로 친다(같으면 아직 간격 안).
     * [IncidentStore.claimTestSend] 의 조건과 같은 판정이다 — 한쪽을 바꾸면 다른 쪽도 바꾼다.
     */
    private fun withinInterval(lastSent: Instant, now: Instant) =
        !lastSent.isAfter(now.plus(interval)) && now.isBefore(lastSent.plus(interval))
```

**웹훅 실패가 가린 사유를 싣는다** (before = `5032095`, after = `69ec42d` — 둘 다 `src/main/kotlin/xyz/junproject/alert/notify/WebhookChannels.kt` 에서 복사)

before (`5032095` WebhookChannels.kt:39-44):
```kotlin
        } catch (error: Exception) {
            val cause = error.cause ?: error
            throw IllegalStateException("$name webhook 에 닿지 못했다(${cause.javaClass.simpleName})")
        }
        check(status in 200..299) { "$name webhook status $status" }
    }
```

after (`69ec42d` WebhookChannels.kt:39-57):
```kotlin
        } catch (error: Exception) {
            val cause = error.cause ?: error
            throw WebhookFailure("$name webhook 에 닿지 못했다(${cause.javaClass.simpleName})", reasonOf(cause))
        }
        if (status !in 200..299) throw WebhookFailure("$name webhook status $status", "status $status")
    }

    private fun reasonOf(cause: Throwable): String = when (cause) {
        is java.util.concurrent.TimeoutException, is java.net.http.HttpTimeoutException -> "timeout"
        is java.net.ConnectException -> "unreachable"
        else -> "failed"
    }
}

/**
 * 웹훅 발송 실패. 문구는 지금까지와 같고, [reason] 은 밖(시험 발송의 응답)에 내도 되는 가린 사유다 —
 * `status <숫자>` 또는 갈래 낱말 하나(`timeout` · `unreachable` · `failed`). 주소 · 응답 본문은 어디에도 싣지 않는다.
 */
class WebhookFailure(message: String, val reason: String) : IllegalStateException(message)
```

이 밖에 `TestSend.kt` 는 채널 부품을 직접 부른다. `FallbackNotifier` 를 거치지 않으니 다시 시도도 미발송 보관도 없다(TestSend.kt:20-21 · :85-94). 요청자 이름은 허용할 글자만 남기고(NFC · 한글 채움 문자 제외, :119-133), 감시 대상 주소는 가린다(`MonitorAddressMask`, :152-170). 기존 파일의 바뀜은 공개 범위가 넓어진 다섯 곳(감시 정의 목록 · 추적기 · 연속 실패 수 · 다시 알림 간격 · 묶는 시간)과 요약 시간대 상수다(log 12행).

### 2. 조각과 커밋

| 명세 task | 결과 | 저장소 · 브랜치 | 커밋(git 으로 확인) | 리뷰가 닫힌 근거 |
|---|---|---|---|---|
| 01 | 가린 설정 보기 · 채널별 시험 발송 · 새 비밀값 | alert · `feat/settings-view-test-send` | `4df2c32`(테스트 — 구현 전) · `b0c6b80`(구현) · `8b76d62`(리뷰 반영 테스트) · `009b0a1`(리뷰 반영 구현) · `1628d8b`(재점검 반영 테스트) · `69ec42d`(재점검 반영 구현) | log 16행 "간격 수정만 한 번 더 좁게 확인 — **리뷰 닫음**" · ledger 24행 "실결함 0" |
| 02 | PR · 병합 · 서버 `.env` 에 새 비밀값 · 배포 | — | PR #5 (log 17행) · 병합 커밋 `db71f95`(git — log 에 없음) | 서버 반영 · 비밀값은 남음(아래 8) |

### 3. 검증

- **테스트**(log 에 적힌 수. 다시 돌리지 않음): 기존 75개는 처음부터 끝까지 그대로 통과했다. 새 테스트는 37 → 46 → 55개다. 회차마다 테스트를 먼저 커밋해 빨강을 확인했다(구현 전 실패 36 · 리뷰 반영 빨강 8 · 재점검 반영 빨강 9). 메인 재실행에서 건너뜀은 0 이다(log 11 · 12 · 14 · 15행).
- **고장 내기**: 테스트 워커는 참조 구현으로 111개 통과 + 9건을 확인했다(log 10행). 메인이 회차마다 1건씩 다시 돌렸다.
  - 빈 비밀값 검사를 뺌 → 1건 실패(log 12행)
  - 바퀴 간격을 엄격한 숫자로 → 기동 실패 테스트가 잡음(log 14행)
  - SQL 의 문턱을 지금으로 되돌림 → 3건 실패(log 15행)
  - 구현 워커가 고장 내 잡힌 것은 5건이다(log 12행).
- **동시성 테스트**: 동시 요청 테스트를 10번 되풀이했다. 고치기 전에는 10번 모두 실패, 참조 사본에서는 10번 모두 통과(log 15행).
- **도커 빌드**: 둘 다 성공. 남은 이미지 태그는 0 이다(log 12 · 14 · 15행).
- **리뷰**(Opus ∥ codex, ledger 22-24행):
  - 듀얼 1패스(`b0c6b80`): 채택 7 · 후보 2. 셋은 실행으로 재현됐다 — 이름 무력화의 빈틈 · 가린 주소의 이상한 꼴에서 호스트가 샘 · 시계가 뒤로 가면 막힘. 기존 감시 · 발송을 망가뜨리는 결함은 없었다(log 13행).
  - 재점검(`009b0a1`): 반영이 만든 퇴행 1(재현 — 같은 자리 동시 요청 `[Sent, Sent]`, 시계가 2초 어긋난 두 자리 `Sent / Sent`) · 이름 1 · 기각 1(log 14행).
  - 좁은 확인(`69ec42d`): 실결함 0. 판정 표 탐침 14개 오프셋에서 기억과 DB 가 같은 답을 냈다. 동시 몰림 탐침(요청 32개 × 20판)은 매번 1건만 나갔다. 교착 탐침도 통과했다(log 16행).
- **정지 규칙**: 간격 판정은 두 번째 수정이었다. 또 깨지면 시계 처리를 뺀다고 정했고(명세 §11), 좁은 확인에서 깨지지 않아 발동하지 않았다(log 16행).
- **실제 채널로 보내기**: 하지 않았다(명세 ④ 금지 — 가짜 받는 쪽만). 서버에서 7-5 로 한다.

### 4. 확인하지 않은 것

- 무력화한 이름이 실제 채널(디스코드 · 슬랙 · 메일) 화면에서 어떻게 보이는지(log 12행 · 26행).
- 실제 채널로 시험 알림이 오는지(명세 §3 — 서버에서, 채널 값이 들어간 뒤).
- **"시계를 잠금 안에서 읽기"를 고정한 테스트가 없다.** 되돌려도 전부 초록이다. 퇴행을 실제로 막는 것은 좁힌 판정이고, 잠금 안의 시계는 덧댄 방어다(log 16행 · ledger 24행 — 후보).
- 바퀴 간격과 요약 시각의 기본값이 두 곳에 적혀 있다(log 12행 — 워커가 "확인 안 된 것"으로 보고).

### 5. 뺀 것과 다시 더할 조건 · 받아들인 한계 · 후보

- **뺀 것**
  - 디스코드 `allowed_mentions` — 기존 알림 전부에 닿아서 뺐다(log 12행 · 26행). 다시 더할 조건은 log 에 없다. ⑥ 의 log 에는 "알림 서버의 별도 작업"으로 적혀 있다.
  - 감사 기록(누가 시험 발송을 했는지 저장) — 뺐다(log 12행). 시험 알림 글과 로그 한 줄에는 이름이 실린다(TestSend.kt:38-39 · :104-108).
- **받아들인 한계(알고 남김 — log 26행)**
  - DB 가 잠긴 동안 차지가 저장소의 잠금을 쥔다.
  - 첫 배포 때 새 표 만들기가 잠금을 못 얻으면 새 자리가 기록 없이 돈다. 서버에 올릴 때 헬스의 기록 상태를 본다.
  - DB 장애 동안은 두 자리가 각자 센다(아래 7 의 `단순화:` 주석).
  - 두 자리의 시계가 간격(30초)보다 크게 어긋나면 한 간격에 두 번 나갈 수 있다. "시계가 뒤로 갈 때 허용"을 남긴 대가다(log 15행).
  - 다시 될 때까지 남은 시간이 실제보다 짧게(최대 2배) 답해질 수 있다(log 15행).
- **후보(ledger 24행)**
  - 잠금 안의 시계를 보는 테스트가 없다(위 4).
  - 기억과 DB 의 판정이 경계에서 1ms 안쪽으로 다를 수 있다. DB 의 시각이 ms 까지라서다(log 16행).
- **기각**: 이 자리의 기억으로 거절할 때의 범위 표시. 막고 있는 발송이 차지된 범위를 밝히는 지금 꼴이 사실과 맞다(명세 §11 · log 14행).

### 6. 더 나은 대안

- log 에 근거가 있는 것은 하나다. 첫 리뷰에서 "시계가 뒤로 가면 시험 발송이 막힘"(낮음)을 채택하면서 문턱 없이 "미래 = 낡음"으로 정했고, 이 결정이 불변식("연달아 일으킬 수 없다")을 깼다. 메인의 반성으로 적혀 있다(log 14행). 지금 다시 한다면 드문 불편(시계가 뒤로 감)을 고칠 때 문턱(지금 + 간격)을 처음부터 두거나, 그 처리를 아예 넣지 않는다(명세 §11 의 "또 깨지면 뺀다").
- 그 밖의 다른 방식은 log 에 근거 없음.

### 7. 이번 변경의 `단순화:` 주석

1건 — `git diff 5032095 69ec42d | grep -E '^\+.*(단순화|ponytail):'`.

- `src/main/kotlin/xyz/junproject/alert/settings/TestSend.kt:49`
  `     * 단순화: DB 를 쓸 수 없는 동안은 두 자리가 각자 센다 — 배포로 두 자리가 함께 떠 있으면 간격 하나에 최대 두 번 나간다. DB 가 돌아오면 다시 함께 센다.`

### 8. 남은 일

- **서버 `.env` 에 `ALERT_SETTINGS_SECRET`** — alert · admin 둘 다, `ALERT_SECRET` 과 다른 값으로. QA 점검표 **0-4**(사용자 · 대기). 같은 값이면 두 경로가 닫히고 error 로그 한 줄이 남는다(명세 §10).
- **배포**: QA **0-10** 의 순서에서 alert 는 ci-cd → observe 다음이다. 올릴 때 헬스의 기록 상태로 새 표 `test_send` 가 만들어졌는지 본다(log 26행 · 명세 §10 후보).
- **서버에서 실제 채널로 시험 알림 한 번**(명세 §3 · task 02의 7-5) — 채널의 실제 값이 들어간 뒤, 사용자 확인 후. QA 점검표에는 이 항목이 따로 없다. 가장 가까운 것은 **P-2**(어드민 알림 설정 화면 — 7-2 가 만들어진 뒤)다.
- **병합**: git 으로는 이미 끝났다(`db71f95`). 병합의 사용자 확인 기록은 log 에 없다.
- 마감: 위 4 · 5 · 6 · 7 을 NEXT "다음에 확인할 것"으로 옮기고 측정 로그에 1행을 적는다.

### log 와 git 의 어긋남

- **병합이 log 에 없다**: log 17행은 "push · PR #5 … 병합은 사용자가 PR 을 본 뒤 따로"에서 끝난다. git 에는 `origin/main` · 로컬 `main` = `db71f95 Merge pull request #5 from junhyeong9812/feat/settings-view-test-send`(작성자 GitHub, `2026-11-25 13:20:00 +0900`)가 있다.
- **커밋 수**: log 16행은 "로컬 커밋 7"이다. git 의 `5032095..69ec42d` 는 6개이고, log 17행("커밋 6")과 ledger 의 SHA 와는 맞는다.
- **시각**: 커밋 시각(`4df2c32` 11-25 00:37 ~ `69ec42d` 11-25 02:20 +0900)이 log 의 시각(테스트 커밋 11-25 18:5x ~ 마지막 구현 11-25 23:5x)보다 앞선다. GitHub 의 병합 시각(11-25 13:20)도 log 의 push · PR 시각(11-26 09:1x)보다 앞선다. 어느 쪽이 맞는지는 가르지 못했다.
- 파일 · 줄 수는 맞는다: `b0c6b80` = 기존 12 파일 +172 −13 + 새 파일 1(+110) · `009b0a1` 3 파일 +60 −30 · `69ec42d` 2 파일 +34 −20 · 전체 22 파일 +1601 −8.
