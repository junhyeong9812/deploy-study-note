# log — 색인 속도 (indexing-speed)

> 사용자의 순서 3번 "색인 속도 — 조사부터". 지금은 조사(L0)만 한다. 고칠 것이 정해지면 인터뷰 → 명세 → 합의 뒤에 구현한다.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-12 16:45 | 작업 폴더를 엶 — 알려진 수치(12-11 의 동기화 셋): 251 파일 62분 · 454 파일 173분 · 661 파일 약 220분(20:25 ~ 00:05 KST). 그동안 다른 동기화 요청은 409 로 기다린다(12-11 의 워크플로가 2시간 27분을 기다림) · 색인이 도는 동안 backend 를 배포하지 않는다는 제약이 걸린다 | 조사 워커(읽기만 — backend 의 동기화 · 색인 코드와 운영 로그)를 띄움 |
| 12-12 16:47 | 조사 워커(Opus · 읽기만 · 16:43 ~ 16:46 — backend `origin/main` `e02c147` 을 scratchpad 에 풀어 읽음) 회수 | 흐름: 동기화는 스레드 하나에서 파일마다 차례로 — 그 경로의 조각을 **전부 지우고**(`IndexingService.kt:33`) → 파일의 모든 조각을 한 요청으로 임베딩(`:44-52` · 재시도 없음 · read 3분) → ES `_bulk`(`:59-71`) → `_count`. 조각 · 벡터는 PostgreSQL 이 아니라 **Elasticsearch**(`study-v1`)에 든다(메인의 브리핑이 틀렸음). 내용 해시가 없어 **한 줄만 바뀐 파일도 모든 조각을 다시 임베딩**한다. 조각은 `##` 단위 · 크면 `###` · 문단으로 8KB 이하(`Chunker.kt`) · 겹침 없음. 로그의 수치: 조각 하나에 1.188초(A · B 같음) · 지우기만 한 21 파일은 48ms · 트리 → 이력 재구성 55 ~ 57ms → **거의 모든 시간이 임베딩 추론**. `last_sha` 는 다 성공해야 앞으로 간다(중간에 끊기면 처음부터). 워커의 가설: 임베딩 컨테이너가 GPU 를 잃고 CPU 로 돈다(추측) |
| 12-12 16:50 | 메인이 가설을 운영에서 읽기만으로 확인 + 임베딩 서버에 시험 요청 넷(컨테이너 안에서 `/embed` · dense 만 · 변경 없음) | **가설은 틀렸다 — GPU 를 쓰고 있다.** 컨테이너에서 새로 띄운 파이썬은 `torch.cuda.is_available()=False`(`Can't initialize NVML` — 새 프로세스는 GPU 를 못 잡는 상태)지만, 3개월째 떠 있는 서버 프로세스(`uvicorn` · pid 가 `backend-embedding` 의 것)가 GPU 메모리 4.9GB 를 쥐고 있고 시험 요청 동안 **GPU 사용률이 100%**(1초 표본 22개). 잰 시간: 짧은 글 1개 0.09초 · 짧은 글 16개 1.56초 · **긴 글(약 3,000자) 1개 1.32초 · 16개 18.86초(개당 1.18초 — 묶어도 줄지 않음)**. 운영의 1.19초/조각과 같다 → 느린 까닭은 **긴 조각을 이 GPU(GTX 1660 SUPER)가 처리하는 데 드는 시간 자체**다(조각이 길수록 급히 느려짐 — 워커가 적은 "512 토큰에서 잘린다"는 이 시간과 맞지 않는다: 확인 필요). 관측 DB: `metric_gpu` 는 0줄(GPU 지표가 수집되지 않음 — 따로 볼 것) · 색인 동안 임베딩 컨테이너 CPU 는 약 100%(코어 하나). **곁가지 위험**: 임베딩 컨테이너가 다시 뜨면 GPU 를 못 잡을 수 있다(새 프로세스가 지금 못 잡음 — 7-31 의 일과 같은 꼴) |
| 12-12 16:58 | 측정 워커(Opus · 읽기와 임시 스크립트만 · ~ 16:55 — `Chunker` 와 색인 대상 규칙을 파이썬으로 옮겨 어젯밤 동기화 셋을 앞 · 뒤로 나눠 조각의 임베딩 입력 해시를 견줌 · 결과 `scratchpad/indexing/measure/`) 회수 | 검산: 옮긴 것이 낸 조각 수가 로그와 셋 다 같다(B 11,118 · C 20 · A 1,697 — A 의 시작은 `437c30a1`). **실제로 바뀐 조각: B 1,814 / 11,118(16.3%) · A 197 / 1,697(11.6%) · C 11 / 20**. B 의 파일마다 바뀐 조각은 중앙값 2(조각 수 중앙값 16) · 고친 줄이 없는데 경계가 밀려 바뀐 조각은 1,814 가운데 1개. 바뀐 조각은 전체보다 길다(글자 수로는 23.4%). 어림: 바뀐 조각만 임베딩했다면 B 는 3시간 40분 → **36 ~ 50분**(조각 수 × 1.19초 = 36분 · 길이로 보정한 값 50분 — 거친 어림). 덤: 지금 저장소를 처음부터 다시 색인하면 9,888 파일 · 72,742 조각 · 약 19 ~ 24시간. 확인하지 못한 것: 조각의 내용이 Kotlin 과 바이트까지 같은지(개수만 검산) · ES 안의 실제 상태 → 사용자에게 범위를 물음 |
| 12-12 19:08 | 인터뷰(AskUserQuestion — 셋 가운데 둘에 답이 옴): GPU 위험 = **따로 조사만 먼저** · 자율성 = **auto — 병합 · 배포 전 확인** · **범위의 답은 오지 않음 → 다시 물음**. GPU 위험을 운영에서 읽기만으로 조사 | 서버: Ubuntu 24.04 · 도커 29.1.3 · cgroup v2 + systemd 드라이버 · NVIDIA Container Toolkit 1.19.1 · 드라이버 535 · 부팅 7-31 07:12. 임베딩 컨테이너(8-24 시작 · GPU 를 요청한 컨테이너는 이것 하나): 안에 `/dev/nvidia*` 장치 파일은 있는데 `nvidia-smi` 가 `Failed to initialize NVML: Unknown Error`. 호스트의 `nvidia-smi` 는 정상. 이 꼴은 NVIDIA Container Toolkit 문서의 알려진 문제(cgroup 드라이버가 systemd 일 때 호스트에서 `systemctl daemon-reload` 가 돌면 떠 있는 컨테이너가 GPU 장치 접근 권한을 잃는다 — 이미 장치를 열어 둔 프로세스는 계속 쓰고 새 프로세스만 실패)와 맞는다 — **메인의 기억에 기댄 판단이고 문서 원문과 이 서버의 `daemon-reload` 기록은 아직 대조하지 않음**. 맞다면: 지금 서버 프로세스는 계속 동작 · **컨테이너를 다시 띄우면 권한이 새로 붙어 되살아나는 쪽**이고, 위험한 것은 "같은 컨테이너 안에서 프로세스만 다시 시작"되는 경우다. 서버는 건드리지 않음 |
| 12-12 19:35 | 범위의 답 = **건너뛰기만** → 메인이 `IndexingService.kt` · `ports.kt` · `EsClient.kt` 를 읽음 → 가정을 운영에서 읽기만으로 확인 → 명세 작성 → 사용자에게 합의를 구함 | 운영 ES: `study-v1` 문서 73,030 · 1.2GB · 한 경로(25 조각)의 `_source` 에 `heading` · `content` · `dense`(1024) 가 그대로 있다 → **새 칸(내용 해시) 없이** 저장된 글로 임베딩 입력을 다시 만들어 견주는 설계(매핑 변경 · 데이터 이행 없음 · 배포한 다음 동기화부터 듣는다) |
| 12-12 19:46 | 사용자의 물음 "임베딩이 164 에 있어?" → 읽기로 확인: 임베딩 컨테이너는 **158** 서버(backend · ES · observe 와 같은 서버 · GTX 1660 SUPER)에 있다 — 164 는 이번에 접속하지 않음. 사용자: "진행하자" → `set-state`(SPEC=1 · auto) · 작업 트리 `backend-indexing`(브랜치 `feat/reuse-unchanged-chunk-vectors` · 기준 `e02c147`) · 요구 대조 · 구현 워커(Opus) 시작 | task 하나(`IDX-01`) |
| 12-12 20:29 | 구현 워커(Opus · 19:45 ~ 19:56) → 테스트 워커(다른 Opus · 명세에서 · 19:57 ~ 20:27 — 27개 · 고장 내기 21 모두 실패) 회수 → 메인이 구현(`IndexingService.kt` 의 `indexPaths` · `storedVectorsByInput` · `EsClient.chunksByPath`)을 읽음 → 메인 회수 시작 | 구현: 차례 = 기존 조각 읽기 → 지우기 → 저장된 벡터가 없는 입력만(같은 입력은 한 번) 임베딩 → 쓰기 → 수 확인 · `IndexStore.chunksByPath` → `Read(조각들)` / `Unreadable(까닭)` · 한 번에 500개까지(`track_total_hits` 로 다 읽었는지 확인) · 끝 로그 `sync ok sha=… files=N chunks=N embedded=E reused=R …ms` · 새 칸 · 새 설정 없음. **가정 1 스모크**: 실제 ES 8.17.3 에 쓴 벡터 셋을 같은 질의로 다시 읽음 — 1024개 가운데 다른 값 0(비트까지 같음 · 파이썬으로 같은 JSON 을 보낸 것이고 Kotlin `EsClient` 를 실제 ES 에 붙인 것은 아직). **전체 색인도 재사용을 탄다**(`SyncService.kt:83-92` — 모두 `'A'` 로 같은 `indexPaths`) → 모델이 바뀌어 전부 다시 임베딩해야 하면 새 설정 없이 되는 길은 "인덱스를 지우고 전체 동기화"(그동안 검색이 빔 — 약 19 ~ 24시간) · 무중단은 코드 변경이 필요 → 후보. 워커의 전체 실행: 1,620 · 실패 0 · **건너뜀 55**(54 = 이미지에 git 이 없어 `assumeTrue` 에 걸린 실제 git 테스트 · 1 = 무관) — git 을 깔고 돌리면 1,620 · 실패 0 · 건너뜀 1(테스트 워커). **명세의 틀린 줄**: 5절 "제목만 바뀐 파일 — 임베딩은 0"은 이룰 수 없다(`Chunker` 가 h1 줄을 첫 조각의 본문에 넣음) → 명세를 고침(첫 조각만 다시 임베딩 · `title` 은 모두 새 값). 명세가 정하지 않아 테스트가 고정하지 않은 것: 한 요청 안의 글의 차례 · `_source` 가 없는 hit 의 처리 · 경고의 문구 |
| 12-12 20:54 | 메인 회수(고장 내기: 재사용한 조각의 `commit_sha` 를 옛 값으로 → `UnchangedChunkReuseTest` 20 가운데 1 실패 → 사본으로 되돌림 · `cmp` 같음 / git 을 깐 이미지에서 전체 1,620 · 실패 0 · 건너뜀 1(무관한 `QuizSplitterTest`) 다시 셈) → 커밋 둘(`9f4f971` 구현 · `c47c1fb` 테스트) → Opus ∥ codex(내용을 붙인 방식) 시작 · 검증 워커(Opus · 20:36 ~ 20:53) 회수 | **실제 ES 8.17.3(저장소의 Dockerfile 로 빌드 · nori 포함)에 실제 `EsClient` · `IndexingService` 를 붙임** — 판정 28줄 모두 OK(근거 `/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/indexing/verify/out/report.txt`): 색인 25 조각 → 같은 글 재색인은 요청 **0** · `dense` 가 비트까지 같음(-0.0 · 지수 표기 포함) · `commit_sha` 는 새 값 / 앞 시점 → 뒤 시점 재색인은 요청 7(측정의 그 파일 값과 같음) · 빈 인덱스에 한 번에 색인한 것과 칸마다 같음 / 한글 · 따옴표 · 역슬래시가 든 경로도 재사용 / 조각 502개 파일은 `Unreadable` 로 물러나 전부 다시 임베딩 · 경고 한 줄 · 색인 성공 / 색인 직후 곧바로 재색인해도 읽힘(`refresh=true`) / `chunksByPath` 는 25 조각 557KB · 30 ~ 41ms · 499 조각 9.4MB · 약 0.4초. **측정의 재현(동기화 B · 실제 ES · 가짜 임베딩)**: `IndexResult(11118, 1814, 9304)` — 측정값과 같고 661 파일 모두 파일마다 같다 · 중복을 뺀 실제 임베딩 요청 1,814(호출 661회). 재사용을 위해 읽는 비용: 661 파일에 약 29초 더(파일당 약 45ms). 덤: ES 8.17 은 `dense` 를 양자화해 색인하지만 `_source` 에는 보낸 JSON 이 그대로 남는다 — 9.x 의 "`_source` 에서 벡터 빼기"를 켜면 이 길이 깨진다(후보) |
| 12-12 20:55 | 듀얼 리뷰 종합(Opus 20:5x — 실제 ES 를 띄워 왕복을 실행 · codex — 내용을 붙인 방식) → 반영 워커 시작 · 명세 5절의 되돌리기 줄을 메인이 고침 | **틀린 벡터가 조용히 남는 길은 둘 다 찾지 못함**. 지적: codex 4 · Opus 2. **채택 3**: D1 hit 의 `_source` 가 없으면 빈 칸의 조각으로 넘어가 나머지는 재사용 · 경고 없음(codex R2 — 명세 "읽지 못하면 전부 다시") → `Unreadable` / D2 기존 조각은 읽히는데 벡터를 쓸 수 없으면 경고 없이 늘 `reused=0`(Opus R2 — 사본에서 실행해 경고 0 확인 · 느려질 뿐이지만 알아챌 표시가 없다) → 파일마다 warning 한 줄 / D3 README · 명세가 "그 경로를 다시 색인"이라 적었지만 이제 다시 동기화해도 같은 벡터가 다시 쓰인다 · 모델이 바뀌었을 때의 길(직전 버전을 배포한 채 전체 색인 = 검색이 산다 / 인덱스를 지우고 전체 색인 = 약 19 ~ 24시간 검색이 빔)이 적혀 있지 않다(Opus R1 · codex R1) → README 와 명세. **후보 2**: D4 새로 받은 벡터의 차원을 첫 것만 확인(codex R3 — 이 변경 전부터의 동작 · 명세 "그대로") · D5 이름 바꾸기 둘이 엇갈리면 새로 쓴 문서를 뒤의 `D` 가 지울 수 있음(Opus 범위 밖 관찰 · 재현 안 함 · 기존). **기각 1**: D6 `embedded` 가 조각 수라 실제 요청 수보다 클 수 있음(codex R4 — 조각 수로 세는 것이 뜻이고 `embedded + reused = chunks` · README 에 적음) |
| 12-12 21:19 | 반영 워커(20:55 ~ 21:07 — 셋 반영 · 테스트 3 더함) → 메인 회수(고장 내기: `EsClient` 의 `_source` 없음 갈래를 죽임 → `EsStoredChunksReadTest` 7 가운데 1 실패 → 되돌림 · `cmp` 같음 / git 이 있는 환경에서 전체 1,623 · 실패 0 · 건너뜀 1 다시 셈) → 커밋 둘(`ef653e0` · `e0ce400`) → codex 재점검 "새 지적 없음" → push 전 검사(파일 12 · 걸린 것 0) → push → **backend PR**(병합 전 — 번호는 요구 대조) | 새 경고 `index reuse partial <경로>: 저장된 청크 N 개 가운데 M 개의 벡터를 쓸 수 없다`(파일마다 한 줄). README 에 벡터를 실제로 다시 만드는 길 둘과 한 경로만 다시 만드는 길. **확인하지 않은 것**: README 의 `_delete_by_query` 절차와 직전 버전을 배포한 채 전체 색인하는 길은 실제로 돌려 보지 않음 · 운영 임베딩 서버를 붙인 재색인(실제 벡터)은 배포 뒤의 첫 동기화가 처음 |
| 12-13 08:59 | 사용자: "진행하자" → 병합 직전 재확인(색인이 돌지 않음 — 20분 동안 동기화 로그 없음 · 내용 저장소 `f42ac0d7` 그대로 · 문서 73,030 · PR #70 OPEN · MERGEABLE · head = worktree HEAD `e0ce400` · base main) → 사이트가 끊긴 구간(08:49 — 000)이라 닿을 때까지 기다림(08:53 에 200) → **backend PR #70 병합**(`40d353d` · merge 커밋) → 배포 success(08:58) → 스모크 | `backend-app-blue` healthy · 재시작 0 · ERROR 0 · 문서 수 73,030 그대로 · 공개 `/api/doc` 200 · 검색 두 건(컨테이너 안에서 `/api/search` — 공개 경로로는 검색 API 가 열려 있지 않아 404 가 났고 메인이 처음에 그것을 잘못 짚음): "프로세스와 스레드" 결과 3 · `dense=true` / "HTTP 캐시" 결과 3(`cs/network/34-http-caching`) · `dense=true`. 곁가지: 첫 검색에서 `rewrite fallback: ServiceUnavailable`(LLM 서버 쪽 — 이 변경과 무관 · 검색은 계속 됨). **남은 것**: 재사용의 효과는 다음 실제 동기화의 끝 로그(`embedded` · `reused` · 시간)에서 본다 — 요구 대조의 열린 줄 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| IDX-01 | spec §2 | 임베딩 입력이 같은 조각은 다시 임베딩하지 않고 저장된 벡터를 쓴다 | `IndexingService.kt:41-75` · `9f4f971` | 닫음 |
| IDX-01 | spec §2 | 바뀐 · 새 조각만 임베딩 요청에 든다 — 없으면 요청하지 않는다 | `IndexingService.kt:62-73` | 닫음 |
| IDX-01 | spec §2 | 색인 결과는 전부 다시 임베딩한 것과 같다 — 재사용한 조각도 `commit_sha` · `updated_at` 은 이번 값 | `IndexingService.kt:75-88` · 실제 ES 검증 (2) · (3) | 닫음 |
| IDX-01 | spec §2 | 조각의 번호가 밀려도 내용이 같으면 재사용한다(짝은 임베딩 입력으로) | `IndexingService.kt:29,75` · 테스트 `조각의 번호가 밀려도 …` | 닫음 |
| IDX-01 | spec §2 | 저장된 벡터가 온전하지 않으면(없음 · 1024 가 아님) 다시 임베딩한다 | `IndexingService.kt:119-138` · `ef653e0` | 닫음 |
| IDX-01 | spec §2 | 기존 조각을 읽지 못하면 전부 다시 임베딩하고 경고 — 색인을 멈추지 않는다 | `IndexingService.kt:108-117` · `EsClient.kt:99-120` · 실제 ES 검증 (5) | 닫음 |
| IDX-01 | spec §2 | 지워진 파일 · 응답 개수와 차원의 확인 · 문서 수의 확인 · 진행 로그는 그대로 | `IndexingService.kt:43-48,66-72,90-99` · 테스트 다섯 | 닫음 |
| IDX-01 | spec §2 | 동기화의 끝 로그에 임베딩한 수와 재사용한 수 | `SyncService.kt:92-103` · `SyncReusedChunksLogTest` | 닫음 |
| IDX-01 | spec §2 | 전체 색인이 재사용을 타는지 확인 · 새 설정이 필요하면 멈추고 알림 | 탄다(`SyncService.kt:83-92`) · 새 설정 없이 README 의 절차로 — log 19:5x · 12-12 21:19 | 닫음 |
| IDX-01 | spec §5 | 테스트는 다른 워커가 명세에서 · 고장 내기 · 기존 테스트 통과 · 듀얼 1패스 + 재점검 | log 20:3x · 12-12 21:19(전체 1,623 · ledger D1 ~ D6 · 재점검 clean) | 닫음 |
| IDX-01 | spec §5 | 실제 Elasticsearch 로 색인 → 한 줄 고쳐 재색인(요청 수 · 벡터 같음) | log 12-12 20:54 · `/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/indexing/verify/out/report.txt` | 닫음 |
| IDX-01 | spec §5 | 측정의 재현: 동기화 B 에서 임베딩을 요청하는 조각 수가 1,814 와 맞는지 | log 12-12 20:54 · `/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/indexing/verify/out/B-perfile.tsv`((11118, 1814, 9304)) | 닫음 |
| IDX-01 | spec §5 | 배포 뒤 스모크: 다음 동기화의 로그(재사용 수 · 시간) · 검색 · 문서 수 | | 열림 |

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

- review packet IDX-01: base `e02c147` / 리뷰한 `c47c1fb` / `$OUT`=/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/indexing/review

| id | task | first_seen_loop | source | 근거(file:line) | repro | impact | need | disposition | status | fixed_in_loop |
|----|------|-----------------|--------|-----------------|-------|--------|------|-------------|--------|---------------|
| D1 | IDX-01 | 1 | codex(R2) | `EsClient.kt:110-113` | hit 둘 가운데 하나의 `_source` 없음 → 나머지 재사용 · 경고 없음 | 데이터 | 하면 좋다 | 채택 | fixed | 1 |
| D2 | IDX-01 | 1 | opus(R2) | `IndexingService.kt:119-127` | 사본에서 실행: `reused=0` · `warnings=[]` | 검증 | 있으면 좋다 | 채택(실패를 드러냄) | fixed | 1 |
| D3 | IDX-01 | 1 | opus(R1) · codex(R1) | `README.md:40-43` · 명세 5절 | 코드 경로로 판단(`IndexingService.kt:43` · `SyncService.kt:83,88`) | 문서 | 하면 좋다 | 채택 | fixed | 1 |
| D4 | IDX-01 | 1 | codex(R3) | `IndexingService.kt:70-73` | 둘째 벡터가 1023 차원 | 검증 | 있으면 좋다 | 후보(기존 동작) | open | |
| D5 | IDX-01 | 1 | opus(범위 밖) | `GitRepository.kt:477` | 재현 안 함 | 데이터 | 있으면 좋다 | 후보(기존 · 이 diff 밖) | open | |
| D6 | IDX-01 | 1 | codex(R4) | `IndexingService.kt:93-95` | 같은 새 입력이 조각 둘 | 계약 | 있으면 좋다 | 기각(조각 수가 뜻) | fixed | 1 |

### 후보 (이 작업에서 고치지 않는 지적 — `playbooks/review-triage.md`)

| id | task | 지적 | 멈춘 질문과 근거 | 우선순위(S/A/B) | 목표에 필요 | NEXT |
|----|------|------|------------------|-----------------|-------------|------|
| D4 | IDX-01 | 새로 받은 임베딩 벡터의 차원을 첫 것만 확인한다 | 이 변경 전부터의 동작 — 명세 "그대로" | B | 아니오 | 예 |
| D5 | IDX-01 | 이름 바꾸기 둘이 엇갈리면(`R c→a` 가 `R a→b` 보다 앞) 새로 쓴 문서를 뒤의 `D` 가 지울 수 있다(재현 안 함) | 기존 · 이 diff 밖 — 재현부터 | A | 아니오 | 예 |
| D7 | IDX-01 | 임베딩 모델을 바꿀 때 검색을 비우지 않고 전부 다시 임베딩하는 길이 "직전 버전을 배포"뿐이다(무중단 재색인은 `indexName` 이 상수라 코드 변경 필요) | 명세 밖 — 모델을 바꾸게 될 때 | B | 아니오 | 예 |
| D8 | IDX-01 | ES 를 올려 `_source` 에서 벡터를 빼는 설정이 켜지면 재사용이 늘 0 이 된다(경고는 남는다) | 지금 버전(8.17)에는 해당 없음 | B | 아니오 | 예 |

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]

