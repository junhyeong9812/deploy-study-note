# log — study-quiz-progress (⑩ 첫 조각: CS 퀴즈 화면 + 로그인 없는 진행 기록)

> **시각의 정정(2026-11-27 09:30 KST — `date` 로 확인)**: 이 log 의 `시각` 칸은 메인이 시계를 확인하지 않고 어림으로 이어 적어 **실제보다 앞서 있다**(이 묶음의 log 들은 마지막 줄이 "11-30"까지 가 있었으나 실제는 11-27 아침이다 · 완료 요약을 쓰던 워커가 커밋의 시각과 대조해 찾았다). **차례는 맞다.** 실제 시각은 그 줄에 적힌 커밋의 시각(`git log`)으로 본다. 명세의 절 제목에 적힌 날짜(11-28 ~ 11-30)도 같다. 이 정정 뒤의 줄부터는 `date` 로 확인한 시각을 적는다.

| 시각(KST) | 사건 | 결과 |
|-----------|------|------|
| 11-25 02:4x | 발단 — 사용자가 ⑩ · ⑪ · ⑫ 를 자원 지표(④)와 병렬로 진행하자고 함("별도 fable 에이전트에게 설계를 맡기고 너의 분신으로 진행시키고") | 분신이 조사 · 설계(L0) → `2026-11-25/study-site-design/`(findings · design · interview-questions). 작업 열(S1~S10)로 나눔 |
| 11-25 04:4x | 인터뷰 1(선택 질문) | 첫 조각 = **CS 퀴즈 화면 + 진행 기록**(로그인 없이 쿠키로 식별 · 스스로 채점 · backend 에 PostgreSQL) · Claude 는 `.158` 전용 컨테이너에서 본인 구독 토큰으로 주인의 요청에만(이번 조각은 Claude 를 쓰지 않는다) |
| 11-25 06:0x | 인터뷰 2(선택 질문) | 정답은 답을 낸 질문의 것만(문서 주소로 직접 여는 길은 막지 않음) · 쓴 답의 글도 서버에 남김(푸터 고지 + 내 기록 지우기) · 비로그인 기록은 마지막 방문부터 1년 |
| 11-25 06:1x | 이 폴더의 `log.md` 생성 → 명세 작성 | 게이트가 초기화됨 — 명세 합의 뒤 다시 기록한다(자원 지표 · 통로 수정이 같은 세션에서 진행 중) |
| 11-25 06:3x | 명세 초안 작성 → 사용자 확인 대기 | 범위 = S1 + S2 · task 여섯(가정 실측 → backend 식별 · 기록 → 질문 단위 경로 → front 퀴즈 화면 → 복습 목록 · 고지 → 반영) · stakes: backend 높음 · front 중간 · 이 폴더의 문서를 만들며 초기화된 게이트는 진행 중인 두 작업(자원 지표 · 통로 수정 — 둘 다 합의된 명세)을 위해 다시 기록함 — **이 작업의 구현은 사용자가 이 명세를 확인하기 전에는 시작하지 않는다** |
| 11-25 08:1x | 사용자 승인("10번 진행해보자") · task 01 — 가정의 실측(메인, 읽기만) | 가정 1: cs 786주제 · 질문 8,311개 전수 — **전 주제에서 질문 번호와 정답 번호의 집합이 같음**. 730(92.9%)은 1부터 차례, 56(7.1% — 전부 `domain-modeling` 의 옮겨 온 주제)은 0번부터 시작 · 질문 하나가 여러 줄(코드 포함)인 주제가 있음 → 쪼개는 규칙을 "같은 번호끼리 · 다음 번호 줄 앞까지"로(명세 §10) · 설계 문서의 "표본 200개가 맞았다"는 1부터 차례인 꼴만 본 것이었음 · 가정 2: backend compose 에 PostgreSQL 없음 · 이름 겹침 없음 · backend `bfa52be` · front `e138dec`(둘 다 main, 작업 트리 깨끗) |
| 11-25 08:4x | 설계 선검증(Opus 워커 — 읽기만) → 명세 §11 | 명세가 코드와 안 맞는 곳 9 · 불변식의 충돌과 빈 곳 17 · 구현 전에 정할 것(사용자 몫 7 · 메인 몫 13) · 가장 무거운 것: ① front 의 서버 컴포넌트는 쿠키를 싣지도 놓지도 못함 → 방문자에 매인 것은 Route Handler 로만 ② 프록시가 `Set-Cookie` 를 하나만 옮김(쿠키가 둘이면 깨짐 — 기존 채팅 프록시 둘 포함) ③ 지금 주제 화면은 정답 파일을 받아 안 보이는 탭까지 HTML 에 넣음 — 그대로 두면 "서버가 정답을 내주지 않는다"가 화면에서 무너짐 ④ `spring-boot-starter-jdbc` 를 쓰면 DB 가 죽을 때 앱 헬스가 떨어져 전환이 막힘 ⑤ **DB 가 죽으면 정답을 볼 수 있나 — 명세 §2.2 와 §2.3 이 정면으로 부딪힘**(사용자에게) ⑥ DB 오류를 "모르는 토큰"으로 다루면 새 쿠키가 옛 쿠키를 덮어 기록 연결이 끊김 ⑦ "답을 냄"과 "채점"이 한 줄이면 덧붙이기만으로는 못 씀 → 사건 둘로 ⑧ 질문 끝 규칙이 묶음 제목을 삼킴 ⑨ 내용 저장소의 규칙은 "정리를 먼저 읽고 답하지 않는다"인데 새 배치는 정리 글과 퀴즈를 함께 보임(사용자에게) · 메인 몫 13을 §11 에 반영 · task 를 다시 나눔(03 을 03a · 03b 로, 06 에 서버 절차) · 사용자 몫 넷을 물음 |
| 11-25 09:0x | 사용자 답(선택 질문 넷) → 명세 §12 | 정리 글은 함께 보이되 접을 수 있게 · DB 가 죽어도 답을 낸 그 응답에는 정답(저장 안 됨을 알림) · front 에 화면 테스트 도구(개발용 의존성)를 더함 · 내 기록 지우기는 퀴즈 기록 + 대화 이력 둘 다 |
| 11-25 09:2x | task 02 · 03a 의 테스트 작성 착수(Opus 워커 둘 — 같은 저장소, 파일 범위를 나눔) | 02: 엔진 테스트 틀(gradle · 스크립트 · 새 의존성) + 방문자 식별 · 기록 저장소 · DB 장애 · `chat_session` 속성 — 계층의 계약은 테스트 워커가 정해 보고 / 03a: 새 패키지 하나(질문 쪼개기)와 그 테스트만, `build.gradle.kts` 는 건드리지 않음 · 둘 다 구현은 쓰지 않음(빈 뼈대만) · Docker 는 자기 이름의 것만 지움 |
| 11-25 10:4x | task 03a 테스트(Opus 워커 130k) 수령 → 커밋 → 구현 워커(다른 Opus) 착수 | 테스트 37(뼈대라 실패 36 · 건너뜀 1 = 전수 확인, 환경 변수 없음) — **메인 재실행은 하지 않음**(같은 저장소에서 task 02 워커가 빌드 중 — 구현 회수 때 센다) · 워커가 저장소 밖 사본의 참조 구현으로 37 통과 + 전수 786주제 · 8,311질문 · 쪼갤 수 없음 0 확인, 고장 내기 5건 잡힘 · 그 사본은 메인이 지움(구현 워커가 보지 않게) · 실제 내용에서 찾은 꼴: 백틱 울타리 안의 물결 줄(주제 하나 — 단순 여닫기면 깨짐) · 정답 절 이름이 제각각(`## 정답` 776 · `## 답변` 5 · 없음 5) · 들여 쓴 번호 목록 38줄 · 정답 쪽 굵은 묶음 줄 433줄(앞 정답 끝에 붙음 — 단순화 후보) · 메인이 정함(§13): 해시 = SHA-256 16진 · 끝 공백은 글 전체의 끝만 · CRLF 는 맞춘 뒤 |
| 11-25 11:4x | task 02 테스트(Opus 워커) 수령 → 커밋 → 구현 워커(다른 Opus) 착수 | 단위 58(실패 55 · 통과 3 = 기존 쿠키 동작의 특성 테스트) + 엔진 21(실패 21) · 기존 59 그대로 통과(워커 보고) — **메인 재실행은 구현 회수 때**(03a 구현 워커가 같은 gradle 캐시를 쓰는 중 — 워커들의 잠금 충돌이 한 번 있었음) · 워커가 저장소 밖 사본의 참조 구현으로 전부 통과 + 고장 내기 14건 모두 잡힘 확인(사본은 스크래치에 남김 — 구현 워커에게 알리지 않음, 회수 때 씀) · 워커의 실측: `CREATE TABLE IF NOT EXISTS` 만으로는 두 자리 동시 생성에서 깨짐 · `Cookie.setAttribute("SameSite")` 는 응답 헤더에 안 나옴 · 메인이 정함(§14): 복습 단계 해석 · 상한 4,000자 / 하루 1,000번 · 다시 채점은 첫 채점이 남음 · 테스트가 없는 02 범위(compose · `.env.example` · `application.yml` · 보관 삭제 예약의 배선)는 구현 브리핑에 따로 적음 |
| 11-25 12:1x | task 03a 구현(Opus 워커 96k) 회수 → 커밋 | 메인 재실행(커밋된 상태에 구현 파일만 얹은 사본 · 실제 cs 를 읽기 전용으로): **37 통과 · 실패 0 · 건너뜀 0** · 전수 786주제 · 8,311질문 · 쪼갤 수 없음 0 · 변경 1 파일(+165 −3) · 새 의존성 0 · 워커 고장 내기 4건 잡힘(메인의 재실행은 생략 — 전수 확인이 같은 규칙을 실제 내용으로 봄) · `단순화:` 1건(정답 쪽 굵은 묶음 줄이 앞 정답 끝에 붙음) · 확인하지 않은 것: 4칸 넘게 들여 쓴 울타리 · 질문 절 제목의 다른 이름(지금 0개) · 리뷰(중간 — 듀얼 1패스)는 03b 와 묶어서 |
| 11-25 14:1x | task 02 구현(Opus 워커 188k) 회수 → 커밋 → 리뷰 루프 1(Opus ∥ codex) | 메인 재실행: 단위 기존 59 · 새 58 · 쪼개기 37(전수 포함) **전부 통과 · 건너뜀 0**, 엔진 21 통과 · 건너뜀 0 · 고장 내기 1건 재실행(쿠키의 `Secure` 를 끔 → 쿠키 테스트 2건 실패 → 복원 확인) · 변경 15 파일(+422 −33 + 새 파일 둘) · 테스트 파일 변경 0, 테스트 도우미 1(`FakeProgressRecords` 에 `findAttempt` — 포트에 함수 하나 추가, 허용 범위) · 남은 컨테이너 0 · 매달린 볼륨 3 → 3 · **명세와 다른 곳**: `application.yml` 에 `study.db.*` 키를 두지 않고 코드의 기본값으로(엔진 테스트의 기본 속성이 yml 에 가려져서) — 환경 변수 `STUDY_DB_*` 가 느슨한 이름 맞추기로 잡히는 것은 **실제 컨테이너로 확인 안 됨**(리뷰 · 06 에서) · `단순화:` 1건(하루 상한이 원자적이지 않음) · 뺀 것: 헬스 전용 풀 · 보관 삭제 결과를 헬스에 싣기 · 서버에 올릴 때: `.env` 에 `STUDY_DB_NAME/USER/PASSWORD`(없으면 compose 가 모든 서비스에서 멈춤 — 자리 교체 전에) → DB 첫 기동 → 자리 교체 |
| 11-25 15:2x | task 02 리뷰 루프 1 종합 | codex finding 3(테스트 못 돌림) · Opus finding 6(177k — 셋은 실행 재현) · 가장 무거운 것: **DB 가 기동 때부터 없으면 표 준비 확인의 잠금이 가상 스레드의 실행 자리를 붙잡아 읽기 요청까지 밀림**(리뷰어 재현 — 무관한 작업이 2ms → 5.9초) — 명세 2.2 "DB 가 죽어도 읽기는 된다" 위반 · 그 밖: 첫 답의 방문자 만들기와 시도 넣기가 한 묶음이 아님(고아 방문자 줄 — 재현) · 쿠키 없이 내면 매번 새 방문자라 하루 상한이 무력(재현 — 03b 로) · NUL 이 든 답이 저장소 장애로 보고됨(재현) · 보관 삭제가 5초 제한 안의 한 문장 · 03b 가 틀리게 쓰기 쉬운 계약 · **리뷰어가 풀어 준 것**: 환경 변수 `STUDY_DB_*` → `study.db.*` 연결을 실제 앱으로 확인(특수 문자 비밀번호 포함) · compose 의 fail-closed 는 CI 단계에서 멈추고 운영 중인 자리는 건드리지 않음(코드 확인) · 판정: 채택 6 · 후보 3 · 기각 1 → 명세 §15 |
| 11-25 16:3x | task 02 리뷰 루프 1 반영 테스트(같은 테스트 워커 300k 누적) 회수 → 커밋 → 구현 워커 재개 | 메인 재실행: 단위 165(실패 11 · 건너뜀 1 = 전수 확인) · 엔진 32(실패 10) — 워커 보고와 일치, 실패는 전부 새 테스트 · **리뷰 지적의 재현이 테스트로 들어감**: 닿지 않는 DB 에서 저장소를 부르는 동안 무관한 가상 스레드가 5.7초 밀림(빨강) · 계약의 변화: `recordFirstAttempt`(방문자 + 시도 한 트랜잭션) · `Saved(attempt, cookieToken, newVisitor)` · `InvalidInput` · `AttemptsOutcome` · `Purged(visitors, remaining)` · 저장소의 쉼(연결 실패 뒤 5초 — 메인 확인) · 한 실행의 보관 삭제 상한 50,000(메인 확인) · `build.gradle.kts` 에 테스트 JVM 인자 한 줄(가상 스레드 실행 자리 2개) · 워커가 컴파일을 위해 구현 4줄을 고침(쿠키 토큰 — 사실상 그 항목의 구현) |
| 11-25 18:2x | task 02 리뷰 루프 1 반영 구현(같은 구현 워커 255k 누적) 회수 → 커밋 → 리뷰 루프 2 | 메인 재실행: 단위 165(실패 0 · 건너뜀 1 = 전수 확인, 환경 변수 없음) · 엔진 32 통과 · 고장 내기 1건 재실행(쉼을 걸지 않음 → `ProgressStoreUnavailableTest` 2건 실패 → 복원, diff 동일 확인) · 변경 3 파일(+173 −59) · 테스트 변경 0 · 워커의 실측: `inTransaction` 의 `!!` 가 null 결과에서 NPE(엔진 3건 실패 → 고침) · **테스트의 빈틈(워커 보고)**: 쉼을 모든 `DataAccessException` 에 거는 고장이 단위에서 안 잡힘(엔진 5건 실패는 우연) → 루프 2 반영 때 테스트 보강 · 알아 둘 것: 헬스의 postgres 검사는 저장소를 거치지 않아 DB 가 없으면 매번 2초 대기 · 쉼이 걸리기 전 동시에 온 요청들은 각자 2초(나란히) |
| 11-25 19:2x | task 02 리뷰 루프 2 종합 — **루프 1 에서 들인 쉼이 새 결함을 만듦** | codex finding 2(코드 추적) · Opus finding 4(둘은 실행 재현) · ① DB 가 멀쩡해도 풀 4개가 2초 넘게 쓰이면 쉼이 걸려 5초 동안 모든 기록 요청이 실패(리뷰어 재현 — 풀 대기 초과가 연결 실패와 같은 예외로 옴. 두 경우는 원인 사슬로 가를 수 있음) ② 쉼을 벽시계로 잼(재현) ③ 넣은 뒤 다시 읽는 사이 쉼이 걸리면 저장됐는데 실패로 답함 ④ 새 읽기 함수가 답 본문까지 상한 없이 읽음 ⑤ 테스트 빈틈 넷 · **메인의 반성**: 루프 1 에서 "닿지 못한 직후에는 곧바로 실패"를 명세에 넣으면서 "연결을 못 얻음"이 DB 장애와 풀 고갈 둘을 뜻한다는 것을 가르지 않음 · 판정: 채택 5 · 후보 2 → 명세 §16 · 정지 규칙: 루프 3 에서 쉼이 또 깨지면 쉼을 뺌 |
| 11-25 20:5x | task 02 리뷰 루프 2: 반영 테스트(같은 테스트 워커 366k 누적) 회수 · 커밋 → 반영 구현(같은 구현 워커 304k 누적) 회수 · 커밋 → 리뷰 루프 3 | 테스트: 메인 재실행 단위 171(실패 4) · 엔진 35(실패 4) — 워커 보고와 일치 · 구현: 메인 재실행 **단위 171(실패 0 · 건너뜀 1) · 엔진 35 통과** · 고장 내기 1건 재실행(쉼을 모든 연결 실패에 → "풀이 바닥나…" 1건 실패 → 복원, diff 동일) · 변경 2 파일(+115 −61) · 테스트 변경 0 · 쉼의 판정: 원인 사슬에 SQL 상태 `08…`(연결 예외 부류) 또는 `ConnectException` · `UnknownHostException` 이 있을 때만 — 메시지 글자는 읽지 않음, 워커 판단으로 정지 규칙에 해당 안 함 · 지난 루프의 테스트 빈틈(쉼을 모든 `DataAccessException` 에)이 메워짐 · 알아 둘 것(워커, 미실측): 패킷을 버리는 주소는 "풀 바닥"으로 읽혀 쉼이 안 걸리고 요청마다 2초 · 비밀번호가 틀리면 쉼 없이 요청마다 실패 |
| 11-25 21:3x | task 02 리뷰 루프 3 종합 — **쉼을 남김** | codex finding 3(코드 추적만 — "쉼을 빼야 한다") · Opus: 구현 결함 0, 테스트 빈틈 1 · 주석 1 — 실제 PostgreSQL 과 운영과 같은 풀로 실패 꼴 일곱 · DB 재시작(200ms 간격 25초) · "연결을 끊어 실패를 남긴 뒤 풀 바닥" 3번을 실행 · codex 의 핵심 지적(풀이 보관한 앞선 실패가 뒤의 대기 초과에 실려 멀쩡한 DB 에서 쉼이 걸림)은 **Opus 가 바로 그 조건을 만든 실행에서 재현되지 않음**(새 연결 만들기가 성공하면 지워짐) → 잠재로 남김 · 메인의 앞선 보고("codex 가 맞다면 쉼을 뺀다")는 실행 결과로 뒤집힘 — 정지 규칙의 조건은 "실결함"이고 코드 추적만으로는 아님 · 채택 2(다시 쉬는지 보는 테스트 · 주석) · 후보 2 · 04 입력(저장 실패 응답에 같은 번호로 한 번 다시) · 03b 입력(시도 목록의 주제 단위 질의) → 명세 §17 · 루프 상한 — 반영 뒤 좁은 재점검 |
| 11-25 22:5x | task 02: 루프 3 반영(테스트 1 · 주석 — 메인 재실행 단위 172 통과, 주석 줄만 바뀐 것 확인 · 커밋) → **좁은 재점검**(Opus ∥ codex) → 주석 정리 · 커밋 — **task 02 리뷰 닫음** | codex: 결함 0, 병합을 막을 것 없음(풀의 실제 소스와 주석을 대조) · Opus(108k — 닫기 전 전체 훑기 포함): 병합을 막을 것 없음 · 세 루프의 반영이 서로를 되돌린 곳 없음 · 테스트가 없던 범위(compose · `.env.example` · 예약 · 헬스) 제자리 · 새 테스트를 고장 낸 사본으로 확인 · 남은 `TODO` 0 · 작은 정리 2(서비스가 더는 부르지 않는 `createVisitor` 의 쓰임을 주석에 · 쉼의 조건을 옛 말로 적은 주석 넷) → 반영(주석 줄만 — 메인 확인, 컴파일 통과) · backend 브랜치 `feat/study-quiz-progress` 로컬 커밋 11(쪼개기 2 포함), 작업 트리 깨끗 |
| 11-25 23:1x | task 03b 의 계약을 명세 §18 로 모음 → 테스트 워커 착수 | task 02 의 리뷰에서 넘어온 것(새 방문자 발급의 속도 제한 · 확인 불가 응답에 쿠키 없음 · 주제 경로 검증 · 주제 단위 읽기 · 저장소는 서비스로만)과 11 · 12절의 결정(정답이 나가는 길 · DB 가 죽었을 때 · 대화 이력 지우기)을 한 절로 · 메인이 기본으로 정함: 새 방문자 발급은 앱 전체 분당 30(주소로 세지 않음 — 엣지가 주소를 넘기는지 미확인 · 주소를 남기지 않는 방향) · 넘으면 저장만 안 하고 정답은 줌 |
| 11-26 01:1x | task 03b 테스트(Opus 워커 315k) 회수 → 메인이 정할 것을 §19 로 → 빈틈 둘을 되돌려 보냄 | 메인 재실행: 단위 256(실패 81 — 새 80 + 앱 조립 1 · 건너뜀 1) · 엔진 40(실패 5) — 워커 보고와 일치, 기존 단위 172 · 엔진 35 는 그대로 통과 · 워커: 저장소 밖 참조 구현에서 전부 초록 + 고장 내기 15건 전부 잡힘("정답이 질문 목록에 실림" · "확인 불가 응답에 쿠키" · "한쪽만 지워졌는데 성공" 등) · 계약: 경로 일곱 · 저장하지 못했지만 정답은 싣는 경우 셋(200 + `saved:false`) · 입력 검증의 차례를 가짜의 호출 기록으로 봄 · SHA 는 git 인자로 가므로 16진 꼴을 먼저 봄 · 워커의 실수(스스로 보고): 스크래치의 `ref`(알림 서버 테스트 워커의 옛 참조 사본)에 backend 파일을 덮어씀 — 그 사본은 더는 쓰지 않는 것이라 영향 없음 · 테스트가 없는 두 가지를 되돌려 보냄: 주제는 있는데 질문 번호가 없어진 기록을 수로 드러내기 · 쪼갤 수 없는 주제에 답을 내면 409 |
| 11-26 03:1x | task 03b: 보강 테스트 회수(단위 260 중 실패 85 — 메인 재실행 일치 · 커밋 `38a8eca`) → 구현(다른 Opus 워커 274k) 회수 · 커밋 → 리뷰 루프 1(03a 와 묶음) | 메인 재실행: **단위 260(실패 0 · 건너뜀 0 — 실제 cs 전수 포함) · 엔진 40 통과** · 고장 내기 1건 재실행(내용 SHA 의 꼴 검사를 느슨하게 → 1건 실패 → 복원, diff 동일) · 변경 6 파일(+652 −21) + 새 파일 3 · 테스트 변경 0 · 남은 컨테이너 · 이미지 태그 0 · 워커: 고장 내기 7건 잡힘 · 도커 빌드(test 단계 포함) 성공 · **실제 Redis 스모크**(앱 이미지 + redis:7 — 세션 키 1,200개 삭제 · 다른 세션 그대로 · `chat_session=*` 은 건드리지 않음 · Redis 를 멈추면 503 `not_fully_deleted`) · 기존 코드에 닿은 것: 대화 이력의 키 꼴과 대화 쿠키를 한 곳으로 모음(`ChatService` · `ChatController` — 동작은 같다고 보고, 기존 쿠키 테스트 통과) · `단순화:` 2(속도 제한을 앱 하나의 메모리에서 셈 · 질문 목록이 SHA 를 먼저 읽고 파일을 나중에 읽음) · **확인 안 된 것**: 실제 git 으로 `readFileAt` 을 돌린 적 없음(얕은 사본의 대체 경로 포함) · 복습 목록이 주제마다 파일 둘을 읽음(최악 1,572회 — 미측정) · **Redis 가 죽으면 지우기 요청이 수십 초 이상 붙잡힘**(Redis 클라이언트의 기본 시간 제한 — 기존 설정) |
| 11-26 04:1x | task 03a + 03b 리뷰 루프 1 종합 | codex finding 5(코드만) · Opus finding 3 + 질문 4 — **정답이 새는 길 · 쿠키 · 식별 · 경로와 git 인자 · 기존 채팅의 변화에서는 둘 다 결함 0**(Opus: 실제 cs 8,311질문에 정답이 섞인 질문 글 0 · 786주제 전부 실제 git 의 옛 판 읽기와 작업 트리 읽기가 같은 결과 — 구현 워커의 "실제 git 으로 돌린 적 없음"이 풀림 · 고장 낸 결함 여섯 전부 잡힘) · 재현된 것: **Redis 가 응답 없이 멈추면 로그 한 번마다 60초, 내 기록 지우기 240초**(전부터 있던 요청 로그의 설계 + Redis 시간 제한 설정 없음 — 03b 가 키움) · 그 밖: 저장된 시도의 재전송이 판 확인에 먼저 걸림 · 실패한 첫 답이 발급 한도를 씀 · 답 하나에 git 프로세스 둘 · 지어낸 SHA 가 기록에 남음 · 판정: 채택 5 · 후보 5 · 알고 남긴 것 1 → 명세 §20 · **범위가 넓어지는 것 하나**: Redis 시간 제한은 backend 전체의 Redis 호출에 걸리는 설정(채팅 포함) — 사용자에게 알림 |
| 11-26 05:1x | task 03 리뷰 루프 1: 반영 테스트(같은 테스트 워커 380k 누적 — 단위 273 중 실패 9, 메인 재실행 일치 · 커밋 `a795775`) → 반영 구현(같은 구현 워커 318k 누적) 회수 · 커밋 → 리뷰 루프 2 | 메인 재실행: **단위 273(실패 0 · 건너뜀 1) · 엔진 40 통과** · 고장 내기 1건 재실행(Redis 시간 제한 삭제 → `RedisStallTest` 3건 실패 → 복원, diff 동일) · 변경 3 파일(+67 −14) · 테스트 변경 0 · Redis 를 쓰는 곳 넷(대화 이력 · 요청 로그 · 헬스 · 대화 이력 지우기) 전부 짧은 명령 — 오래 기다리는 쓰임 없음(워커 `git grep`) · **메인의 오독**: "요청 로그 사례가 한계 5초에 4.68초"를 여유 0.3초로 읽고 시간 제한을 2초 → 1초로 내리게 했으나, 그 숫자는 사례 전체의 시간(스프링 준비 포함)이었고 한계가 재는 구간이 아니었음 — 단위 전체 안에서 그 사례는 1.2초(메인 재실행 1.222초). 1초는 그대로 둠(Redis 가 멈췄을 때 지우기 한 번이 8.6초 → 4.5초, 짧은 명령뿐이라 대가 없음) · 워커의 고장 내기 중 "재전송 알아보기를 쿠키 없이도 탐"은 실패를 만들지 못함 — 그 조건문이 없어도 동작이 같음(남의 것을 막는 것은 저장소의 방문자 조건) · 워커가 밝힌 것: 지금 판을 알려고 요청마다 `git rev-parse` 한 번은 여전히 뜸 · 아는 방문자의 답은 DB 왕복이 늘어남(식별 두 번 + 시도 조회) |
| 11-26 06:1x | task 03 리뷰 루프 2 종합 | codex finding 3(코드만) · Opus finding 2 + 질문 2(실행 — 실제 `redis:7` 을 `docker pause`) · **Redis 1초가 채팅을 깨는가(codex)는 Opus 의 실측으로 잠재**: 정상 Redis 에서 대화 이력 2,000항목(4MB) 0.17초 · 50,000항목(100MB) 1.1초에 성공 · 멈추면 로그 1.0초 · 지우기 4.0초 · 풀리면 바로 정상 · 채택 3: 재전송 길에서 바뀐 질문의 정답이 안 나가게 막는 줄을 지키는 테스트가 없음(그 줄을 빼도 전부 초록 — 리뷰어 재현, 지금 동작은 맞음) · 내용 동기화의 틈에서 검증에 쓰지 않은 판의 SHA 가 저장됨(끼어들기를 흉내 낸 가짜로 재현 — 구현 워커가 `단순화:` 로 밝힌 틈의 실제 결과) · 명세 §20 의 문장이 동작과 다름("저장됨인데 정답 없음"이 나올 수 있음) → 명세 §21 · 확인된 것: 재전송 길은 자기 시도에만 · 한도 칸은 새지 않음 |
| 11-26 07:1x | 루프 2 반영 구현 수령 — **커밋하지 않고 정지 규칙 발동**(같은 자리 세 번째 수정) | 구현 워커: 단위 281 · 엔진 40 통과, 고장 내기 3건 잡힘 · 그러나 워커가 밝힌 남는 틈이 **리뷰어가 짚은 바로 그 순간**임 — 동기화(`reset --hard`)는 작업 트리를 먼저 바꾸고 지금 판의 표시를 나중에 옮기므로, 그 사이에는 지금 판을 두 번 읽어도 같은 값인데 글은 새 판의 것. 새 테스트의 가짜는 "표시와 파일이 함께 바뀌는" 끼어들기만 만들어 초록이 된 것 — **초록이지만 실제 틈은 안 닫힘** · 뿌리: 메인이 루프 1 에서 "지금 판이면 작업 트리에서 읽기"(git 프로세스 둘을 아끼는 낮은 등급의 지적)를 채택하며 작업 트리가 판을 보장하지 않는다는 것을 놓침 · 결정(명세 §22): 다듬지 않고 되돌림 — **퀴즈 경로는 내용을 늘 판(SHA)을 지정해 git 에서 읽는다**(답 · 저장된 시도의 정답 · 질문 목록 · 복습 목록 · 다시 보기). 대가는 요청당 git 프로세스 둘(약 20ms) · 워커의 작업 트리 변경은 버리고 테스트부터 다시 |
| 11-26 08:1x | §22 반영: 테스트(같은 테스트 워커 435k 누적 — 단위 287 중 실패 11, 메인 재실행 일치 · 커밋 `c2afd6f`) → 구현(같은 구현 워커 372k 누적) 회수 · 커밋 → 리뷰 루프 3(마지막) | 테스트: 가짜 내용 저장소가 판별 글과 작업 트리를 따로 두게 고쳐 **"작업 트리는 새 판인데 지금 판의 표시는 옛것"**(실제 동기화의 순간)을 만듦 — 그 상태에서 질문 목록이 옛 판의 글을 내고, 답이 옛 판으로 저장되며, 재전송이 같은 정답을 받는 것 · 경로 다섯이 작업 트리를 읽지 않는 것 · 구현: 메인 재실행 **단위 287(실패 0 · 건너뜀 1) · 엔진 40 통과** · 퀴즈 경로의 작업 트리 읽기 0건(`git grep`) · 고장 내기 1건 재실행(재전송의 해시 확인 제거 → 1건 실패 → 복원, diff 동일) · 변경 1 파일(+24 −24) · 테스트 변경 0 · **워커가 실제 git 으로 확인**: 커밋 둘인 임시 저장소에서 `readFileAt(옛 SHA)` · `readFileAt(지금 SHA)` 가 각 판의 글을 냄 · 작업 트리의 파일을 손으로 바꿔 둔 채로도 `readFileAt(지금 SHA)` 는 커밋된 글(작업 트리 읽기는 바뀐 글 — 대조) · 없는 SHA · 없는 경로는 읽기 실패 · 워커의 고장 내기 4건 중 "질문 목록이 지금 판을 두 번 읽음"은 안 잡힘(가짜의 지금 판이 한 요청 안에서 바뀌지 않음 — 후보) · 남은 `단순화:` 는 속도 제한을 앱 하나의 메모리에서 세는 것 하나 · 확인 안 된 것: git 프로세스의 비용(요청당 `rev-parse` 1 + `show` 2) · 얕은 사본의 경계 밖 SHA 는 없는 SHA 로 대신 확인 |
| 11-26 09:3x | task 03 리뷰 루프 3 종합(마지막 루프) | codex finding 3(코드만) · Opus: 병합을 막을 것 1 + finding 3(실제 git · 실제 cs 786주제) · **판으로 읽기는 틈을 닫음**(동기화 80번 동안 판 지정 읽기 0/1,366 어긋남 — 같은 동안 "지금 판의 표시 + 작업 트리"는 198/683 어긋남: 옛 설계의 틈이 실재했음) · **그 대가가 컸음**: 복습 목록의 최악이 한 요청 12.7초 · git 프로세스 1,573개(작업 트리에서 읽던 때의 약 20배) — 메인이 §22 에서 "요청당 약 20ms"라고만 적고 복습 목록의 최악을 재지 않았음 · git 의 일시 장애가 "없는 주제" · "퀴즈 없음"으로 바뀌고 로그에 안 남음(재현 — `readFileAt` 이 모든 실패를 파일 없음으로) · git 명령의 시간 제한 120초 · 판정: 채택 5 · 후보 1 → 명세 §23(쪼갠 결과를 판과 주제로 기억 · 장애와 없음을 가름 · 읽기의 짧은 시간 제한) · 사용자 답: Redis 시간 제한을 ⑩ 에 함께 넣는다 |
| 11-26 12:1x | task 03 리뷰 루프 3 반영 테스트(같은 테스트 워커 520k 누적) 회수 → 커밋 → 구현 워커 재개 | 메인 재실행: 단위 322(실패 27 — 전부 새 테스트 셋 · 건너뜀 1) — 워커 보고와 일치 · 워커가 main 에 둔 뼈대를 줄 단위로 확인: `QuizService` 에 기억의 상한 인자와 상수 · `GitRepository` 의 생성자를 (저장소 폴더 · git 실행 파일 · 요청 시간 제한)으로 바꾸고 기존 꼴의 생성자를 남김 — 동작은 그대로(기존 테스트 통과) · 계약: 내용 장애는 503 `content_unavailable`(복습 목록도) · 답 내기 응답에 `correct_answer_unavailable` 칸 · git 이 "없음"이라고 답하는 문구 셋만 파일 없음(호스트의 실제 git 2.43 으로 확인) · **워커의 발견: 이 PC 의 git 은 한국어로 답함** — 문구로 가르려면 실행 환경의 로케일을 고정해야 함(`LC_ALL=C` — 실행 이미지에는 로케일 설정이 없음: 메인 확인) → 구현 브리핑에 · 워커: 참조 사본에서 단위 322 · 엔진 40 초록, 고장 내기 4건 잡힘(장애를 기억 · 방문자 상태가 기억에 섞임 · 정답 파일의 장애를 빈 글로 · 상한 무시) · progress 테스트의 "리뷰 루프 N 반영" 주석은 다섯이 아니라 일곱 곳 — 전부 무엇을 지키는가로 고침 · 확인 안 된 것: 기억을 넣은 뒤 복습 목록의 최악값(12.7초 → ?) |
| 11-25 12:1x | task 03 리뷰 루프 3 반영 구현(구현 워커 재개 448k 누적) 회수 → 커밋 `9b3fb93` → 좁은 재점검(Opus ∥ codex) 시작 | 메인 재실행: 단위 322(실패 0 · 건너뜀 1) · 엔진 40 · 변경 5파일(+161/−63 — `QuizService` · `GitRepository` · `QuizController` + 예상 밖 두 파일은 남아 있던 "뼈대" 주석 한 줄씩 삭제뿐임을 diff 로 확인) · 고장 내기 재실행 1건(git 의 모든 실패를 없음으로 → `GitRepositoryReadTest` 1건 실패 — 퀴즈 쪽 14건은 가짜 git 원천이라 못 봄) 되돌림 확인 · **워커의 실제 git · 실제 글 786주제 측정: 복습 목록 첫 요청 14.6초(git 1,573회) → 둘째 40ms(1회) · 질문 목록 첫 39ms → 둘째 15ms · `.git` 없는 폴더는 장애(503)로 갈림** · 한국어 로케일: 컨테이너의 git 은 한국어로 답하지 않아 확인 못 함 — 호스트의 git 2.43 에서는 "없음"을 가르는 세 문구가 한국어 환경에서도 영어 그대로("저장소가 아님"은 번역됨) → `LC_ALL=C` 는 지금 결과를 바꾸지 않는 대비이고 그 줄을 지키는 테스트는 없음 · 남은 것: 기억이 빈 첫 복습 목록은 여전히 느림(자리를 바꿀 때마다 비워짐) · 동시 요청은 재지 않음 |
| 11-25 12:3x | task 03 좁은 재점검(Opus ∥ codex) 종합 → **task 03 닫음** | codex finding 2(정규식만 실행 · 나머지 코드) · Opus finding 2(낮음 — 1건 실제 git 2.53 으로 재현) + 질문 2(144k — 단위 322 재실행 · 고장 낸 사본 둘 다 잡힘 · `/api/doc?at=` 입력 아홉 가지를 실제 git 으로 확인) · **막아야 할 결함 0** · 판정: codex 1(문구를 위치와 무관하게 찾음 · 줄바꿈 든 경로) 기각 — 경로는 검증된 주제에서만 만들어지고, 경고가 앞에 섞여도 실제 git 에서 바르게 갈림(Opus 실행) · codex 2(자식이 출력을 쥠) 기각 — 요청 중의 명령(`show` · `rev-parse`)은 자식을 띄우지 않음(Opus 코드 확인) · Opus F1(객체가 빠진 저장소가 없음으로 갈리고 기억됨) · F2(무작위 SHA 로 기억 밀어내기) 후보 → 명세 §24 |
| 11-25 12:4x | task 04 착수 — front 탐색(explorer 91k) → 04 를 셋(04a 프록시 · 경로 · 상태 전이 · 테스트 도구 / 04b 배치 / 04c 퀴즈 흐름)으로 나눔 → 명세 §25 → 04a 테스트 워커(Opus) 시작 | 탐색으로 확인된 것(메인이 git 상태 · 테스트 수는 직접 확인: 브랜치 `feat/study-quiz-progress` = main `e138dec`, 작업 트리 깨끗, 8파일 45건 통과): **정답 글이 지금 주제 화면의 첫 HTML 에 전부 실림**(숨긴 탭도 DOM 에 남김 — `WikiView.tsx` · `Tabs.tsx`) · 채팅 route 셋이 Set-Cookie 를 `get` → `set` 으로 옮겨 둘 이상이면 합쳐짐(지금은 쿠키가 하나라 안 드러남 — 방문자 쿠키가 더해지면 드러남) · 공통 프록시 모듈 없음(파일마다 복붙) · 화면 테스트 환경 없음(jsdom · testing-library 없음) · 푸터 컴포넌트 없음(05 에서 새로) · front 는 cs 주제를 폴더가 아니라 문서 종류로 가름 → 판별 기준을 §25 에 정함 |
| 11-25 12:5x | task 04a: 테스트(Opus 215k) 회수 → 커밋 `860accc` → 구현(다른 Opus 151k) 회수 → 커밋 | 테스트 회수(메인 재실행): 139 중 실패 81(전부 새 계약 — 채팅 route 셋의 "Set-Cookie 가 둘이면 둘"이 지금 결함 그대로 빨강) · 기존 45 통과 · tsc 오류 2건은 기존 `tree.test.ts`(이번 변경과 무관 — 후보) · 더한 개발 의존성 5(jsdom 29 · testing-library 넷) · 워커: 참조 사본에서 139 초록 + 고장 내기 16건 잡힘 · 실패한 테스트 빌드가 남긴 종료된 컨테이너 하나는 ID 확인 뒤 메인이 지움 · 구현 회수(메인 재실행): 139 통과 · 건너뜀 0 · tsc 기존 2건뿐 · 변경 10파일(+250/−50) 테스트 파일 0 · "구현 전" 0 · 고장 내기 재실행 1건(쿠키를 합쳐 옮김 → 실패 확인) 되돌림 확인 · 워커: 도커 빌드(test + build 단계) 통과 — `src/app` 안의 테스트 파일은 빌드에 걸리지 않음 · 고장 내기 7건 잡힘 · 알고 둔 것: "잠시 뒤 다시" 뒤에 답을 고쳐 내도 같은 시도 번호(응답만 잃고 저장된 경우 처음 답이 남음) · 브라우저가 떠나도 backend 연결을 끊지 않음(10초 제한만) · 확인 안 된 것: 실제 Next 서버 · 엣지를 거쳐 Set-Cookie 둘이 브라우저까지 둘로 가는가 → 04c 의 미리보기에서 확인 |
| 11-25 13:1x | task 04b: 테스트(Opus 170k) 회수 → 커밋 `7e1a128` → 구현(04a 의 구현 워커 재개 214k 누적) 회수 → 커밋 `74ae437` · 미리보기 환경(Opus 119k) 회수 → front 교체 시작 | 테스트 회수(메인 재실행): 180 중 실패 35(전부 새 배치 — "cs 주제는 정리 문서만 가져온다"가 지금 코드에서 셋을 다 가져오는 것으로 빨강) · 워커: 참조 사본 180 초록 + 고장 내기 11건 잡힘 · 워커가 정한 것(메인 수용 — 화면에서 사용자가 보고 바꿀 수 있음): 단추 이름 "정리 가리고 풀기" · 영역 이름 "문서에게 질문" · 저장 키 `layout.summary` · cs 주제에서는 `LayoutShell` 의 채팅 aside 를 끄고 새 배치 안에 채팅(헤더의 채팅 단추 · Ctrl+/ 없음) · 구현 회수(메인 재실행): 180 통과 · 건너뜀 0 · tsc 기존 2건뿐 · 변경 6파일 + 새 CSS 1(테스트 파일 0) · 고장 내기 재실행 1건(cs 주제에서 정답 문서도 가져옴 → 2건 실패) 되돌림 확인 · 워커: 도커 빌드 통과 · 빌드된 page 에 `3-answer` 0건 · 고장 내기 7건(형식 단언은 tsc 만 잡음) · `ChatPanel` 에 선택 prop `fillContainer`(기본은 지금과 같음) · 미리보기: `quiz-preview-*` 컨테이너 넷(메인이 떠 있음과 front 를 거친 질문 9개를 직접 확인) — 워커가 front 를 거쳐 답 저장 → 방문자 쿠키가 front 응답에 실림 → 내 기록 1건 → 삭제 0건을 확인(04a 의 미확인 항목 해소 — 실제 브라우저의 쿠키 저장은 아직) · 확인 안 된 것: 실제 브라우저에서의 배치(sticky · 두 칸의 높이 · 1200px 근처) → 사용자 확인 대기 |
| 11-25 14:0x | 사용자: 새 배치 확인("퀴즈를 준비하고 있다고 나오고") → task 04c: 테스트(Opus 198k) 회수 → 커밋 `b987020` → 구현(04a · 04b 의 구현 워커 재개 273k 누적) 회수 → 커밋 `a69a653` → 미리보기 교체 시작 | 테스트 회수(메인 재실행): 229 중 실패 43(전부 새 계약) · 워커: 참조 사본 229 초록 + 고장 내기 10건 잡힘 · 구현 회수(메인 재실행): 229 통과 · 건너뜀 0 · tsc 기존 2건뿐 · 변경 3파일 + 새 CSS 1(테스트 파일 0) · 고장 내기 재실행 1건(기록되지 않았을 때 정답을 숨김 → 3건 실패) 되돌림 확인 · 워커: 도커 빌드 통과 · 고장 내기 9건 · StrictMode 의 이중 실행을 임시 테스트로 확인(첫 응답 버려짐) · 메인이 정한 것: 다음 질문 뒤 초점은 답 칸 · 풀 것이 없을 때의 문구 · 정답은 답을 낸 뒤에만 그림 · 고칠 것 하나(후보 — 05 에서): "기록을 불러올 수 없습니다 — 이번에 푼 것은 기록됩니다"의 뒷부분은 장담이라 뺀다 · 뺀 것: 다시 보기 · 채점 고치기 · 쿠키가 꺼져 있음 표시 · 질문의 묶음 이름 |
| 11-25 19:5x | 사용자 지시: "우선 전체 다 진행하고 한번에 배포해놓고 QA진행하도록 하자. 그리고 지금과 같이 확인해야되는 체크포인트는 QA문서형태로 작성하고" | 화면 확인을 기다리지 않고 다음 조각으로 간다(메인의 이해 — 단계별 화면 확인은 이 묶음에서는 QA 로 모은다) · 점검 항목은 `../qa-checklist.md` 에 더한다 · push · PR · 병합 · 서버 조작은 전체가 끝난 뒤 묶어 확인을 받는다 |
| 11-25 20:5x | 05 테스트(Opus 217k) 회수 → 커밋 `cd74c6a`(front) → 구현 워커 | 메인 재실행: 24파일 · 287 중 실패 52(전부 새 계약 — 뼈대가 null) · 건너뜀 0 · **backend 는 바꿀 것이 없다**(복습 목록 · 내 기록 수 · 지우기 경로가 03 에 이미 있음 — file:line 대조) · 정한 것(받아들임): 복습 구역은 브라우저가 부른다(서버 렌더는 기다리지 않음) · 새 방문자에게는 구역을 그리지 않음 · 푸터는 `RootLayout` 에 · 지우기 전 지워질 수를 보이고 확인을 거침 — 수를 확인하지 못하면 지우기를 내밀지 않음 · 반만 지워지면 남은 쪽을 말함 · 삭제 route 의 출처 검사는 `Sec-Fetch-Site`(cross-site · same-site 거절) · 고칠 과한 말 = "이번에 푼 것은 기록됩니다" · 고지 문구 초안은 QA 문서에(사용자가 확인) · 워커: 참조 사본 287 통과 · 고장 내기 14건 잡힘 |
| 11-25 21:1x | 05 구현(Opus 153k) 회수 → 커밋 `8c0a0f0` → front 전체 리뷰(Opus 실행 ∥ codex) → 종합 → 명세 §26 → 테스트 워커 | 회수: 24파일 · 287 통과 · 건너뜀 0 · 테스트 변경 0 · 고장 내기(새 방문자에게도 복습 구역) → 2건 실패 · 고지의 보관 기간을 backend 코드로 대조(대화 7일 · 퀴즈 1년) / 리뷰: 병합을 막을 보안 결함 0 · Opus(실행): **쿠키가 막힌 브라우저에서 채점이 영영 "다시 골라 주세요"**(§11.2 미이행 — `visitor_unknown` 을 가르지 않음) · 지운 뒤 같은 화면의 퀴즈도 같은 길 · 방문자별 GET 응답에 Cache-Control 없음(미리보기의 실제 응답으로 확인) · 본문 상한 없음(5MB 가 그대로 넘어감) / codex: 본문 · 캐시(같은 것) · 질문 목록의 모든 4xx 를 "퀴즈 없음"으로 · 채점 없이 다음(기각) → 지금 고침 5 · 기각 1 · 후보 4 · 확인된 것: SSRF 없음(목적지 고정 — 네 가지 시도) · Set-Cookie 그대로 · HTML 주입 없음 · CSRF 는 SameSite=Lax + preflight 로 막힘(출처 검사는 두 번째 방어선) · 늦게 온 응답이 새 주제를 덮지 않음 |
| 11-25 22:5x | front 리뷰 반영 테스트(Opus 192k — 세션 끊김으로 두 번 재개) 회수 → 커밋 → 구현 워커 | 메인 재실행: 24파일 · 356 중 실패 58(전부 §26 의 새 계약) · 통과 298 · 건너뜀 0 · main 코드 변경 0 · 정한 계약(받아들임): 채점이 `visitor_unknown` · `attempt_not_found` 면 알림 `records_not_continuable` 과 채점 단추 disabled(그 질문에서만) · 중계 route 일곱의 모든 응답에 `private, no-store` · 본문 상한 65,536바이트(413 `request_body_too_large`) · 본문 읽기도 10초 기한(408 `request_body_timeout`) · `no_quiz` 는 200 `quiz_available:false` · 404 `not_found` · 409 `quiz_unavailable` 뿐 · 빈 답은 "답을 써 주세요" · 워커가 찾은 것: 자기 테스트의 "끝없는 본문" 스트림이 지금 코드에서 끝나지 않아 메모리를 계속 키웠음 → 1MB 에서 닫게 고침 |
| 11-25 23:1x | front 리뷰 반영 구현(Opus 159k) 회수 → 커밋 `9d6618a` → 다음: 재점검 1회 | 메인 재실행: 24파일 · 356 통과 · 건너뜀 0 · 테스트 변경 0 · 고장 내기(캐시 금지 값을 바꿈) → 33건 실패 · 원복 · 워커의 고장 내기 27건 중 **2건은 어느 테스트도 못 잡음**: 길이 머리글의 사전 검사를 빼도 통과(읽으며 끊는 검사가 대신 잡는다 — 사전 검사는 빨리 거절하는 최적화) · 공백만 써도 "답을 써 주세요"가 사라지는 경우의 테스트 없음 — 재점검에서 판정 · 채팅 route 는 `copySetCookies` 만 써서 영향 없음 |
| 11-26 10:3x | front 재점검(Opus — 사본과 실제 `next dev` 로 실행) → **front 조각(05) 닫음**(다음: 06 — PR · 배포는 묶음의 끝에) | 새 결함 0 · 리뷰의 재현 여섯이 다시 나오지 않음(사본의 재현 테스트 7 통과) · 사본 전체 356 통과 · 건너뜀 0 · **살아남은 고장 둘은 둘 다 테스트의 빈 곳**(실행): (가) `Content-Length` 사전 검사를 지운 서버로도 100KB · 1MB · chunked · 말한 것보다 덜 보낸 본문이 모두 413(0.03~0.09초 — 읽으며 64KB 에서 끊는 쪽이 같은 답) (나) 공백뿐인 입력의 안내 유지는 명세가 정하지 않은 동작 — 분기를 빼도 요청은 나가지 않는다 · 끝나지 않는 본문(상한 1MB) → 408 · 10~11초 · 서버 메모리 늘지 않음(479 → 420MB) · backend 가 준 `public` 캐시 머리글은 버려지고 `private, no-store` · 후보(NEXT): 사전 검사를 실제로 보는 테스트 하나 · 공백 입력의 안내를 고정하는 테스트 하나 · 정답을 보는 동안 상태가 바뀌면 초점이 옮겨질 수 있음(코드로만) |

