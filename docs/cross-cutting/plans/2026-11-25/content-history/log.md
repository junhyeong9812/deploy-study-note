# log — ⑧ 내용의 변경 이력 보기

> **시각의 정정(2026-11-27 09:30 KST — `date` 로 확인)**: 이 log 의 `시각` 칸은 메인이 시계를 확인하지 않고 어림으로 이어 적어 **실제보다 앞서 있다**(이 묶음의 log 들은 마지막 줄이 "11-30"까지 가 있었으나 실제는 11-27 아침이다 · 완료 요약을 쓰던 워커가 커밋의 시각과 대조해 찾았다). **차례는 맞다.** 실제 시각은 그 줄에 적힌 커밋의 시각(`git log`)으로 본다. 명세의 절 제목에 적힌 날짜(11-28 ~ 11-30)도 같다. 이 정정 뒤의 줄부터는 `date` 로 확인한 시각을 적는다.

설계: `../content-history-design/{findings,design,interview-questions}.md`

| 시각 | 사건 | 결과 |
|---|---|---|
| 11-25 (앞선 선택 질문) | 사용자 답 넷 | 범위: 최근 바뀐 글 + 글마다의 변경 목록 · 커밋 메시지: 제목만 · 전체 이력으로 바꾼다 · 정답 파일의 이력: cs 주제 화면에서는 보이지 않는다 |
| 11-25 13:5x | 사용자 "질문들 전부 처리해서 구현시작하자" · 명세 합의 방식: "방금 답한 내용으로 명세 확정, 전부 자율 실행" | 남은 질문(숨김 폴더만 고친 커밋)은 설계의 기본대로 "최근 바뀐 글에서 뺀다" |
| 11-25 15:0x | H0 테스트(Opus 153k) 회수 → 커밋 `7aa03db`(작업 공간 `wt/backend-history`, 브랜치 `feat/content-history` — ⑩ 의 브랜치 위) → H0 구현 워커(다른 Opus) 시작 | 메인 재실행(별도 gradle 볼륨 — 다른 워커들과 잠금이 겹쳐 워커의 첫 실행 일부가 무효였음): 단위 340 · 실패 16(전부 새 테스트 둘) · 건너뜀 1 — 보고와 일치 · **워커의 실측(호스트 git 2.43)이 설계의 전제를 고침: 깊은 저장소에 평소의 받기 `fetch --depth=50` 을 돌리면 다시 얕아진다(2,785 → 50)** → 평소의 받기에서도 `--depth` 를 뺀다(메인 승인 — 사용자 결정 "전체 이력으로 바꾼다"의 성립 조건) · 얕은 사본을 깊게 받기 10~13초 · `.git` 48M → 90M(**설계의 "16M 더"는 틀림 — 약 40M**) · 깊은 저장소의 평소 받기 0.03초 · 이미 깊은 저장소에서 `--unshallow` 는 종료 128 · 계약: 얕은지 묻기 → 얕을 때만 깊게 받기 → 평소의 동기화, 실패해도 계속하고 `historyState()` 와 동기화 상태의 `history` 칸 · 로그에 드러냄 · 동기화의 최악 시간이 명령 다섯 × 120초로 늘어남(실제 얕은지 묻기는 ms) · 워커: 참조 사본 340 초록 + 고장 내기 8건 |
| 11-25 15:5x | H0 구현(Opus 120k) 회수 → 커밋 `c82d6af` → 빈 곳 하나의 보강 테스트를 테스트 워커에게 | 메인 재실행: 단위 340 · 실패 0 · 건너뜀 1 · 변경 3파일(+47/−6) 테스트 파일 0 · 고장 내기 재실행 1건(평소의 받기에 `--depth` 를 남김 → 7건 실패) 되돌림 확인 · 워커의 실제 git 확인 다섯(컨테이너의 git 2.53 · 원격은 내용 저장소의 `file://` — GitHub 에 닿지 않음): 얕은 사본 50 → 2,785 · 15.1초 · 한 번 더 동기화해도 다시 얕아지지 않고 0.2초 · 원격이 닿지 않으면 동기화 실패 + problem · 빈 폴더에서 새로 받기 29.5초 · **빈 곳: 원격 자체가 얕으면 깊게 받기가 성공(종료 0)해도 얕은 채로 남는데 "깊다"고 쥔다** → 메인이 정함: 깊게 받은 뒤 `.git/shallow` 파일이 남아 있으면 `shallow=true` + "아직 얕다"(git 명령을 더 띄우지 않는다) → 명세에 더하고 테스트 먼저 · 되돌리면: 옛 코드가 깊은 저장소에서 다시 얕게 만든다(데이터 손실 아님 — 새 코드를 올리면 다시 깊어진다) · 확인 안 된 것: GitHub 원격 · 서버 볼륨에서의 시간, 시간 초과로 끊긴 깊게 받기가 남기는 임시 팩 파일 |
| 11-25 17:2x | H0 보강 테스트 회수 → 커밋 `3af8411` → 구현 워커 재개 | 결정: 깊게 받은 뒤에도 `.git/shallow` 가 남으면 `shallow=true` · "아직 얕다"(원격이 얕은 경우 — 성공으로 꾸미지 않는다) · 메인 재실행: 345 중 실패 3(새 계약) · 건너뜀 1(기존) |
| 11-25 18:1x | H0 보강 구현 회수 → 커밋 `5fde82a` → 리뷰(중간 — 듀얼 1패스) 시작 | 메인 재실행: 단위 345 · 실패 0 · 건너뜀 1(기존) · diff 범위 = `GitRepository.kt` +12/−2 · README 1줄 · 고장 내기(얕음 판정을 뺌) → 3건 실패 · 원복 확인 · **가정 실증(실제 git)**: 얕은 원격(깊이 10)에서 받은 저장소는 `fetch --unshallow` 가 0 으로 끝나도 `.git/shallow` 가 남고(커밋 10) 전체 원격에서는 없어진다(커밋 30) |
| 11-25 18:4x | H0 리뷰 종합(Opus 실제 git ∥ codex) → 명세에 반영 절 → 테스트 워커 | **둘이 함께 짚음(중간 · 실행 재현)**: 시간 초과로 git 을 곧바로 SIGKILL → `.git/shallow.lock` 이 남아 그 뒤 깊게 받기가 매번 128 로 실패(동기화 1 `git timeout` → 2 · 3 `shallow.lock: File exists`) · 평소 동기화는 계속 됨 · SIGTERM 이면 잠금이 지워짐(실측) · 테스트는 전부 가짜 git 이라 "다음 동기화에서 다시 성공"이 초록(그린 위장) → 지금 고침 4 · 기각 1(`.git` 이 파일인 경우) · 후보 3 |
| 11-25 19:5x | 사용자 지시: "우선 전체 다 진행하고 한번에 배포해놓고 QA진행하도록 하자. 그리고 지금과 같이 확인해야되는 체크포인트는 QA문서형태로 작성하고" | 화면 확인을 기다리지 않고 다음 조각으로 간다(메인의 이해 — 단계별 화면 확인은 이 묶음에서는 QA 로 모은다) · 점검 항목은 `../qa-checklist.md` 에 더한다 · push · PR · 병합 · 서버 조작은 전체가 끝난 뒤 묶어 확인을 받는다 |
| 11-25 20:0x | H0 리뷰 반영 테스트(Opus 150k) 회수 → 커밋 `10c2073` → 구현 워커 | 메인 재실행(git 을 설치한 컨테이너): 360 중 실패 10 · 건너뜀 1(기존) · **실제 git 테스트 3건은 건너뛰지 않고 돌았다**(그 가운데 "시간 초과 뒤 잠금이 남지 않는다"가 지금 구현에서 의도대로 빨강) · 정함: 깊게 받기 상한의 설정 `STUDY_NOTE_DEEPEN_TIMEOUT_SECONDS`(잘못된 값이면 300 + 경고) · 요청 중 읽기는 기다림 없이 곧바로 끊는다(5초 계약 유지) · Dockerfile 의 test 단계에 git 설치 · 워커가 찾은 것: 컨테이너의 PID 1 이 java 면 고아 프로세스가 좀비로 남아 `isAlive` 가 끝나지 않는다 |
| 11-25 23:2x | H0 리뷰 반영 구현(Opus 122k) 회수 → 커밋 `2576d02` → 테스트 보강(같은 테스트 워커 — 세션 끊김으로 재개) → 커밋 `cc4c668` → 다음: 재점검 1회 | 구현 회수: 360 통과 · 건너뜀 1(기존) · 실제 git 3건 실행 · 고장 내기(깊게 받기 상한을 평소 것으로) → 6건 실패 · 원복 / **구현 워커가 스스로 알린 빈 곳 둘**: 실제 git 잠금 테스트가 "곧바로 강제 종료"로 되돌려도 통과(1초 상한이 잠금을 쥐기 전에 옴) · 요청 중 읽기를 지키는 테스트 없음 → 보강: 느린 원격으로 묶음을 10초 남짓 받게 하고 별도 스레드가 잠금을 관찰(581ms 에 보임 — 관찰되지 않으면 "전제가 서지 않는다"로 실패) · 종료 신호를 무시하는 가짜 git 으로 읽기 2건 / 보강 회수: 362 통과 · 건너뜀 1 · 실제 git 3 · 읽기 10 실행 · **메인이 스크래치 사본에서 고장 내기 재실행**(종료 신호를 뺌) → 5건 실패 — 실제 git 잠금 테스트 포함 · 작업 공간 변경 0 |
| 11-26 11:1x | H0 재점검(Opus — 실제 git 2.53 으로 실행) → **H0 닫음(결함 0)** → 다음: H1 | 처음 리뷰의 재현(깊게 받기가 시간 초과로 끊긴 뒤 `.git/shallow.lock` 이 남음)이 다시 나오지 않음: 4.3초에 HEAD 를 돌려주고 잠금 · 남은 git 프로세스 0 · 실제-git 잠금 테스트 5/5 통과(8.1~8.3초 — 잠금은 0.66초에 보이고 상한 2.5초) · 전제를 깨는 고장 내기 셋이 모두 실패(SIGKILL 만 쓰게 되돌림 → "잠금을 남겼다" · 시간 초과가 안 나게 → 단언 실패 · 잠금이 생기기 전에 끊음 → "전제가 서지 않는다") · 새 WARN 에 원격 주소 없음 · 알고 둘 것(코드로만 → QA 8절): 배포 · 재시작으로 컨테이너가 내려가면 도는 git 이 SIGKILL 로 죽어 잠금이 남을 수 있다(남은 잠금은 지우지 않고 `problem` 에 드러낸다 — 판정된 범위) · 두 자리가 동시에 동기화하면 늦은 쪽의 문구가 "잠금 파일이 남아 있다"(실제로는 도는 중 — 기존 후보에 붙임) |
| 11-26 13:0x | H1 테스트(Opus 299k) 회수 → 커밋 → 구현 워커 · 정한 계약을 명세 "H1 — 테스트 설계에서 정한 것"에 | 메인 재실행(git 을 설치한 컨테이너): 403 중 실패 36(전부 새 계약 — 뼈대가 `TODO`) · 통과 366 · 건너뜀 1(기존) · 실제 git 클래스 11건이 건너뛰어지지 않고 돎 · main 의 변경 = 포트의 자료형 · 뼈대 · `SyncService` 의 다섯째 인자 · 워커: 참조 사본에서 새 테스트 초록 · 고장 내기 19건 잡힘(본문 노출은 처음 고장이 결과에 닿지 않아 방식을 바꿔 다시 잡음) · 메인이 정함: 정답 파일의 이력도 backend 는 낸다(감추기는 H2 · H3) · 재시작 직후의 `complete:false` 는 화면에서 "확인하는 중"으로 · 옛 `/api/history` 는 front 에 쓰는 곳 0(grep) · 워커가 확인하지 못한 것 → 리뷰에: 실제 내용 저장소 크기에서의 시간 · 공백 · 한글이 든 경로의 git 출력 · 동시 상한 테스트의 흔들림 · 참조 구현의 전체 재실행 |
| 11-26 14:5x | H1 구현(Opus 218k) 회수 → 커밋 → 테스트의 빈 곳 둘을 메운 뒤 리뷰(중간 — 듀얼 1패스) | 메인 재실행(git 을 설치한 컨테이너 · 결과 폴더를 지우고): 403 통과 · 건너뜀 1(기존) · 테스트 변경 0 · 고장 내기(스크래치 사본 — 동기화의 이력 갱신 호출을 뺌 · 적용 확인) → `SyncHistoryTest` 1건 실패 · 워커: 실제 내용 저장소의 사본(2,785 커밋 — 원본은 읽기만)에서 최근 변경 0.14~0.27초 · 글 하나 0.06~0.78초 · **두 번 옮겨진 글 2.1초**(상한 5초 — 서버에서는 재지 않음 → QA) · 한글 · 공백 · 따옴표가 든 경로가 바르게 읽힘(실제 git) · 고장 내기 5건 잡힘 · **워커가 찾은 테스트의 빈 곳 둘**: pathspec 마법을 끄는 옵션을 빼도 계약 테스트 0건 실패(빼면 `cs/*.md` 가 다른 글의 이력을 끌어옴 — 실제 git 으로 확인) · 이력 읽기에 기다림을 붙여도 0건 실패 → 테스트 워커에게 · 남긴 것: 쓰는 곳이 없어진 `recentCommits`(테스트의 가짜가 override — 테스트와 함께 지운다) · 알고 둘 것: `--follow` 가 비슷한 다른 파일을 옛 이름으로 잡는 경우가 실제 저장소에 한 건 · 제목에 0x1e 가 들면 잘못 읽힘(만나지 않음) |
| 11-26 15:2x | H1 테스트의 빈 곳 메우기(Opus 320k) 회수 → 커밋 → 리뷰(중간 — Opus ∥ codex 1패스) | 메인 재실행(git 을 설치한 컨테이너): 409 통과 · 건너뜀 1(기존) · 지운 이름(`recentCommits` · `CommitInfo`)의 남은 곳 0(grep) · 워커: 새 테스트 6 — 앞서 살아남은 고장 둘을 사본에 넣으면 이번에는 5건 빨강("글로브가 다른 글의 판을 끌어왔다" 2 · "상한 뒤에 기다렸다: 5.4초" 3) · 테스트가 드러낸 것: `PathGuard` 는 pathspec 마법(`:(glob)…` · `:(top)../…`)을 거의 막지 못한다 — git 쪽의 `--literal-pathspecs` 가 유일한 방어였고 이제 실제 git 테스트가 지킨다 · 확인하지 않은 것: 단계별 테스트의 1.6초 여유가 부하에서 흔들리는지 |
| 11-26 16:2x | H1 리뷰(Opus 221k — 실제 git · 스프링을 띄워 실행 ∥ codex) 종합 → 명세 "H1 리뷰의 반영" → 테스트 워커 | **높음(실행) — 이 작업 밖의 기존 결함**: `GET /api/doc?path=./docs/secret.md` 가 숨김 글의 내용을 200 으로 냄(`PathGuard` 가 `.` 마디를 막지 않음 — **운영 중인 main 에 같은 코드**, 메인이 `git show main:` 으로 확인) · H1 의 새 경로는 404 로 막혀 있음 → 지금 고치되 따로 떼어 낼 수 있는 커밋으로 · 사용자에게 알림 / 중간(실행): 첫 요청의 `synchronized` 안 git 이 가상 스레드의 캐리어를 붙잡아 앱 전체가 멈춤(동시 28 → 다른 작업이 30초 동안 시작 못 함) / codex: 세 단계가 각각 5초(요청은 15초까지) / **둘이 함께(실행)**: 제목의 0x1e 로 커밋이 조용히 빠짐 / 낮음~중간(실행): 느린 글로 4자리를 채우면 다른 사람의 이력이 503(문서 읽기는 멀쩡 — 후보: H3 의 front 가 앞에서 쥔다) → 지금 고침 4 · 받아들임 2 · 후보 4 · 확인된 것(실행): 숨김 경계의 옮김 · 숨김만 고친 커밋 · 빈 커밋 · 모드만 바뀐 커밋 · 한글 · 이모지 · 제어 문자 제목 · 세마포어는 실패 100 + 시간 초과 100 뒤에도 4 · 단계별 시간 테스트는 부하에서 10/10(최대 0.96초) · 무작위 글 30개의 이력 평균 0.95초 · 최대 2.98초 |
| 11-26 17:3x | H1 리뷰 반영 테스트(Opus 388k) 회수 → 커밋 둘(숨김 글의 테스트를 따로) → 구현 워커 | 메인 재실행(git 을 설치한 컨테이너): 427 중 실패 12(전부 새 계약 — `PathGuard` 1 · 숨김 글 읽기 4 · 첫 계산 4 · 한 기한 1 · 0x1e 2) · 건너뜀 1(기존) · **테스트가 드러낸 것: 채팅의 세 경로(`/api/chat` · `/escalate` · `/history`)도 `./docs/…` 를 받아들였다**(리뷰어는 `/api/doc` 만 재현 — 워커가 `PathGuard` 를 쓰는 곳을 전부 찾음) · 숨김 글의 테스트 둘은 H1 의 새 코드에 기대지 않는다(워커가 main 과 대조 — main 으로 따로 옮길 수 있다) · 실제 파일 · 실제 git 으로 읽고, 막지 않으면 정말 읽힌다는 것을 먼저 확인 · 정한 계약: 점 마디 · 빈 마디는 422 · 실패는 5초 쥔다 · 0x1e 는 제목에 그대로 두고 NUL 의 자리로 해석(40자 16진처럼 보이는 조각이 제목에 있어도 가짜 커밋 없음) · 기존 테스트 하나를 새 계약으로 좁힘("실패를 쥐지 않는다" → 쥔다) · 워커: 참조 사본 427 통과 · 고장 내기 세 묶음 빨강 · 좁은 곳 둘: 빈 마디만 놓치는 고장은 단위 표만 잡는다 · 가상 스레드 테스트는 `synchronized` 꼴만 잡는다(JDK 24 이상에서는 저절로 초록) |
| 11-26 18:2x | H1 리뷰 반영 구현(Opus 266k) 회수 → 커밋 둘(숨김 글의 수정을 따로) → 재점검 1회 | 메인 재실행(git 을 설치한 컨테이너): 427 통과 · 건너뜀 1(기존) · 테스트 변경 0 · 고장 내기(스크래치 사본 — `PathGuard.kt` 를 고치기 전으로 · 적용 확인) → 5건 실패(숨김 글 읽기 4 · 표 1 — 남은 둘은 "막지 않으면 정말 읽힌다"의 준비와 공개 글 회귀라 통과가 맞다: 메인이 테스트 이름으로 확인) · **숨김 글의 수정은 `PathGuard.kt` 한 줄**(마디 검사에 `.` 과 빈 마디) — 테스트 `7775a23` 과 이 수정 커밋 둘만 main 으로 옮기면 먼저 배포할 수 있다(README 는 다른 번호와 섞여 뒤 커밋에 둠) · 워커: 스프링을 실제로 띄워 `./docs/secret.md` · `.//docs/…` · 인코딩된 꼴 · 옛 판 · 이력 경로 모두 422 · 응답에 숨김 글의 낱말 없음 · 고장 내기 4건 잡힘 · 채팅 경로는 띄운 앱이 아니라 테스트로만 |
| 11-26 18:5x | H1 재점검(Opus — 스프링 · 실제 git · 실제 내용 저장소의 사본으로 실행) → 명세 "H1 재점검의 반영" → 테스트 워커(하나) | 리뷰의 넷은 재현되지 않음: 숨김 글을 겨눈 경로 열다섯 가지(점 마디 · 빈 마디 → 422 · 역슬래시 · U+FF0E · U+2024 · 탭 · 두 번 인코딩 · NUL → 404)가 모두 읽지 못함 · 채팅 넷 422 · **내용 저장소의 `.md` 9,066 경로 가운데 새로 거절되는 것 0** · 가상 스레드 28개: git 1번 · 나머지 27은 곧바로 실패 · 다른 작업 지연 0ms · 늦게 끝난 계산이 새 판을 덮지 않음 · 세 단계 0.45초씩 + 상한 1초 → 1,008ms 에 시간 초과 · 0x1e · 탭 · 줄바꿈이 든 이름 · 형이 바뀐 파일 · 서브모듈 · 병합에서 어긋남 0 · 실제 저장소: 최근 변경 175ms · 글 30개의 이력 장애 0 / **새로 찾은 기존 결함(중간~높음 · 실행)**: `/api/doc?path=secret.md&at=<docs 폴더의 tree id>` 가 숨김 글을 200 으로 냄(`at` 이 커밋이 아닌 객체도 받음) → 지금 고침(따로 떼어 낼 수 있게) · 리뷰어의 말: 내용 저장소의 원격이 공개라면 숨김은 "사이트에서 안 보이게"의 선이다(사용자가 판단 — QA 0-14) |
| 11-26 20:0x | H1 재점검 반영 테스트(Opus 418k) 회수 → 커밋 → 구현 워커(한 줄) | 메인 재실행(git 을 설치한 컨테이너): 436 중 실패 4(새 파일 3 — `docs` 폴더의 tree id 로 숨김 글이 실제로 읽힘 · 루트 tree 로 공개 글이 읽힘 · `/api/doc` 200 + 바꾼 단언 1) · 건너뜀 1(기존) · 변경 = 새 테스트 파일 하나 + 기존 단언 한 줄 · **메인이 정함**: 수정을 넣으면 깨지는 기존 단언(git 에 넘기는 인자의 글자를 그대로 봄)은 새 꼴로 바꾼다 — 객체 종류를 확인하는 git 호출을 하나 더 띄우는 길은 택하지 않음 · **퀴즈에도 같은 입구**: 답을 낼 때의 `content_sha` 를 꼴(40 · 64자 16진)로만 검사 — 같은 함수라 한 곳의 수정으로 함께 막힘(퀴즈 경로를 끝까지 타는 테스트는 없다 — 공유 함수의 테스트가 지킴) · 주석 달린 태그는 가리키는 커밋으로 풀어 받는다(숨김 판정은 그대로) · 워커: 참조 사본 436 = 통과 435 · 건너뜀 1 · 반쯤 고친 고장(40자일 때만 묶음) → 2건 빨강 |
| 11-26 21:1x | H1 재점검 반영 구현(Opus) 회수 → 커밋 → **H1 닫음**(다음: H2 · H3 — front) | 메인 재실행(git 을 설치한 컨테이너): 436 = 통과 435 · 건너뜀 1(기존) · 변경 = `GitRepository.readFileAt` 의 한 줄(`$sha^{commit}:$path`)과 주석 · 고장 내기(스크래치 사본 — 그 줄을 되돌림 · 적용 확인) → 새 테스트 3건 실패 · 워커: 스프링을 띄워 `at=<docs 폴더의 tree id>`(40자 · 7자) · 숨김 글의 blob id → 404 · 정상 커밋 → 200 · 응답에 숨김 글의 낱말 없음 · 재점검 뒤의 반영은 한 줄이라 다시 리뷰하지 않고 회수로 닫는다 · **숨김 글 노출의 수정을 main 으로 먼저 옮기려면**: `7775a23`(테스트) · `3c36b8e`(`PathGuard.kt` 한 줄)은 그대로 옮길 수 있고, 둘째 길(`70a8464` 의 테스트 · 이 커밋)은 `GitRepository.kt` 가 이 브랜치에서 많이 바뀌어 main 에는 같은 한 줄을 손으로 넣는다 — QA 0-14 에서 사용자가 고른다 |
| 11-27 14:1x | H2 · H3 테스트(Opus 443k — front 새 작업 공간 `feat/content-history`, ⑩ 브랜치 `9d6618a` 위) 회수 → 커밋 `d51cef8`(H2) · `bff9023`(H3) → 구현 워커 · 정한 것을 명세에 | 메인 재실행: 29파일 · 454 중 실패 87(전부 새 계약 — 뼈대가 `not implemented`: 처리되지 않은 거부 1건도 그 뼈대) · 통과 367(기존 343 모두) · 건너뜀 0 · tsc 는 기존 2건뿐 · 기존 파일 변경 0 · 워커: 참조 사본 454 통과 · 고장 내기 31건 잡힘 · backend 의 실제 계약을 파일로 확인(글쓴이 · 메일 칸은 없다 · 정답 글의 이력도 낸다 → front 가 뺀다) · 설계와 다르게 정한 것(받아들임): 옛 판 주소는 지금 글의 경로 + `at`(front 가 이력으로 커밋임을 확인) · 옛 판에는 퀴즈 · 채팅 없음 · 이력 단추는 화면의 끝(⑩ 의 키보드 순서 테스트 — QA 에서 자리 확인) · 링크는 Header 하나 · 확인하지 않은 것: 실제 Next 서버의 렌더 · backend 실물과의 스모크 |
| 11-27 15:0x | H2 · H3 구현(Opus 344k) 회수 → 커밋 `17aeb36`(H2) · `877c883`(H3) → 리뷰(중간 — 듀얼 1패스: Opus 실행 ∥ codex) | 메인 재실행: 29파일 · 454 통과 · 실패 0 · 건너뜀 0 · 처리되지 않은 오류 0 · tsc 는 기존 2건뿐 · 테스트 변경 0 · 새 파일 넷(`historyCache.ts` 70 · `historyText.ts` 22 · `RecentChangesView.tsx` 95 · `OldRevisionView.tsx` 33) · 기존 파일: `wiki/[...slug]/page.tsx` +49 −3 · `tree.ts` +16(열 수 있는 글의 판정 `openableDoc` — front 에 기존 판정이 없어 새로 두고 셋이 함께 씀) · `CsTopicView.tsx` +4 · `Header.tsx` +1 · 고장 내기(스크래치 사본 — 정답 글을 거르지 않게 · 적용 확인) → 8건 실패 · 워커: `next build` 성공 · 고장 내기 10건 잡힘 · 명세와 다르게 정한 것(받아들임): 중계는 backend 의 `history.problem` 글을 싣지 않는다(서버의 경로가 들 수 있다) · `단순화:` 주석 둘(이력 1,000개 · 옛 판 200개를 넘으면 통째로 비움) · 확인하지 않은 것: 실제 backend · 브라우저로 끝에서 끝까지(QA) |
| 11-27 15:3x | H2 · H3 리뷰 종합(Opus 272k — 실제 Next 서버 + 가짜 backend + 헤드리스 Chrome ∥ codex — 읽기만) → 명세 → 테스트 워커 | 병합을 막을 결함 0 · Opus: 옛 이름이 `analyze.md` 인 판이 열림(낮음~중간 · 실행 — 실제 저장소에 47개 · 그 판은 빈 파일) · 제목의 U+202E(낮음 · 실행) · 이름이 바뀐 옛 판의 상대 링크(낮음 · 실행 → 후보) / codex: 옛 판의 숨김 경로(기각 — backend 가 404 · Opus 가 실행으로 확인) · 중계의 `public, max-age=60`(Opus 의 물음과 같음 → 지금 고침) → 지금 고침 4 · 기각 1 · 후보 3 · 확인된 것(실행): `/recent` 에 정답 · 숨김 · 지운 글이 없음 · 경로의 꼴 여덟 가지가 422 · `at` 의 틀린 꼴 열 가지가 404 · 펴기 전 호출 0 · 옛 판에서 퀴즈 · 채팅 호출 0 · 받는 도중 다른 글로 옮겨도 낡은 응답이 붙지 않음 · 쥠보다 트리 판정이 먼저 |
| 11-27 16:0x | H2 · H3 리뷰 반영: 테스트 `a352724`(Opus 468k — 462 중 실패 8: 메인 재실행) → 구현(Opus 364k) 회수 → 커밋 → 재점검 1회(Opus — 반영분만) | 메인 재실행: 29파일 · 462 통과 · 실패 0 · tsc 는 기존 2건뿐 · 테스트 변경 0 · 변경 +27 −19(`page.tsx` +7 −2 · `tree.ts` +4 −3 · `historyText.ts` · `route.ts` · `RecentChangesView.tsx` +9 −6 · README) · 고장 내기(스크래치 사본 — 읽은 답의 `doc_kind` 판정을 뺌 · 적용 확인) → 실패를 봄 · **메인이 실코드로 확인**: backend 의 `/api/doc?at=` 는 청한 경로(그 판의 경로)로 `DocClassifier.classify` 를 해 `doc_kind` 를 싣는다(`ContentController.kt:73` — 워커가 "가짜로만 봤다"고 적은 것) · 워커가 지시 밖에서 더한 것(받아들임): 정답 파일 이름에 `analyze.md`(backend 의 표와 같게 — 이력 단추에도 걸린다) · 리뷰가 찾은 테스트의 빈틈(`3-answer.md` 판을 backend 를 부르기 전에 404)도 고정됨 |
| 11-27 16:3x | H2 · H3 재점검(Opus — 실제 Next 서버 + 가짜 backend + 헤드리스 Chrome) → **H2 · H3 닫음**(다음: H5 서버 반영 — 마지막 일괄 배포 · QA 7절) | 결함 0 · 옛 이름이 `analyze.md` 인 판 404(backend 를 부르지 않음) · 답의 `doc_kind` 가 answer 인 판 404 — 두 번째는 쥠에서 꺼낸 답을 다시 보고 막음(backend 호출 1) · 정답이 아닌 옛 이름 판은 200 · **실제 저장소에 지금 `analyze.md` 인 파일 0개**(더한 이름이 지금 글에 닿지 않는다) · backend 의 정답 이름은 둘뿐 — front 와 같다 · 제목의 U+202E 사라짐 · 머리는 성공 · 쥔 답 · 404 · 422 모두 `no-store` 이고 그동안 backend 호출 0 · 섞인 차례의 날짜가 두 묶음 · key 경고 0 · 사본 462 통과 · `next build` 성공 / 받아들임: 서식 문자를 빼며 ZWJ 도 빠져 이어 붙인 이모지가 낱낱으로 보인다(커밋 제목에서 드물다 — 거슬리면 방향 문자만 빼게 좁힌다: NEXT) |
| 11-27 22:1x | 사용자 답(QA 0-14 — 숨김 폴더의 글이 운영 사이트에서 읽힘): "1번은 수정하는게 맞다고 생각해." | 고친다 — backend main 위의 따로 뗀 브랜치로 준비한다(⑧ 브랜치의 `7775a23` + `3c36b8e` 와 둘째 길의 한 줄). push · PR · 배포는 준비되면 따로 확인받는다(메인의 이해: "먼저 반영"을 뜻하는지는 그때 함께 묻는다) |
| 11-27 23:4x | 숨김 글이 읽히는 두 길 — **운영 main 위의 따로 뗀 수정**(backend 새 브랜치 `fix/hidden-docs-read` — `bfa52be` = main = origin/main 위 · Opus 328k: H1 구현 워커가 ⑧ 의 테스트 · 수정을 옮김) 회수 → 테스트 · 수정으로 갈라 커밋 → 리뷰(Opus) | 메인 재실행: 77 통과 · 실패 0 · 건너뜀 0 · 변경 = main 코드 두 파일 세 줄(`PathGuard.kt` 의 마디 검사 · `GitRepository.readFileAt` 의 `^{commit}`) + 테스트 셋(새 파일 둘) · 워커: 수정 전에 새 테스트 8건이 빨강(숨김 글이 200 으로 실제로 나옴) · 고장 내기 2건 잡힘 · **호출처 전수**: `/api/doc`(지금 판 · 옛 판) · 채팅 세 경로 — 공유 지점 두 곳에서만 고침 · 퀴즈의 `content_sha` 는 main 에 없다(⑩ 에만) · 설정 · 데이터 변경 없음 · 되돌리기 = 두 커밋 revert · **병합 때 주의**: ⑩ 브랜치와 `GitRepository.kt` 가 충돌한다 — ⑩ 의 함수를 남기되 `"$sha:$path"` 를 `"$sha^{commit}:$path"` 로 바꿔야 한다(⑩ 쪽을 그대로 고르면 수정이 조용히 되돌려진다 — 새 테스트가 잡는다) · 메인이 확인: 운영 front(main)는 `/api/doc?path=` 에 트리 · 주소에서 온 경로를 `encodeURIComponent` 로 보낸다(`./` 를 직접 만드는 곳 없음 — 본문 안 상대 링크의 풀이는 리뷰에 넘김) |
| 11-28 00:3x | 숨김 글 수정의 리뷰(Opus 295k — 이 판의 스프링을 띄워 HTTP 로 ∥ codex — 읽기만) → 사용자에게 push · 배포 확인을 받는다 | 결함 0(둘 다) · **두 길이 닫힘**(실행): 경로 꼴 여덟이 422 · 꼴 일곱이 404 · `at=` 의 tree · blob id 가 404 · 커밋과 주석 달린 태그 객체는 200 · `at` 에 끼워 넣는 꼴 아홉이 422 · 채팅 세 경로 422 · **운영 회귀 0**: 실제 글 9,066개가 새 규칙에서 거절 0 · 운영 front(main `e138dec`)의 링크 풀이를 옮겨 본문 링크 57,224개 가운데 실제로 있는 글로 가는 30,156개에서 걸리는 것 0(없는 대상을 가리키던 106개는 404 → 422) · ⑩ 과의 병합을 흉내 내 `^{commit}` 을 잃게 하면 새 테스트 3건이 잡는다 / 남는 길(둘이 함께 — 후보 · 지금 영향 없음): 숨김 폴더를 가리키는 심볼릭 링크(실제 내용 저장소에 링크 0개) · 리뷰어의 판단: 배포해도 된다 |
| 11-28 01:0x | 사용자 확인("지금 push + PR까지") → push 전 범위 대조(origin/main 대비 파일 다섯 — 말한 범위와 같음 · 커밋 둘 · 작성자 · 메시지에 AI 표기 없음) → `git push -u origin fix/hidden-docs-read` → PR | **PR #42**(`junhyeong9812/study-note-deploy-system-backend` — main 대상 · 열림): 병합은 사용자가 한다 · 병합되면 배포가 돈다 — 그 뒤 운영에서 두 길이 닫혔는지와 정상 글이 열리는지를 확인한다(사용자가 알려 주면) |

