# findings — ⑩ Study 사이트 설계를 위한 조사 (2026-11-25)

> 설계 전 조사 기록이다. 실제로 읽은 파일과 센 숫자만 적는다. 확인하지 못한 것은 맨 아래에 따로 모았다.
> 조사 범위: 내용 저장소 `study-note` · 문제 저장소 `myway` · 지금의 사이트(front · backend · llm) · 낯선 기술 셋(브라우저 코드 에디터 · 코드 실행 격리 · 비로그인 기록 합치기).
> 모든 저장소는 읽기만 했다. 서버에는 접속하지 않았다.

## 한눈에

- **퀴즈 화면의 재료는 이미 있다.** cs 주제 786개에 질문이 8,311개(주제당 평균 10.6개) 있고, 질문 번호와 정답의 `### N.` 헤딩이 짝이 맞는다(표본 200개 전부).
- **코딩 테스트의 재료도 있다. 다만 사이트가 읽을 수 있는 꼴이 아니다.** `myway` 는 Java 21 + Gradle + JUnit 5 문제집(스켈레톤의 TODO · 테스트 · 정답 구현)인데 **git 저장소가 아니다.** backend 는 git 저장소 하나(study-note)만 읽는다.
- **진행 기록을 둘 곳이 지금은 없다.** backend 의 저장소는 Elasticsearch 와 Redis 뿐이고, 그 Redis 는 디스크에 쓰지 않게 켜져 있다. 대화 이력도 거기에 7일만 산다.
- **사용자 식별의 싹은 있다.** backend 가 이미 `chat_session` 쿠키(UUID · HttpOnly · 30일)를 발급한다. 다만 `Secure` · `SameSite` 속성이 없고 서버에 세션 목록을 두지 않는다.
- **코드를 돌릴 자리는 `.164` 가 가장 낫다**(16코어 · 31GB 중 1GB 사용). 다만 세 서버 모두 ci-cd agent 가 root 로 docker.sock 을 쥐고 있어, 실행기가 뚫리면 배포 권한까지 간다.

## 1. 내용 저장소 — `/home/jun/project/study-note`

원격: `github:junhyeong9812/study-note`. 다른 세션이 동시에 커밋하므로 읽기만 했다.

### 1.1 규모

| 최상위 폴더 | md 수 | 성격 |
|---|---|---|
| `cs/` | 3,224 | 개념 지식 — 1/2/3 인출퀴즈 |
| `languages/` | 2,849 | 언어 레퍼런스(13개 언어) — 1/2/3 |
| `opensource/` | 1,340 | 오픈소스 코드 읽기 · 기여 |
| `issue/` | 796 | 실전 이슈 → CS 패턴 카드 |
| `project/` | 282 | 만든 것의 기록 |
| `docs/` | 200 | 작업 기록 |
| `practice/` | 142 | 프로그래머스 문제 → 풀이 |
| `history/` | 92 | 기술 변천사 8주제 |
| `portfolio/` · `lab/` · `reference/` · `workflow/` · `templates/` | 66 · 33 · 21 · 8 · 6 | |
| `독후감/` · `세미나/` | 3 · 2 | 후기 |
| **합** | **9,066** | |

### 1.2 인출퀴즈 포맷(1/2/3)

- 한 주제 = 폴더 하나에 `1-question.md` · `2-summary.md` · `3-answer.md` · `metadata.md`. 정답을 다른 파일에 둔 까닭은 "정답이 실수로 눈에 들어오는 경로를 없애기 위해서"다(`README.md`).
- 개수: `1-question.md` 1,768 · `2-summary.md` 1,721 · `3-answer.md` 1,768 · `metadata.md` 1,768.
- `1-question.md` 가 있는 곳: cs 786 · languages 707 · issue 191 · practice 47 · project 36 · templates 1.
- **질문의 꼴**(`cs/security/30-security-incidents/1-question.md`): `## 질문` 아래 번호 목록, 각 줄이 `N. (태그) 질문`. 태그는 `(왜)` · `(사실)` · `(연결)` · `(구분)` · `(예측)` · `(그림)` · `(장애 진단)` 등.
- **정답의 꼴**(같은 폴더 `3-answer.md`): `## 정답` 아래 `### N. 제목` 헤딩마다 글머리표. cs 표본 200개가 전부 번호 헤딩 꼴 → 질문 N 과 정답 N 을 기계로 짝지을 수 있다.
- **요약의 꼴**: `2-summary.md` 의 최상위 헤딩은 7개로 고정(`cs/README.md` 작성 규칙 3절) — 해결하는 문제 · 동작·원리 · 쓰이는 자료구조·알고리즘 · 적용 — 풀어나가는 법 · 장애 시나리오와 대처 · 핵심 문장 · 관련 주제·근거.
- **복습 기록은 쓰이지 않는다.** `1-question.md` 끝의 `## 복습 기록` 표에 날짜가 적힌 파일은 0개다.