## 완료 요약

> 12-13 마감 정리(task `NEXT-정리` — log 의 줄에서 옮김 · 새 사실 없음). 요구 대조의 "다음 동기화의 로그" 줄은 `열림` 그대로다(효과 확인 대기).

### 무엇이 됐나

- backend #70(`40d353d` · 12-13 08:5x 병합 · 08:58 배포): 색인할 때 기존 조각을 먼저 읽어, 임베딩 입력이 같은 조각은 저장된 벡터를 다시 쓰고 바뀐 · 새 조각만 임베딩한다. 새 칸 · 새 설정 · 매핑 변경 없음(`_source` 의 `heading` · `content` · `dense` 로 견줌). 끝 로그에 `embedded=` · `reused=` · 기존 조각을 읽지 못하거나 벡터를 쓸 수 없으면 경고 한 줄(log 12-12 20:29 · 21:19 · 12-13 08:59).
- 조사의 결론: 느린 까닭은 GPU 를 잃은 것이 아니라 **긴 조각의 임베딩 추론 자체**(조각 하나 약 1.19초) · 한 줄만 바뀐 파일도 모든 조각을 다시 임베딩하던 것 · 실제로 바뀐 조각은 11 ~ 16% → 어림으로 3시간 40분 → 36 ~ 50분(log 12-12 16:50 · 16:58).