## 리뷰 ledger
| 1 | H0 (`7aa03db^..5fde82a`) | Opus ∥ codex | 시간 초과 뒤 잠금이 남아 영영 얕음(중간 · 실행 재현) · 가짜 git 만 쓰는 테스트(낮음~중간) · 되풀이 비용(낮음) · `.git` 파일(기각) | 지금 고침 4 · 기각 1 · 후보 3 |
| H0 재점검 | 반영분(`5fde82a..cc4c668`) | Opus | 없음 | 닫음 |
| H1 | 변경 이력 API(`cc4c668..22570a0`) | Opus ∥ codex | `./docs/` 로 숨김 글 읽기(높음 · 기존 결함 · 실행) · 가상 스레드 붙잡기(중간 · 실행) · 단계마다 5초(codex 중간) · 0x1e(낮음 — codex 중간 · 실행) · 이력 경로의 자리 채우기(낮음~중간 — 후보) | 지금 고침 4 · 받아들임 2 · 후보 4 |
| H1 재점검 | 반영분(`22570a0..047616c`) | Opus | 반영분의 결함 0 · 옛 판 읽기의 `at` 에 tree id(중간~높음 — 기존 결함 · 실행) · 서브모듈 자리(그대로 둠) | 지금 고침 1 |
| H2·H3 | front 의 이력(`9d6618a..877c883`) | Opus ∥ codex | 옛 이름이 정답인 판(낮음~중간) · 서식 문자(낮음) · 공유 캐시(둘) · 같은 날짜의 묶음(코드) · 숨김 경로(기각) | 지금 고침 4 · 기각 1 · 후보 3 |
| H2·H3 재점검 | 반영분(`877c883..dba4d44`) | Opus | 없음(ZWJ — 받아들임) | 닫음 |
| 숨김 글 수정 | `bfa52be..dc6c224`(backend `fix/hidden-docs-read`) | Opus ∥ codex | 심볼릭 링크(둘 — 후보 · 저장소에 링크 0) | 결함 0 — 배포는 사용자 확인 뒤 |

