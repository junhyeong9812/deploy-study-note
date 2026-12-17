# log — 통신 지도를 흐름의 꼴로 (traffic-map-flow)

> 사용자의 순서 4번(⑬). 사용자(12-11): "12번과 13번 통신지도의 결함은 수정하면 될꺼 같고, 그리고, 모니터링 시스템에서 플로우차트 형태로 흐름을 그려달라고 했지 누가 원형태로 각 서버 서클 형태로 그린거야? 이부분 확인해봐야될꺼같은데". 할 일: 알려진 결함 둘 + 원 위에 놓인 지금의 배치를 흐름(플로우차트)의 꼴로 다시 그리기 — 꼴을 먼저 묻고 화면을 보여 드린다.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-13 08:59 | 작업 폴더를 엶 · 조사 워커(explorer — 지금의 통신 지도 코드 · 설계 문서 · 알려진 결함)를 띄움 | 조사가 끝나면 꼴을 묻는다(AskUserQuestion) |
| 12-13 09:07 | 조사 워커(Opus · 읽기만 · ~ 09:06 — admin `origin/main` `297d782` 을 저장소 밖에 풀어 읽음 · 가짜 데이터로 지금 화면을 찍음 `scratchpad/traffic-map/shots/now-desktop.png` · `now-desktop-figure.png`) 회수 → 메인이 그림을 봄 → 사용자에게 꼴을 물음 | **지금 그림**: 서비스 이름 마디(서버가 아님 · 닫힌 목록 10개: front · backend · llm-wrapper · alert · observe · admin · ci-master · ci-agent · edge · outside)를 반지름 180 의 원 위에 고정된 차례로 놓고 굽은 화살표로 잇는다(`TrafficMapBody.tsx:62-103`) · 선은 모두 같은 굵기 · 색(덜 채워진 선만 점선) · 수치는 그림이 아니라 표에만 · 눌러도 아무 일 없음 · 30초마다 갱신. **누가 원으로 그렸나**: 설계(`design.md:39`)는 "서버 상자 안에 서비스 · 구간은 선 — 선의 굵기와 색이 수 · 오류율"이었고 원 배치는 설계 어디에도 없다 — T8 의 구현 커밋 `fdf8f7c`(11-26)에서 들어왔고, 명세(`requirement-spec.md:146`)가 "관측 서버의 응답에 서버 칸이 없어 서버 상자를 그리지 않는다 · 굵기 · 색으로 수를 나타내지 않는다"를 **메인이 받아들인 것으로** 적었다(사용자에게 물은 기록 없음) · 화면을 사용자가 확인하는 QA 13-9e · 13-9l 의 결과 칸은 비어 있다. "플로우차트"라는 낱말은 11-24 ~ 25 의 문서에서 찾지 못함(가장 가까운 원문: "a→b→c 를 통과 중이면 그 요청이 어디까지 진행됐고 돌아가는지"). **흐름의 꼴이 지금 데이터로 되는가**: 선에 방향(부른 쪽 → 받는 쪽)과 갈래(요청 · 헬스 · 스트림)가 있다 · 그대로 층을 계산하면 alert 의 헬스(거의 모든 서비스로)와 서로 부르는 쌍(observe ↔ alert · admin ↔ alert · ci-master ↔ ci-agent) 때문에 엉킨다 → 마디가 닫힌 목록이라 이름별 고정 단계 표가 단순 · 헬스 선은 흐리게 하거나 접는 길이 필요. 서버 소속은 응답에 없다(저장소에는 있으나 `/traffic/map` 이 합쳐서 줌) → 서버 상자는 observe 의 응답 변경이 앞서야 함. 같은 파일의 "의존 연결" 그림이 이미 층 배치의 선례(SVG 직접 · 라이브러리 없음). **결함 둘**: ① `.164` 의 `unreadable` — 남음: 값을 내는 곳은 ci-cd 에이전트(`internal/agent/traffic.go:729-736,898-899`) — 도커 로그의 시각이 뒤로 가면(`errTrafficTimeReversal`) 읽은 자리를 옮기지 않아 주기마다 같은 곳에서 실패(1,946회 ≈ 16시간) · 원인 짐작(실증 아님): 윈도우와 같이 쓰는 PC 의 시계가 부팅 직후 어긋났다가 바로잡히며 로그 시각이 역전 · 고친 커밋 0 · 운영의 지금 상태는 미확인 ② observe 의 `ALERT_EVENTS_URL` 없음 — 12-11 에 풀려 있음을 확인(재발은 미발송 감시가 맡음) |
| 12-13 09:38 | 인터뷰의 답 넷(꼴 = 흐름 층 배치 · 헬스 선 = 기본은 숨기고 켜서 보기 · 선의 뜻 = 굵기 = 요청 수 · 색 = 오류율 + 선 위 수치 · `.164` = 먼저 운영 상태만 확인) → 운영 관측 서버의 최근 30분 지도를 읽기만으로 조회 → 명세 작성 → 사용자에게 합의를 구함 | **운영의 지금**: 서버 셋 · 선 13(요청 넷: `front → backend` 300 · `outside → front` 61 · `front → alert` 23 · `outside → admin` 4(모두 4xx) / 헬스 아홉: `alert →` 일곱(자기 자신 포함) · `outside → ci-agent · ci-master`). **`ci-agent-164` 는 지금도 `missing: ["ci-cd-agent:unreadable", "llm-nginx:unreadable"]`** — 12-02 부터 llm 쪽 선이 지도에 없다(수신 자체는 살아 있음 · `receive_delayed=false`). 자율성은 지난 작업들과 같이 auto 로 적고 합의 때 함께 확인 |
| 12-13 13:49 | 사용자: "진행하고 지금 남은 작업이 어떤게 있는지 보여줄래?" → `set-state`(SPEC=1 · auto) · 작업 트리 `admin-traffic-flow`(브랜치 `feat/traffic-map-flow-layout` · 기준 `297d782`) · 요구 대조 · 구현 워커(Opus) 시작 | task 하나(`TM-01`) |
| 12-13 15:23 | 구현 워커(Opus · 13:49 ~ 14:05) 회수 → 메인이 스크린숏 둘(① 운영과 같은 선 13 · 헬스 끔 / ④ 열 마디 + 목록 밖 둘 · 헬스 켬)을 직접 봄 → **사용자에게 화면을 보이고 기다림**(테스트 워커는 화면의 답 뒤에) | 단계의 칸 = 들어오는 곳(edge · outside) → 화면(front · admin) → 서비스(backend · alert · observe · ci-master) → 뒤쪽(llm-wrapper · ci-agent) → 목록 밖 · 굵기 4단계(1.5 / 2.75 / 4.25 / 6px · 그 그림의 최대에 대한 로그 눈금 · 헬스는 최대에 넣지 않음) · 색 = 오류율(0 초과 주의 · 5% 이상 문제) · 선 위의 글은 표의 포맷 함수 그대로(`300건 · 95% ≤ 50ms` — 명세의 본보기 `95% 42ms` 와 다름: 표가 칸의 경계를 `≤` 로 씀) · 헬스 확인 보기 체크(기본 꺼짐 · "헬스 확인의 선 N개는 숨김") · 뜻풀이 · 칸을 건너뛰는 선은 줄 사이의 길로(마디를 뚫지 않게) · 자기 자신은 고리. **가정 1 성립**: ④에서도 글이 읽힘(가까운 곳은 있으나 겹쳐 못 읽는 곳 없음 — 메인이 봄). **워커가 정한 것(사용자에게 알림)**: 덜 채워진 선의 경고색을 뺌(경고색이 이제 "오류 있음"이라 — 점선과 글 "+ 채우는 중 N건"으로만) · 굵기의 수에 채우는 중인 수를 넣음. 기존 테스트 셋의 기대를 새 꼴로 고침(헬스가 기본으로 숨음 · 고정 크기 480). 전체 8,561 통과 · `next build` 통과(워커). 긴 글이 든 장면(③ · ④)은 폭 1,370 ~ 1,530px 로 가로 스크롤. 스크린숏 `/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/traffic-map/flow/shots/flow-<1~6>-*.png` |
| 12-13 18:27 | 스크린숏 여섯 장면을 한 쪽(`scratchpad/traffic-map/flow/shots/index.html`)에 모아 이 PC 의 브라우저로 엶 → **사용자(화면을 보고)**: "서버 단위로 묶고 그 안에 각 서비스가 띄워져있는 구조로 하고 각 서버 내 인스턴스 도커들이 각각 표시되어야하는거아니야?" → 테스트 · 리뷰로 넘어가지 않고 멈춤 · 데이터 조사 워커(읽기만)를 띄움 | **꼴이 바뀐다 — 명세를 다시 합의해야 한다**(목표 · 범위의 변경): 인터뷰에서 사용자가 고른 것은 "흐름 층 배치"였으나 실제 화면을 보고 원한 것은 서버 상자 ⊃ 서비스 ⊃ 컨테이너(처음 설계 `design.md:39` 의 "서버 상자 안에 서비스"에 컨테이너를 더한 꼴). 지금까지 만든 것(굵기 · 색 · 선 위의 글 · 헬스 숨김)은 커밋하지 않은 채 둔다 — 새 꼴에서 다시 쓸 수 있는 것을 조사가 가린다. 관측 서버의 `/traffic/map` 은 서버 소속을 합쳐서 주고, 컨테이너 목록은 자원 지표(`metric_container` — `server` · `name` · `project` · `state`) 쪽에 있다 |
| 12-13 18:32 | 데이터 조사 워커(Opus · 읽기만 · 18:27 ~ 18:29) 회수 → 운영 관측 서버의 `/metrics/latest` 를 읽기만으로 조회(서버별 컨테이너) → 대강의 그림(`scratchpad/traffic-map/mock/server-boxes.html` — 실제 컨테이너 목록 + 운영 선 13 · 손으로 잡은 배치)을 만들어 메인이 찍어 본 뒤 이 PC 의 브라우저로 엶 → 사용자에게 꼴을 물음 | **서버 소속은 저장소에 이미 있다**: `TrafficStore.edgeTotals` 가 서버별 행을 돌려주는데 `TrafficController.map`(`:103-110`)의 `groupBy` 한 곳이 서버를 합친다 → 선마다 `by_server` 를 **덧붙이는** 변경(옛 어드민은 모르는 칸을 버려 그대로 돈다). **컨테이너 목록은 이미 받을 수 있다**: `GET /metrics/latest` 의 서버마다 `containers[]`(`name` · `project` · `state` · `restarts`) — 어드민의 파서가 `project` 를 버리고 있을 뿐. **서비스 ↔ 컨테이너**: compose 프로젝트 이름으로 잇고 예외는 고정 표(`llm-wrapper` ↔ 프로젝트 `llm` · `ci-master` / `ci-agent` ↔ 프로젝트 `ci-cd` 의 컨테이너 이름) · 통신 이름이 없는 컨테이너(`claude-runner` · `runner-app`)는 "그 밖". 부르는 쪽의 서버는 데이터에 없다(이름으로 추론 — 한 서버에만 있는 서비스는 안전 · `ci-agent` 가 부른 것은 모름). **운영의 지금**(18:3x): `.9` 컨테이너 11 · `.158` 15 · `.164` 5(**지금 꺼져 있음 — 70분 전 값 · `stale`**) · 블루/그린의 쉬는 자리가 서비스마다 `exited` 로 남아 있다(정상 — 고장으로 칠하면 안 된다). 다시 쓸 것: 선의 뜻(굵기 · 색 · 글 · 헬스 가름) · 곡선 · 화살촉 · 글 자리 / 버릴 것: 칸 = 단계의 격자와 길 계산. 저장소가 둘(observe · admin)로 늘고 배포 차례(observe 먼저)가 생긴다 |
| 12-13 18:51 | 둘째 인터뷰의 답 넷(구조 = 서버 ⊃ 서비스 ⊃ 컨테이너 · 컨테이너 = 전부 · 쉬는 자리는 흐리게 · 범위 = 관측 서버 + 어드민 · 선 · 배치 = 이대로) → 명세를 다시 씀(첫 판은 git 이력 `1c4f862`) → 사용자(쓰는 중에): "지금 형태 좋은거 같아 그리고 이때 감시 서버가 어떤 데이터들을 감시하는지 컨테이너와 이런 것들에 대해서도 디테일하게 표시해주면 좋을 꺼 같아." → 물음 → **칩에 표시 + 누르면 자세히** → 데이터 조사 워커(`TM-조사3` · 읽기만)를 띄우고 명세에 task 03 의 자리를 더함 | task 셋: 01 observe(`by_server`) · 02 admin(서버 ⊃ 서비스 ⊃ 컨테이너의 그림) · 03 감시의 표시(조사 뒤에 불변식) — 01 · 02 는 03 을 기다리지 않는다. 다시 합의를 구함(AI 게이트 · PR 검사와 함께) |
| 12-13 18:52 | 사용자: "진행하자"(세 명세 — 통신 지도의 다시 쓴 판 · AI 게이트 마무리 · PR 검사와 main 보호) → `set-state`(SPEC=1 · auto) · 작업 트리 · 구현 워커 시작 | 셋을 나란히(저장소가 겹치지 않음: observe · admin = 통신 지도 / backend · front = AI 게이트 / llm = PR 검사) |
| 12-13 20:37 | 감시 데이터 조사 워커(`TM-조사3` · 18:51 ~ 18:54) 회수 → 물음 셋의 답(직접 / 간접 / 없음 셋으로 · 이번에 관측 서버에 조회를 더함 · 빈틈은 화면에 보이고 메우는 일은 NEXT) → 명세 2절에 task 03(03a observe · 03b admin)을 채움 / **TM-01(observe) 구현 워커**(18:54 ~ 19:06) 회수 → 메인이 diff 를 읽음 → 테스트 워커(다른 Opus) 시작 / **TM-02(admin) 구현 워커**(~ 19:19) 회수 → 메인이 스크린숏 둘(① 운영과 같은 모습 · ④ 가장 복잡한 경우)을 직접 봄 → 여덟 장면을 한 쪽(`/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/traffic-map/servers/shots/index.html`)에 모아 브라우저로 엶 → **사용자에게 화면을 보이고 기다림** | **조사**: 감시의 갈래 넷 — 자원 지표(컨테이너 31개 전부) · 로그(서비스 단위 — front · backend · llm-wrapper · admin · 배포 마스터/에이전트만 보냄) · 통신(nginx 와 배포 컨테이너만) · 헬스 감시(이름 12 + 미발송 감시 — 응답에는 이름과 상태뿐: 컨테이너와의 대응은 고정 표가 필요) · 임계값 규칙은 지금 넘어 있는 자원 규칙만 받을 수 있다(목록 · 수치의 조회 없음). **빈틈**: `backend-redis-aof-rewrite`(자원뿐) · 알림 서버 자신(시스템 안의 헬스 감시 없음) · 로그를 보내지 않는 앱(observe · alert · claude-runner · runner-app) · 검색 엔진 · 임베딩 · DB · Redis · ollama · observe-postgres 는 간접뿐. **TM-01**: `TrafficController.map` 에서 선과 서버 몫이 같은 함수(`edgeStatistics`)로 계산됨 · `by_server` 는 선의 맨 뒤에 붙고 서버 이름의 글자 차례 · 백분위까지 서버별로 낼 수 있었다(저장소가 서버별 분포를 준다) · 단위 594 · 엔진 332 통과(워커) · 기존 테스트 둘은 `by_server` 를 뺀 나머지를 견주게 맞춤. **TM-02**: 새 파일 `traffic-server-boxes.ts`(뜻 · 고정 표 셋) · `traffic-figure-layout.ts`(좌표 — 곡선을 버리고 모서리가 둥근 직각 꺾은선) · 통신 지도의 허브가 `/metrics/latest` 를 함께 부름(실패가 따로 갈림 · 추적 ID 도 따로) · 자원 파서가 `project` 를 읽음(이름 꼴이 아니면 null) · 전체 8,563 통과 · `next build` 통과(워커). **가정 1 성립**(메인이 봄): ① · ④ 에서 선이 칩 · 상자의 글을 가리지 않고 글끼리 겹치지 않는다. **워커가 정한 것(사용자에게 알림)**: 칩의 넷째 갈래 "상태 모름" · 상자 밖 마디의 두 갈래("받은 서버를 가르지 못함" · "서버를 모름") · 선이 없는 빈 지도에서도 서버 상자는 그림 · 서버 상자의 머리글이 서버 이름 `ci-agent-9` 그대로(`.9` 가 아님). 알아 둘 것: 헬스를 켜면 서버 사이 틈의 글("30건")이 어느 선의 것인지 가늠하기 어렵다(② · ④) |
| 12-13 22:03 | TM-01(observe): 테스트 워커(다른 Opus · 20:36 ~ 20:59 — 단위 6 · 엔진 2 · 고장 내기 8) 회수 → 메인 회수(고장 내기: 서버 몫에 선 전체를 실음 → `TrafficControllerTest` 13 가운데 4 실패 → 사본으로 되돌림 · `cmp` 같음 / 단위 600 · 엔진 334 · 실패 0 · 건너뜀 0 다시 셈) → 커밋 둘(`cd22b15` · `8ceb63c`) → push 전 검사(파일 5 · 걸린 것 0) → push → **observe PR #12**(병합 전) → Opus ∥ codex(어드민의 해석 코드를 함께 붙임) 시작 | 규칙과 구현이 어긋난 곳 없음(워커). 엔진 테스트는 `by_server` 안의 차례를 지키지 못한다(PostgreSQL 이 우연히 이름순으로 줌 — 차례는 단위 테스트 넷이 지킨다). **어드민과의 맞춤**: 어드민의 해석은 `by_server` 가 있는데 꼴이 틀리면 지도 전체를 못 읽은 것으로 본다 → 리뷰어 둘에게 칸마다 대조하게 함 |
| 12-13 22:14 | TM-01 리뷰 종합(Opus 22:04 ~ 22:13 ∥ codex): **반드시 필요 0건**. codex 지적 없음. Opus 지적 둘 — D1 계약 문서 4.5 에 `by_server` 가 없음(문서 · 낮음 → **지금 고침**: 4.5 끝에 12-13 덧붙임) · D2 어드민 `traffic-map-client.ts:2` 머리 주석의 줄 번호가 낡음(문서 · 낮음 → TM-02 에서 고칠 몫으로 넘김) | Opus 가 실행으로 본 것: observe 컨트롤러의 JSON 을 어드민 해석기(`createTrafficMapClient`)에 그대로 넣어 `ok: true`(`gt_ms` · 수 0 인 서버 몫 · `error_rate 1.0` · 섞인 칸 포함) · 고장 내기 둘(서버 몫의 정렬 제거 → 13 가운데 4 실패 / 채우는 중을 수치에 섞음 → 3 실패). 응답 크기: 선 200 × 서버 4 이면 약 +140KB, 지금 운영(선 13)은 약 +9KB. 코드를 고친 것이 없어 재점검 대상 없음. 확인하지 못한 것: 리뷰어는 엔진 테스트를 돌리지 않음(메인 회수 때 334 통과로 봄). **observe PR #12 — 병합 확인을 기다림** |
| 12-14 22:58 | **재부팅(12-14 14:42)으로 `/tmp` 의 스크래치가 지워짐** — TM-02 의 작업 트리 `admin-traffic-flow`(구현 전부 · **커밋 전**)와 스크린숏 여덟 장 · 대강의 그림 · 가짜 응답 · 운영에서 읽어 둔 컨테이너 목록이 사라짐. TM-01(observe `feat/traffic-map-by-server` · PR #12)은 커밋 · push 돼 있어 무사 → `git worktree prune` → 작업 트리를 `~/.cache/claude-worktrees/deploy-study-note/admin-traffic-flow`(가지는 `297d782` 그대로)에 다시 만듦 → 구현 워커(Opus)를 다시 시작(단위마다 곧바로 커밋 · 스크린숏은 `~/.cache/claude-worktrees/deploy-study-note/tm02/shots/`) | 다시 만드는 김에 메인이 권장했던 둘을 넣음(사용자의 답 전 — 스크린숏을 다시 보여 드릴 때 함께 확인받는다): 서버 상자의 머리글 "서버 9" 꼴 · 헬스 선에는 글을 싣지 않음. TM-01 의 리뷰가 남긴 D2(어드민 주석의 낡은 줄 번호)는 새로 쓰므로 해당 없음. 잃은 까닭: 구현을 커밋하지 않은 채 화면 확인을 기다렸다 — 앞으로 확인을 기다릴 때도 가지에 커밋해 둔다 |
| 12-14 23:13 | 사용자의 답(12-14 23:2x): observe PR #12 병합 승인 → 병합 · 배포 지켜보기 시작 | 배포 뒤 스모크: `/traffic/map` 의 선에 `by_server` 가 실리는지(서버 쪽에서 읽음). 03a(관측 서버의 규칙 조회)는 이 병합 뒤에 시작할 수 있다 |
| 12-15 00:09 | **observe PR #12 병합 · 배포(12-14 23:14 ~ 23:16 — `6cac53a` · run `49306279599` 성공)** → 운영 스모크(읽기만 — `observe-app-green` 안에서 `/traffic/map`): 선 14 모두에 `by_server` · 서버별 `count` · `filling_count` 의 합이 선과 다른 선 0 · 여러 서버가 받은 선 둘(`ci-agent ← alert` · `ci-agent ← outside` — `ci-agent-158` · `ci-agent-9`) · `ci-agent-164` 의 `missing` 은 여전히 `ci-cd-agent:unreadable` · `llm-nginx:unreadable`. TM-02(다시): 구현 워커(Opus · 12-14 22:58 ~ 23:25 — 커밋 다섯 `9ec29ce` · `a9467ac` · `15c56a0` · `f43fe8f` · `9a79e06` · vitest 8,563 · tsc 0 · build 통과 · 스크린숏 여덟 장 `~/.cache/claude-worktrees/deploy-study-note/tm02/shots/`) 회수 → 메인이 ① 을 직접 봄(상자 셋 · 겹침 없음 · `.164` 흐림과 "70분 전 값" · 통신 못 읽음) → push 전 검사(파일 15 · 걸린 것 0) → 가지를 push(지켜 두려고 — PR 은 화면 확인 뒤) → 사용자 화면에 모음을 띄움 → **화면 확인을 기다림**. TM-03a 착수: 작업 트리 `observe-rules`(가지 `feat/watch-rules-query` — `origin/main` `6cac53a`) | TM-01 닫음. 워커가 고친 기존 테스트 여덟 군데는 모두 화면 · 호출의 꼴이 바뀐 탓(헬스 선이 기본 숨김 · `/metrics/latest` 를 함께 부름 · 점선의 꼴 · 해석 결과에 `project`) — 리뷰에서 다시 본다. 확인하지 않은 것(워커): 운영의 실제 compose 프로젝트 이름(가짜 응답은 `study-note-deploy-system-<저장소>` 를 가정) → 메인이 운영의 `/metrics/latest` 로 대조할 것 · 컨테이너 50 · 선 200 의 장면 · 다크 모드 |
| 12-15 01:51 | TM-03a(observe · `GET /watch/rules`): 구현 워커(Opus · ~ 12-15 00:35 — `d9b80be` · `925402f`) → 테스트 워커(다른 Opus · ~ 01:26 — `5728368` · `d916254` · `efcca76` · 새 테스트 15 · 고장 11 모두 잡음 · README 의 표와 어긋난 곳 없음) → 메인 회수(사본에서 글자 규칙의 응답에 패턴의 글자를 싣게 고장 → `WatchRules*` 단위 9 가운데 1 실패 → 되돌림 · status 0 / 단위 **609** · 엔진 **340** · 실패 0 · 건너뜀 0 다시 셈) → 리뷰(Opus ~ 01:49 ∥ codex) 종합 → 반영 워커(Opus) 시작 | 꼴: 자원 규칙 여섯(판정이 쓰는 `ResourceThresholds` 빈에서 그대로) · 로그 무소식 감시의 대상 · 상태 · 마지막 수신 · 글자 규칙은 이름 · 서비스 · 심각도만. 판정: **W1 + W4**(판정이 보류된 동안 — warm-up · 로그 수집이 멈춘 동안 — 옛 상태 줄의 `firing:false` 가 지금 상태로 나온다 · README 는 null 이 보류라고 적었으나 실제로는 줄이 없을 때뿐 · Opus 가 엔진 탐침으로 재현 · 계약 · 중) → **지금 고친다**(`log_silent` 에 `judging` · `last_judged_at` 을 덧붙임 + README + 보류 장면의 테스트) / **W2**(상태 표에 모르는 규칙 글자의 줄이 있으면 봉투 없는 500 — 재현됨 · 두 자리의 판이 섞일 때 · 낮음) → 지금 고친다(조회가 필요한 규칙 둘만 읽음 — 판정의 길은 그대로) / **W3 = C-WR-02 의 실체**(README 의 "시간 초과 10초"는 요청이 아니라 문장 하나의 상한) → 지금 고친다(문서) / C-WR-01(상태 표가 없으면 200 에 `firing:null`) → 기각: null 은 "모름"이고 README 와 같다(Opus 탐침) — 보류의 구별은 W1 의 칸이 맡는다 / C-WR-02(조회의 SQL 에 시간 제한이 없다) → 기각: 지표 조회 풀에 문장 시간 제한 10초 · 연결 대기 5초가 이미 있다(`ObserveConfiguration.kt:76,180-181`) / C-WR-03("어느 서비스든"의 읽기가 큰 표를 훑는다) → 기각: Opus 가 400만 줄에서 `EXPLAIN ANALYZE` — 서비스 질의 `Index Only Scan` 0.08 ~ 0.18ms · 전체는 PK 역방향 0.1ms / C-WR-04(서비스 수만큼 쿼리) → 기각(지금 규모 · 문장마다 0.1ms). 판정을 바꾸지 않았음을 Opus 가 옮기기 전 판과 SQL 글자까지 대조 · 실제 요청 21 ~ 23ms. 워커가 본 엔진의 흔들림(`LogAlertHttpEngineTest` 의 정리 때 deadlock — 원래 있던 것): 그 뒤 전체 엔진 실행 다섯 번(테스트 워커 2 · 메인 1 · Opus 1 · 구현 워커의 둘째)에서 다시 나지 않음 → NEXT 후보 |
| 12-15 09:37 | TM-03a: 반영 워커(Opus · 12-15 01:51 ~ 02:29 — `26dae54` `log_silent` 에 `judging` · `last_judged_at` · `366f198` 조회가 무소식 감시의 상태 줄 둘만 읽음 · `d2acfcf` README) 회수 → 메인 회수(사본에서 `judging` 을 늘 참으로 → `WatchRules*` 단위 12 가운데 1 실패 → 되돌림 · status 0 / 단위 **612** · 엔진 **343** · 실패 0 · 건너뜀 0) → codex 재점검 → push 전 검사 → push → PR | W1 · W2 · W3 · W4 fixed(루프 1). **워커가 브리핑과 다르게 정한 것(메인이 받아들임)**: `last_judged_at` 을 `/health` 의 `lastJudgedAt` 에서 가져오지 않음 — 그 값은 문이 닫힌 보류 바퀴에도 갱신돼 로그 수집이 멈춘 동안에도 30초마다 앞으로 간다(오래된 `firing` 이 최근 것처럼 보인다) → `LogAlertRound` 에 메모리 칸 `lastOpenJudgedAt`(`@Volatile` · 문이 열린 채로 판정한 바퀴에만 갱신)을 더함 — 판정 · `/health` 의 값 · DB 는 그대로. 어드민이 읽을 새 꼴: `log_silent = {judging: bool, last_judged_at: ISO|null, services: [...], all: {...}|null}` · 감시가 꺼지면 `judging=false` · `last_judged_at=null` · `services=[]` · `all=null`. 재점검의 판정: **P1**(`judging` 을 읽고 상태 줄을 따로 읽는 사이의 경쟁 — 문이 막 열리거나 닫히는 순간 `judging:true` 와 옛 `firing` 이 함께 나올 수 있음 · 중간) → 후보(받아들인 한계): 한 바퀴(30초) 안의 어긋남이고 `last_judged_at` 이 null 이거나 오래된 값이라 읽는 쪽이 알아볼 수 있다 — PR 본문 · README 에 적음 · 03b 가 `last_judged_at` 의 나이도 함께 보게 한다 / **P2**(문 확인이 예외여도 `judging=false` — 헬스가 원래 하던 방식) → 기각(이번 변경이 만든 것이 아님). 남은 것: 병합 확인 → 배포 뒤 스모크(운영의 실제 응답) → 03b |
| 12-15 09:38 | **observe PR #13**(TM-03a — 병합 전). TM-02: 가정 2 를 운영으로 대조(읽기만 — `observe-app-green` 안에서 `/metrics/latest`): 서버 셋 · 컨테이너 31(`.158` 15 · `.164` 5 · `.9` 11) · compose 프로젝트는 모두 `study-note-deploy-system-<이름>`(backend · observe · ci-cd · llm · admin · alert · front + `claude` → `claude-runner` · `runner` → `runner-app`) — 구현이 가정한 이름과 같다 · "그 밖"에 드는 것은 운영에서 둘 · `backend-redis-aof-rewrite` 는 backend 프로젝트의 `running` · 지금은 `.164` 도 켜져 있음(`stale=false`) → 이름 · 프로젝트 · 상태만 고정값으로 저장(`~/.cache/claude-worktrees/deploy-study-note/tm02/latest-containers.json` — 주소 없음을 확인) → 테스트 워커(다른 Opus · 명세의 표에서 · 운영 31개를 고정값으로) 시작 | 화면 확인(사용자)은 아직 — 테스트는 불변식을 보는 것이라 머리글의 글자가 바뀌어도 거의 닿지 않아 먼저 시작함(화면이 바뀌면 그만큼만 고친다) |
| 12-15 09:47 | 사용자: "잠시 작업 중지시켜줄래?" → TM-02 의 테스트 워커를 멈춤(도는 워커 · 백그라운드 실행 0) | 멈춘 자리: TM-02 는 구현이 커밋 · push 돼 있고(`9a79e06`) 테스트는 쓰다 멈춤(작업 트리에 커밋 전 파일이 있으면 다시 시작할 때 워커가 이어 받거나 버린다) · TM-03a 는 PR #13(병합 전). 다시 시작할 때: 화면 확인의 답 → TM-02 테스트 워커 → 회수 → 리뷰 → PR |
| 12-16 19:50 | 사용자의 답(12-16 19:5x): **화면은 이대로 진행**(서버 상자 · 머리글 "서버 9" 꼴 · 헬스 선은 기본 숨김이고 글 없음 · 가로 스크롤) · **observe PR #13 병합** → TM-02 의 테스트 워커를 이어서 시작(앞선 워커의 커밋 `9a0ce2a` · `8b280b5` 위에) · observe #13 의 병합과 배포 지켜보기 시작 | TM-02 의 화면 확인 닫음(사용자 12-16). 03b 는 02 의 PR 뒤 · 03a 의 배포 뒤 |
| 12-16 20:06 | **observe PR #13 병합 · 배포(12-16 19:50 ~ 19:52 — `b37f093` · run `49779140156` 성공)** → 운영 스모크(읽기만 — `observe-app-blue` 안에서 `/watch/rules`): 자원 규칙 여섯이 차례대로 · 메모리 90% / 5분 · `log_silent.judging=true` · `last_judged_at` 이 방금 · 대상 둘(`backend@ci-agent-158` 10분 · `front@ci-agent-9` 10분 — 둘 다 `firing=false` · 마지막 수신이 방금) · 전체 15분 · 글자 규칙 넷(칸은 `name` · `service` · `severity` 뿐). TM-02: 테스트 워커(이어서 · Opus · 19:47 ~ 20:01 — 커밋 넷 `0181322` · `fa99c7b` · `cb6e228` · `ac59646` · 새 테스트 54 + 앞선 워커 35 · 전체 **8,652** · tsc 0 · 고장 18 모두 잡음) 회수 → 메인 회수 시작(stale 서버의 칩을 실행 중으로 고장 → 되돌림 → 전체 · tsc · build) → 리뷰(Opus ∥ codex) 시작 | TM-03a 닫음(배포 · 스모크). **테스트 워커가 찾은 어긋남 둘**(고치지 않고 보고): ① 클라이언트가 `by_server: []` 를 맞는 꼴로 받는다(계약은 한 줄 이상) — 그 선이 "서버를 모름" 마디로 조용히 그려진다 · 서버별 합 = 선의 값도 검사하지 않는다 ② 컨테이너의 `state` 글자를 가리지 않고 그대로 그린다 → 리뷰어 둘에게 판단하게 함. 고친 기존 테스트 여덟 군데의 판단(워커): 일곱은 꼴이 바뀐 탓의 최소 · 하나(`server/traffic-map.test.ts` 의 "주기당 한 번"이 `/traffic/map` 에만 걸림)는 약간 약해짐. 가정 1: 운영 장면과 가장 복잡한 장면에서 겹침 0(선이 195개일 때 끝을 나누지 않는 선끼리 한 줄로 겹치는 곳 14 — 명세 밖) · 가정 2 성립 |
| 12-16 20:14 | TM-02: 메인 회수(stale 서버의 칩을 실행 중으로 고장 → 통신 지도 묶음 389 가운데 2 실패(모델 · 렌더) → 사본 파일로 되돌림 · status 0 / 전체 **8,652** · tsc 0 · `next build` 통과) → 리뷰(Opus 20:05 ~ 20:11 ∥ codex) 종합 → 반영 워커(Opus) 시작 | **받지 않은 값을 지어 그리는 결정적인 길은 없음**(Opus). 판정 — **지금 고친다**: **F1**(CSS 모듈에 `.outsideName` 이 두 번 — 표의 "(목록 밖)"이 굵어진다 · 금지영역 "표 둘 그대로" · 반드시) / **F3 = C-TM-06 = 테스트 워커의 어긋남 ②**(모르는 상태 낱말을 "멈춤"으로 단정하고 원문을 글 · title · data 속성에 실음 — Opus 가 주소가 든 글로 렌더해 재현 · XSS 는 없음) → 도커 상태의 닫힌 목록만 받고 그 밖은 "상태 모름" · 원문은 싣지 않음 / **F4 = C-TM-10**(`stale` 이 값 없음이면 칩만 회색이고 까닭이 없다) → 상자에 적음 / **F5**(컨테이너가 정말 없는 것과 정보가 없는 것이 같은 글) / **F6 = C-TM-03 · 04 · 05 = 어긋남 ①**(`by_server` 의 빈 목록 · 겹친 서버 · 합 ≠ 선을 두 해석기가 받는다 — Opus 가 `createTrafficMapClient` 에 넣어 재현: 합 3 / 선 20 이면 그림은 3건 · 표는 20건) → 두 해석기에서 같은 규칙으로 거부 / **F2 = C-TM-02**(자원 지표가 답하지 않으면 지도의 사건이 최대 5초 늦는다 — 막지는 않음 · 테스트가 7초 안을 받아들임) → 주석을 사실대로(동작은 그대로 — 받아들인 한계) / **F7**(머리 주석 "같은 값을 표 둘로 읽는다"가 사실이 아님 — 컨테이너의 상태는 `aria-hidden` 인 그림에만) → 주석을 고침 · 읽히는 꼴은 03b(칩을 단추로)에서 / **F11**(가로 스크롤 상자에 키보드가 닿지 않을 수 있음) → 표의 스크롤 상자와 같은 방식으로. **후보(NEXT)**: F8(쓰지 않게 된 `TrafficMapView.nodes` — 서버 · 브라우저를 한 배포에서 함께 빼야 함) · F9(선 200개의 상한이 `by_server` 로 갈리기 전에 걸림 — 운영은 14) · F10(선 위의 글끼리의 겹침 검사 · `useState` mock 의 깨지기 쉬움 · 여러 구독자일 때 `/metrics/latest` 의 호출 수) · F12(`/metrics/latest` 를 기간마다 따로 부름 — 30초에 최대 세 번). **기각**: C-TM-01(자원 지표가 없을 때 이름의 표로 상자를 그림 — 명세가 정한 동작 · 화면에 알림) · C-TM-08(그때 부른 쪽을 이름의 표로 — 같음) · C-TM-07(쉬는 자리의 이름 규칙 — 운영 31개에 맞고 셋째 색 · 규칙 밖은 멈춤으로 · Opus 확인) · C-TM-09(오류율과 상태별 수의 모순 — 관측 서버가 계산한 값을 그대로 쓰는 것이 계약). 리뷰어가 본 스크린숏 ① · ④: 겹침 없음. 확인하지 못한 것: 지금 운영에서 통신 쪽 서버 이름과 자원 지표 쪽 이름이 같은가(12-15 의 스모크에서는 둘 다 `ci-agent-9/158/164`) · 다크 모드 |
| 12-16 21:05 | TM-02: 반영 워커(Opus · ~ 20:27 — 커밋 일곱 `7eb3689` · `1a76637` · `1bf7bdb` · `5d9e5ef` · `e37f435` · `3875700` · `b672a5a` · 새 테스트 18 · 스크린숏 아홉 장면으로 갱신) 회수 → 메인이 ⑨ 를 직접 봄(상태 모름 칩 셋 · "값의 낡음을 모름" · "컨테이너 없음" · 겹침 없음) · ① ⑨ 를 사용자에게 보냄 → 메인 회수(서버별 수의 규칙 함수를 "한 줄이라도 있으면 통과"로 고장 → 통신 지도 묶음 407 가운데 6 실패 → 사본 파일로 되돌림 · status 0 / 전체 **8,670** · tsc 0 · `next build` 통과) → codex 재점검 → push 전 검사 → push → PR | F1 · F2(주석) · F3 · F4 · F5 · F6 · F7(주석) · F11 fixed(루프 1). 서버별 수의 규칙은 `traffic-map-view.ts` 의 `isByServerConsistent` 한 함수 — 두 해석기가 함께 쓴다. 워커가 고친 이번 가지의 테스트: `traffic-map-client-by-server.test.ts` 의 틀린 꼴 21가지 표(한 줄짜리 경우가 합의 규칙에 함께 걸려 보려던 규칙과 무관하게 통과하게 되는 것을 막으려 맞는 짝과 함께 두게 바꿈). 재점검의 판정: **P1**("컨테이너 없음"이 묶음이 하나도 없는 상자에만 — 통신이 묶음을 만든 서버는 묶음에 "컨테이너 정보 없음"이 남음 · 중간) → 후보: 프로젝트 이름의 대응이 틀려 "그 밖"에 들었을 수 있어 묶음 단위로는 단정하지 않기로 한 것(워커) / **P2**(빈 `by_server` 를 늘 거부 — 0건인 선에 빈 목록이 오면) → 기각: 관측 서버는 칸이 있는 선에만 줄을 만들어 늘 한 줄 이상이다(TM-01 의 리뷰 · 운영 스모크의 `admin <- edge request 0 [('ci-agent-9', 0)]`) / **P3**(브라우저 쪽이 서버 이름을 가린 뒤 겹침을 검사 — 주소 꼴의 서버 이름 둘이 같은 가림 글자가 됨) → 후보: 운영의 서버 이름은 `ci-agent-N` / **P4**(상태의 닫힌 목록 — 관측 서버가 사람이 읽는 `Up 3 hours` 를 주면 모두 상태 모름) → 기각: 운영의 `/metrics/latest` 는 `running` · `exited` 를 준다(12-15 에 읽은 31개). 남기는 한계(워커): 서버별 `status` 의 합은 검사하지 않음 · CSS 머리 주석의 "같은 값은 표에 있다". 남은 것: 병합 확인 → 배포 → 사용자가 운영 화면을 봄(로그인 필요) → 03b |
| 12-16 21:06 | **admin PR #18**(TM-02 — 병합 전). push 전 검사가 "확인 필요 2"(사설 IP 꼴 `172.16.4.2` — `traffic-server-figure-render.test.ts:456-457`)를 냈는데 같은 명령 줄에 이어 둔 push 가 그대로 나감(메인의 실수 — 검사와 push 를 한 줄에 잇지 않는다) → 곧바로 대조: 그 값은 "주소 꼴의 서버 이름을 가리는가"를 보는 테스트의 지어낸 값 · diff 안의 IPv4 꼴 5개 가운데 실제 서버 주소 목록과 겹치는 것 0 · 같은 /24 대역 0 → 그대로 둠. TM-03b 착수: 작업 트리 `admin-traffic-watch`(가지 `feat/traffic-map-watch` — 02 의 `b672a5a` 위) | 앞으로 push 전 검사는 결과를 읽은 뒤 다음 호출에서 push 한다("확인 필요"가 0 이 아니면 멈춤) |
| 12-16 21:12 | 사용자: "진행하자"(12-16 21:0x) → **admin PR #18 병합**(`c7d1508`) → 배포 run `49792947342` 성공(21:11) → 스모크(읽기만 — `.9`): `admin-app-green` healthy · 뜬 뒤 로그에 error · unhandled 0 · 어드민 주소는 로그인으로 넘김(307) · 사이트 200. TM-03b 의 구현 워커(Opus)는 02 의 끝 `b672a5a` 위에서 진행 중 | TM-02 의 배포까지 끝. **사용자가 볼 것**(로그인 필요 — QA 13-9e): 운영의 통신 지도가 서버 상자 셋 · 칩 31 로 그려지는가 · `.164` 가 켜진/꺼진 때의 모습 · 헬스 확인 보기 |
| 12-16 22:35 | TM-03b: 구현 워커(Opus · ~ 21:41 — 커밋 셋 `d79b57c` 받아 오기 · `0023c09` 화면 모델 `traffic-watch-coverage.ts` · `1db1db1` 칩의 표시와 자세히 보기 · vitest 8,673 · tsc 0 · build 통과 · 스크린숏 열 장면 `~/.cache/claude-worktrees/deploy-study-note/tm03b/`) 회수 → 메인이 ① · ② 를 직접 봄(칩 오른쪽에 칸 넷 — 자원 · 로그 · 통신 · 헬스 · 빈틈 셋은 "자원뿐" · 패널에 상태 · 규칙 여섯의 수치 · 로그 · 통신 · 헬스 감시 · 의존 헬스 · 링크 · 겹침 없음) → **운영의 `/monitors` 와 고정 표를 대조**(읽기만 — 알림 서버 안에서): 감시 13(`admin` · `backend` · `backend-deps` · `claude-runner` · `deploy-agent-backend/front/llm` · `deploy-master` · `front` · `llm` · `observe` · `observe-undelivered` · `practice-runner` — 모두 UP) = 표의 열셋과 같음 → push 전 검사(확인 필요 2 — 테스트의 지어낸 주소 꼴 `10.20.30.40` · `172.16.4.2`: 실제 주소와 겹침 0 · 같은 대역 0 을 확인한 **뒤에** push) → 가지를 push(지켜 두려고) → 사용자에게 화면을 보냄 → **화면 확인을 기다림** | 표시의 모양(워커가 고름): 칩 오른쪽 14px 칸 넷에 글자(✓ · 직 · 간 · 활 · – · ✕ · ! · … · ?) + 결의 색 · 그림 아래 범례 한 줄 · 상자 폭 276 → 312. 운영 31개의 빈틈: **자원 지표뿐** `alert-app-blue/green` · `backend-redis-aof-rewrite` / **헬스 감시 없음** `alert-nginx` / 간접뿐 — DB · Redis · 검색 엔진 · 임베딩 · `observe-postgres` · `llm-ollama` · nginx 여섯. 그림의 `aria-hidden` 은 풀림(svg 는 이름 있는 묶음 · 선과 장식만 숨김 · 칩과 묶음의 머리는 단추 · Enter/Space 로 열고 Esc 로 닫으면 포커스가 칩으로). 워커가 정한 값: 로그의 "최근" = 2시간 창 · 무소식 판정을 지금의 사실로 보는 한계 = 마지막 판정 90초. 워커가 고친 기존 테스트 넷(호출 수 2 → 5 · `aria-hidden` · 경로 목록) — 리뷰에서 본다. 알아야 할 위험: 통신을 읽는 대상과 ci-cd 의 서비스 이름은 저장소의 예시에서 옮긴 것(운영 `.env` 는 읽지 않음) · 로그 통계의 캐시가 모듈에 하나라 테스트 순서에 따라 호출 수가 달라질 수 있음 · 다크 모드 |
| 12-16 22:39 | 사용자(스크린숏 다섯 장을 보고): "이대로 진행해보자" → TM-03b 의 화면 확인 닫음(메인이 권한 "발화하지 않은 규칙을 한 줄로 접기"는 하지 않음 — 지금 모습 그대로) → 테스트 워커(다른 Opus · 명세의 03b 표에서 · 운영 31개와 감시 13을 고정값으로) 시작 | 차례: 테스트 → 메인 회수 → 듀얼 리뷰 1패스 → PR → 병합 확인 |
| 12-16 23:10 | TM-03b: 테스트 워커(다른 Opus · ~ 22:58 — 커밋 넷 `f9146bd` · `0f1b33c` · `d0ea5e3` · `08178a7` · 새 테스트 89 · 전체 **8,762** 두 번 · 고장 20 모두 잡음) 회수 → 메인 회수(첫 시도의 고장은 코드의 꼴과 맞지 않아 **적용되지 않았음** — 고장 없이 통과한 것이라 인정하지 않고 다시: "헬스 감시를 받지 못했으면 자원뿐으로 단정하지 않는다"의 조건을 뺌 → 통신 지도 묶음 496 가운데 3 실패(모델 둘 · 렌더 하나) → `git checkout` 으로 되돌림 · status 0 / 전체 8,762 · tsc 0 · `next build` 통과) → 리뷰(Opus ~ 23:07 ∥ codex) 종합 → **운영 설정과 고정 표의 대조**(읽기만 — 배포 에이전트 컨테이너의 환경에서 두 값만): `.158` 이 읽는 것 `backend-nginx` · `observe-nginx` · `ci-cd-agent` / `.9` 가 읽는 것 `front-nginx` · `admin-nginx` · `alert-nginx` · `ci-cd-master` · `ci-cd-agent` · 로그의 서비스 이름 `ci-agent-158` · `ci-agent-9` · `ci-master` — 표와 같음(`.164` 는 통신 지도의 `missing` 이 `llm-nginx` · `ci-cd-agent` 를 대어 같은 것으로 봄) → 반영 워커(Opus) 시작 | 고정 표 셋은 운영과 어긋난 곳 없음(Opus 가 감시마다 근거를 대조 · 실제 Chrome 에서 Tab · Enter · Esc · 포커스 복귀 확인). 판정 — **지금 고친다**: **F1**(통신 수집이 밀린 서버 — `receiveDelayed` · 읽기 진도 없음 — 의 칩이 "읽음 ✓" · Opus 재현: 정상 장면과 글자 하나 다르지 않음 · 데이터 · 중간 · 반드시) / **C-W06**(표에 있는 감시가 성공한 `/monitors` 응답에서 빠지면 남은 감시로만 정상이 됨 — 빈 목록도) → 빠진 감시는 "상태 받지 못함" / **F2 = C-W04 의 한 면**(무소식 감시 대상이 아닌 서비스가 2시간 조용하면 ✕ — 밤새 조용한 `admin` 이 거짓 경보 · Opus 재현) → 문제의 결을 쓰지 않고 중립으로(메인이 정함 — 관측 서버가 감시하지 않는 것을 어드민이 문제로 단정하지 않는다) / **F3 = 테스트 워커의 어긋남 ①**(규칙 목록에서 빠진 규칙의 발화가 패널에서 사라짐 — 재현됨) → 줄의 목록을 고정 차례로 / **F4**(무소식 감시가 꺼진 설정에서도 보류 안내) / **C-W03**(미래 시각을 신선하다고 봄) → 1분 넘는 미래는 모름. **후보(NEXT)**: F5 = C-W01(브라우저가 받은 사건의 `watch` 가 틀리면 사건 전체를 버림 — 배포 중 옛 자리의 SSE 를 새 번들이 받는 순간뿐 · TM-02 의 `containers` 와 같은 꼴) · F6(`/watch/rules` · `/monitors` 를 기간마다 따로 — 30초에 최대 세 번 · TM-02 의 F12 와 묶음) · F7(렌더 테스트의 `useState` · jsx-runtime 감싸기의 깨지기 쉬움) · C-W04(시간대의 끝을 마지막 수신으로 — 창이 최대 한 시간 후함) · C-W08(규칙의 풀림 조건 일부가 글에서 빠짐). **기각**: 어긋남 ②(`/monitors` 실패 때 표에 감시가 없는 칩은 "헬스 감시 없음" — 표에서 정해지는 사실 · 자원뿐 판정은 꺼짐) · 어긋남 ④(모르는 규칙 이름은 상자와 패널에서 함께 빠져 어긋나지 않음) · C-W02(느린 조회만큼 지도가 늦어짐 — 조회마다 5초 기한 · 병렬이라 최악 5초 · TM-02 에서 받아들인 한계와 같음) · C-W05(같은 서비스가 두 서버에 — 운영 구성 아님) · C-W07(수치가 빠진 규칙 → "?"로 보임: 받지 못함의 표시) · C-W09(실행 중 관측 서버 주소가 바뀜 — 환경 변수는 뜰 때 정해짐) |
| 12-16 23:29 | TM-03b: 반영 워커(Opus · ~ 23:24 — 커밋 일곱 `60942b8` · `24737bf` · `6c30278` · `c89a32a` · `8deba5a` · `5dfcaf0` · `a9cef81` · 새 테스트 11 · 스크린숏 열한 장면) 회수 → 메인이 ⑩ 을 직접 봄(서버 9 의 통신 칸 `…` · 빠진 감시의 헬스 칸 `?` · `admin` 의 로그 칸 `조` · 겹침 없음)·사용자에게 보냄 → 메인 회수(고장이 실제로 적용됐는지부터 확인: 밀린 서버의 판정을 `"read"` 로 되돌림 — 바뀐 줄 1 → 통신 지도 묶음 507 가운데 1 실패 → `git checkout` 으로 되돌림 · status 0 / 전체 **8,773** · tsc 0 · `next build` 통과) → codex 재점검 → 재점검 반영 워커(Opus) 시작 | F1 · C-W06 · F2 · F3 · F4 · C-W03 fixed(루프 1). 워커가 더한 글자: 조용함 = `조`(처음의 `○` 는 칸 안에서 빈 칸처럼 보여 바꿈 — 사용자에게 알림). 재점검의 판정: **P1**(`/watch/rules` 를 받지 못하면 대상 여부를 모르는데 조용한 서비스가 ✕ — 모르는 것을 문제로 단정) → 지금 고친다(모름 `?` 으로) / **P3**("전체" 무소식 감시가 발화 중인데 서비스별 대상이 아닌 칩은 `조` — 전체 장애가 칩에서 가려짐) → 지금 고친다(전체 감시가 지금 발화 중이면 최근 로그가 없는 서비스는 ✕) / 범례의 `…` 가 "오래됨"뿐(워커가 짚음) → "오래됨 · 밀림" / **P2**(대상 여부를 모든 서버의 줄에서 찾음 — 같은 서비스의 줄이 다른 서버에만 있을 때) → 기각: 운영 구성 아님 · 틀려도 문제 쪽 / **P4**(규칙 목록에서 빠진 규칙이 발화도 없으면 "수치 받지 못함 — 발화 아님"이 초록) → 기각: 발화 여부는 `/metrics/latest` 에서 실제로 받은 값(404 장면과 같은 꼴 — 리뷰에서 맞다고 봄). 재점검에서 나온 것을 한 번 더 고치므로, 그 반영은 메인이 diff 와 테스트로 확인한다(리뷰어를 다시 돌리지 않는다 — 중간의 1패스 + 재점검 1회) |
| 12-16 23:45 | TM-03b: 재점검 반영 워커(Opus · ~ 23:36 — `91950b0` 규칙을 받지 못했으면 조용한 서비스는 모름 `?` · `5318a2e` 전체 무소식 감시가 지금 발화 중이면 최근 로그가 없는 서비스는 ✕ + 그림 위 안내 · `7cafb47` 범례 "… 오래됨 · 밀림" · 새 테스트 6 · 스크린숏 11a · 11b) 회수 → 메인이 diff 를 읽음(로그 칸의 판정 한 줄: 규칙 없음 → 모름 / 대상 → ✕ / 전체 발화 → ✕ / 그 밖 → 조 · 운영 31개의 갈래 표는 그대로) → 메인 회수(고침 1 을 되돌림 — 바뀐 줄 1 → 통신 지도 묶음 513 가운데 1 실패 → `git checkout` · status 0 / 전체 **8,779** · tsc 0 · `next build` 통과) → push 전 검사(확인 필요 2 — 앞서 대조한 테스트의 지어낸 주소 꼴 둘 · 결과를 읽은 뒤 다음 호출에서 push) → push → **admin PR #19** | P1 · P3 · 범례 fixed(재점검 뒤의 반영 — 리뷰어를 다시 돌리지 않고 메인이 diff · 테스트 · 고장 내기로 확인). 워커가 남긴 것: 무소식 감시의 대상이라 원래 ✕ 인 칩에는 "전체 감시 발화 중"을 덧붙이지 않음 · 범례의 `?` 는 "받지 못함"뿐(새 상태도 그 글자). 남은 것: 병합 확인 → 배포 → 사용자가 운영 화면을 봄(로그인 필요) → 사이클 마감(NEXT · 완료 요약 · 측정 로그) |
| 12-17 08:56~08:59 | admin PR #19 병합(사용자 확인 "진행하자") → 배포 | 병합 전 사이트 200 · PR CLEAN. deploy 실행 49936548766 success. 운영 `admin-app-blue` healthy(이미지 51355be), 시작 뒤 로그의 오류 낱말 0건, 사이트 200. 화면은 로그인이 필요해 사용자가 본다 |
| 12-17 09:06 | 마감 정리 | 완료 요약(Opus 워커의 초안 — 스니펫 하나를 `c7d1508` 의 실제 파일과 대조해 같음)을 아래에 붙임 · 요구 대조를 채움(운영 화면 확인 한 줄과 곁가지 한 줄만 `열림`) · QA A-15 에 새 꼴을 적음(명세 1절의 "설계 · QA 문서") · NEXT · 측정 기록 갱신 · CS 이슈 0건(아카이브할 것 없음 — 재부팅으로 잃은 작업 트리는 절차의 일로 메모리에 남김) |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|
| 12-13 15:23 | TM-01 | 덜 채워진 선의 경고색을 빼고 점선과 선 위의 글로만 나타낸다 · 굵기의 수에 채우는 중인 수를 넣는다 · 선 위의 응답 시간은 표와 같은 `95% ≤ 50ms` 꼴 | 화면을 보일 때 함께 알리고 바꿀 수 있다(스크린숏 단계) | 테스트 워커가 이 꼴로 쓴다 |

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| TM-01 | spec §8 | 착수 직후 한 장: 겹침이 심하면 멈추고 알림 | log 12-13 15:23(①·④ 를 메인이 봄 — 읽힘) | 닫음 |
| TM-01 | spec §2 task 01 | `/traffic/map` 의 선마다 `by_server`(합이 선의 수와 같음 · 여러 서버는 갈림 · 기존 칸 그대로) | observe `traffic/TrafficController.kt` 의 `edgeStatistics` · 병합 `6cac53a`(#12) · 운영에서 선 14 모두 합이 같고 둘이 서버마다 갈림(log 12-14) · 계약 문서 `d7a295d` | 닫음 |
| TM-02 | spec §2 task 02 | 서버 상자(정해진 차례 · 바깥과 엣지는 밖) · 서비스 묶음(프로젝트 + 고정 표) · 그 밖 묶음 | admin `lib/traffic-server-boxes.ts`(`buildTrafficServerMap`) · `lib/traffic-figure-layout.ts` · 병합 `c7d1508`(#18) | 닫음 |
| TM-02 | spec §2 task 02 | 컨테이너 칩(실행 중 · 쉬는 자리 · 멈춤 · 두 자리가 다 멈춤) · 값이 오래된 서버 · 컨테이너 정보 없음 | admin `lib/traffic-server-boxes.ts:181-189`(`chipKindOf` — `c7d1508` 판의 줄) · `freshnessUnknown` · 병합 `c7d1508`(#18) | 닫음 |
| TM-02 | spec §2 task 02 | 선: 받는 쪽은 `by_server` · 부른 쪽은 이름으로 · 모르면 상자 밖 · 옛 observe 에서도 그려짐 | admin `lib/traffic-map-view.ts`(`isByServerConsistent`) · `lib/traffic-server-boxes.ts` · 병합 `c7d1508`(#18) | 닫음 |
| TM-02 | spec §2 task 02 | 선의 뜻(굵기 · 색 · 글 · 점선 · 헬스 숨김)은 첫 판 그대로 · 통신을 읽지 못한 컨테이너의 표시 | admin `ui/TrafficMapBody.tsx` · `lib/traffic-figure-layout.ts` · 병합 `c7d1508`(#18) · 헬스 선에는 글을 싣지 않게 바꿈(log 12-13 20:37 뒤) | 닫음 |
| TM-02 | spec §2 task 02 | 선이 상자와 칩을 가리지 않음 · 자원 지표가 없어도 지도는 뜸 · 표 · 안내 · 상한 · `aria-hidden` 은 그대로 | admin `lib/traffic-figure-layout.ts` · `server/traffic-map.ts`(자원 조회 실패는 따로 갈림) · 병합 `c7d1508`(#18) · `aria-hidden` 은 03b 에서 풀림(칩이 단추가 됨 — 03b 의 합의한 불변식 · 병합 `51355be`) | 닫음 |
| TM-03 | spec §9 | 감시의 표시(칩 · 묶음의 표시 + 누르면 자세히) — 조사 뒤 불변식을 채워 다시 합의 | 03a observe `watch/WatchRulesController.kt` · 병합 `b37f093`(#13) / 03b admin `lib/traffic-watch-coverage.ts` · `ui/TrafficMapBody.tsx`(`WatchMarks` · `TrafficWatchPanel`) · 병합 `51355be`(#19) · 불변식 여덟은 명세 03b 표(다시 합의) | 닫음 |
| TM-01·02 | spec §5 | 테스트는 다른 워커가 명세에서 · 고장 내기 · 기존 테스트 통과 · 듀얼 1패스 + 재점검 | 타임라인의 회수 행들 — TM-01 unit 600 · engine 334 / TM-03a 고장 1/9 · 612 · 343 / TM-02 고장 2/389 · 6/407 · 전체 8,670 / TM-03b 고장 3/496 · 1/507 · 1/513 · 전체 8,779 · 리뷰 판정은 아래 ledger 절이 가리키는 행 | 닫음 |
| TM-02 | spec §5 | 스크린숏 여덟 장면을 사용자가 봄 | 12-16 사용자가 TM-02 아홉 장면을 보고 "이대로 진행" · 03b 장면을 보고 12-16 22:39 "이대로 진행해보자" | 닫음 |
| TM | spec §5 | 배포 뒤: observe 의 `by_server`(서버에서 읽음) · 사용자가 운영 화면을 봄(QA 13-9e) | observe 는 서버에서 읽음(log 12-14 · 12-16) · **사용자의 운영 화면 확인은 아직**(로그인 필요 — QA A-15 에 새 꼴을 적음 12-17) | 열림 |
| 곁가지 | spec §9 | `.164` 의 `unreadable` 의 원인을 읽기만으로 실증하고 고칠 범위를 물음 | 12-13 09:37 에 운영에서 지금도 그 상태임을 확인(원인 실증은 아직) | 열림 |

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

> 이 작업은 ledger 를 표로 따로 쓰지 않았다 — 지적마다의 판정(기각 / 지금 고친다 / 후보)은 타임라인의 리뷰 행에 있다: 12-13 22:14(TM-01) · 12-15 01:51 · 09:37(TM-03a) · 12-16 20:14 · 21:05(TM-02) · 12-16 23:10 · 23:29(TM-03b). 후보로 남긴 것은 아래 완료 요약 4절.

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]

## 완료 요약 (마감 시)

> 근거: 작업 폴더 `docs/cross-cutting/plans/2026-12-13/traffic-map-flow/` 의 `requirement-spec.md` · `log.md`(마지막 행 12-17 08:56~08:59) + 서비스 저장소의 `origin/main`(observe `b37f093` · admin `51355be`)과 PR 병합 커밋의 diff. 스니펫은 `git show` · `git diff` 출력에서 그대로 옮겼다.

### 1. 무엇이 됐나

**task 01 — observe: 선마다 서버별 수(PR #12 · 병합 `6cac53a` · 12-14 23:14 ~ 23:16 배포)**
`GET /traffic/map` 의 `edges[]` 마다 `by_server[]` 를 덧붙였다 — 그 선을 받은 서버마다 `{server, <통계>, filling_count}` 한 줄이고, 선의 값과 같은 함수(`edgeStatistics`)로 그 서버의 칸만 계산한다. 기존 칸 · 선의 차례는 그대로다(덧붙이기만). 운영 스모크에서 선 14 모두에 `by_server` 가 실렸고 서버별 합이 선과 다른 선은 0, 여러 서버가 받은 선 둘(`ci-agent ← alert` · `ci-agent ← outside`)이 서버마다 갈렸다. 계약 문서 `communication-protocol.md` 4.5 에 12-13 덧붙임으로 적었다.

**task 02 — admin: 서버 ⊃ 서비스 ⊃ 컨테이너의 그림(PR #18 · 병합 `c7d1508` · 12-16 21:11 배포)**
원 위에 서비스 이름 마디를 놓던 그림을 버리고, 서버 상자(`.9` → `.158` → `.164`) 안에 compose 프로젝트로 묶은 서비스 묶음과 컨테이너 칩(실행 중 · 쉬는 자리 · 멈춤 · 상태 모름)을 그리고 묶음 사이를 굵기 = 요청 수 · 색 = 오류율 · 선 위 수치의 선으로 잇는다. 받는 쪽 서버는 `by_server` 로, 부른 쪽은 이름으로 정하고 모르면 상자 밖 마디로 보낸다. 통신 지도가 `/metrics/latest` 도 받아 오고(실패는 따로 갈림) 자원 파서가 `project` 를 읽게 됐다. 리뷰 반영으로 `by_server` 의 빈 목록 · 겹친 서버 · 합 ≠ 선을 두 해석기가 같은 규칙(`isByServerConsistent`)으로 거부하고, 도커의 닫힌 목록 밖의 상태 낱말은 "상태 모름"으로 원문 없이 그린다.

**task 03a — observe: 걸려 있는 감시 규칙의 조회(PR #13 · 병합 `b37f093` · 12-16 19:50 ~ 19:52 배포)**
`GET /watch/rules`(기존 조회와 같은 비밀값 머리글 인증)가 자원 규칙 여섯의 수치, 로그 무소식 감시의 대상 · 상태 · 마지막 수신, 글자 규칙의 이름 · 서비스 · 심각도(찾는 글자는 싣지 않음)를 낸다. 리뷰(W1 · W4)로 `log_silent` 에 `judging` · `last_judged_at` 을 더했고, `last_judged_at` 은 문이 열린 채 판정한 바퀴에만 갱신되는 새 메모리 칸 `lastOpenJudgedAt` 에서 온다. 운영 스모크에서 규칙 여섯 · 대상 둘 · 전체 15분 · 글자 규칙 넷(칸은 `name` · `service` · `severity` 뿐)을 확인했다.

**task 03b — admin: 컨테이너마다 감시 표시와 자세히 보기(PR #19 · 병합 `51355be` · 12-17 08:56 ~ 08:59 배포)**
칩 오른쪽에 감시 갈래 넷(자원 · 로그 · 통신 · 헬스)의 칸을 글자와 결의 색으로 그리고, 헬스 감시는 이름의 고정 표로 직접 / 간접 / 없음(쉬는 자리는 "활성 자리만")으로 가른다. 칩과 묶음 머리는 단추가 되어 Enter/Space 로 자세히 보기 패널(상태 · CPU · 메모리 · 규칙 수치와 발화 · 로그 · 통신 · 헬스 감시 · 의존 헬스 · 링크)을 열고 Esc 로 닫는다(그림의 `aria-hidden` 을 풀었다). 받지 못한 값은 "받지 못함"(`?`)으로, 표에 없는 감시는 "컨테이너와 잇지 못한 감시"로 따로 보인다. 운영 31개의 빈틈 — 자원 지표뿐(`alert-app-blue/green` · `backend-redis-aof-rewrite`) · 헬스 감시 없음(`alert-nginx`) — 이 화면에 드러난다.

### 2. 핵심 diff (before / after)

#### task 01 — `TrafficController.map` 이 선마다 서버 몫을 싣는다

저장소 `study-note-deploy-system-observe` · 파일 `src/main/kotlin/xyz/junproject/observe/traffic/TrafficController.kt` · 병합 커밋 `6cac53a3feeba3dd7ca7fc6bdfe49953364292b1`(부모 `f41bbf1`) — `git diff 6cac53a3^1 6cac53a3` 에서 옮김.

```diff
             val progress = reader.serverProgress()
-            // 저장소가 (서버 · 선 · 채우는 중)마다 합쳐 준다 — 여기서는 서버들을 선마다 더하기만
+            // 저장소가 (서버 · 선 · 채우는 중)마다 합쳐 준다 — 여기서는 서버들을 선마다 더하고, 서버마다의 몫은 같은 계산으로 따로 싣는다
             val edges = reader.edgeTotals(start, end).groupBy { Triple(it.service, it.caller, it.trafficClass) }
                 .toSortedMap(compareBy({ it.first }, { it.second }, { it.third.wireName }))
                 .map { (key, rows) ->
-                    val (filling, settled) = rows.partition { it.filling }
-                    mapOf("service" to key.first, "caller" to key.second, "class" to key.third.wireName) +
-                        statistics(settled.fold(TrafficTotals.EMPTY) { sum, row -> sum + row.totals }) +
-                        ("filling_count" to filling.sumOf { it.totals.count })
+                    val byServer = rows.groupBy { it.server }.toSortedMap().map { (server, serverRows) -> mapOf("server" to server) + edgeStatistics(serverRows) }
+                    mapOf("service" to key.first, "caller" to key.second, "class" to key.third.wireName) + edgeStatistics(rows) + ("by_server" to byServer)
                 }
@@ -192,6 +192,12 @@ class TrafficController(
+    /** 지도의 선 하나(또는 그 선의 서버 하나 몫)의 수치 — 채워진 칸의 [statistics] 와 채우는 중인 칸의 요청 수(`filling_count`) */
+    private fun edgeStatistics(rows: List<TrafficEdgeTotals>): Map<String, Any?> {
+        val (filling, settled) = rows.partition { it.filling }
+        return statistics(settled.fold(TrafficTotals.EMPTY) { sum, row -> sum + row.totals }) + ("filling_count" to filling.sumOf { it.totals.count })
+    }
```

#### task 02 — 원 배치에서 서버 ⊃ 서비스 ⊃ 컨테이너로

저장소 `study-note-deploy-system-admin` · 병합 커밋 `c7d15080577bee7bfee09b7ea557459ce2f5a238`(부모 `297d782`).

before — `src/features/traffic-map/ui/TrafficMapBody.tsx` 의 부모 판(`git show 297d7829:…` 62-72행 · 이 병합에서 지워짐):

```tsx
const FIGURE_SIZE = 480;
const FIGURE_RADIUS = 180;
const NODE_RADIUS = 34;

/** 마디를 원 위에 고르게 놓고, 선은 부른 쪽 → 받는 쪽의 굽은 선(같은 두 마디의 갈래는 굽은 정도로 가른다). 덜 채워진 선은 점선. */
function TrafficFigure({ view }: { view: TrafficMapView }) {
  const center = FIGURE_SIZE / 2;
  const positions = new Map(view.nodes.map((name, index) => {
    const angle = (2 * Math.PI * index) / view.nodes.length - Math.PI / 2;
    return [name, { x: center + FIGURE_RADIUS * Math.cos(angle), y: center + FIGURE_RADIUS * Math.sin(angle) }] as const;
  }));
```

after — 새 파일 `src/features/traffic-map/lib/traffic-server-boxes.ts`(`git show c7d15080:…` 181-189행 — 칩의 갈래):

```ts
/** 칩의 갈래 — 값이 오래된 서버 · 상태 없음 · 목록 밖의 낱말이면 상태 모름(fresh 가 아니면 실행 중의 색을 쓰지 않는다). */
function chipKindOf(container: TrafficContainerView, siblings: readonly TrafficContainerView[], fresh: boolean): ContainerChipKind {
  const state = containerChipStateOf(container.state);
  if (!fresh || state === null || state === "unrecognized") return "unknown";
  if (container.state === "running") return "running";
  const base = slotBaseOf(container.name);
  const otherSlotRunning = base !== null && siblings.some((other) => other.name !== container.name && slotBaseOf(other.name) === base && other.state === "running");
  return container.state === "exited" && otherSlotRunning ? "idle_slot" : "stopped";
}
```

#### task 03a — `/watch/rules` 의 로그 무소식 감시 칸

저장소 `study-note-deploy-system-observe` · 새 파일 `src/main/kotlin/xyz/junproject/observe/watch/WatchRulesController.kt` · 병합 커밋 `b37f0932ad11ac425acd9d10167fb6166f87a462`(부모 `6cac53a`). before: 파일 없음(새 조회). after: `git show b37f0932:…` 94-113행.

```kotlin
    /**
     * 무수신 감시의 대상(설정의 차례)과 상태 — 상태 줄이 없으면 `firing` 은 null. `judging` 이 false 면(보류) 상태 줄은 마지막 판정의 값이다.
     * 감시가 꺼져 있으면 판정이 돌지 않으므로 `judging` false · `last_judged_at` null
     */
    private fun logSilent(): Map<String, Any?> {
        if (!logAlertSettings.enabled) return mapOf("judging" to false, "last_judged_at" to null, "services" to emptyList<Any>(), "all" to null)
        val judging = logAlertRound.judgingNow(Instant.now())
        val lastJudgedAt = logAlertRound.lastOpenJudgedAt
        val states = logSilentStatus.committedStates()
        fun stateOf(service: String, rule: LogRule) = states.firstOrNull { it.service == service && it.rule == rule }
        val lastReceived = logSilentStatus.lastReceivedOf(logAlertSettings.services.map { it.service })
        val services = logAlertSettings.services.map { watched ->
            mapOf("service" to watched.service, "server" to watched.server, "threshold_ms" to watched.threshold.toMillis()) +
                status(stateOf(watched.service, LogRule.SILENT), lastReceived[watched.service])
        }
        val all = logAlertSettings.allThreshold?.let { threshold ->
            mapOf("threshold_ms" to threshold.toMillis()) + status(stateOf(LogSilentJudge.ALL_SERVICES, LogRule.SILENT_ALL), logSilentStatus.lastReceivedOfAny())
        }
        return mapOf("judging" to judging, "last_judged_at" to lastJudgedAt?.toString(), "services" to services, "all" to all)
    }
```

#### task 03b — 칩마다 통신 · 헬스 감시의 판정

저장소 `study-note-deploy-system-admin` · 새 파일 `src/features/traffic-map/lib/traffic-watch-coverage.ts` · 병합 커밋 `51355be18248a19503f3ec299d2427b9c776adf2`(부모 `c7d1508`). before: 파일 없음. after: `git show 51355be1:…` 270-289행.

```ts
        // 통신
        const collector = view.servers.find((candidate) => candidate.server === server);
        const trafficState: TrafficState = !TRAFFIC_READ_CONTAINERS.includes(name) ? "not_target" : chip.unreadable ? "unreadable"
          : collector === undefined ? "unknown" : collector.behind ? "behind" : "read";
        // 헬스 감시
        const links: LinkedMonitor[] = [];
        for (const [monitorName, entry] of Object.entries(HEALTH_MONITOR_CONTAINERS)) {
          const relation = entry.direct.some((target) => targetMatches(target, name, server, serverOf)) ? "direct"
            : entry.indirect.some((target) => targetMatches(target, name, server, serverOf)) ? "indirect" : null;
          if (relation === null) continue;
          matchedMonitors.add(monitorName);
          const monitor = monitorByName?.get(monitorName) ?? null;
          links.push({ name: monitorName, relation, monitor, notListed: monitorByName !== null && monitor === null });
        }
        const relation: HealthRelation = links.length === 0 ? "none" : idle ? "active_slot" : links.some((link) => link.relation === "direct") ? "direct" : "indirect";
        const worst = links.reduce<WatchMonitorView["status"] | null>((current, link) => (link.monitor === null ? current
          : current === null || STATUS_WEIGHT[link.monitor.status] > STATUS_WEIGHT[current] ? link.monitor.status : current), null);
        // 장애가 먼저 · 그다음 목록에 없음(받지 못함) · 확인 전 · 모두 정상일 때만 정상
        const status: HealthStatus = links.length === 0 ? null : monitorByName === null ? "not_received" : worst === "DOWN" ? "down"
          : links.some((link) => link.notListed) ? "not_listed" : worst === "UNKNOWN" ? "unknown" : "up";
```

(`collector.behind ? "behind"` 는 리뷰 F1 — 통신 수집이 밀린 서버의 칩이 "읽음 ✓"으로 보이던 것 — 의 반영이고, `notListed` · `"not_listed"` 는 C-W06 — 표에 있는 감시가 `/monitors` 응답에서 빠지면 남은 감시로만 정상이 되던 것 — 의 반영이다.)

### 3. 배운 것 (log 의 타임라인 · 리뷰 판정에서)

- **인터뷰의 답이 화면을 본 뒤 뒤집혔다.** 첫 인터뷰의 "흐름 층 배치"로 만든 화면을 보고 사용자가 서버 ⊃ 서비스 ⊃ 컨테이너를 원했다(12-13 18:27). 원래 설계(`design.md:39`)는 "서버 상자 안에 서비스"였고, 원 배치는 T8 구현 커밋에서 들어와 메인이 사용자에게 묻지 않고 받아들인 것이었다(12-13 09:07). 꼴은 대강의 그림을 먼저 보이고 묻는 것이 맞았다.
- **커밋하지 않은 채 화면 확인을 기다리다 구현을 잃었다.** 12-14 재부팅으로 `/tmp` 의 TM-02 작업 트리(커밋 전)와 스크린숏 · 가짜 응답이 사라져 다시 구현했다. 작업 트리를 `~/.cache/claude-worktrees/` 로 옮기고 워커가 단위마다 커밋하게 바꿨다.
- **push 전 검사와 push 를 한 줄에 이으면 검사가 막지 못한다.** PR #18 때 "확인 필요 2"가 나왔는데 push 가 그대로 나갔다(테스트의 지어낸 값이라 해는 없었음 — 대조로 확인). 그 뒤로 결과를 읽은 다음 호출에서 push 했다(12-16 21:06 · 22:35 · 23:45).
- **고장 내기가 실제로 적용됐는지부터 본다.** TM-03b 회수의 첫 고장은 코드의 꼴과 맞지 않아 적용되지 않은 채 "통과"했다 — 인정하지 않고 다시 걸어 496 가운데 3 실패를 봤다(12-16 23:10).
- **이름이 같아 보이는 값이 뜻이 다를 수 있다.** `/health` 의 `lastJudgedAt` 은 보류 바퀴에도 앞으로 가서, 그대로 쓰면 로그 수집이 멈춘 동안의 오래된 `firing` 이 최근 것처럼 보인다 → 문이 열린 바퀴에만 갱신하는 `lastOpenJudgedAt` 을 따로 뒀다(12-15 09:37).
- **"받지 못함"과 "문제"를 섞지 않는 결함이 리뷰마다 나왔다.** TM-02 F3(모르는 상태 낱말을 "멈춤"으로) · F6(빈 `by_server` 가 "서버를 모름"으로 조용히 그려짐) · TM-03b F1(밀린 수집을 "읽음"으로) · C-W06 · F2(감시 대상이 아닌 조용한 서비스를 ✕) · 재점검 P1(규칙을 받지 못했는데 ✕) — 모두 실행으로 재현된 뒤 고쳤다.
- **리뷰어의 성능 지적은 실측으로 기각할 수 있었다.** C-WR-03(큰 표를 훑는다)은 400만 줄 `EXPLAIN ANALYZE`(0.08 ~ 0.18ms)로, C-WR-02(시간 제한 없음)는 풀의 문장 시간 제한 10초가 이미 있음(`ObserveConfiguration.kt:76,180-181`)으로 기각했다.
- **고정 표는 운영과 대조해야 믿을 수 있다.** 가정 2(compose 프로젝트 이름)는 운영 `/metrics/latest` 31개로, 헬스 감시 표는 운영 `/monitors` 13개로, 통신을 읽는 대상은 배포 에이전트 환경의 두 값으로 대조해 어긋난 곳 0 을 확인했다(12-15 09:38 · 12-16 22:35 · 23:10).

### 4. 남은 것

#### 남은 빚 / 이월

- 긴급 경로가 아니어서 DEBT 빚은 없다(log "생략한 검증" 칸이 비어 있다).
- **사이클 마감이 남았다**(log 12-16 23:45 "남은 것"): NEXT 갱신 · 이 완료 요약 · 측정 로그 1행 · CS 이슈 아카이브.
- **log 의 "요구 대조" 표가 TM-01 첫 줄 말고는 모두 `열림`이고 "만든 곳" 칸이 비어 있다** — 닫지 않고 끝났다. 이 표를 채워 닫아야 한다.
- **log 의 "리뷰 ledger" 절이 비어 있다** — 리뷰 판정은 타임라인 행(12-13 22:14 · 12-15 01:51 · 09:37 · 12-16 20:14 · 21:05 · 23:10 · 23:29)에만 있다.
- **명세 1절의 "docs — 이 화면의 설계 · QA 문서에 꼴이 바뀐 것을 적는다"**: 12-13 이후 커밋에서 계약 문서(`communication-protocol.md` 4.5 — `d7a295d`) 말고 설계 · QA 문서를 고친 커밋을 찾지 못했다 — 했는지 확인하지 못함.
- 곁가지 `.164` 의 `unreadable`(`ci-cd-agent` · `llm-nginx`): 운영에서 지금도 그 상태임만 확인(12-13 · 12-15) — 원인 실증과 고칠 범위 묻기는 남음.
- **후보(NEXT)로 넘긴 리뷰 지적**:
  - TM-02: F8 쓰지 않게 된 `TrafficMapView.nodes`(서버 · 브라우저를 한 배포에서 함께 빼야 함) · F9 선 200개 상한이 `by_server` 로 갈리기 전에 걸림(운영은 14) · F10 선 위 글끼리의 겹침 검사 · `useState` mock 의 깨지기 쉬움 · 여러 구독자일 때 `/metrics/latest` 의 호출 수 · F12 `/metrics/latest` 를 기간마다 따로 부름(30초에 최대 셋) · 재점검 P1("컨테이너 없음"이 묶음 없는 상자에만) · P3(서버 이름을 가린 뒤 겹침 검사).
  - TM-03a: P1 `judging` 과 상태 줄을 따로 읽는 사이의 경쟁(한 바퀴 30초 안의 어긋남 — PR 본문 · README 에 적은 받아들인 한계).
  - TM-03b: F5 = C-W01(받은 사건의 `watch` 가 틀리면 사건 전체를 버림 — 배포 중 옛 자리의 SSE 를 새 번들이 받는 순간) · F6(`/watch/rules` · `/monitors` 를 기간마다 따로 — TM-02 F12 와 묶음) · F7(렌더 테스트의 `useState` · jsx-runtime 감싸기) · C-W04(시간대의 끝을 마지막 수신으로 — 창이 최대 한 시간 후함) · C-W08(규칙의 풀림 조건 일부가 글에서 빠짐).
  - 엔진 테스트 `LogAlertHttpEngineTest` 정리 때의 deadlock(원래 있던 것 — 그 뒤 다섯 번 재현 안 됨).
  - 메워야 할 감시의 빈틈(명세 03: "화면에 보이고 메우는 일은 NEXT"): 자원뿐 `alert-app-blue/green` · `backend-redis-aof-rewrite` · 헬스 감시 없음 `alert-nginx` · 로그를 보내지 않는 앱(observe · alert · claude-runner · runner-app) · 간접뿐인 DB · Redis · 검색 엔진 · 임베딩 · `observe-postgres` · `llm-ollama` · nginx.

#### 확인하지 않은 것과 알아야 할 위험

- **운영 화면은 로그인이 필요해 사용자가 아직 보지 않았다 — PR #18 · #19 둘 다**(QA 13-9e: 서버 상자 셋 · 칩 31 · `.164` 의 켜짐/꺼짐 · 헬스 확인 보기 · 감시 표시). 배포 스모크는 컨테이너 healthy · 로그 오류 0 · 사이트 200 까지다.
- 다크 모드(TM-02 · TM-03b 워커 · 리뷰 모두 확인하지 않음).
- 컨테이너 50 · 선 200 에 가까운 장면: 테스트 워커가 선 195개에서 끝을 나누지 않는 선끼리 한 줄로 겹치는 곳 14 를 봄(명세 밖).
- 헬스를 켜면 서버 사이 틈의 선 글이 어느 선의 것인지 가늠하기 어렵다(12-13 20:37 — 그 뒤 헬스 선에는 글을 싣지 않게 바꿈. 요청 선끼리의 같은 문제는 확인하지 못함).
- 통신 쪽 서버 이름과 자원 지표 쪽 서버 이름이 늘 같다는 것(12-15 스모크에서는 둘 다 `ci-agent-9/158/164`) — 바뀌면 상자가 갈린다.
- 고정 표 셋(헬스 감시 ↔ 컨테이너 · 통신을 읽는 대상 · 로그를 보내는 컨테이너)은 운영과 대조했지만, 운영의 감시 · 컨테이너 구성이 바뀌면 표를 손으로 고쳐야 한다(표에 없는 감시는 "잇지 못한 감시"로 드러난다).
- 로그 통계의 캐시가 모듈에 하나라 테스트 순서에 따라 호출 수가 달라질 수 있다(TM-03b 구현 워커).
- 테스트 워커 판단: `server/traffic-map.test.ts` 의 "주기당 한 번"이 `/traffic/map` 에만 걸려 약간 약해짐(TM-02).
- 서버별 `status` 의 합은 검사하지 않는다 · CSS 머리 주석의 "같은 값은 표에 있다"(TM-02 반영 워커가 남긴 한계).
- `/metrics/latest` · `/watch/rules` · `/monitors` 가 느리면 지도의 사건이 최대 5초 늦는다(TM-02 F2 · TM-03b C-W02 — 받아들인 한계).
- TM-03a 리뷰어는 엔진 테스트를 돌리지 않았다(메인 회수에서 340 · 343 통과로 봄).

#### 뺀 것과 다시 더할 조건

- 메인이 권한 "발화하지 않은 규칙을 한 줄로 접기"는 하지 않았다(사용자가 12-16 22:39 "이대로 진행") — 다시 더할 조건은 log 에 적혀 있지 않음.
- 명세 "대상이 아닌 것": ci-cd 에이전트의 `.164` `unreadable` 고치기(따로 묻는다) · "통신 선" · "수집 상태" 표 · "의존 연결" · 자원 화면 · 기간 조작.
- 그 밖에 "뺀 것 — 다시 더할 조건" 꼴로 적힌 항목은 log · 명세에서 찾지 못함.

#### 더 나은 대안

- log · 명세에 "더 나은 대안"으로 적힌 것은 없음. 후보로 넘긴 F12 · F6(지도 · 규칙 · 감시 조회를 기간마다 따로 부르지 않고 한 번만)이 가장 가까운 개선안이다.

#### 이번 변경의 `단순화:` 주석

- 없음. 네 PR 이 건드린 파일을 `origin/main`(observe `b37f093` · admin `51355be`)에서 grep 하면 observe `ObserveConfiguration.kt:303` 하나가 나오지만(90일 삭제와 수집이 연결을 나눠 씀), 네 PR 의 diff 에 `단순화` 가 든 추가 줄은 0 이라 이번 변경의 것이 아니다.