### 핵심 diff — before(`e02c147`) / after(`origin/main` = `40d353d`) · `IndexingService.kt`

```kotlin
// before (33 · 52 ~ 53행)
            es.deleteByPath(path)                       // 삭제·개정 공통 선행 (고아 방지)
…
            val vectors = embedding.embed(embedInputs)
            check(vectors.size == doc.chunks.size) {   // 응답 개수 검증 (silent 부분 응답 차단)
// after (42 ~ 44 · 63 ~ 75행)
            // 지우기 전에 기존 청크를 읽는다 — 임베딩 입력이 같은 청크는 그 벡터를 다시 쓴다
            val storedVectors = if (state == 'D') emptyMap() else storedVectorsByInput(requestId, path)
            es.deleteByPath(path)                       // 삭제·개정 공통 선행 (고아 방지)
…
            // 저장된 벡터가 없는 입력만, 같은 입력은 한 번만 요청한다(같은 입력 = 같은 벡터)
            val requestedInputs = embedInputs.filter { it !in storedVectors }.distinct()
            val embeddedVectors = if (requestedInputs.isEmpty()) emptyMap() else {
                val vectors = embedding.embed(requestedInputs)
                check(vectors.size == requestedInputs.size) {   // 응답 개수 검증 (silent 부분 응답 차단)
                    "임베딩 개수 불일치 $path: vectors=${vectors.size} requested=${requestedInputs.size}"
                }
                check(vectors.first().size == EMBEDDING_DIMENSIONS) {      // 매핑 dims와 일치 (감사 지적)
                    "임베딩 차원 불일치 $path: ${vectors.first().size}"
                }
                requestedInputs.zip(vectors).toMap()
            }
            val chunkVectors = embedInputs.map { input -> storedVectors[input] ?: embeddedVectors.getValue(input) }
```