### 1.3 cs 의 구조와 순서

- 영역(주제 수): domain-modeling 90 · database 57 · software-design 56 · reliability 53 · network 52 · data-structure 44 · algorithm 43 · os 38 · distributed 36 · security 30 · api-design 29 · language 28 · data-analysis 28 · web-platform 27 · ai-engineering 26 · ops-patterns 22 · architecture 22 · testing 21 · systems 20 · engineering-practice 20 · math 17 · data-engineering 17 · engineering 9 · foundations 1.
- 순서의 정본: 영역마다 `cs/<영역>/README.md`(생성 문서)의 주제 표 — **"번호 = 권장 학습 순서"**(`cs/README.md` 6절). 주제 폴더 이름도 `NN-slug`.
- 영역 README 는 `scripts/notes/gen_area_readme.py` 가 `metadata.md` 의 「단계」 칸을 읽어 만든다.

### 1.4 메타데이터의 지금 꼴

`metadata.md` 는 표 하나다 — 항목: 단계 · 초안 · 검수 · 학습 (일부에 형식).

- 단계 분포: `초안` 1,666 · `원고` 81.
- `형식`: `과제 이식` 150 · `원고 이관` 36.
- **`검수` · `학습` 칸에 날짜가 적힌 것은 0개.** "최신 여부를 확인한 날"을 적는 칸은 없다.
- `history/` 와 `opensource/` 에는 `metadata.md` 가 없다.

### 1.5 history(변천사)

- 8주제: database 7편 · java 28 · js 7 · network 7 · python 7 · rust 7 · spring 13 · web 7. `post.md` 한 파일 꼴(83개) — **퀴즈가 없다.**
- 편 폴더 이름이 `01-탄생-ES5` … `99-그-뒤` 처럼 시대순 번호다.

### 1.6 myway 에서 옮겨 온 주제

`| 형식 | 과제 이식 |` 150개: domain-modeling 60 · data-structure 35 · algorithm 30 · ops-patterns 19 · api-design 6. 폴더 이름이 myway 의 문제 폴더와 같다(`cs/algorithm/01-elementary-sort` ↔ `myway/algorithm/01-elementary-sort`) → **CS 주제와 코딩 문제를 이름으로 짝지을 수 있다.**

### 1.7 독후감 · 세미나

파일 5개(`독후감/index.md` · `독후감/README.md` · `독후감/아키텍트-첫걸음/README.md` · `세미나/index.md` · `세미나/nerdcon/nerdcon-5.md`). 그 폴더를 가리키는 다른 문서 6개(루트 `README.md` · `index.md` 등).

### 1.8 practice(프로그래머스)

47문제. `1-question.md` · `3-answer.md` · `metadata.md`(요약 없음). 테스트 코드는 없다.

## 2. 문제 저장소 — `/home/jun/project/myway`

- **git 저장소가 아니다.** 최상위 README 도 없다.
- java 2,995 · md 578 · gradle 182. Java 21 · JUnit Jupiter 5.11.4 · Gradle 래퍼.

| 폴더 | 하위 항목 | java | md |
|---|---|---|---|
| `algorithm` | 41 | 279 | 33 |
| `data-structure` | 46 | 870 | 222 |
| `domain-modeling-basic` | 41 | 662 | 123 |
| `domain-modeling-advanced` | 41 | 929 | 123 |
| `ops-patterns` | 29 | 255 | 21 |
| `api-design` | 8 | 0 | 26 |
| `debugging` | 16 | 0 | 20 |

(하위 항목 수에는 빌드 폴더 · 파일이 섞여 있다.)

### 2.1 문제 하나의 꼴 — `algorithm/01-elementary-sort`

