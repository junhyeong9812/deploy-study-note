# 인계 — 2026-11-28 12시에 멈춘 자리 (다음: 12-02 수요일)

> 사용자의 말(11-28): "QA까지 마무리 오래걸려? 조직 api는 이제 거의 다 썻으니 그리고 마무리도 해볼래? 다음주 수요일에 이어서 해야겠네"
> 이 글만 읽고 이어 갈 수 있게 적는다. 세부는 각 작업 폴더의 `log.md` 가 정본이다.

## 1. 지금의 상태 (한눈에)

| 일 | 상태 | 어디에 있나 | 다음에 할 것 |
|---|---|---|---|
| 배포 시스템 ④~⑬ 의 로컬 구현 · 리뷰 | 끝(로컬 커밋 · **push 하지 않음**) | 서비스 저장소 여덟의 로컬 브랜치 약 55개(쌓임의 나무 = `pr-order/pr-order.md`) | PR 순서를 사용자와 정함 → push · PR · 병합 → 서버의 손작업 → **QA 앞에서 멈춤** |
| 조각 8 — Claude 질문을 API 키로 먼저 | 구현 · 듀얼 리뷰 루프 2 닫음 · 커밋 | `study-note-deploy-system-claude` 의 `feat/api-key-first`(`1976e4c`) | 닫기 전 요구 대조 표 · QA 줄(실제 키로 한 번 · 틀린 키로 넘어가는 것 · 크레딧 소진의 실제 꼴) |
| V6a — Redis 디스크 저장 | 구현 · 리뷰 · 반영 둘 · 닫음 · 커밋 | `study-note-deploy-system-backend` 의 `feat/redis-persistence`(`22e29e2`) | 요구 대조 표 · QA 줄(서버에서 Redis 다시 만들기 — README 의 네 단계) |
| 하네스 — 닫기 전 요구 대조 | task 01~06 커밋(테스트 569) · **배포 전** | `agent-discipline/harness` 의 `feat/close-out-requirement-check`(`3564bb4`) | 사용자에게 바뀐 규칙을 보이고 → push · PR · `deploy.sh` → 새 세션 smoke |
| 레퍼런스 허브 | **공개됨** | <https://junhyeong9812.github.io/design-reference-hub/> · 저장소 `junhyeong9812/design-reference-hub`(`0a2b39e`) · 원본 `/home/jun/project/hobby/design-reference-hub` | 사이트 헤더의 "스터디 레퍼런스" 링크(front · 작은 PR) · Pages 주소로의 브라우저 확인 · 작은 원 아이콘 안의 글자 넘침 |
| study-site → study-note | 243 가운데 **240** 생성(누적 $49.05) · **study-note 에는 아직 넣지 않음** | `/home/jun/project/study-site-import-work/pipeline/`(스크립트 · `run/out/playground` 240 주제 · `run/state`) | 아래 3절 |

## 2. 배포까지의 차례 (QA 앞까지)