(backend 저장소에서 `git show e02c147:` · `git show origin/main:` 로 읽어 옮김.)

### 확인한 것과 근거

- 테스트: 다른 워커가 명세에서 27(+3) · git 이 있는 환경에서 전체 1,623 · 실패 0 · 건너뜀 1(무관) — 메인이 다시 셈 · 고장 내기 둘(log 12-12 20:54 · 21:19).
- 실제 ES 8.17.3 에 실제 `EsClient` · `IndexingService`: 같은 글 재색인은 임베딩 요청 0 · 벡터가 비트까지 같음 · `Unreadable` 갈래 · 측정의 재현 `IndexResult(11118, 1814, 9304)`(log 12-12 20:54).
- 듀얼 1패스(Opus ∥ codex) → 채택 3(D1 ~ D3) · codex 재점검 "새 지적 없음"(log 12-12 20:55 · 21:19).
- 배포 뒤: `backend-app-blue` healthy · ERROR 0 · 문서 수 73,030 그대로 · 검색 둘 `dense=true`(log 12-13 08:59).

### 확인하지 않은 것과 알아야 할 위험

- **재사용의 효과**: 운영 임베딩 서버를 붙인 재색인은 배포 뒤 첫 동기화가 처음 — 그 끝 로그(`embedded` · `reused` · 시간)를 아직 보지 않았다(요구 대조의 열린 줄).
- README 의 `_delete_by_query` 절차와 직전 버전을 배포한 채 전체 색인하는 길은 실제로 돌려 보지 않음(log 12-12 21:19).
- 워커가 적은 "512 토큰에서 잘린다"는 잰 시간과 맞지 않는다 — 확인 필요(log 12-12 16:50).
- 임베딩 컨테이너 안의 새 프로세스는 GPU 를 잡지 못한다(`Failed to initialize NVML`) — 떠 있는 서버 프로세스만 GPU 를 씀 · 같은 컨테이너 안에서 프로세스만 다시 시작되면 CPU 로 떨어질 수 있다(메인의 기억에 기댄 판단 · 문서 원문 대조 전 — log 12-12 19:08).
- 관측 DB 의 `metric_gpu` 가 0줄 — GPU 지표가 수집되지 않음(log 12-12 16:50).