## 리뷰 ledger
### task 02 (방문자 식별 · 시도 기록 — stakes 높음)

| 루프 | 리뷰한 SHA | 리뷰어 | 지적 → 판정 | 반영 커밋 |
|---|---|---|---|---|
| 1 | `5089aad` | Opus ∥ codex | 채택 6 · 후보 3 · 기각 1 — DB 가 없을 때 무관한 요청이 밀림(재현) · 첫 답이 한 묶음이 아님(재현) · NUL · 보관 삭제 · 03b 계약 | `900b971`(테스트) · `017e2b2` |
| 2 | `017e2b2` | Opus ∥ codex | 채택 5 · 후보 2 — 루프 1 에서 들인 쉼이 멀쩡한 DB 에서 걸림(재현) · 벽시계 · 저장한 뒤 실패로 답함 · 본문까지 읽는 목록 | `93971b6`(테스트) · `b7a6bcd` |
| 3 | `b7a6bcd` | Opus ∥ codex | 채택 2(테스트 1 · 주석 1) · 잠재 1 · 후보 2 — codex 의 쉼 지적은 Opus 의 실행에서 재현되지 않음 → 쉼을 남김 | `4585f6f`(테스트) · `79ef35c` |
| 재점검 | `79ef35c` | Opus ∥ codex | 병합을 막을 것 0 · 작은 정리 2(주석) | 주석 커밋(HEAD) |