1. **PR 순서를 정한다** — `pr-order/pr-order.md`(읽기 전용 조사의 밑감 — 합친 뒤의 빌드 · 테스트는 돌리지 않았다) · `pr-order/conflicts.tsv`(충돌 21파일 · 41줄).
   - 알아 둘 것: 앞선 병합은 모두 **병합 커밋**이다 — 이번에도 병합 커밋으로(스쿼시를 한 번이라도 쓰면 그 위의 가지가 다시 겹친다) · admin 의 로컬 `origin/main` 이 낡았다(fetch 부터 · PR #2 는 GitHub 에서 `CONFLICTING`) · claude 저장소는 원격이 없다 · backend 의 `study-quiz-progress` 는 서버에 `STUDY_DB_*` 가 없으면 compose 가 실패한다.
   - 손으로 코드를 합쳐야 하는 것 넷: observe `CollectorHealth.kt` · `ObserveConfiguration.kt` · `ObserveSchedule.kt` · backend `GitRepository.kt`(사슬 쪽을 그대로 고르면 PR #42 의 수정이 조용히 되돌려진다).
   - 합친 뒤 고쳐야 하는 것: front `wiki/[...slug]/page.tsx:66` 의 `newRequestId()` · `api/history/doc/route.ts` · `recent/page.tsx` · admin `redeploy-accept-client.ts:102`(caller · request-id) · `claude-runner-client.ts`(`ourService:false`) · 진입 16곳의 `inRequestScope` · 진입을 늘어놓는 테스트 둘.
2. **사용자에게 물을 것**(조사가 낸 열 — 추려서): backend PR #42 를 먼저 병합하나 · admin 의 PR 을 기능마다 12개로 끊나 사슬 끝 넷으로 묶나 · 충돌은 가지에 main 을 병합해 푼다(권함) · 합친 뒤의 고침을 어디에 싣나 · claude 저장소의 이름 · 공개 여부 · ci-cd 를 서버에 올리는 때 · 병합의 간격(병합마다 배포가 돈다 — backend 12 · admin 12 · front 9) · 서버에 `STUDY_DB_*` · `MONITOR_CLAUDE_RUNNER_URL` 이 있는가.
3. 물결(조사의 표): 0 준비 → 1 기반(ci-cd 전부 · `traffic-access-log` 여섯 · backend #42 · observe 로그 알림) → 2 backend 기능 · 실행 자리 → 3 추적 ID · 의존 · 호출자 → 4 front → 5 admin.
4. **서버에서 사용자가 할 것**: ci-cd 마스터 · 에이전트를 손으로 올림(그래야 admin PR #2) · Redis 다시 만들기(채팅 이력을 한 번 잃는다) · 비밀값(DB · `CLAUDE_RUNNER_API_KEY` · 구독 토큰 · 알림).
5. 마감에 남은 것: 작업 폴더들의 완료 요약 · 문서의 불일치 아홉 · `measurement-log` · QA 문서(`2026-11-25/qa-checklist.md`)에 조각 8 · V6a 의 줄.

## 3. study-site → study-note (명세: `study-note/docs/plans/2026-11-27/study-site-import/`)

- 끝난 것: 대상 243(없음 93 + 없음 후보 132 + CSE 18 새로) · 실제 배치로 240 생성 · 실행 예제 37은 격리해 돌림 · 스크립트의 리뷰(듀얼 1패스 + 재점검 + 반영 둘) 닫음 · 테스트 149.
- **남은 실패 셋은 검사기 P 의 거짓 양성**(`java/template-engine` · `python/jinja2` · `rust/http-reqwest` — 본문이 템플릿 문법 `{{ … }}` 을 설명한다): `check.py` 의 P 를 "스크립트가 쓰는 자리표시의 이름"으로 좁히고, 저장된 원문(`run/state/raw/`)으로 다시 조립한다(다시 부르지 않는다 — 다시 조립하는 길 `--reassemble` 은 아직 없다: 만들어야 한다).
- 그다음: `check.py --out-dir run/out --state-dir run/state --targets targets.tsv` 로 **세 수의 대조**(243) → 갈래마다 다섯의 표본 읽기 + 독립 검증(표본 40) → `generate.py … --write-readme` → **S3**: study-note 의 따로 된 작업 트리에 `playground/**` · `playground/_source/`(원본 JSON 88 — `/home/jun/project/use-css/data/` 에만 있다) · 갈래 표 · 폴더 구조 · index → 갈래마다 로컬 커밋 → **S4**: 사용자 확인 뒤 가장 작은 갈래부터 push · 색인 확인.
- 다시 돌리는 법: `cd /home/jun/project/study-site-import-work/pipeline` → `env -u ANTHROPIC_AUTH_TOKEN -u CLAUDE_CODE_OAUTH_TOKEN ANTHROPIC_API_KEY="$(cat ~/.config/study-note-deploy/anthropic-api-key)" python3 generate.py --targets targets.tsv --model claude-opus-5-5 --batch --max-cost 60 --out-dir run/out --state-dir run/state …`(상한은 `usage.tsv` 의 누적 — 지금 $49.05).
- 뒤로: 나머지 약 1,300 항목(있음 · 일부 — 견적 Opus 배치 약 $270) · 프론트의 실습 화면에 CSS/JS 미리보기(⑭).

## 4. 돈 — API 크레딧(11월분 $200)

- 쓴 합 **약 $178**(작업마다의 수는 각 `log.md`) · 남은 약 $22. 키: `~/.config/study-note-deploy/anthropic-api-key`(0600 · 값은 어디에도 옮기지 않는다 · 사용자가 "쓰고 바로 버릴" 키라고 했다 — 다 쓰면 Console 에서 폐기).
- 병렬의 규칙: $120 을 넘었으므로 동시에 둘.

## 5. 임시 자리에만 있던 것 — 옮겨 둔 곳

| 무엇 | 옮긴 곳 |
|---|---|
| study-site 의 스크립트 · 생성물 · 실행 기록 · 조사 보고 | `/home/jun/project/study-site-import-work/`(28MB · git 저장소 아님) |
| PR 순서의 조사 | 이 폴더 `pr-order/` |
| 도우미 스크립트(codex 분리 실행 · 테스트 실행) | 이 폴더 `scripts/` |
| 하네스 작업 폴더의 질문 기록(훅이 쓴 것 · 추적 안 됨) | 이 폴더 `harness-closeout-decisions.md` |

- 코드는 모두 각 저장소의 **로컬 브랜치에 커밋**되어 있다(임시 작업 트리 `/tmp/claude-1000/…/scratchpad/wt/*` 의 커밋되지 않은 변경 0 — 11-28 12:10 확인: 남은 것은 `node_modules` 뿐). 작업 트리의 폴더가 사라져도 브랜치는 남는다 — 사라졌으면 `git worktree prune` 뒤 다시 만든다.
- 임시 자리에만 남은 것(없어져도 되는 것): 리뷰어의 재현 스크립트 · 화면 그림 · 고장 내기의 사본.

## 6. 이번에 겪은 것 — 다음에 조심할 것

- **새 작업 폴더를 열면 진행 중이던 다른 작업의 게이트가 닫힌다**(하네스 NEXT N14). 그때 `set-state.sh` 를 메인이 실행하면 권한 판정이 거부한다 — 사용자가 `!` 로 직접 실행해야 한다(까닭과 함께 먼저 보인다). 새 작업 폴더는 앞 작업의 커밋이 끝난 뒤에 연다.
- codex 는 샌드박스 오류(`bwrap: loopback`)로 파일을 열지 못한다 — 명세 · 차이 · 파일 전문을 입력에 붙여 준다(`scripts/detached-codex.sh`).
- 화면 없는 세션(`claude -p`)의 마지막 답은 깨움 한 번으로 덮일 수 있다(Redis 둘째 반영의 보고를 잃었다) — 워커에게 보고를 파일로도 쓰게 한다.
- 공개 범위의 독립 검증은 세 번이 필요했다(로고 · 연락처 · 고지) — 눈 판정이 아니라 규칙과 빌드의 검사로 닫은 뒤에야 줄었다.

## 7. 병합의 진행 (11-28 12:38 까지 — 사용자: "전체 머지는 해야되는게 맞지않아? PR들 올리고 1번 2번까지 전체 진행하는게 맞지않아?" · "깃에 올릴때 환경변수나 키 값이 같이 올라가지 않게 조심해줘")

- 사용자의 답: 서버의 `STUDY_DB_*` · `MONITOR_CLAUDE_RUNNER_URL` 은 "아직 없다 — 그 기능은 뒤로" · PR 은 "기능별로 하나씩" · claude 저장소는 "다른 저장소와 같게"(= 공개 — 여덟 저장소가 모두 PUBLIC).
- **push 전 검사**: `scripts/push-scan.py`(그 범위가 더하는 파일 이름 · 줄에서 환경 파일 · 키 · 토큰 · 실제 API 키의 값 · 사설 IP · 개인 경로를 찾는다 — 값은 찍지 않는다) · `scripts/pr-merge.sh`(검사 → push → PR → 병합 커밋 → 배포 워크플로의 결과 — 검사에 걸리면 push 전에 멈춘다: 처음에는 멈추지 않아 claude 의 첫 가지가 "확인 필요 11"인 채 올라갔다 → 올라간 범위를 다시 검사해 14건 모두 시험용 값 · 이름임을 확인하고 스크립트를 고침). 올릴 가지 약 50개와 claude 의 전체 이력을 미리 검사함: 실제 키 · 토큰 · 서버 주소 · 환경 파일 0.
- **병합된 것(20)**: ci-cd #29~#35(일곱 — 배포 없음) · claude 저장소 생성 + #1~#4(배포는 접수에서 실패 — 서버의 마스터가 claude 를 모른다: 예상) · 접속 기록(T4): alert #6 · observe #4 · llm #27 · admin #4 · front #51 · backend #43 — 배포 모두 성공 · alert #7(추적 ID) 성공 · backend #42(숨김 글) — 첫 배포는 `ci_build` 에서 실패(서버가 `registry-1.docker.io` 의 이름을 찾지 못함 — 일시적) → 같은 실행을 다시 돌려 성공.
- **서버에서 사용자가 할 것(생김)**: 여섯 저장소의 nginx 컨테이너 다시 만들기(로그 상한) · ci-cd 마스터 · 에이전트를 새 판으로.
- **남은 것**: observe 의 사슬 여섯(main 과 충돌 — 손 병합) · 서버의 값 뒤: backend 3~12 · front 2~9 · admin 2~12 · llm 2~3 · alert 3~4.

## 8. 서버 작업과 병합의 진행 (11-28 16:09 까지)

사용자의 지시(11-28 오후): "1번과 2번 그리고 164서버의 에이전트랑 시스템이 컴퓨터가 껏다켜지면 자동으로 동작하도록 하고 각 서버의 .env는 직접 서버에 작성해서 넣자. 그리고 별도 시크릿 문서에서 통합관리 형태로 진행하자." · 선택: 서버 접속 "Claude가 SSH로 직접" · 값 "전부 Claude가 정리" · 자동 시작 "세 서버 모두 점검하고 맞춘다" · "아니야 바로 다 진행하자" · "디스코드는 비우고, 배포할떄 각 서버당 동시배포가 아니라 순차배포처리를 할 수 있게 나중에 수정하는게 좋겠네".

### 서버에서 한 것
| 무엇 | 결과 |
|---|---|
| 자동 시작의 점검(읽기만) | 세 서버 모두 docker enabled · 컨테이너 전부 `unless-stopped` · `metrics-agent.service` enabled · `.164` 는 이틀 전 재부팅 뒤 전부 떠 있음(`@reboot llm-boot.sh`) · `.9` · `.158` 은 17주 동안 재부팅 없음(실제 재부팅 확인은 하지 않음) |
| ci-cd 마스터 · 에이전트를 새 판(`c3c27d1`)으로 | 세 서버 · healthy · 재시작 0 · 소스와 `.9` 의 배포 이력 DB 를 `~/backup/` 에 백업 · 서버의 ci-cd 는 git 저장소가 아니라 소스 사본이다(`git archive | tar -x`) |
| nginx 여섯을 다시 만듦 | 로그 상한 10MB × 3 적용 · 끊김 0.9~1.6초 · 새 형식의 접속 줄 확인 |
| 환경 파일(`scripts/env-add.py` — 없는 변수만 더함 · 쓰기 전 서버에 백업 · 권한 600 · 새 값은 `docs/secrets.md` 에 기록) | backend: `STUDY_DB_*` · `OWNER_COOKIE_SECRET` · `CLAUDE_RUNNER_URL/SECRET` / admin: `OWNER_COOKIE_SECRET` · `CLAUDE_RUNNER_*` · `LLM_URL` · `GITHUB_TOKEN`(사용자가 준 읽기 전용 토큰 — 한도 5,000 확인) / alert: `MAIL_*`(사용자가 준 새 앱 비밀번호 · 시험 발송 `mail=delivered`) · `ALERT_SETTINGS_SECRET` · `MONITOR_CLAUDE_RUNNER_URL` · `DISCORD_WEBHOOK_URL` 을 비움(죽어 있었다 — `unreachable`) / front: `VISITS_REDIS_URL` · `VISITS_TRUSTED_PROXIES`(엣지의 공인 주소 — **QA 5-6 에서 실제 기록으로 확인**) / claude: 새 `.env`(비밀값 둘 · API 키 · 사용자가 발급한 구독 토큰) / ci-cd: `AGENT_URL_CLAUDE` · `DEPLOY_*_CLAUDE` · front · backend · llm 의 `.env` 권한 664 → 600 |
| Claude 실행 자리(`.158:15200`) | 손으로 처음 올림 · 헬스 200 · 실제 호출 한 번(`path=api` · 3.7초) |
| backend 의 PostgreSQL(`backend-postgres`) | 첫 병합 전에 가지의 compose 로 미리 띄움(배포 에이전트는 `--no-deps` 라 띄우지 않는다) |
| Redis 다시 만들기(README 의 네 단계) | AOF 켜짐 · 볼륨 `backend-redis-data` · 곁 서비스 실행 · 스트림 넷과 그룹이 다시 생김(관측 서버가 스스로 만든다) · 옛 익명 볼륨(빈 것)을 이름으로 지움 · 대화 이력을 한 번 잃음 |

### 병합(모두 병합 커밋 · 배포 결과를 확인하며)
- **끝난 저장소 일곱**: ci-cd 7(#29~#35) · claude 4(#1~#4) · observe 7(#4~#10) · backend 12(#42~#53) · llm 3(#27~#29) · front 9(#51~#59) · alert 4(#6~#9) — PR 48 · 배포 성공 36.
- 충돌은 가지마다 "앞으로의 main"을 미리 병합해 풀었다(워커 — observe: `CollectorHealth.kt` 손 병합 · backend: `GitRepository.kt` 의 `^{commit}` 을 지킴 + 합친 뒤 컴파일이 깨지는 테스트 한 줄 · front: 변경 이력의 호출처가 추적 ID 를 잇게 하는 fix 커밋).
- **남은 것**: admin 11(충돌 풀이 중 — 합친 뒤의 고침 포함).
- 실패 · 멈춤: backend #42 의 첫 배포가 `ci_build` 에서 실패(서버의 DNS — 다시 돌려 성공) · backend #53 에서 배포 감시가 끊겨 스크립트가 실패로 오해(실제는 성공 — 스크립트를 고침) · 검사가 이름 상수(`SECRET_VARIABLE = "OWNER_COOKIE_SECRET"`)에서 멈춤(검사를 고침).

### 사용자에게 권한 것(대화에 적힌 값 — 나중에 교체)
Gmail 앱 비밀번호 · GitHub 읽기 토큰 · **Claude 구독 토큰(1년)** · Anthropic API 키 — 서버와 `docs/secrets.md` 에만 넣었으나 대화 기록에 남았다. 그리고 `docs/secrets.md` 가 스스로 적어 둔 것: 관리자 비밀번호를 도메인을 열기 전에 긴 문구로.

### 그 뒤에 할 것
admin 병합 → QA 문서에 줄 더하기(조각 8 · V6a · 방문 기록의 믿는 프록시 · observe 의 DB 연결 60) → **QA 앞에서 멈춤**. 나란히: study-site 통합의 S3 · S4 · 하네스 배포 · 헤더의 "스터디 레퍼런스" 링크 · 옛 Claude 중계(`claude-bridge-relay` · `CLAUDE_BRIDGE_URL`) 걷어내기 · 서버마다 순차 배포(NEXT).

## 9. 병합이 모두 끝났다 (11-28 17:05) — QA 앞에서 멈춤

- **여덟 저장소의 병합되지 않은 가지 0**(메인이 `origin/main..<가지>` 를 전수로 셈). PR 59 · 배포 성공 47: ci-cd #29~#35 · claude #1~#4 · observe #4~#10 · backend #42~#53 · llm #27~#29 · front #51~#59 · alert #6~#9 · admin #2 · #4~#14.
- admin: 충돌은 워커가 "앞으로의 main"을 병합해 풀었고(테스트 3,584 → 7,883 — 줄어든 것 0), 마지막 가지에 `test(trace)` → `fix(trace)`(새 화면 · 호출처의 진입 10곳을 `inRequestScope` 로 · 재배포 접수에 머리글 둘 · 실행 자리에는 싣지 않음). 워커가 알린 것: (8)의 병합 커밋에 충돌 밖의 테스트 고침 하나(SIGTERM 처리기의 수 1 → 2 — 두 사슬이 하나씩 물린다) · 되돌려도 테스트가 잡지 못하는 진입 하나(`loadOwnerMarkScreen` — 밖에서 볼 것이 없다) · **고치지 않은 것**: 재배포 접수의 결과 줄 · 분석의 진행 줄은 ID 자리에 접수 번호 · 분석 번호를 쓴다(통신 규약 1.2 와 다르다 — NEXT 후보).
- 끝난 뒤의 확인(메인): 세 서버의 컨테이너에 unhealthy 0 · `https://www.junproject.xyz/` 200(제목 study-note) · `/recent` 200 · `https://admin.junproject.xyz/login` 200(브라우저의 UA 로 — 엣지는 자동화 도구의 UA 를 444 로 끊는다: `curl` 의 기본 UA 로는 "Empty reply"가 정상이다).
- 주소: 사이트 `https://www.junproject.xyz`(집 포트 11000 → `.9` front) · 어드민 `https://admin.junproject.xyz`(10000 → `.9` admin). `project-deploy-data` 의 표는 이 둘을 옛 프로젝트(local-llm)의 것으로 적고 이 프로젝트를 "미정"이라 적었다 — 낡은 줄이다(그 표는 손대지 않았다). admin 의 `SITE_ORIGIN` · `OWNER_COOKIE_DOMAIN=junproject.xyz` 를 넣음.
- 엣지의 오류 로그(읽기만): 11-28 15:43 · 16:33 · 16:36 에 "upstream timed out"(집으로의 연결) 세 번 — nginx 다시 만들기 · 잇단 배포의 시간대다. 작업 뒤에도 이어지는지 본다.

### QA 에 들어가기 전에 남은 것
1. QA 문서(`2026-11-25/qa-checklist.md`)에 줄을 더한다: 조각 8(실제 키로 한 번 — 11-28 에 `path=api` 한 번 확인됨 · 틀린 키로 넘어가는 것 · 크레딧 소진의 실제 꼴) · V6a(Redis 는 다시 만들었다 — 지운 방문이 디스크에서 사라지는지 · 곁 서비스의 FAILED 줄) · 방문 기록의 믿는 프록시(5-6) · observe 의 DB 연결 60(13-9d 의 수를 고친다) · 메일 알림.
2. 에이전트의 통신 수집 설정(`TRAFFIC_CONTAINERS` · `SERVER_NAME` — 세 서버의 `.env.agent`): 아직 넣지 않았다 — 통신 지도에 수치가 나오려면 필요하다(헬스에 `disabled_reason: no_containers`).
3. observe 의 로그 알림 설정(`LOG_ALERT_SERVICES` · `LOG_ALERT_PATTERNS`): 넣지 않았다(비면 판정하지 않는다 — QA 0-10a 의 순서대로).
4. 옛 Claude 중계(`claude-bridge-relay` · backend 의 `CLAUDE_BRIDGE_URL`)를 걷어낼지.
5. `.9` · `.158` 의 실제 재부팅 확인(운영이 끊긴다 — 사용자가 고르는 때에).
6. 닫기 전 요구 대조 표(조각 8 · V6a) · 작업 폴더들의 완료 요약 · `measurement-log`.

## 10. 9절 뒤에 바뀐 것 (11-28 17:36)

- 9절 "QA 에 들어가기 전에 남은 것"의 2 · 3 은 그 뒤 같은 날 일부 끝났다: 에이전트의 통신 수집(`TRAFFIC_CONTAINERS`)을 세 서버에서 켰고(헬스의 `traffic.enabled` true · 관측 서버가 받기 시작함) 관측 서버에 `LOG_ALERT_PATTERNS`(Claude 관련 넷)을 넣었다(헬스의 `pattern_rules` 4). **남은 것은 로그 무수신의 기준값(`LOG_ALERT_SERVICES`)뿐이다** — 실제 로그 간격을 보고 정한다(`qa.md` R-1).
- QA 문서는 옛 점검표에 줄을 더하지 않고 새로 짰다: `../qa.md`(149항목 · 옛 158항목과의 대응은 부록 A). 전체에서 남은 작업은 `../remaining-work.md`.
- 하네스: PR #17 병합 · 사용자가 `deploy.sh` 를 실행해 배포됨(자체 smoke 통과 · 배포본 `core.md` = main). **남은 것**: 새 세션으로 하는 확인(표가 있는 log 에서 막히는지 · 워커의 쓰기) · T07 닫기 · 측정 로그 · NEXT — 구독 주간 한도(12-02 14시에 풀림)로 멈춤. 로컬 커밋 `67211c5`(가지 `docs/close-out-requirement-check-deploy`)는 push 전.
- 1절의 "push 하지 않음" · 하네스 "배포 전"은 낡은 줄이다(이 절과 9절이 지금의 사실).

## 11. 옛 Claude 중계의 철거(서버 쪽)와 하네스 마감 (11-28 17:57)

사용자의 말: "가능한 두개만 마무리 하자."(⑪ 조각 7 · 하네스 마감)

- **⑪ 조각 7 — 서버 쪽은 끝남**: 먼저 확인 — backend 의 기동 로그 `claude escalation: runner (auto=true)`(실행 자리를 쓰고 있다) · 이 PC 에 브리지 프로세스 · 터널 없음 · 중계 컨테이너의 최근 6시간 로그 0줄. 한 것(`.158`): 중계 컨테이너 `claude-bridge-relay`(socat 하나)의 정의와 backend `.env` 를 `~/backup/` 에 백업(11-28 17:43) → 컨테이너를 지움 → `.env` 의 `CLAUDE_BRIDGE_URL` 값을 비움(줄은 남김 — 다음 배포부터 읽힌다. 지금도 실행 자리가 이긴다). 뒤의 확인: 그 포트를 듣는 것 0 · backend `/actuator/health` 200 · 실행 자리 헬스 200 · 알림 서버에 새 장애 줄 0.
- **⑪ 조각 7 — 남은 것(코드)**: backend 의 옛 통로 코드(`ClaudeBridgeClient` · `EscalateConfiguration` 의 고르는 곳 · 테스트 셋 · compose · README)와 다른 저장소의 글(admin 5 · ci-cd 4 · claude 2 · observe 1 파일)은 그대로다. 실행물의 변경(중간 stakes — 구현 워커 · 다른 테스트 워커 · 듀얼 리뷰)이라 구독 한도가 풀린 뒤(12-02 14시) PR 로 한다. `BRIDGE_SECRET` 은 건드리지 않았다(다른 쓰임이 있는지 그때 확인). QA 의 R-3 는 "정함 — 서버 쪽 철거됨"이고 V-21 은 그대로 본다.
- **하네스 — 닫음**: 배포본 자리의 훅 테스트 569 통과 · 새 세션(임시 저장소)에서 명세 합의 전의 L1 쓰기가 막히고 docs 쓰기가 통과 · T07 닫음 · 측정 로그 · NEXT N15 · 문서 PR #18 병합. 실제 세션에서 보지 않은 것 둘(서브에이전트의 Write 의 agent_id · `닫음` + 빈 칸의 차단)은 N15 에 있다.

## 12. study-site 의 결과를 가지에 · QA 준비 둘 (11-28 18:51)

- study-site: 최신 결과를 `/home/jun/project/study-site-import-work`(로컬 git)로 옮기고, study-note 의 가지 `feat/playground-import`(작업 트리 `/home/jun/project/study-note-playground-wt`)에 240주제 · 960파일을 갈래마다 한 커밋으로 넣어 push 함(main 은 그대로). 남은 것은 study-note 의 작업 폴더 log 의 마지막 줄.
- QA 준비: R-1(로그 무수신의 기준 — backend · front 10분 · 전체 15분 · 판정 켜짐) · R-2(어드민 계정 이름에 `@` 없음) 끝. R-4(관리자 비밀번호) · R-5(재부팅의 때)는 사용자.
- ⑪ 의 코드 철거: 사용자 — "11번은 이번 리팩토링으로 처리될꺼 같은데" → 따로 PR 을 내지 않고 뒤의 리팩토링(AI 게이트를 `.158` 로 모으는 일)에 넣는다.
- 후보(사용자의 물음 — `.164` 를 다른 OS 로 부팅해 꺼 두면): 관측 서버가 "지표 끊김"을 1시간마다 다시 알린다(`METRICS_ALERT_REMIND_EVERY` 기본 `1h`) — 일부러 꺼 둔 서버의 알림을 잠재우는 길(점검 중 표시)이 없다.

## 13. 옛 지표 서비스의 정리 · `.164` 재부팅 (11-29 01:59)

- **바로잡음**: 8절의 "자동 시작의 점검 — `metrics-agent.service` enabled"는 정상처럼 읽히지만 틀렸다. 그 서비스는 옛 프로젝트(jun-bank)의 호스트 지표 수집기이고, 실행 파일의 폴더가 세 서버에서 지워진 채 등록만 남아 5초마다 실패 · 다시 시작을 되풀이하고 있었다(`.9` · `.158` 은 다시 시작 약 150만 번 — 석 달쯤). 메인이 enabled 만 보고 도는지를 보지 않았다. 이 프로젝트의 자원 지표는 ci-cd 에이전트가 모으므로 영향은 없었다(시스템 로그만 채웠다).
- 정리: 사용자가 세 서버에서 서비스를 끄고 등록 파일을 지움(11-29 01:57 까지). 메인의 확인 — 세 서버 모두 등록 파일 없음 · inactive · 새 시도 없음.
- `.164` 재부팅(11-28 23:01 — 사용자가 윈도우를 쓰고 돌아옴): 컨테이너 넷 healthy · llm 헬스 200 · 배포 에이전트 200 · 통신 수집 켜짐 · GPU 인식 · 시계 맞음 → `.164` 의 자동 시작은 실제 재부팅으로 한 번 더 확인됨. 관측 서버의 헬스에 `undelivered_alerts: 5` 가 보였다(까닭은 보지 않았다 — QA 에서).
- 세 서버의 sudo 비밀번호는 어느 문서에도 없다(사용자만 안다) — sudo 가 필요한 조작은 사용자가 한다.
- `.164` 사용 중 스위치의 명세 초안: `../server-in-use-switch-draft.md`(11-29 00:10 커밋 `323c0b4` · 구현 전).