### 뺀 것과 다시 더할 조건

- 범위는 "건너뛰기만"(사용자 답 — log 12-12 19:35): 묶어 보내기 · 중간 진척 저장 · 색인 중 동기화 요청의 처리는 하지 않음 → 재사용 뒤에도 색인이 길면.

### 더 나은 대안

- 모델을 바꿀 때의 무중단 재색인 — 지금은 `indexName` 이 상수라 "직전 버전을 배포한 채 전체 색인" 또는 "인덱스를 지우고 전체 색인(약 19 ~ 24시간 검색이 빔)"뿐(D7 · log 12-12 20:29).

### 이번 변경의 `단순화:` 주석

- log 에 적힌 것 없음(grep 하지 않음).

### 후보 (후보 표에서)

- D4 새 벡터의 차원을 첫 것만 확인(B) · D5 이름 바꾸기 둘이 엇갈릴 때 새로 쓴 문서를 뒤의 `D` 가 지울 수 있음 — 재현부터(A) · D7 무중단 재색인(B) · D8 ES 를 올려 `_source` 에서 벡터를 빼면 재사용이 늘 0(B).

### 남은 열린 줄

- IDX-01 「배포 뒤 스모크: 다음 동기화의 로그(재사용 수 · 시간) · 검색 · 문서 수」 — 검색 · 문서 수는 12-13 08:59 에 봤고, 다음 실제 동기화의 끝 로그를 본 뒤 닫는다.