- `README.md` — 왜 이 문제인가 · 복잡도 · 채울 것(TODO 1~14) · 함정 · 측정이 알려준 것
- `src/main/java/…` — 스켈레톤 6파일. 핵심만 `// TODO N` 으로 비어 있다
- `src/test/java/…` — 테스트 6파일
- `impl/…` — 정답 구현 4파일(`checkImpl` 소스셋으로 따로 컴파일)

- TODO 주석이 답 대신 질문을 던진다("부등호에 등호를 넣으면 … 그때 무엇이 깨지나") — "LLM 은 정답을 알려 주지 않고 놓친 부분을 짚는다"와 같은 결.
- `run.sh`: 전체 · 한 문제 · `--check`. 테스트 실패는 정상(exit 0), 컴파일 실패 · 결과 없음은 인프라 실패(exit 1). 테스트마다 시간 상한 30초.
- 작성 규칙 `docs/문제집-작성-계약.md`: `impl/` 과 `src/main` 의 시그니처가 같다 · 정답은 100% 통과 · 스켈레톤에서 TODO 를 건드리는 테스트는 반드시 실패.

**코딩 테스트로 옮길 수 있나** — 그렇다. 걸림돌 셋: ① git 저장소가 아니다 ② Gradle 로 돌리면 느리다(미리 컴파일한 테스트 + `javac` + JUnit 콘솔 실행기로 줄여야 한다) ③ 한 문제의 편집 파일이 여러 개다(에디터에 파일 탭이 필요).

`api-design` 8 · `debugging` 16 은 md 뿐이라 코드 실행형이 아니다.

## 3. 지금의 사이트

### 3.1 front

- Next.js 15 · React 19. 의존성: `highlight.js` · `ioredis` · `react-markdown` · `rehype-highlight` · `remark-gfm`. **코드 에디터 라이브러리 없음.**
- **브라우저 스크립트를 쓴다**(`"use client"` 10파일 — `ChatPanel` · `Tabs` · `PaneReader` 등). 어드민의 "스크립트 없음"은 어드민만의 불변식이다.
- 주제 화면(`src/app/wiki/[...slug]/page.tsx`): 질문 · 요약 · 정답을 탭으로. 정답 탭을 누르면 그대로 보인다.
- 배치: 왼쪽 드릴 사이드바 · 가운데 본문 · 오른쪽 채팅 패널(`LayoutShell`).
- 사용자 식별: front 는 쿠키를 만들지 않고 backend 의 쿠키를 전달만 한다(`src/app/api/chat/route.ts`). `localStorage` 는 테마와 패널 여닫이에만.
- 임포트는 절대경로(`@/...`)만.

### 3.2 backend

- 도메인: `content` · `search` · `indexing` · `sync` · `chat`. API: `/api/tree` · `/api/docs` · `/api/doc` · `/api/history` · `/api/search` · `/api/suggest` · `/api/chat`(+`/history` · `/escalate`) · `/internal/sync`.
- 문서 종류는 파일 이름으로(`indexing/domain/DocClassifier.kt`): `1-question.md` → question · `2-summary.md` → summary · `3-answer.md` → answer · `problem.md` → question · `analyze.md` → answer · `README.md` → readme · 그 밖 → post.
- **저장소**: Elasticsearch + Redis(`docker-compose.yml:84` — `--appendonly no --save ""`, 디스크에 쓰지 않음). **관계형 DB 없음.**
- **세션 쿠키**(`chat/api/ChatController.kt:45-55`): `chat_session` · UUID · `HttpOnly` · `path=/` · 30일. `Secure` · `SameSite` 미설정. 쿠키 값이 Redis 키의 일부(`chat:{session}:{path}`, 7일).
- **Claude 로 올리기**(`shared/infra/ClaudeBridgeClient.kt`): `CLAUDE_BRIDGE_URL` 의 `/ask`. 읽기 기한 3분. 주석: "PC의 Claude Code headless 브리지". 수동 경로.

### 3.3 llm

`.164` 의 Ollama(`qwen3:8b`) + FastAPI 래퍼. 동시 추론 2건, 채팅 대기열 8, 대기 상한 60초. 프롬프트의 단일 출처는 이 저장소.

### 3.4 서버 세 대(11-24 실측)