남긴 것(알고 남김): 하루 상한의 원자성 · 헬스 전용 풀 · 보관 삭제와 같은 순간에 돌아온 방문자 · 첫 응답을 잃은 브라우저의 재전송 · 소켓 시간 제한 · 기동 중인 DB 에서 쉼이 안 걸림 · 연결 실패 직후의 풀 바닥(잠재). 03b 로 넘긴 것: 새 방문자 발급의 속도 제한 · 확인 불가 응답에 `Set-Cookie` 없음 · 주제 경로 검증 · 시도 목록의 주제 단위 질의. 04 로 넘긴 것: 저장 실패 응답에 같은 번호로 한 번 다시 · "번호가 이미 쓰임"에 새 번호로 다시.


### task 03 (쪼개기 · 퀴즈 경로 — stakes 높음)

| 회차 | 리뷰한 SHA | 리뷰어 | 판정 요지 | 반영 |
|---|---|---|---|---|
| 1 | `fae31c0` 무렵 | Opus ∥ codex | Redis 시간 제한 · 저장된 시도의 재전송 · 새 방문자 칸의 예약과 반환 등 → 명세 §20 | `2447d20` |
| 2 | `2447d20` 무렵 | Opus ∥ codex | 재전송의 정답 · 동기화 중 판 어긋남 → §21, 같은 곳을 다시 고치게 되어 정지 규칙 → §22(늘 판으로 읽는다) | `a0bca62` |
| 3 | `a0bca62` | Opus ∥ codex | 판으로 읽는 대가(복습 목록 12.7초 · git 1,573회) · git 장애가 없는 주제로 바뀜 · 읽기의 시간 제한 → §23 | 테스트 `29d9257` · 구현 `9b3fb93` |
| 재점검 | `9b3fb93` | Opus ∥ codex | 막아야 할 결함 0 · 기각 2 · 후보 2(+ 질문 2) → §24 | — |

