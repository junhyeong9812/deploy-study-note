# ⑨ 로그 기반 알림 — 조사 (11-25, 읽기만)

기준: observe 브랜치 `feat/resource-metrics`(④, 병합 전). 경로는 `study-note-deploy-system-observe/src/main/kotlin/xyz/junproject/observe/` 아래. 서버에는 접속하지 않았다 — 실제 로그 분포는 모른다.

## 1. 지금 있는 것

- **로그 저장**: 표 `log_entry(stream_ms, stream_seq, level, service, request_id, message)`. 색인: `(service, stream_ms DESC, stream_seq DESC)`, `(level, stream_ms DESC, …) WHERE level <> 'info'`(`log/LogStore.kt:48-63`). 서비스별 마지막 로그 한 줄과 warning · error 세기는 둘 다 색인으로 읽힌다. 보관 30일.
- **시각의 뜻**: `stream_ms` 는 Redis 가 그 로그를 받은 시각이다(`log/LogEntry.kt:6`). 관측 서버가 늦게 가져와도 값은 그대로다.
- **레벨**: `debug · info · warning · error` 넷, 모르는 값은 `info`(`log/LogEntry.kt:39-44`). 서비스 이름은 발신 쪽이 줄에 적은 글자이고, 나눌 수 없는 줄은 `unknown`.
- **수집 헬스**(`collect/CollectorHealth.kt`): `ok · unreachable · failing · starting · stalled`. **스트림이 조용한 것은 `ok` 다** — 수집 바퀴가 돌기만 하면 된다. NEXT 의 메모("스트림 이름을 잘못 적거나 발신이 멈추면 헬스는 200 인 채 로그만 안 들어온다")가 가리키는 틈이 이것이다. `last_stored_at` 은 본문에만 나온다(전 서비스 합친 값).
- **보내는 서비스**(코드에서 확인한 것): backend(`shared/infra/RequestLog.kt:28-37`) · front(`src/shared/lib/logger.ts`) · admin(`src/shared/lib/logger.ts`) · llm(`wrapper/src/app/logger.py`) · ci-cd(`internal/shared/logger.go` — 서비스 이름은 환경 변수 `SERVER_NAME`, 없으면 `ci-<MODE>`: 서버마다 이름이 다를 수 있다). alert · observe 가 스트림으로 보내는 코드는 찾지 못했다(확인 못함 — 서버의 `SELECT DISTINCT service` 로 본다).
- **발신 실패는 조용하다**: ci-cd 로거는 "실패 무해 — 30초 백오프 · 에러 전량 흡수"(`logger.go:11-12`). 다른 로거도 같은 방침으로 보인다(추정). 즉 보내는 쪽에서는 로그가 안 가는 것을 알 수 없다 — 받는 쪽에서 봐야 한다.

## 2. ④ 의 임계값 틀에 얹을 수 있나

| 부품 | 다시 쓸 수 있나 | 근거 |
|---|---|---|
| 보낼 표 + 보내기(`AlertQueue` · `AlertDispatcher` · `HttpAlertSender`) | **쓸 수 있다 — 단 알림의 타입을 넓혀야 한다** | 보내기는 대상별로 돌아가며 한 건씩 · 한 바퀴 30초 · 재시도/거절을 이미 한다. 그런데 `ResourceAlert.rule` 이 `ResourceRule` enum 이고(`threshold/ThresholdJudge.kt:99-109`), 표에서 읽을 때 **모르는 규칙 글자면 예외**다(`threshold/ThresholdStore.kt:327` · `:336-338`) |
| 판정 상태 표(`resource_rule_state`) | **그대로는 못 쓴다** | 판정 한 바퀴가 표를 **통째로 지우고 다시 쓴다**(`ThresholdStore.kt:177-181`). 로그 판정이 같은 표에 줄을 넣으면 자원 판정이 지운다. 열쇠도 (서버, 규칙, 대상)이라 서비스 단위와 안 맞는다 |
| 판정기(`ThresholdJudge`) | **못 쓴다** | 입력이 자원 표본(`JudgeInput.samples`)이고 규칙이 enum 여섯 개로 닫혀 있다(`ThresholdJudge.kt:13-20`). 넘음 → 다시 알림(1시간) → 해소의 흐름과 key 의 꼴(`…:resolved`)만 본뜬다 |
| 판정 잠금 · 예약(`ObserveSchedule` 의 30초 판정) | 꼴을 본뜬다 | 두 자리(blue · green)가 함께 판정하지 않게 하는 잠금이 필요하다 |
| 침묵 관문(`SilentGate`) | 뜻은 같고 조건이 다르다 | 지표가 아니라 **로그 수집이 따라잡았는가**(밀린 건수 0)를 봐야 한다. 관측 서버가 쉬었다 뜨면 밀린 로그 때문에 "마지막 로그가 오래됨"으로 잘못 본다 |

**섞인 판 위험(구현 검증)**: 보낼 표를 함께 쓰면, 배포 전환 동안 옛 자리가 새 규칙 글자의 줄을 읽다 예외를 낸다 → 그 자리의 보내기 바퀴가 실패로 끝난다(보내기 잠금을 쥔 자리가 옛 자리인 동안 자원 알림도 못 나간다). 전환은 짧고 줄은 남아 새 자리가 보내지만, 조용히 넘길 일은 아니다.

## 3. 알림 서버가 받는 꼴

`POST /events` — `{source, kind, severity, key, title, detail}`, 같은 `key` 는 10분에 한 번(`study-note-deploy-system-alert/README.md:28`). severity 는 `info · warning · critical` 셋. 받는 쪽은 바꿀 것이 없다(새 `kind` 글자를 채널 규칙이 가르는지는 확인 못함).

## 4. 기준을 코드만으로 정할 수 없는 까닭

- **조용한 것이 정상인 서비스가 있다**: 방문이 없는 밤의 front · backend · llm, 배포가 없는 날의 ci-cd. 주기적으로 로그를 남기는 서비스가 어느 것인지는 코드로 단정하지 못했다.
- **오류의 평소 수를 모른다**: 평소에도 error 가 흐르는 서비스가 있으면 절대 기준이 곧장 울린다.
- 그래서 NEXT 의 "며칠치 실제 분포를 본 뒤 기준을 정한다"가 맞다 — ② 가 11-21 부터 저장 중이라 **지금 잴 수 있다**(design 3절의 조회문).

## 5. 확인하지 못한 것

- alert · observe 자신의 로그가 스트림으로 가는가. 서비스 이름의 실제 목록(ci-cd 의 서버별 이름 포함).
- 실제 로그 양 · 간격 · 오류 수(전부).
- 알림 서버의 채널 규칙이 새 `kind` 를 어떻게 다루는가.