| 서버 | CPU | 메모리(사용/전체) | 디스크 | GPU | 하는 일 |
|---|---|---|---|---|---|
| `.9` | 8코어 | 2 / 15GB | 18% | — | front · ci-cd · alert · admin |
| `.158` | 6코어 | 6 / 15GB | 38% | GTX 1660 SUPER(4.9/6GB 사용) | backend · ES · Redis · observe |
| `.164` | 16코어 | 1 / 31GB | **67%** | RTX 2070 SUPER | llm |

세 서버 모두 ci-cd agent 가 root 로 docker.sock 을 쥔다.

## 4. 낯선 기술 — 검색으로 확인한 것

### 4.1 브라우저 코드 에디터
- **CodeMirror 6**: 조립식, 묶음 작음(자료에 따라 50~200KB), 터치 기기 지원. Replit · Sourcegraph 가 Monaco 에서 옮겨 왔다.
- **Monaco**: VS Code 수준의 기능. 묶음 큼(압축 1~5MB — 자료마다 다름), 모바일 미지원이라는 서술이 여럿.
- 한계: 비교 자료가 대부분 Monaco 를 떠난 팀의 블로그다. 통제된 측정은 못 찾았다.
- 출처: [Replit — Betting on CodeMirror](https://replit.com/blog/codemirror) · [Replit — code editors 비교](https://replit.com/blog/code-editors) · [Sourcegraph — Monaco → CodeMirror](https://sourcegraph.com/blog/migrating-monaco-codemirror)

### 4.2 믿을 수 없는 코드의 실행 격리
- 컨테이너만: 호스트 커널 공유 — 적대적 코드에 약함.
- nsjail · isolate: 네임스페이스 + 자원 제한 + seccomp. 가볍다. 호스트 커널 공유.
- gVisor: 사용자 공간 커널이 시스템 호출을 받는다. 격리가 더 세고 호환성 · 성능 비용이 있다.
- 마이크로VM(Firecracker · Kata): 여러 사용자의 적대적 코드에 권하는 경계. 가장 무겁다.
- 출처: [Google — code sandboxing](https://developers.google.com/code-sandboxing) · [NsJail(HN)](https://hn.nuxt.dev/item/42944858) · [온라인 저지 설계 정리](https://techinterview.org/lld-online-judge/) · [nsjail 소개](https://www.morphllm.com/nsjail-sandbox)

### 4.3 비로그인 기록을 계정에 합치기
손님 ID 는 서버가 발급한 것인지 서버에서 확인 · 합치기는 한 트랜잭션(실패하면 손님 기록이 남는다) · 충돌 규칙을 미리 정한다 · 합친 뒤 손님 세션을 무효로 · 손님 세션은 30일 이상. 사용자가 11-21 에 말한 규칙이 이 틀과 같다.
- 출처: [Logto — guest mode](https://blog.logto.io/implement-guest-mode-with-logto) · [commercetools — migrate anonymous resources](https://docs.commercetools.com/learning-implement-carts-and-shopping-lists/manage-signups-and-signins/migrate-anonymous-resources-to-authenticated-accounts) · [Auth0 — anonymous sessions](https://auth0.com/docs/manage-users/sessions/anonymous-sessions/anonymous-sessions-use-cases) · [better-auth + Postgres 예](https://dev.to/pawsinside/anonymous-first-auth-with-better-auth-postgres-56ck)

## 확인하지 못한 것

- **`.164` 의 OS 와 커널.** 10월 기록(`2026-10-17/llm-host-windows`)에 "Windows 부팅"이 있고 11월에는 ssh · docker · systemd 유닛이 있었다. 리눅스 직접인지 WSL 인지 모른다 — 실행기를 거기 두려면 먼저 확인.
- **gVisor 아래 Java 21 + JUnit 의 왕복 시간.**
- **Judge0 · Piston 의 격리 방식.** 검색 결과에 없었다.
- **Claude 브리지의 지금 배치와 사용량.** 주석만 읽었다(⑪ 몫).
- **study-note 저장소가 공개인지.**
- **myway 의 정확한 문제 수.**
- **로컬 모델(`qwen3:8b`)의 한국어 서술 채점 · Java 코드 힌트 품질.**
- **languages(707) · issue(191) 의 질문 · 정답이 cs 와 같은 꼴인지.** cs 표본만 봤다.