남긴 것(알고 남김 — §24): 객체가 빠진 저장소가 "없음"으로 갈리고 기억됨(실행 재현 · 잠재) · 무작위 SHA 로 기억 밀어내기(코드) · 기억이 빈 첫 복습 목록 14.6초(786주제 실측) · `LC_ALL=C` 를 지키는 테스트 없음 · 표준 오류가 표준 출력에 섞임 · 새 방문자 한도는 앱마다 따로 셈. 회차별 종합표: 스크래치 `review-quiz03-{1,2,3}/synthesis.md`(세션 한정).
| front | 퀴즈 front 전체(`main..8c0a0f0`) | Opus ∥ codex | 기록을 이어 갈 수 없는 경우의 안내(중간 · 실행) · 캐시 머리글(낮음~중간) · 본문 상한(낮음 — codex 는 높음) · 4xx 를 퀴즈 없음으로(중간 · 코드) · 초점 · 빈 답(낮음) · 채점 없이 다음(기각) | 지금 고침 5 · 기각 1 · 후보 4 |
| front 재점검 | 반영분(`8c0a0f0..9d6618a`) | Opus | 없음(테스트의 빈 곳 둘 — 후보) | 닫음 |

## 생략한 검증

## 진행 중 결정

## 완료 요약

(2026-11-27 09:46 작성 — 조사 · 작성은 Opus 워커 · 스니펫은 `git show` 의 출력에서 복사 · 시각은 커밋의 시각 · 메인이 브랜치의 끝과 PR #42 의 상태를 git 으로 교차 확인)

(2026-11-27 09:5x 작성 — 조사 · 작성은 Opus 워커 · 스니펫은 `git show` 의 출력에서 복사 · 시각은 커밋의 시각(`git log --format='%h %ad'`)으로 — log 의 `시각` 칸은 쓰지 않았다)

### 0. 조각별로 닫혔는가 — 판정: **01 ~ 05 닫힘, 06(서버 반영 · 마감)만 남음 → 완료 요약을 쓴다**

명세 §11.3 의 조각 표(8절을 고친 것)와 §25(04 를 셋으로 나눔)를 log 와 git 에 대 보았다.

| 조각 | stakes | 닫힘의 근거(log 행 · ledger 행) | 판정 |
|---|---|---|---|
| 01 가정 실측 | — | log 12행(가정 1 · 2 실측 — 명세 §10 "끝") | 닫힘 |
| 02 방문자 식별 · 기록 | 높음 | 듀얼 루프 3 + 좁은 재점검 → "**task 02 리뷰 닫음**"(log 26행 · ledger 55-58행) | 닫힘 |
| 03a 질문 쪼개기 | 중간 | 03b 와 묶어 리뷰(log 18행 "리뷰는 03b 와 묶어서" · 30행 "task 03a + 03b 리뷰 루프 1") → "**task 03 닫음**"(log 38행) | 닫힘 |
| 03b 퀴즈 경로 | 높음 | 루프 3 + 좁은 재점검 → "**task 03 닫음**"(log 38행 · ledger 67-70행 · 명세 §24 "task 03 을 닫는다") | 닫힘 |
| 04 (04a · 04b · 04c) front 배치 · 퀴즈 흐름 | 중간 | 아래 참고 | **닫힘(근거는 05 와 같은 리뷰)** |
| 05 복습 목록 · 푸터 | 중간 | front 듀얼 1패스 + 재점검 → "**front 조각(05) 닫음**"(log 48행 · ledger 73-74행) | 닫힘 |
| 06 올리기 · 서버 반영 · 마감 | — | 시작 전 | 남음(아래 8) |

**04 의 판정**: log 에 "04 닫음"이라는 낱말은 없다. 닫힘을 알리는 줄은 48행의 "front 조각(05) 닫음" 하나다. 그래도 04 는 닫혔다고 본다. 근거는 셋이다.
1. 명세 §25 는 04 를 "각각 테스트 먼저 — 구현자와 다른 워커 · **04 전체가 끝난 뒤 듀얼 1패스**"로 정했다. 명세 §26 의 제목이 "front 리뷰(듀얼 1패스 — **04a~05**)의 반영"이다.
2. 그 리뷰의 범위는 ledger 73행의 `main..8c0a0f0` 이다. git 으로 보면 이 범위에 04a(`860accc` · `ce7d0b1`) · 04b(`7e1a128` · `74ae437`) · 04c(`b987020` · `a69a653`) · 05(`cd74c6a` · `8c0a0f0`)가 모두 든다(`git log e138dec..8c0a0f0`).
3. 리뷰가 지금 고친 다섯 가운데 넷은 04 의 몫이다 — 쿠키가 막힌 브라우저의 채점(04c) · 캐시 머리글 · 본문 상한(04a 의 중계) · 질문 목록의 4xx(04c)(명세 §26). 반영분(`8c0a0f0..9d6618a`)의 재점검이 "새 결함 0"으로 닫혔다(log 48행 · ledger 74행).

다만 log 48행의 낱말 "front 조각(05)"은 04 와 05 를 함께 닫았다는 것을 드러내지 않는다. 메인이 이 행을 "front 조각(04 · 05)"로 읽어도 되는지 확인해 주면 좋다. 화면의 단계 확인은 사용자가 04b 의 배치만 보았고(log 42행), 그 뒤는 사용자 지시로 QA 에 모았다(log 43행).

---

**무엇이 됐나**: 로그인 없이 cs 주제를 공부할 수 있다. cs 주제를 열면 가운데에 정리 글이 있고("정리 가리고 풀기"로 접을 수 있다), 오른쪽 위에 그 주제의 질문이 한 개씩 나오며, 오른쪽 아래가 "문서에게 질문" 칸이다. 서술 답을 써서 내면 그 질문의 정답이 보이고, 맞음 · 부분 · 틀림을 스스로 고른다. 쓴 답과 결과는 서버(PostgreSQL)에 남는다. 같은 브라우저로 다시 오면 이어지고, 첫 화면에 "오늘 복습할 것"이 보인다(복습 간격 1 · 3 · 7일). 모든 쪽의 푸터에는 무엇을 얼마 동안 저장하는지 알리는 고지와 "내 기록 지우기"가 있다. 지우기 전에 지워질 수를 보이고, 퀴즈 기록과 대화 이력을 함께 지운다.

서버의 약속은 이렇다.
- **식별**: 첫 답을 낼 때만 방문자 토큰 쿠키 `study_visitor` 를 준다(256비트 난수 · 서버에는 SHA-256 만 · `HttpOnly` · `Secure` · `SameSite=Lax` · 365일). 기존 `chat_session` 에도 `Secure` · `SameSite=Lax` 가 붙었다.
- **정답**: 답을 낸 그 요청의 응답과, 답을 낸 기록이 있는 질문의 다시 보기에만 실린다. cs 주제 화면의 HTML 에는 정답 글이 없다. 문서 주소로 정답 파일을 직접 여는 길은 그대로다(사용자 결정).
- **DB 가 죽어도 읽기는 된다**: 답을 낸 응답에 정답을 싣고 `saved: false` 로 "기록이 저장되지 않았습니다"를 알린다.
- **판**: 퀴즈 경로는 내용을 늘 판(SHA)을 지정해 git 에서 읽는다. 쪼갠 결과는 (판, 주제)로 기억한다. git 의 장애는 "없는 주제"가 아니라 503 `content_unavailable` 이다.
- **Redis**: backend 의 모든 Redis 명령에 1초 제한이 붙었다(채팅 포함 — Redis 가 멈췄을 때 더 빨리 포기한다).

- backend `study-note-deploy-system-backend` · `feat/study-quiz-progress`: 기준 `bfa52be`(main = origin/main) → `9b3fb93`, 커밋 20개(테스트 10 · 구현 8 · 주석만 2), 63 파일 +8246 −35.
- front `study-note-deploy-system-front` · `feat/study-quiz-progress`: 기준 `e138dec`(main) → `9d6618a`, 커밋 10개(테스트 5 · 구현 5), 48 파일 +5671 −19.
- 두 브랜치 모두 원격에 없다(`git branch -r` 에 없음). 다른 작업이 이 위에 쌓였다 — backend 는 ⑧ `feat/content-history` 와 다른 브랜치 여섯(`feat/owner-mark` · `feat/practice-hidden` 등)이 `9b3fb93` 을 담고, front 는 ⑧ `feat/content-history` · ⑤ `feat/visit-tracking` 과 다른 브랜치 넷(`feat/owner-mark` · `fix/tree-test-types` 등)이 `9d6618a` 를 담는다(`git branch --contains`).
- 커밋의 시각: backend 2026-11-24 22:52(`ba825e7`) ~ 11-25 12:01(`9b3fb93`) · front 11-25 12:34(`860accc`) ~ 23:00(`9d6618a`).

### 1. 핵심 diff

**퀴즈 경로는 내용을 늘 판으로 읽고, git 의 장애를 "없음"으로 바꾸지 않는다** (before = `bfa52be`, after = `9b3fb93` — 둘 다 backend `src/main/kotlin/xyz/junproject/backend/shared/infra/GitRepository.kt` 에서 복사)

before (`bfa52be` GitRepository.kt:66-71):
```kotlin
    override fun readFileAt(sha: String, path: String): String =
        try {
            run("git", "-c", "core.quotepath=off", "show", "$sha:$path")
        } catch (error: IllegalStateException) {
            throw java.io.FileNotFoundException("$sha:$path")   // 부재·잘못된 sha → 404 계약
        }
```

after (`9b3fb93` GitRepository.kt:77-86):
```kotlin
    /**
     * 그 판의 그 파일(요청 중의 읽기 — [requestTimeout]). git 이 "그 판에 그 파일이 없다 · 그 판이 없다"고 답한 경우만
     * FileNotFoundException(없음 — 문서 주소는 404), 그 밖의 실패(시간 초과 · 저장소가 아님 · 깨진 객체)는 IllegalStateException(장애)
     */
    override fun readFileAt(sha: String, path: String): String {
        val (exitCode, output) = execute(arrayOf("-c", "core.quotepath=off", "show", "$sha:$path"), repoDir, requestTimeout)
        if (exitCode == 0) return output
        if (NOT_FOUND_ANSWERS.any { answer -> answer.containsMatchIn(output) }) throw java.io.FileNotFoundException("$sha:$path")
        error("git 실패(show $sha:$path): ${output.take(300)}")
    }
```

이 함수를 퀴즈가 판과 주제로 기억해 쓴다(새 파일 — after 만. `9b3fb93` `src/main/kotlin/xyz/junproject/backend/quiz/usecase/QuizService.kt:205-236` 에서 복사):
```kotlin
    /** 판을 지정한 읽기 — 그 판에 그 파일이 없으면 null, 그 밖의 실패는 [ContentUnavailable] */
    private fun readAt(sha: String, path: String): String? =
        try {
            notes.readFileAt(sha, path)
        } catch (_: FileNotFoundException) {
            null
        } catch (error: Exception) {
            throw ContentUnavailable(error)
        }

    /** 지금 판의 SHA — 한 요청에서 한 번 읽어 그 값으로 읽는다(두 번 읽으면 SHA 와 글이 갈릴 수 있다). 실패는 [ContentUnavailable] */
    private fun currentHead(): String =
        try {
            notes.currentHead().trim()
        } catch (error: Exception) {
            throw ContentUnavailable(error)
        }

    /**
     * [sha] 판의 그 주제(git) — 그 판을 읽을 수 없으면(얕은 사본 · 없는 SHA · 그때 없던 주제) null. 정답 파일이 없으면 정답이 모자란 주제로 쪼개진다.
     * 퀴즈 경로는 내용을 늘 판을 지정해 읽는다 — 작업 트리는 어느 판의 글인지 보장하지 않는다(동기화는 파일을 먼저 바꾸고 지금 판의 표시를
     * 나중에 옮긴다, 명세 22). [sha] 는 [COMMIT_SHA] 를 통과한 값이거나 지금 판의 SHA.
     * 두 파일을 다 읽은 뒤에만 기억한다 — 장애([ContentUnavailable])는 기억하지 않는다
     */
    private fun topicAt(sha: String, topic: String): QuizSplitResult? {
        val key = sha to topic
        synchronized(rememberedTopics) { rememberedTopics[key] }?.let { remembered -> return remembered.content }
        val questions = readAt(sha, questionFile(topic))
        val content = questions?.let { QuizSplitter.split(it, readAt(sha, answerFile(topic)) ?: "") }
        synchronized(rememberedTopics) { rememberedTopics[key] = RememberedTopic(content) }
        return content
    }
```
이 꼴은 정지 규칙에서 나왔다(명세 §22 · log 33행). 같은 자리를 세 번 고쳤다 — ① 지금 판이면 작업 트리에서 읽기 → ② 그 틈을 닫으려고 지금 판을 한 번 더 읽기 → ③ 그래도 남는 틈. 메인은 다듬지 않고 되돌려 "늘 판으로 읽는다"로 바꿨다. 그 대가(복습 목록 최악 12.7초 · git 1,573회)는 루프 3 이 재 쟀고, 기억으로 갚았다(명세 §23).

**정답은 답을 낸 질문에만 — 다시 보기** (새 함수 — after 만. `9b3fb93` QuizService.kt:402-427 에서 복사)
```kotlin
    /** 답을 낸 지금 질문의 정답과 내 답들 — 이 방문자의 지금 질문 시도가 없으면 정답을 내주지 않는다(명세 18.2 · 19) */
    fun revisit(requestId: String, presentedToken: String?, topicValue: String?, numberValue: String?): QuizOutcome<Revisit> {
        val action = "revisit"
        val topic = topicValue?.takeIf(::isTopicPath) ?: return rejected(requestId, action, QuizRejection.INVALID_REQUEST, "topic")
        val number = numberValue?.takeIf(QUESTION_NUMBER::matches)?.toInt()
            ?: return rejected(requestId, action, QuizRejection.INVALID_REQUEST, "question number")
        val read = try {
            topicAt(currentHead(), topic)
        } catch (failure: ContentUnavailable) {
            return contentFailure(requestId, action, "topic=$topic", failure)
        }
        val content = read ?: return rejected(requestId, action, QuizRejection.NOT_FOUND, "topic=$topic")
        val split = content as? QuizSplitResult.Split ?: return rejected(requestId, action, QuizRejection.QUIZ_UNAVAILABLE, "topic=$topic")
        val question = split.questions.firstOrNull { it.number == number }
            ?: return rejected(requestId, action, QuizRejection.INVALID_REQUEST, "topic=$topic question=$number(no such question)")
        val attempts = when (val read = progress.attemptsOfQuestion(requestId, presentedToken, topic, number)) {
            is VisitorRead.Read -> read.value
            VisitorRead.NoVisitor -> return QuizOutcome.Rejected(QuizRejection.NOT_ANSWERED)
            VisitorRead.StorageUnavailable -> return QuizOutcome.Rejected(QuizRejection.STORAGE_UNAVAILABLE)
        }
        if (attempts.isEmpty()) return QuizOutcome.Rejected(QuizRejection.NOT_ANSWERED)
        val (current, outdated) = attempts.partition { it.questionHash == question.hash }
        val correctAnswer = if (current.isNotEmpty()) split.answerOf(number) else null
        requestLog.log(requestId, "quiz revisit topic=$topic question=$number attempts=${current.size} outdated=${outdated.size}")
        return QuizOutcome.Done(Revisit(topic, number, correctAnswer, current, outdated))
    }
```

**cs 주제 화면은 정답 글을 받지 않는다** (front `src/app/wiki/[...slug]/page.tsx` 에서 복사)

before (`e138dec` page.tsx:55-58 — cs 주제도 다른 주제와 같은 길로, 정답 문서까지 가져와 숨긴 탭의 HTML 에 넣었다):
```tsx
      const needed = node.docs.filter((doc) =>
        CHAPTER_KINDS.includes(doc.doc_kind) || doc.doc_kind === "readme" ||
        (!isChapter && contentDocs.length <= 1));   // 폴백(빈/단일 실패)만 전량(소량)
      await Promise.all(needed.map(async (docRef) => {
```

after (`9d6618a` page.tsx:46-57):
```tsx
  } else if (node && quizTopic !== null) {
    // cs 주제 = 정리 글 · 퀴즈 · 질문 칸. 정리 문서만 가져온다 — 질문은 퀴즈가 내고, 정답은 답을 낸 뒤에만 퀴즈가 보인다.
    // 채팅은 CsTopicView 안의 질문 칸 하나 — LayoutShell 에는 넘기지 않는다(넘기면 오른쪽 aside 와 둘이 된다).
    const [summaryRef] = documentsToLoad(node);
    const summary = summaryRef ? await fetchDoc(summaryRef.path).catch(() => null) : null;
    body = (
      <CsTopicView title={node.name}
                   summary={summary ? { path: summary.path, markdown: summary.markdown } : null}
                   quiz={<QuizPanel topic={quizTopic} />}
                   chatDocPath={summary?.path ?? null} />
    );
    wide = true;
```
after (`9d6618a` `src/features/wiki/lib/subjectDocuments.ts:5-8` — 새 파일):
```ts
/** 주제 화면(묶음 · 여러 기록 · 폴백)을 그리려고 서버가 backend 에서 가져올 문서.
 * cs 주제는 정리 문서만 — 질문 문서(퀴즈가 낸다)와 정답 문서(답을 낸 뒤에만 보인다)는 가져오지 않는다. */
export function documentsToLoad(node: TreeNode): TreeDocRef[] {
  if (isCsTopic(node)) return node.docs.filter((doc) => doc.doc_kind === "summary");
```

**쿠키가 둘이 되는 응답 — 하나로 합치지 않는다 · 기존 대화 쿠키에 `Secure` · `SameSite`**

before (`e138dec` front `src/app/api/chat/route.ts:24-25`):
```ts
  const setCookie = upstream.headers.get("set-cookie");
  if (setCookie) headers.set("set-cookie", setCookie);
```
after (`9d6618a` route.ts:25 — 같은 고침이 `chat/escalate` · `chat/history` 에도):
```ts
  copySetCookies(upstream.headers, headers);   // 쿠키가 둘이면 둘 — 하나로 합치지 않는다
```
before (`bfa52be` backend `src/main/kotlin/xyz/junproject/backend/chat/api/ChatController.kt:51-53`):
```kotlin
        response.addCookie(Cookie("chat_session", issued).apply {
            isHttpOnly = true; path = "/"; maxAge = 60 * 60 * 24 * 30
        })
```
after (`9b3fb93` `src/main/kotlin/xyz/junproject/backend/chat/api/ChatSessionCookie.kt:6-14` — 새 파일. 방문자 쿠키 `progress/api/VisitorCookie.kt:6-15` 도 같은 꼴 · 365일):
```kotlin
/** 대화 세션 쿠키 `chat_session` — HttpOnly · Secure · SameSite=Lax · Path=/ · 30일(명세 2.1). 값의 꼴은 ChatService.isSessionId */
object ChatSessionCookie {
    const val NAME = "chat_session"
    private val LIFETIME: Duration = Duration.ofDays(30)

    private fun cookie(value: String, maxAge: Duration): ResponseCookie =
        ResponseCookie.from(NAME, value).httpOnly(true).secure(true).sameSite("Lax").path("/").maxAge(maxAge).build()

    fun issue(sessionId: String): ResponseCookie = cookie(sessionId, LIFETIME)
```

이 밖의 변경:
- backend:
  - `progress/**` — 방문자 · 시도 · 채점 표 셋(`study_visitor` · `quiz_attempt` · `quiz_grade`), 저장소의 쉼(연결을 만들지 못했을 때만 5초), 보관 삭제(마지막 방문부터 1년 · 묶음으로), 하루 한 번의 예약.
  - `quiz/**` — 쪼개기 `QuizSplitter.kt`, 경로 일곱 `QuizController.kt`.
  - `RedisChatHistory.kt`(대화 이력 지우기) · `DependencyHealthController.kt`(postgres) · `application.yml`(Redis 1초) · compose · `.env.example` · 엔진 테스트 틀(`engineTest`).
  - 새 의존성 `spring-jdbc` · `HikariCP` · `org.postgresql:postgresql`(명세 §11.1).
- front:
  - 중계 `backendRelay.ts`(쿠키를 개수 그대로 · `private, no-store` · 본문 64KB · 10초) · `src/app/api/quiz/**`.
  - `quizFlow.ts`(흐름의 상태 전이) · `QuizPanel.tsx` · `CsTopicView.tsx` · `TodayReview.tsx` · `SiteFooter.tsx` · 첫 화면 · 뿌리 레이아웃.
  - 개발 의존성 5(jsdom · testing-library 넷 — 사용자 결정, 명세 §12).

### 2. 조각과 커밋

| 명세 task | 결과 | 저장소 · 브랜치 | 커밋(git 으로 확인) | 리뷰가 닫힌 근거 |
|---|---|---|---|---|
| 01 | 가정 셋의 실측 | — | — | log 12행 |
| 03a (중간) | cs 문서를 질문 단위로 쪼개 짝짓기 | backend · `feat/study-quiz-progress` | `ba825e7`(테스트) · `7f1ee5d`(구현) | 03b 와 함께 "task 03 닫음"(log 38행) |
| 02 (높음) | PostgreSQL · 방문자 토큰 · 시도와 채점의 저장 · 조회 · 삭제 · `chat_session` 속성 | backend · 같은 브랜치 | `4d98af6`(테스트) · `5089aad`(구현) · `900b971` · `017e2b2`(루프 1 반영) · `93971b6` · `b7a6bcd`(루프 2 반영) · `4585f6f` · `79ef35c`(루프 3 반영 — 테스트 1 · 주석) · `2fd6bd5`(재점검의 주석 정리) | "task 02 리뷰 닫음"(log 26행 · ledger 55-58행) |
| 03b (높음) | 퀴즈 경로 — 질문 · 답 · 채점 · 다시 보기 · 복습 목록 · 지워질 수 · 지우기 | backend · 같은 브랜치 | `38a8eca`(테스트) · `fae31c0`(구현) · `a795775` · `2447d20`(루프 1 반영) · `b98fe60`(루프 2 반영 테스트 — 그 구현은 정지 규칙으로 커밋하지 않음, log 33행) · `c2afd6f` · `a0bca62`(§22 늘 판으로 읽기) · `29d9257` · `9b3fb93`(루프 3 반영) | "task 03 닫음"(log 38행 · ledger 67-70행) |
| 04a (중간) | 쿠키를 개수 그대로 옮기는 중계 · 퀴즈 경로 일곱 · 흐름의 상태 전이 · 화면 테스트 도구 | front · `feat/study-quiz-progress` | `860accc`(테스트) · `ce7d0b1`(구현) | front 리뷰 `main..8c0a0f0` + 재점검(log 45 · 48행 · ledger 73-74행 — 위 0 의 판정) |
| 04b (중간) | cs 주제 화면의 새 배치 — 정답 글이 HTML 에 없다 | front · 같은 브랜치 | `7e1a128`(테스트) · `74ae437`(구현) | 위와 같음 · 사용자가 배치를 확인(log 42행) |
| 04c (중간) | 퀴즈 흐름(답 → 정답 → 채점 → 다음) | front · 같은 브랜치 | `b987020`(테스트) · `a69a653`(구현) | 위와 같음 |
| 05 (중간) | 오늘 복습할 것 · 푸터의 고지와 내 기록 지우기 | front · 같은 브랜치 | `cd74c6a`(테스트) · `8c0a0f0`(구현) | "front 조각(05) 닫음"(log 48행) |
| (04 · 05 리뷰 반영) | 기록을 이어 갈 수 없을 때의 안내 · 캐시 금지 · 본문 상한 · 4xx 의 구분 · 빈 답과 초점 | front · 같은 브랜치 | `c13af20`(테스트) · `9d6618a`(구현) | 재점검 "새 결함 0"(log 48행 · ledger 74행) |
| 06 | 올리기 → 서버 `.env` → DB 첫 기동 → 자리 교체 → 메모리 → 서버에서 확인 → README → 마감 | — | — | 남음(아래 8) |

### 3. 검증

- **테스트**(log 에 적힌 수 — 다시 돌리지 않음):
  - backend: 마지막 메인 재실행에서 단위 322(실패 0 · 건너뜀 1) · 엔진 40(log 37행). 건너뜀 1 은 환경 변수가 없을 때 건너뛰는 전수 확인이다(log 22 · 26행). task 02 를 닫을 때 단위 172 통과(log 26행). 03a 는 37 통과 · 전수 786주제 · 8,311질문 · 쪼갤 수 없음 0(log 18행).
  - front: 마지막 메인 재실행에서 24파일 · 356 통과 · 건너뜀 0 · 테스트 변경 0(log 47행). 중간값은 139(실패 81 — 채팅 route 의 "Set-Cookie 가 둘이면 둘"이 지금 결함 그대로 빨강) → 139 → 180(실패 35) → 180 → 229(실패 43) → 229 → 287(실패 52) → 287 → 356(실패 58) → 356(log 40-47행). tsc 오류 2건은 기존 `tree.test.ts` 의 것이다(log 40행).
  - 회차마다 테스트를 먼저 커밋했고, 빨강은 전부 새 계약이었다.
- **가정의 실측**(log 12행):
  - 가정 1: cs 786주제 · 질문 8,311개 전수에서 질문 번호와 정답 번호의 집합이 같다. 56주제(7.1% — `domain-modeling`)는 0번부터 시작한다. 그래서 쪼개는 규칙을 "같은 번호끼리"로 정했다.
  - 가정 2: backend compose 에 PostgreSQL 이 없고 관측 서버의 DB 와 이름이 겹치지 않는다. 메모리는 서버에서 다시 잰다.
- **실제 PostgreSQL · Redis · git 으로 본 것**:
  - 루프 3: 실제 PostgreSQL 과 운영과 같은 풀로 실패 꼴 일곱 · DB 재시작(200ms 간격 25초)을 돌렸다. 쉼의 결함은 재현되지 않았다(log 25행 · 명세 §17).
  - 실제 Redis 스모크: 세션 키 1,200개 삭제 · 다른 세션은 그대로 · Redis 를 멈추면 503 `not_fully_deleted`(log 29행). 실제 `redis:7` 을 `docker pause` 해도 로그 1.0초 · 지우기 4.0초(log 32행).
  - 판으로 읽기: 동기화 80번 동안 판을 지정한 읽기 1,366번이 전부 그 판의 글이었다. 같은 동안 "지금 판의 표시 + 작업 트리"는 683번 가운데 198번 어긋났다 — 옛 설계의 틈이 실재했다(log 35행).
  - 기억을 넣은 뒤: 복습 목록 첫 요청 14.6초(git 1,573회) → 둘째 40ms(log 37행).
  - 정답이 새는 길은 0 이었다(log 30행). 실제 cs 8,311질문에 정답이 섞인 질문 글이 없고, 786주제 전부 실제 git 의 옛 판 읽기와 작업 트리 읽기가 같은 결과였다.
- **front 미리보기**(log 41행): front 를 거쳐 답을 저장하면 방문자 쿠키가 front 응답에 실리고, 내 기록 1건 → 삭제 0건이 된다. 재점검은 실제 `next dev` 로 돌렸다(log 48행). 끝나지 않는 본문 → 408 · 10~11초 · 서버 메모리는 늘지 않았다. backend 가 준 `public` 캐시 머리글은 버려지고 `private, no-store` 가 나간다.
- **고장 내기**(메인 재실행 — 회차마다 1건, log 19 · 22 · 24 · 29 · 31 · 34 · 37 · 40-42 · 45 · 47행):
  - 쿠키의 `Secure` 를 끔 → 2건 실패
  - 쉼을 걸지 않음 → 2건 실패
  - 쉼을 모든 연결 실패에 → 1건 실패
  - 내용 SHA 의 꼴 검사를 느슨하게 → 1건 실패
  - Redis 시간 제한 삭제 → 3건 실패
  - 재전송의 해시 확인 제거 → 1건 실패
  - git 의 모든 실패를 없음으로 → 1건 실패
  - 쿠키를 합쳐 옮김 → 실패
  - cs 주제에서 정답 문서도 가져옴 → 2건 실패
  - 기록되지 않았을 때 정답을 숨김 → 3건 실패
  - 새 방문자에게도 복습 구역 → 2건 실패
  - 캐시 금지 값을 바꿈 → 33건 실패
- **리뷰**(Opus ∥ codex — ledger 53-74행):
  - task 02: 루프 1 채택 6 · 후보 3 · 기각 1 → 루프 2 채택 5 · 후보 2(루프 1 에서 들인 쉼이 멀쩡한 DB 에서 걸림 — 재현) → 루프 3 채택 2 · 잠재 1 · 후보 2(codex 의 쉼 지적은 Opus 의 실행에서 재현되지 않아 쉼을 남김) → 재점검 병합을 막을 것 0.
  - task 03: 루프 1 채택 5 · 후보 5 → 루프 2 채택 3 · 정지 규칙(§22) → 루프 3 채택 5 · 후보 1 → 재점검 막아야 할 결함 0 · 기각 2 · 후보 2.
  - front: 병합을 막을 보안 결함 0 · 지금 고침 5 · 기각 1 · 후보 4 → 재점검 새 결함 0.

### 4. 확인하지 않은 것

- **실제 브라우저가 Set-Cookie 둘을 둘로 받아 저장하는가**(log 40-41행): 미리보기의 front 응답에 쿠키가 실리는 것까지 봤다. 엣지를 거쳐 브라우저에 저장되는 것은 아직이다(QA 10-2 · 10-3 · 10-8).
- **front 의 10초 기한과 backend 의 최악 시간**: 기억이 빈 첫 복습 목록이 786주제에서 14.6초였다(log 37행). 기억은 자리를 바꿀 때마다 비워진다. front 중계의 기한은 10초다(명세 §25 · log 40행). 배포 직후 첫 복습 목록이 기한을 넘을 수 있다. 운영에서 잰다(명세 §26 후보 · QA 10-13).
- 동시 요청의 시간은 재지 않았다(log 37행).
- `LC_ALL=C` 를 지키는 테스트가 없다(log 37행). 컨테이너의 git 은 한국어로 답하지 않아 확인하지 못했다. 지금 결과를 바꾸지 않는 대비다.
- 실제 브라우저에서의 키보드 초점(QA 10-11) · 엣지를 거친 `Cache-Control`(QA 10-12) · 엣지 · nginx 가 `Sec-Fetch-Site` 를 바꾸는가(QA 10-10).
- 서버의 메모리 여유(가정 2 — 서버에 올릴 때 다시 잰다, 명세 §10).
- 대화 이력이 수만 항목으로 커지면 Redis 1초 제한을 넘을 수 있다(잠재 — 50,000항목 · 100MB 에서 1.1초, 명세 §21).
- 테스트가 잡지 못한 고장: 질문 목록이 지금 판을 두 번 읽음(가짜의 지금 판이 한 요청 안에서 바뀌지 않는다, log 34행 — 뒤에 명세 §23 의 테스트로 더함) · `Content-Length` 사전 검사를 지움 · 공백 입력의 안내 유지(log 47-48행 — 둘 다 테스트의 빈 곳 · 동작은 같다).

### 5. 뺀 것과 다시 더할 조건 · 받아들인 한계 · 후보

- **뺀 것**
  - 지난 답 다시 보기 화면 · 채점 고치기 · 쿠키가 꺼져 있음 표시 · 질문의 묶음 이름(log 42행). 다시 보기 화면은 route 가 열려 있고 화면이 없다(명세 §26 후보).
  - 헬스 전용 풀 · 보관 삭제 결과를 헬스에 싣기(log 19행).
  - 백업 — 이번에 만들지 않는다. 볼륨에만 둔다(명세 §7 — 잃으면 공부 기록이 사라진다는 것을 README 에 적고 후보로).
  - 로그인 · 기록 합치기(S3) · 모델 채점(S8) — 범위 밖(명세 §4). 방문자 줄에 "계정" 칸의 자리만 두었다.
- **받아들인 한계**(ledger 60 · 72행 · 명세 §20 · §24)
  - 하루 상한의 원자성(아래 7 의 `단순화:`) · 보관 삭제와 같은 순간에 돌아온 방문자 · 첫 응답을 잃은 브라우저의 재전송 · 기동 중인 DB 에서 쉼이 안 걸림 · 연결 실패 직후의 풀 바닥(잠재).
  - 쿠키 없는 답을 분당 상한만큼 보내면 그 분 동안 다른 새 방문자의 첫 답이 기록되지 않는다(주소로 세지 않기로 한 결정의 대가 — 정답은 보인다).
  - 객체가 빠진 저장소가 "없음"으로 갈리고 기억된다(실행 재현 · 잠재) · 무작위 SHA 로 기억 밀어내기(코드) · 기억이 빈 첫 복습 목록 14.6초 · 표준 오류가 표준 출력에 섞임 · 새 방문자 한도는 앱마다 따로 셈.
  - 저장소가 아직 없을 때(첫 동기화 전) `/api/doc?at=` 가 404 가 아니라 500 · 테스트가 "장애"의 예로 쓰는 git 문구 하나(`unable to read tree`)는 실제 git 이 그 상황에서 내지 않는다(명세 §24).
  - 대화나 퀴즈 한쪽의 수를 확인하지 못하면 지우기를 아예 내밀지 않는다(명세 §26 — 받아들임).
- **기각**
  - 채점하지 않고 다음 질문으로 넘어갈 수 있다 — 채점은 스스로 고르는 것이고 건너뛸 수 있다(명세 §26).
  - codex 의 "문구를 위치와 무관하게 찾음 · 줄바꿈 든 경로" · "자식이 출력을 쥠"(log 38행 — Opus 의 실행 · 코드 확인).
- **후보**
  - 쿠키의 수명(답을 낼 때만 365일로 늘어남)과 기록의 보관(마지막 방문부터 1년)의 어긋남 — 읽기만 오래 하면 쿠키가 먼저 끝나 "직접 지울 수 있습니다"가 불가능해진다(명세 §26 — backend).
  - 같은 글이 번호만 바뀐 경우를 옛 기록으로 본다(명세 §11.2 단순화).
  - 깨진 JSON 요청의 오류 응답에 입력 조각이 실릴 수 있다(기존 오류 처리기 — 명세 §19).
  - 지우기 직후 끝나는 채팅이 이력을 다시 만든다 · 분의 경계 · 들여 쓴 제목 · Redis 탐색이 전체 키를 훑는다(명세 §20).
  - `Content-Length` 사전 검사를 실제로 보는 테스트 · 공백 입력의 안내를 고정하는 테스트 · 정답을 보는 동안 상태가 바뀌면 초점이 옮겨질 수 있음(log 48행).
  - 기존 `tree.test.ts` 의 tsc 오류 2건(log 40행 — ⑤ log 의 "⑩ 06 에서 고칠 후보"). front 에 `fix/tree-test-types` 브랜치의 `082c730` "트리 테스트의 가짜 노드에 상위 폴더 경로를 채운다 — 타입 오류 둘"이 있다. 다만 그 브랜치는 ⑤ · ⑪ 의 커밋 위에 있다(`git log feat/study-quiz-progress..fix/tree-test-types`).

### 6. 더 나은 대안

log 에 근거가 있는 것:
- **작업 트리에서 읽기(명세 §20) 대신 처음부터 판으로 읽기**: 루프 1 에서 "지금 판이면 작업 트리에서 읽기"(git 프로세스 둘을 아끼는 낮은 등급의 지적)를 채택한 것이 뿌리였다. 같은 자리를 세 번 고친 뒤 되돌렸다(log 33행 · 명세 §22).
- 객체가 빠진 저장소는 "없음" 문구가 나왔을 때만 `cat-file -e` · `ls-tree` 로 한 번 더 확인하면 가를 수 있다(명세 §24).
- 기억 밀어내기는 "판 없음"을 기억하지 않고 이 길에 속도 제한을 두면 막힌다(명세 §24).

아래 7 의 `단순화:` 주석 셋이 각자 다시 더할 길을 적고 있다(잠금 · 한곳에서 세기 · 굵은 줄 가르기).

### 7. 이번 변경의 `단순화:` 주석

backend 3건(`git diff bfa52be feat/study-quiz-progress` 에서 더해진 줄을 `단순화:` 로 grep) · front 2건(`git diff e138dec feat/study-quiz-progress` 같은 grep).

- backend `src/main/kotlin/xyz/junproject/backend/progress/usecase/StudyProgressService.kt:173`
  `            // 단순화: 세고 나서 넣는다(원자적이 아니다) — 한 방문자의 요청이 동시에 몰리면 상한을 그 동시 수만큼 넘길 수 있다(1,000 에 몇 건).`
  (다음 줄 :174 `            // 정확히 막아야 하면 방문자 줄을 잠그고(SELECT ... FOR UPDATE) 세기와 넣기를 한 트랜잭션으로 묶는다.`)
- backend `src/main/kotlin/xyz/junproject/backend/quiz/domain/QuizSplitter.kt:86`
  `     * 단순화: 정답 파일의 굵은 묶음 줄(`**B. 개념**`)은 제목이 아니라서 앞 정답의 글 끝에 붙어 나온다 — 퀴즈 화면에 묶음 이름이 한 줄 더 보일 뿐이다. 정답 글에서 빼야 하면 이 함수에서 굵은 한 줄을 묶음 줄로 가른다.`
- backend `src/main/kotlin/xyz/junproject/backend/quiz/usecase/QuizService.kt:159`
  `     * 단순화: 이 앱 하나의 메모리에서 센다 — 두 자리(blue · green)가 함께 받으면 앱 전체로는 분당 상한의 2배까지, 창의 경계 앞뒤로`
  (다음 줄 :160 `     * 몰리면 1분 안에 다시 2배까지 받는다. 정확히 막아야 하면 DB(또는 Redis)의 한 곳에서 센다.`)
- front `src/features/quiz/lib/quizFlow.ts:196`
  `  // 단순화: 다시 부른 판에 새로 생긴 질문은 이번 차례에 넣지 않는다 — 주제를 다시 열면 들어온다`
- front `src/features/quiz/ui/CsTopicView.tsx:25`
  `  // 단순화: 접어 둔 채 새로 고치면 첫 순간 펼친 글이 보였다가 접힌다(트리 · 채팅의 열림과 같은 한계) — 깜빡임이 거슬리면 쿠키로 서버에 알린다`

### 8. 남은 일

- **task 06 의 차례**(명세 §11.3):
  1. 올리기 — push · PR · 병합은 묶음이 끝난 뒤 함께 확인받는다(사용자 지시 — log 43행).
  2. 서버 `.env` 에 `STUDY_DB_NAME/USER/PASSWORD` — 사용자가 넣는다(QA **0-6**). 없으면 compose 가 모든 서비스에서 멈춘다 — 자리 교체 전에(log 19행).
  3. DB 첫 기동 — 배포 에이전트는 다른 컨테이너를 띄우지 않는다.
  4. 자리 교체 → 메모리 다시 재기 → 서버에서 확인(한 주제를 풀어 기록이 남고 다시 열어 이어지는지 · 두 자리 전환 뒤에도 기록이 그대로인지 — 명세 §5) → README 둘 갱신 → 마감.
- **병합 · 배포의 순서 제약**:
  - QA **0-10** · **0-10a** — backend → front. 병합 차례와 충돌 파일은 메인이 표로 내고 사용자가 확인한다(QA **0-10b**).
  - 숨김 글의 수정 PR #42(⑧ 의 `fix/hidden-docs-read` — 열린 채 · 병합 전)가 main 에 먼저 들어가면 이 브랜치의 병합에서 `GitRepository.kt` 의 `readFileAt` 이 충돌한다(`git merge-tree` 로 확인 · ⑧ log 35행). **이 브랜치의 함수(위 1 의 `9b3fb93` :81-86)를 남기되 `"$sha:$path"` 를 `"$sha^{commit}:$path"` 로 바꾼다** — 이쪽을 그대로 고르면 수정이 조용히 되돌려진다.
  - 이 브랜치 위에 ⑧ · ⑤ 와 다른 브랜치들이 쌓여 있어 이 브랜치가 먼저 들어가야 한다.
- **QA**: 5절 **10-1 ~ 10-13**.
  - 10-2 · 10-3 · 10-8 — 실제 브라우저의 쿠키(위 4 의 첫 항목).
  - 10-7 — 푸터의 고지 문구(초안)를 사용자가 확인한다. ⑤ 의 방문 기록 고지가 함께 들어가면 문장이 하나 더해진다.
  - 10-11 — 쿠키를 끈 브라우저의 안내 · 초점.
  - 10-13 — 운영에서 답 내기 · 채점 · 첫 복습 목록의 시간(위 4 의 10초 기한).
  - 화면의 단계 확인은 이 묶음에서 QA 로 모았다(log 43행). 단추 이름 "정리 가리고 풀기" · 영역 이름 "문서에게 질문"은 워커가 정했고 사용자가 화면에서 바꿀 수 있다(log 41행).
- 마감: 위 4 · 5 · 6 · 7 을 NEXT "다음에 확인할 것"으로 옮기고 측정 로그에 1행을 적는다.

### log 와 git 의 어긋남

- **시각**:
  - log 12 ~ 36행의 시각은 커밋보다 크게 늦게(앞서) 적혀 있다 — 03a 테스트 `ba825e7` 11-24 22:52 ↔ log 11-25 10:4x(16행) · 02 구현 `5089aad` 11-24 23:35 ↔ log 11-25 14:1x(19행) · 03b 테스트 `38a8eca` 11-25 03:03 ↔ log 11-26 03:1x(29행) · 루프 3 반영 테스트 `29d9257` 11-25 11:29 ↔ log 11-26 12:1x(36행).
  - log 37 ~ 47행은 커밋과 거의 같다 — `9b3fb93` 11-25 12:01 ↔ log 11-25 12:1x(37행) · `860accc` 12:34 · `ce7d0b1` 12:43 ↔ log 12:5x(40행) · `8c0a0f0` 17:27 ↔ log 21:1x(45행 — 여기는 약 4시간 늦다) · `9d6618a` 23:00 ↔ log 23:1x(47행).
  - 그래서 log 의 시각이 36행(11-26)에서 37행(11-25)으로 거꾸로 간다. 행의 차례는 커밋의 차례와 맞다.
- **front 의 범위**: 브리핑의 "front 는 `8c0a0f0..9d6618a` 근처"는 front 리뷰의 반영분이다. 이 작업의 front 는 `e138dec..9d6618a` 의 10커밋이다(`git log`).
- **04 를 닫은 줄**: log 48행은 "front 조각(05) 닫음"이다. 리뷰의 범위(ledger 73행 `main..8c0a0f0`)는 04a ~ 05 를 모두 담는다(위 0).
- **log 에 SHA 가 없는 커밋**: backend `ba825e7` · `4d98af6` · `7f1ee5d` · `5089aad` · `900b971` · `93971b6` · `4585f6f` · `2fd6bd5` · `fae31c0`(ledger 67행에 "무렵"으로만) · `b98fe60`. front 는 04a 의 구현 `ce7d0b1` 과 리뷰 반영 테스트 `c13af20` 에 SHA 가 없다(나머지 여덟은 log 40-47행에 있다).
- **커밋하지 않은 구현 · 커밋한 테스트**: 루프 2 반영의 테스트 `b98fe60`("재전송의 정답 · 내용이 갱신되는 틈")은 커밋됐다. 그 구현은 정지 규칙으로 버렸다(log 33행). 그 테스트 위에 §22 의 테스트 `c2afd6f` 가 다시 쓰였다. log 32 · 33행은 `b98fe60` 을 적지 않았다.
- **주석만의 커밋**: task 02 의 루프 3 반영 `79ef35c` 와 재점검의 정리 `2fd6bd5` 는 둘 다 `docs(progress)` 커밋이다(주석만 — log 26행 "주석 줄만 바뀐 것 확인"과 맞다).
- **03b 구현의 줄 수**: log 29행은 "변경 6 파일(+652 −21) + 새 파일 3"이다. git 의 `fae31c0` 는 9 파일 +728 −21 이다 — 새 파일 셋의 줄을 더한 수로 보인다(따로 세지는 않았다).
- 그 밖의 파일 · 줄 수는 맞는다: task 02 를 닫을 때 로컬 커밋 11(log 26행 — 쪼개기 둘을 포함한 `ba825e7` ~ `2fd6bd5` 의 11개) · `9b3fb93` 5 파일 +161 −63(log 37행) · `ce7d0b1` 10 파일 +250 −50(log 40행).