## 생략한 검증

## 진행 중 결정

## 완료 요약

(2026-11-27 09:46 작성 — 조사 · 작성은 Opus 워커 · 스니펫은 `git show` 의 출력에서 복사 · 시각은 커밋의 시각 · 메인이 브랜치의 끝과 PR #42 의 상태를 git 으로 교차 확인)

(2026-11-27 09:3x 작성 — 조사 · 작성은 Opus 워커 · 스니펫은 `git show` 의 출력에서 복사 · 시각은 커밋의 시각(`git log --format='%h %ad'`)으로 — log 의 `시각` 칸은 쓰지 않았다)

**무엇이 됐나**: 사이트 머리에 "최근 바뀐 글"(`/recent`) 링크가 생긴다. 그 쪽은 내용 저장소의 최근 커밋을 서울 날짜마다 묶어 보인다. 지금 트리에 있고 정답이 아닌 글만 나오고, 커밋 제목은 글자만 남긴다(메일 주소는 `[메일 가림]`, 제어 · 서식 문자는 빼고 200자까지). cs 주제 화면 끝에는 "변경 이력" 단추가 있다. 펴기 전에는 아무것도 부르지 않고, 펴면 그 정리 글이 바뀐 판의 목록이 보인다. "이 판 보기"를 누르면 그때의 판이 "옛 판을 보고 있습니다" 띠와 함께 열린다. 옛 판에는 퀴즈 · 채팅이 없다. 정답 글 · 숨김 폴더의 글 · 이력에 없는 커밋은 열리지 않는다(404).

backend 는 내용 저장소를 전체 이력으로 갖는다. 얕은 볼륨은 다음 동기화에서 한 번 깊게 받는다. 깊게 받기가 실패하면 얕은 채로 동기화는 계속되고, 동기화 상태의 `history`(`shallow` · `problem`)와 로그로 실패가 드러난다. 이력 응답은 그때 `complete:false` 를 싣는다. 새 경로는 둘이다 — `GET /api/history/recent`(동기화가 끝날 때 한 번 계산해 쥔다)와 `GET /api/history/doc?path=`(요청 때 계산 — 요청 전체가 5초 안). git 의 장애는 빈 목록이 아니라 503 `content_unavailable` 이다. 옛 `/api/history` 는 없앴다(쓰는 곳 없음).

리뷰가 이 작업 밖의 기존 결함 둘을 찾았다. 둘 다 운영 중인 main 에서 숨김 폴더(`docs` · `templates`)의 글이 읽히는 길이다 — 경로 앞의 `./`, 그리고 옛 판 읽기의 `at=` 에 폴더의 tree id. 이 둘은 ⑧ 브랜치 안에서 고쳤고, 따로 main 위의 브랜치(`fix/hidden-docs-read`)로도 떼어 PR #42 로 올렸다(사용자 확인 뒤 push — 병합 전).

- backend `study-note-deploy-system-backend` · `feat/content-history`: ⑩ 브랜치 `feat/study-quiz-progress` 의 끝 `9b3fb93` 위 → `a3437e9`, 이 작업의 커밋 16개(테스트 9 · 구현 7), 25 파일 +3181 −41(`git diff 9b3fb93 feat/content-history`). 원격에 없다.
- backend · `fix/hidden-docs-read`: main = origin/main `bfa52be` 위 → `dc6c224`, 커밋 2개(테스트 `b443fe8` · 수정 `dc6c224`), 5 파일 +430 −3. 원격에 있다(`origin/fix/hidden-docs-read` = `dc6c224`). **PR #42 는 열린 채이고 병합되지 않았다**(`gh pr view 42` — state OPEN · mergedAt null · 2026-11-27 09:36 KST 에 확인 · PR 만든 때 2026-11-26 17:39 KST). `git ls-remote` 로 본 origin 의 main 도 `bfa52be` 그대로다.
- front `study-note-deploy-system-front` · `feat/content-history`: ⑩ 브랜치의 끝 `9d6618a` 위 → `dba4d44`, 커밋 6개(테스트 3 · 구현 3), 20 파일 +1587 −6. 원격에 없다.
- 커밋의 시각: backend 2026-11-25 14:36(`7aa03db`) ~ 11-26 08:45(`a3437e9`) · 따로 뗀 수정 11-26 16:35 · front 11-26 14:03 ~ 14:33.

### 1. 핵심 diff

**동기화 — 전체 이력으로 받고, 얕으면 한 번 깊게 받고, 실패해도 동기화는 계속** (before = `9b3fb93` · after = `a3437e9` — 둘 다 backend `src/main/kotlin/xyz/junproject/backend/shared/infra/GitRepository.kt` 에서 복사)

before (`9b3fb93` GitRepository.kt:34-43):
```kotlin
    override fun syncToRemoteHead(): String {
        if (!File(repoDir, ".git").exists()) {
            repoDir.parentFile.mkdirs()
            run("clone", "--depth=50", remote, repoDir.absolutePath, workDir = repoDir.parentFile)
        } else {
            run("fetch", "--depth=50", "origin", "main")
            run("reset", "--hard", "origin/main")
        }
        return run("rev-parse", "HEAD").trim()
    }
```

after (`a3437e9` GitRepository.kt:55-92 · :104-110):
```kotlin
    /**
     * 내용 저장소를 전체 이력으로 받는다 — `--depth` 로 받지 않는다(깊은 저장소에 `fetch --depth` 를 돌리면 다시 얕아진다).
     * 이미 있는 저장소가 얕으면 평소의 받기 전에 한 번 깊게 받는다. 깊게 받기 · 얕은지 묻기의 실패는 [history] 에 쥐고
     * 평소의 동기화를 계속한다(다음 동기화에서 다시 시도). 평소의 받기 · reset 의 실패는 그대로 던진다.
     */
    override fun syncToRemoteHead(): String {
        if (!File(repoDir, ".git").exists()) {
            repoDir.parentFile.mkdirs()
            run("clone", remote, repoDir.absolutePath, workDir = repoDir.parentFile)
            history = historyAfterReceiving()
        } else {
            history = deepenIfShallow()
            run("fetch", "origin", "main")
            run("reset", "--hard", "origin/main")
        }
        return run("rev-parse", "HEAD").trim()
    }

    override fun historyState(): HistoryState = history

    /** 얕은지 묻고, 얕으면 깊게 받는다. 실패 · 시간 초과 · 참도 거짓도 아닌 답은 던지지 않고 그 문구를 problem 으로 돌려준다 */
    private fun deepenIfShallow(): HistoryState {
        val answer = try {
            run("rev-parse", "--is-shallow-repository").trim()
        } catch (error: IllegalStateException) {
            return HistoryState(shallow = null, problem = error.message ?: error.toString())
        }
        return when (answer) {
            "false" -> HistoryState(shallow = false, problem = null)
            "true" -> try {
                run("fetch", "--unshallow", "origin", "main", timeout = deepenTimeout)
                historyAfterReceiving()
            } catch (error: IllegalStateException) {
                HistoryState(shallow = true, problem = withLeftLock(error.message ?: error.toString()))
            }
            else -> HistoryState(shallow = null, problem = "얕은지 알 수 없는 답(rev-parse --is-shallow-repository): ${answer.take(300)}")
        }
    }
```
```kotlin
    /**
     * 받기가 성공한 뒤의 상태 — 원격이 얕은 사본이면 받기가 성공해도 git 의 얕은 표시(`.git/shallow`)가 남는다. 그때는 얕다고 드러낸다
     * (git 을 더 띄우지 않는다). `.git` 이 폴더가 아니면(작업 공간의 `gitdir:` 파일) 표시를 볼 수 없어 받기의 성공대로 얕지 않다고 둔다
     */
    private fun historyAfterReceiving(): HistoryState =
        if (File(repoDir, ".git/shallow").exists()) HistoryState(shallow = true, problem = STILL_SHALLOW)
        else HistoryState(shallow = false, problem = null)
```

**리뷰가 잡은 것 — 시간 초과 때 git 을 곧바로 강제로 끊으면 `.git/shallow.lock` 이 남아 영영 얕다** (새 함수 — after 만. `a3437e9` GitRepository.kt:253-265 에서 복사. 깊게 받기의 상한 300초는 `STUDY_NOTE_DEEPEN_TIMEOUT_SECONDS` 로 바꿀 수 있다)
```kotlin
    /**
     * 시간 초과한 git 과 그 아래 프로세스를 끝낸다 — 먼저 종료 신호(SIGTERM)를 보내 git 이 잠금(`.git/shallow.lock` 등)을 스스로 지우게 하고,
     * [grace] 안에 끝나지 않은 것만 강제로 끊는다. 아래 프로세스의 목록은 신호 전에 잡는다(git 이 먼저 끝나면 목록에서 사라진다)
     */
    private fun stop(process: Process, grace: Duration) {
        val processes = process.descendants().toList() + process.toHandle()
        if (!grace.isZero) {
            processes.forEach { handle -> handle.destroy() }
            val deadline = System.nanoTime() + grace.toNanos()
            while (processes.any { handle -> isRunning(handle) } && System.nanoTime() < deadline) Thread.sleep(50)
        }
        processes.filter { handle -> isRunning(handle) }.forEach { handle -> handle.destroyForcibly() }
    }
```

**숨김 폴더의 글이 읽히던 두 길(운영 중인 main 의 기존 결함) — 따로 뗀 수정** (before = `bfa52be`(main), after = `dc6c224` — 둘 다 backend `fix/hidden-docs-read` 에서 복사)

before (`bfa52be` `src/main/kotlin/xyz/junproject/backend/content/domain/PathGuard.kt`:3-7):
```kotlin
/** repo 상대 .md 경로만 허용 — 트래버설·.git 차단 (content·chat 공용) */
object PathGuard {
    fun isSafeMarkdownPath(path: String): Boolean =
        path.endsWith(".md") && !path.startsWith("/") && !path.startsWith("~") &&
        !path.split("/").any { it == ".." || it == ".git" } && path.isNotBlank()
```

after (`dc6c224` PathGuard.kt:3-10):
```kotlin
/**
 * repo 상대 .md 경로만 허용 — 트래버설·.git 차단 (content·chat 공용).
 * 마디 `.` 과 빈 마디(`//` · 처음 · 끝의 `/`)도 거절한다 — 파일 읽기 · git 이 경로를 정규화하면 `./docs/x.md` 가 숨김 폴더의 글을 가리킨다
 */
object PathGuard {
    fun isSafeMarkdownPath(path: String): Boolean =
        path.endsWith(".md") && !path.startsWith("/") && !path.startsWith("~") &&
        !path.split("/").any { it == ".." || it == "." || it.isEmpty() || it == ".git" } && path.isNotBlank()
```

before (`bfa52be` `src/main/kotlin/xyz/junproject/backend/shared/infra/GitRepository.kt`:66-71):
```kotlin
    override fun readFileAt(sha: String, path: String): String =
        try {
            run("git", "-c", "core.quotepath=off", "show", "$sha:$path")
        } catch (error: IllegalStateException) {
            throw java.io.FileNotFoundException("$sha:$path")   // 부재·잘못된 sha → 404 계약
        }
```

after (`dc6c224` GitRepository.kt:66-72):
```kotlin
    /** 판 표시는 커밋으로 묶어(`^{commit}`) 읽는다 — 폴더의 tree · 글의 blob id 를 판으로 주면 그 안의 숨김 글이 읽히기 때문이다 */
    override fun readFileAt(sha: String, path: String): String =
        try {
            run("git", "-c", "core.quotepath=off", "show", "$sha^{commit}:$path")
        } catch (error: IllegalStateException) {
            throw java.io.FileNotFoundException("$sha:$path")   // 부재·잘못된 sha → 404 계약
        }
```

같은 함수가 ⑩ 브랜치에서는 꼴이 다르다. ⑩ 의 `9b3fb93` GitRepository.kt:82 는 `execute(arrayOf("-c", "core.quotepath=off", "show", "$sha:$path"), repoDir, requestTimeout)` 이다. ⑧ 브랜치의 `a3437e9` GitRepository.kt:218 은 ⑩ 의 꼴에 `^{commit}` 을 넣은 줄이다 — `execute(arrayOf("-c", "core.quotepath=off", "show", "$sha^{commit}:$path"), repoDir, requestTimeout, Duration.ZERO)`. 병합 때 충돌하는 자리가 이 줄이다(아래 8).

**front — 옛 판은 이력에 있는 커밋만, 정답 글이면 열지 않는다** (새 함수 — after 만. `dba4d44` front `src/app/wiki/[...slug]/page.tsx`:29-61 에서 복사)
```tsx
const COMMIT_SHA = /^[0-9a-f]{40}$/;

/** 옛 판 보기 — `at` 은 커밋 40자 하나이고 그 글의 이력에 있는 판이어야 한다(트리 · 블롭의 ID 로 숨김 글을 읽지 못하게).
 *  지금 트리에 있고 정답이 아닌 글만, 그 판의 경로(이름이 바뀌었으면 옛 이름)로 읽는다. 퀴즈 · 채팅은 그리지 않는다. */
async function OldRevisionPage({ currentPath, at, requestId }: { currentPath: string; at: string | string[]; requestId: string }) {
  if (typeof at !== "string" || !COMMIT_SHA.test(at)) notFound();
  const docPath = `${currentPath}.md`;
  const treeData = await backendGet<TreeData>("/api/tree", requestId);
  if (openableDoc(treeData.tree, docPath) === null) notFound();
  const folderPath = currentPath.split("/").slice(0, -1).join("/");
  const folder = findNode(treeData.tree, folderPath) ?? treeData.tree;

  let revision: DocRevision | null = null;
  let markdown: string | null = null;
  let missing = false;
  try {
    const history = await loadDocHistory(docPath, requestId);
    revision = history.revisions.find((candidate) => candidate.sha === at) ?? null;
    if (revision === null || isAnswerDocPath(revision.path)) missing = true;   // 옛 이름이 정답 글이던 판 — backend 를 부르기 전의 한 겹
    else {
      const doc = await loadDocAt(revision.path, at, requestId);
      // 판정은 backend 의 답(doc_kind)으로 — 쥠에서 꺼낸 답도 매번 본다
      if (doc.doc_kind === "answer") missing = true;
      else markdown = doc.markdown;
    }
  } catch (error) {
    if (error instanceof BackendError && (error.status === 404 || error.status === 422)) missing = true;
    else revision = null;   // 이력 · 옛 판을 받지 못함 — 쪽은 서고 안내만
  }
  if (missing) notFound();
  const body = <OldRevisionView currentHref={`/wiki/${currentPath}`} revision={revision} markdown={markdown} />;
  return <WikiView treeData={treeData} folder={folder} folderPath={folderPath} body={body} chatDocPath={null} />;
}
```

이 밖의 변경:
- backend: `HistoryController.kt`(새 경로 둘) · `HistoryService.kt`(최근 변경을 하나만 계산 — 잠금을 기다리지 않음 · 글 하나의 이력 함께 4개까지) · `SyncService.kt`(동기화가 성공하면 최근 변경을 다시 계산) · `ContentController.kt`(옛 `/api/history` 를 지움) · 포트 둘 · README.
- front: `src/app/recent/page.tsx` · `RecentChangesView.tsx`(최근 바뀐 글) · `DocHistory.tsx`(이력 단추) · `OldRevisionView.tsx` · `src/app/api/history/doc/route.ts`(이력 중계 — `no-store`) · `historyCache.ts`(서버의 60초 쥠) · `historyText.ts`(제목의 글자) · `tree.ts` 의 `openableDoc` · `CsTopicView.tsx` · `Header.tsx` 한 줄 · README.

### 2. 조각과 커밋

| 명세 task | 결과 | 저장소 · 브랜치 | 커밋(git 으로 확인) | 리뷰가 닫힌 근거 |
|---|---|---|---|---|
| H0 (중간) | 내용 저장소를 전체 이력으로 · 얕으면 한 번 깊게 · 실패가 드러남 | backend · `feat/content-history` | `7aa03db`(테스트) · `c82d6af`(구현) · `3af8411`(보강 테스트) · `5fde82a`(보강 구현) · `10c2073`(리뷰 반영 테스트) · `2576d02`(리뷰 반영 구현) · `cc4c668`(테스트 보강) | 재점검 "**H0 닫음(결함 0)**"(log 19행 · ledger 41행) |
| H1 (중간) | 최근 변경 · 글 하나의 변경 목록 경로 | backend · 같은 브랜치 | `903e09b`(테스트) · `f52ec29`(구현) · `22570a0`(테스트의 빈 곳) · `7775a23` · `ce945cc`(리뷰 반영 테스트 둘) · `3c36b8e` · `047616c`(리뷰 반영 구현 둘) · `70a8464`(재점검 반영 테스트) · `a3437e9`(재점검 반영 구현 — 한 줄) | 재점검 뒤의 반영이 한 줄이라 다시 리뷰하지 않고 회수로 "**H1 닫음**"(log 28행 · ledger 43행) |
| H2 (낮음) | front "최근 바뀐 글" | front · `feat/content-history` | `d51cef8`(테스트) · `17aeb36`(구현) | H3 과 함께 리뷰 · 재점검 "**H2 · H3 닫음**"(log 33행 · ledger 44-45행) |
| H3 (중간) | cs 주제 화면의 이력 단추 · 옛 판 | front · 같은 브랜치 | `bff9023`(테스트) · `877c883`(구현) · `a352724`(리뷰 반영 테스트) · `dba4d44`(리뷰 반영 구현) | 위와 같음 |
| (H1 리뷰가 찾은 기존 결함) | 숨김 글이 읽히던 두 길을 운영 main 위에서 따로 | backend · `fix/hidden-docs-read` | `b443fe8`(테스트 — 수정 전 8건 빨강) · `dc6c224`(수정) | 리뷰 "결함 0(둘 다)"(log 36행 · ledger 46행) → push · PR #42(log 37행) |
| H5 | 서버 반영 · 첫 깊게 받기의 시간 · 마감 | — | — | 남음(아래 8) |

### 3. 검증

- **테스트**(log 에 적힌 수 — 다시 돌리지 않음):
  - backend H0: 마지막 회수 362 통과 · 건너뜀 1(기존) · 실제 git 테스트 3 · 요청 중 읽기 10 실행(log 18행). 중간값은 340(실패 16) → 340 → 345(실패 3) → 345 → 360(실패 10) → 360 → 362(log 11-18행).
  - backend H1: 마지막 회수 436 = 통과 435 · 건너뜀 1(기존)(log 28행). 중간값은 403(실패 36) → 403 → 409 → 427(실패 12) → 427 → 436(실패 4) → 436(log 20-28행).
  - front H2 · H3: 마지막 회수 29파일 · 462 통과 · 실패 0 · tsc 는 기존 2건뿐(log 32행). 중간값은 454(실패 87) → 454 → 462(실패 8) → 462(log 29-32행).
  - 따로 뗀 수정: 77 통과 · 실패 0 · 건너뜀 0(log 35행).
  - 회차마다 테스트를 먼저 커밋했고, 빨강은 전부 새 계약이었다.
- **실제 git 으로 본 것**:
  - 얕은 사본 50 → 2,785 커밋 15.1초 · 한 번 더 동기화해도 다시 얕아지지 않음 0.2초 · 빈 폴더에서 새로 받기 29.5초 · `.git` 48M → 90M(약 +40M — 설계의 "+16M" 은 틀렸다)(log 11-12행).
  - 얕은 원격(깊이 10)에서는 `fetch --unshallow` 가 0 으로 끝나도 `.git/shallow` 가 남는다(log 14행 — 그래서 `historyAfterReceiving`).
  - H0 재점검: 시간 초과 뒤 잠금 · 남은 git 프로세스 0 · 실제-git 잠금 테스트 5/5(log 19행).
  - H1: 실제 내용 저장소의 사본(2,785 커밋)에서 최근 변경 0.14~0.27초 · 글 하나 0.06~0.78초 · 두 번 옮겨진 글 2.1초(log 21행). 재점검에서 최근 변경 175ms(log 26행).
- **숨김 글의 두 길**:
  - 리뷰어가 스프링을 띄워 재현했다 — `GET /api/doc?path=./docs/secret.md` → 200(log 23행), `at=<docs 폴더의 tree id>` → 200(log 26행).
  - 고친 뒤: 경로 꼴 열다섯 가지가 숨김 글을 읽지 못함 · 채팅 넷 422 · **내용 저장소의 `.md` 9,066 경로 가운데 새로 거절되는 것 0**(log 26행).
  - 따로 뗀 수정의 리뷰(log 36행): 운영 front(main `e138dec`)의 링크 풀이를 옮겨 본문 링크 57,224개 가운데 실제 글로 가는 30,156개에서 걸리는 것 0. 없는 대상을 가리키던 106개는 404 → 422 로 바뀐다. ⑩ 과의 병합을 흉내 내 `^{commit}` 을 잃게 하면 새 테스트 3건이 잡는다.
- **front(실행 — 실제 Next 서버 + 가짜 backend + 헤드리스 Chrome)**(log 31 · 33행):
  - `/recent` 에 정답 · 숨김 · 지운 글이 없다.
  - 경로 꼴 여덟 가지가 422 · `at` 의 틀린 꼴 열 가지가 404.
  - 펴기 전 호출 0 · 옛 판에서 퀴즈 · 채팅 호출 0.
  - 쥠보다 트리 판정이 먼저다. 응답 머리는 모두 `no-store`.
- **고장 내기**(메인 재실행 — 회차마다 1건, log 12 · 14 · 18 · 21 · 25 · 28 · 30 · 32행):
  - 평소의 받기에 `--depth` 를 남김 → 7건 실패
  - 얕음 판정을 뺌 → 3건 실패
  - 종료 신호를 뺌 → 5건 실패(실제 git 잠금 테스트 포함)
  - 동기화의 이력 갱신 호출을 뺌 → 1건 실패
  - `PathGuard.kt` 를 고치기 전으로 → 5건 실패
  - `^{commit}` 을 되돌림 → 3건 실패
  - 정답 글을 거르지 않게 → 8건 실패
  - 읽은 답의 `doc_kind` 판정을 뺌 → 실패
- **리뷰**(Opus ∥ codex — ledger 40-46행):
  - H0: 지금 고침 4(잠금 · 깊게 받기의 따로 된 상한 · 남은 잠금을 드러냄 · 실제 git 테스트) · 기각 1 · 후보 3. 재점검 결함 0.
  - H1: 지금 고침 4(`./docs/` · 가상 스레드 붙잡기 · 한 기한 · 0x1e) · 받아들임 2 · 후보 4. 재점검에서 새 기존 결함 1(`at` 의 tree id) → 지금 고침.
  - H2 · H3: 병합을 막을 결함 0 · 지금 고침 4 · 기각 1 · 후보 3. 재점검 결함 0.
  - 따로 뗀 수정: 결함 0(둘 다). 리뷰어의 판단은 "배포해도 된다"(log 36행).

### 4. 확인하지 않은 것

- **서버에서 첫 깊게 받기가 시간 상한 안에 드는가** — 이 작업의 load-bearing 가정 1(명세 §9). 로컬은 15.1초 · 새로 받기 29.5초였다(log 12행). GitHub 원격이 아니라 내용 저장소의 `file://` 로 쟀다(log 12행). 서버 볼륨에서의 시간과 디스크(+40MB)는 H5 · QA 8-1 · 8-2 에서 본다.
- 운영 컨테이너에서 java 가 PID 1 일 때의 정중한 종료(log 17 · 19행 — 테스트 컨테이너의 PID 1 은 bash 였다, QA 8-3b).
- 배포 · 재시작으로 컨테이너가 내려가면 도는 git 이 SIGKILL 로 죽어 잠금이 남을 수 있다. 남은 잠금은 지우지 않고 `problem` 에 드러낸다(log 19행 · QA 8-9).
- 실제 backend 와 front 를 함께 띄운 끝에서 끝까지(log 30행). front 의 리뷰 · 재점검은 가짜 backend 로 했다(log 31 · 33행). 다만 front 가 기대는 backend 의 `doc_kind` 는 메인이 `ContentController.kt:73` 에서 실코드로 확인했다(log 32행).
- 반쯤 받은 임시 묶음(`tmp_pack_*`) — 시간 초과로 끊긴 깊게 받기가 남기는 것(log 12행 · 명세 H0 후보).
- 운영에서 두 길이 닫혔는지 — PR #42 가 병합 · 배포된 뒤에 본다(log 37행). 운영에 직접 요청해 보지는 않았다(QA 0-14).
- 단계별 시간 테스트의 1.6초 여유는 부하에서 10/10(최대 0.96초)으로 확인됐다(log 23행). 서버의 부하에서는 재지 않았다.

### 5. 뺀 것과 다시 더할 조건 · 받아들인 한계 · 후보

- **뺀 것**
  - 두 판의 차이 보기 — 다음 조각(명세 §1 · 사용자 결정).
  - 이력의 쪽 나눔 — 판 100개에서 자르고 `more_revisions` 로 드러낸다. 실측 글당 최대 14건이다(명세 H1 테스트 설계).
  - 옛 `/api/history` — 쓰는 곳 0(front grep — log 20행).
  - 영영 얕은 원격에서 깊게 받기를 뒤로 미루기 — 동기화마다 다시 시도한다(명세 H0 후보 · QA 10절).
- **받아들인 한계**
  - 공개 글과 숨김 글을 함께 고친 커밋의 제목이 나간다 · 대소문자가 다른 `Docs/` · 깊은 곳의 `cs/docs/` 는 공개다(명세 H1 리뷰 "받아들임").
  - 서브모듈 자리(이름이 `.md` 인 gitlink)가 최근 변경에 `added` 로 실리지만 그 글의 이력 · 읽기는 404(명세 H1 재점검 "그대로 둠" — 내용 저장소에 서브모듈 없음).
  - 서식 문자를 빼며 ZWJ 도 빠져 이어 붙인 이모지가 낱낱으로 보인다(log 33행). 거슬리면 방향 문자만 빼게 좁힌다.
  - 정답 파일 이름에 `analyze.md` 를 더했다(워커가 지시 밖에서 — backend 의 표와 같게, log 32행). 지금 그 이름인 글은 0개다(log 33행).
  - 숨김의 뜻: 내용 저장소의 원격이 공개라면 숨김은 "사이트에서 안 보이게"의 선이다(log 26행 · QA 0-14). 사용자는 그래도 고치기로 했다(log 34행 "1번은 수정하는게 맞다고 생각해.").
- **기각**
  - `.git` 이 파일(`gitdir:`)인 작업 트리에서 얕음을 못 본다 — backend 는 스스로 받은 보통의 저장소만 다룬다(명세 H0 리뷰).
  - 옛 판의 경로가 숨김 폴더일 때 열린다(codex) — backend 가 404 로 막는다(Opus 가 실행으로 확인 · log 31행).
- **후보**
  - 두 자리가 동시에 동기화할 때의 잠금 충돌 — 기존 위험이고, 깊게 받기가 길어진 만큼 창이 넓어졌다. 늦은 쪽의 문구가 "잠금 파일이 남아 있다"가 된다(명세 H0 후보 · log 19행).
  - **글 하나의 이력은 인증 없는 요청 하나가 모두에게 503 으로 만들 수 있다**(느린 글로 4자리를 채움 — 실행, 명세 H1 리뷰). front 의 60초 쥠이 한 겹이다. backend 쪽의 (판, 경로) 캐시는 남았다.
  - 같은 꼴의 기존 `TreeService.get`(첫 요청의 계산이 잠금 안 — 명세 H1 리뷰).
  - 제목 길이의 상한 없음(화면에서 자른다) · 없는 경로가 500(기존) · `.md` 심볼릭 링크가 숨김 글을 가리키면 읽힌다(저장소 주인만 넣을 수 있다 · 실제 링크 0개 — log 36행).
  - 이력 중계가 요청마다 트리를 부른다(명세 H2 · H3).
  - 이름이 바뀐 옛 판의 본문 안 상대 링크가 없는 곳으로 간다 · 101번째 판은 열 수 없다 · 열 수 없는 판(숨김 · 정답이던 이름)도 목록에 링크와 함께 보인다(누르면 404)(명세 H2 · H3 리뷰).

### 6. 더 나은 대안

log 에 근거가 있는 것:
- 이력 경로의 자리 채우기는 backend 쪽에서 (판, 경로)로 쥐는 캐시나 `Cache-Control` 로도 막을 수 있었다. 이번에는 front 가 앞에서 쥐는 쪽을 골랐다(명세 H1 리뷰 후보 → H3).
- 숨김 글의 둘째 길은 객체 종류를 확인하는 git 호출을 하나 더 띄워 막을 수도 있었다. 메인은 그 길을 고르지 않고 `^{commit}` 한 줄로 막았다(log 27행).

아래 7 의 `단순화:` 주석 둘이 각자 다시 더할 길을 적고 있다(오래된 것부터 내보내기).

### 7. 이번 변경의 `단순화:` 주석

front 2건(`git diff 9d6618a feat/content-history` 에서 더해진 줄을 `단순화:` 로 grep) · backend 0건(`git diff 9b3fb93 feat/content-history` · `git diff bfa52be fix/hidden-docs-read` 같은 grep).

- `src/features/history/lib/historyCache.ts:16`
  `// 단순화: 쥐는 글의 수에 상한을 두고 넘으면 통째로 비운다(오래된 것부터 내보내지 않는다) — 열 수 있는 글이 1,000개를 넘으면 그 대신 오래된 것부터 내보낸다`
- `src/features/history/lib/historyCache.ts:18`
  `// 단순화: 옛 판의 글도 수로만 막고 넘으면 통째로 비운다(글의 크기는 재지 않는다) — 옛 판을 여는 사람이 많아 다시 받는 일이 잦으면 오래된 것부터 내보낸다`

### 8. 남은 일

- **PR #42(숨김 글의 두 길) 병합 — 사용자가 한다**(log 37행). 병합되면 배포가 돈다. 그 뒤 운영에서 확인한다 — `/api/doc?path=./docs/measurement-log.md` 가 422 · `at=` 에 tree id 를 준 요청이 404 · 정상 글이 열린다(QA **0-14**).
- **병합의 순서 제약**:
  - ⑧ backend 브랜치는 ⑩ 브랜치 위에 있다. ⑩ 이 병합되면 main 위로 옮긴다(명세 §7).
  - PR #42 가 main 에 들어간 뒤 ⑩ 을 병합하면 `GitRepository.kt` 의 `readFileAt` 이 충돌한다(log 35행). **⑩ 의 함수를 남기되 `"$sha:$path"` 를 `"$sha^{commit}:$path"` 로 바꿔야 한다** — ⑩ 쪽을 그대로 고르면 수정이 조용히 되돌려진다. `GitRepositoryReadAtObjectTest` 의 새 테스트가 잡는다.
  - ⑧ 브랜치에도 같은 줄이 이미 있다(`a3437e9` GitRepository.kt:218). `git merge-tree` 로 흉내 내 보면 ⑧ 과 PR #42 의 병합은 `GitRepository.kt`(내용)와 `GitRepositoryReadAtObjectTest.kt`(양쪽에서 새로 만든 파일)에서 충돌한다. ⑩ 과 PR #42 는 `GitRepository.kt` 하나에서 충돌한다. `PathGuard.kt` 는 같은 변경이라 저절로 합쳐진다.
  - front 의 ⑧(`feat/content-history`)과 ⑤(`feat/visit-tracking`)는 둘 다 ⑩ 의 `9d6618a` 위에서 갈라졌다. 둘을 합치면 `README.md` 에서 충돌한다(`git merge-tree`).
  - 저장소마다의 병합 차례와 충돌 파일은 메인이 표로 내고 사용자가 확인한다(QA **0-10b** — backend `GitRepository.kt` 가 그 표에 든다).
- **배포**(QA 0-10 · 0-10a 의 차례 — backend → front):
  - push · PR · 병합 · 서버 조작은 묶음이 끝난 뒤 함께 확인받는다(사용자 지시 — log 16행).
  - 서버의 내용 저장소 볼륨을 깊게 하는 것은 서버 반영 때 사용자 확인(명세 §4).
  - **첫 깊게 받기 동안(최대 300초) backend 를 다시 배포 · 재시작하지 않는다**(QA **8-9**).
- **QA**: 7절 **8-1 · 8-2 · 8-3 · 8-3b · 8-9 · 8-화면1 · 8-화면2**.
  - 8-1 — 첫 동기화 뒤 `history.shallow: false` · 300초 안. 명세 §9 의 가정 1 은 여기서 확인한다.
  - 8-화면1 — "최근 바뀐 글" 링크의 자리(지금은 머리. 설계는 첫 화면 · 사이드바).
  - 8-화면2 — "변경 이력" 단추의 자리(지금은 화면의 끝. 설계는 제목 옆 — 옮기려면 ⑩ 의 키보드 순서를 함께 바꾼다, 명세 H2 · H3).
  - QA 문서의 8-4 는 아직 `구현 전` 으로, 8-화면1 · 8-화면2 는 `구현 중` 으로 적혀 있다 — 지금은 구현과 리뷰가 닫혔다.
  - QA 10절 — 영영 얕은 원격에서의 되풀이를 눈여겨본다.
- 마감: 위 4 · 5 · 6 · 7 을 NEXT "다음에 확인할 것"으로 옮기고 측정 로그에 1행을 적는다.

### log 와 git 의 어긋남

- **시각**: log 의 시각은 커밋보다 늦게(앞서) 적혀 있다. `7aa03db` 11-25 14:36 ↔ log 15:0x(11행) · H1 테스트 `903e09b` 11-26 05:35 ↔ log 11-26 13:0x(20행) · front 테스트 `d51cef8` 11-26 14:03 ↔ log 11-27 14:1x(29행) · 따로 뗀 수정 `dc6c224` 11-26 16:35 ↔ log 11-27 23:4x(35행) · PR #42 를 만든 때 11-26 17:39 KST(gh) ↔ log 11-28 01:0x(37행). 차례는 맞다.
- **브랜치의 끝**: 브리핑의 범위 `7aa03db … 047616c` 는 H1 리뷰 반영까지다. 브랜치의 끝은 그 뒤의 `70a8464`(테스트) · `a3437e9`(`readFileAt` 의 `^{commit}` 한 줄)다. log 27 · 28행은 이 두 커밋을 SHA 없이 "커밋"으로만 적었다.
- **log 에 SHA 가 없는 커밋**: backend `903e09b` · `f52ec29` · `ce945cc` · `70a8464` · `a3437e9`, `fix/hidden-docs-read` 의 테스트 `b443fe8`. front 의 `dba4d44` 는 ledger 45행의 범위에만 있다.
- **따로 뗀 수정의 크기**: log 35행은 "main 코드 두 파일 세 줄"이다. git 의 `dc6c224` 는 2 파일 +7 −3 이다 — 바뀐 코드 줄은 둘(`PathGuard.kt:10` · `GitRepository.kt:69`)이고 나머지는 주석이다. 테스트 셋 · 새 파일 둘은 `b443fe8`(3 파일 · 새 파일 2)과 맞다.
- **따로 뗀 수정의 커밋**: log 28행은 ⑧ 의 `7775a23` · `3c36b8e` 를 "그대로 옮길 수 있다"고 적었다. 실제 `fix/hidden-docs-read` 는 두 길을 함께 담은 새 커밋 둘(`b443fe8` · `dc6c224`)이다 — log 35행의 "옮김"과 같다.
- **병합 충돌의 범위**: log 35행은 ⑩ 과의 `GitRepository.kt` 충돌만 적었다. `git merge-tree` 로 보면 ⑧ 브랜치와 PR #42 사이에도 `GitRepositoryReadAtObjectTest.kt` 의 충돌이 하나 더 있다(위 8).
- 파일 · 줄 수는 맞는다: `c82d6af` 3 파일 +47 −6(log 12행) · `5fde82a` 2 파일 +13 −3(log 14행 "`GitRepository.kt` +12/−2 · README 1줄") · `3c36b8e` `PathGuard.kt` 한 파일(log 25행) · `a3437e9` `GitRepository.kt` 한 파일 +4 −2(log 28행 "한 줄과 주석") · `dba4d44` 6 파일 +27 −19(log 32행).
