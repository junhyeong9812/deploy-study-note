# log — 글 동기화 워크플로가 실패를 드러내게 (sync-workflow-fail-loud)

> 대상 저장소: `study-note`(글 저장소 · `.github/workflows/sync.yml`). 기록은 이 저장소(cross-cutting)에 둔다.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-11 20:52 | 사용자: "구현 관련 해서 처리할게 많지않아?" → 메인이 NEXT 와 이번 주의 일에서 후보를 정리(1 동기화 워크플로 · 2 색인 속도 · 3 알림 경로의 감시 …) → 사용자: "권장안대로 1번부터 순서대로 진행하자" → 작업 폴더를 엶 | 관측 신호: 12-10 07:40 에 504 가 success 로 표시(NEXT ⑯-7) · 12-10 23:1x 병합 셋 가운데 둘이 409 인데 success · **12-11 하루에 병합 열다섯 가운데 열한 번이 409 · 한 번이 504 였고 실행은 모두 초록**(`note-wording-repair/log.md` 16:29 · 19:55 · 20:27) — 메인이 손으로 로그를 읽고 `gh run rerun` 으로 풀었다. 지금의 워크플로(읽음 — `origin/main:.github/workflows/sync.yml`): `curl -sS … -w "\nhttp:%{http_code}\n"` 한 번 — `--fail` 이 없어 어떤 응답이든 exit 0. backend 의 응답: 받아들이면 202 · 색인 중이면 `409 {"success":false,"error":{"code":"sync_in_progress","retry_after":30}}` · 엣지 시간 초과면 504. 색인은 오래 걸린다(251파일 62분 · 454파일 173분 · 661파일 진행 중) |
| 12-11 21:12 | 인터뷰(409 처리 · 대기 상한 · 그 밖의 실패 · 자율성 — `decisions.md`) → 명세 작성 → 사용자: "진행하자." → `set-state` spec-approved · mode auto → 작업 트리 `studynote-sync-ci`(브랜치 `ci/sync-fail-loud` · 기준 `origin/main`) · 요구 대조 16줄 옮김 | 그 사이 사용자: ⑫ · ⑬ 통신 지도의 결함은 고치면 된다 · 통신 지도를 플로우차트로 그려 달라고 했는데 원형 배치로 그려져 있다 — 확인(조사 워커 띄움) · AI 게이트 정리 · 오픈소스는 변천사와 함께 다음 주로 → 순서: 1 동기화 워크플로 → 2 알림 경로의 감시 → 3 색인 속도 → 4 ⑬ → 5 ⑫ → 6 AI 게이트 |
| 12-11 21:03 | 구현 워커(Opus · 20:58 ~ 21:02 — `request_sync.py` 174줄 · `sync.yml`) ∥ 테스트 워커(Opus · 구현을 열지 않고 명세 · 계약에서 · 20:58 ~ 21:03 — 29개) 회수. **가정 1 확인**(구현 워커가 GitHub 문서의 문장으로): 같은 `concurrency` 묶음에서 진행 중은 그대로 · 기다리는 실행은 기본값(`queue: single`)으로 가장 새 것 하나만 남는다 · `timeout-minutes` 의 기본 · 최대 360 | 메인 회수: 테스트 다시 돌림 29 통과 · 기존 301 통과 · 스크립트와 워크플로 전문을 읽음 · 고장 내기 한 건 다시(`request_sync.py:83` 의 `transient_streak = 0` 을 뺌 → 3개 실패 → 되돌림 통과) · 범위 = 세 파일. 테스트 워커의 첫 실행에서 29 모두 통과 · 고장 내기 19건(한 건은 테스트가 약해 고쳐 씀 — 상한이 일시 실패의 기다림에도 걸리는지). 구현이 명세 밖에서 더한 것: `permissions: contents: read`(권한을 줄이는 쪽 — 받음) · 3xx 를 따라가지 않음 · `SYNC_URL` 덮어쓰기(테스트용). 커밋 `b89a5499` |
| 12-11 21:10 | 듀얼 리뷰 1패스: packet(base `c67fbcf1` · 리뷰한 `b89a5499` · 보안 스캔 — packet 0건 · 미러는 공개 저장소의 글이라 키 꼴 세 파일은 강의 예시) → Opus 워커 ∥ codex(`codex exec --sandbox read-only` — **이번에는 정상으로 돎**) → 메인 종합 | 지적 아홉(codex 3 · Opus 6 — 높음 0) → 채택 5 · 후보 3 · 겹침 1(아래 ledger). **메인의 기본 결정 하나가 틀렸다**: "매 요청마다 `ls-remote` 의 최신 커밋을 보낸다" → 첫 요청에 그 값이 이 push 보다 오래되면 `skipped` 로 잘못된 성공(Opus R4) → 첫 요청은 `run_sha`, 다시 요청할 때부터 최신으로(명세 2절의 문구 "다시 요청할 때마다"와도 이쪽이 맞음 — 계약 파일을 고침) |
| 12-11 21:30 | 반영 워커(Opus · 21:10 ~ 21:13) → 메인 회수(35 통과 · 301 통과 · 고장 내기 한 건 다시: `_NoRedirect` 를 뺌 → 리다이렉트 테스트 실패 → 되돌림 · `cmp` 같음) → 커밋 `5215d1dd` → 고친 부분만 codex 재점검 시작 | 테스트 29 → 35 · 고장 내기 7건(①첫 시도 ②이스케이프 꼴 ③자르기 순서 ④리다이렉트 ⑤시각) 모두 실패를 봄 |
| 12-11 21:33 | codex 재점검(고친 부분만 — 첫 시도는 샌드박스 오류 `bwrap: loopback` 로 파일을 못 읽음 → 1회 재시도) → 리뷰용 사본 지움 → push 전 검사 0 · push → **글 저장소 PR #40**(병합 전) | 재점검: 새 지적 없음(다섯 항목마다 `file:line` 근거). 남은 요구 대조 한 줄 = 병합 뒤 스모크(실제 실행의 로그). 사용자에게 물을 것: 병합 · 후보 F7(CI 에서 이 테스트 돌리기) · F8(`workflow/sync/post.md` 한 줄) |
| 12-11 21:40 | 사용자: "작은 것 둘 넣고 병합하고 순서대로 진행하자"(21:3x) → F7 · F8 을 넣음(메인이 직접 — 낮은 강도: `notes-check.yml` 에 테스트 단계 한 줄 · `workflow/sync/post.md` 의 흐름 그림 두 줄 · 커밋 `098cf592`) → PR 의 검사 pass(**GitHub 러너에서 `Ran 35 tests … OK`** 를 실행 로그로 확인) → 병합 직전 재확인(OPEN · MERGEABLE · head = 작업 트리) → **PR #40 병합**(`a4a43075` · 21:38) → 이어서 **PR #39(web) 병합**(`f42ac0d7` · 21:39) | **스모크(실제 실행 — 진행 중)**: #40 의 병합이 일으킨 실행 `48784192368` 이 `in_progress` 로 기다리는 중 — backend 로그에 `gh-48784192368 … sync rejected: busy` 가 12:38:20 · 12:39:21(UTC)로 **약 61초 간격**(색인 661 가운데 200 진행 중). #39 의 병합이 일으킨 실행 `48784453512` 은 `pending`(concurrency — 진행 중인 실행 뒤에서 기다림). **확인하지 않은 것**: 색인이 끝난 뒤 첫 실행이 202 로 끝나고 둘째가 `skipped` 로 끝나는지 · 실행 요약의 결과 줄 · 러너에서 `git ls-remote` 가 되는지(다시 요청하는 줄의 `commit` 값으로 보인다) — 색인이 끝나는 자정 무렵 뒤에 로그를 읽는다 |
| 12-12 04:28 | 병합 뒤 스모크: 실행 둘의 로그를 읽음(`gh run view --log`) · 백엔드 로그(읽기만) | 첫 실행 `48784192368`(#40 의 병합): 시도 1 ~ 2 는 `commit a4a4307`(이 실행의 sha) · 시도 3 부터 `ls-remote` 가 준 `f42ac0d` · 409 `sync_in_progress` 를 60초마다 142번(8,843초 = 2시간 27분) 기다린 뒤 **202 → `결과: 성공 — 202`** · 백엔드 `sync ok sha=f42ac0d files=23`(00:06 KST). 둘째 실행 `48784453512`(#39 의 병합 · `concurrency` 로 첫 실행 뒤에 돎): 시도 1 에 200 `skipped: in_progress` → 성공. 예전이라면 둘 다 409 를 받고 성공으로 표시된 채 반영이 빠졌을 자리 |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|
| 12-11 21:10 | T01 | 첫 요청은 이 실행의 커밋(`run_sha`)을 보내고, 다시 요청할 때부터 최신 커밋을 보낸다(명세의 "기본으로 정한 것"에 적은 "다시 요청할 때마다 최신 커밋"의 뜻을 좁힘) | 리뷰가 잘못된 성공의 경로를 짚었고 명세 2절 표의 문구와 맞는 쪽이라 | 없음 |
| 12-11 21:10 | T01 | 비밀값을 가릴 때 JSON 이스케이프 꼴 · URL 인코딩 꼴도 가린다 | 명세의 불변식(어디에도 찍히지 않는다)을 넓게 지키는 쪽 | 없음 |
| 12-11 21:03 | T01 | 워크플로에 `permissions: contents: read` 를 둔다(명세에 없던 것) | 권한을 줄이는 쪽 · `notes-check.yml` 과 같은 꼴 | 없음 |

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| T01 | spec §2 | 202 나 200 을 받으면 성공으로 끝난다 | `request_sync.py:84-87` · 테스트 `test_받아들여지면…` · `test_건너뜀…` · 커밋 `b89a5499` | 닫음 |
| T01 | spec §2 | 409 면 간격 뒤에 다시 요청하고 받아들여지면 성공 | `request_sync.py:88-90,108-109` · `test_색인_중이면…` | 닫음 |
| T01 | spec §2 | 409 가 5시간 반까지 이어지면 실패 | `request_sync.py:103-107` · `test_대기_상한을_넘기면…` 과 경계 둘 | 닫음 |
| T01 | spec §2 | 5xx · 연결 실패 · 시간 초과는 1분 간격으로 다시 요청하고 잇달아 10번이면 실패(사이에 409 · 성공이 끼면 다시 센다) | `request_sync.py:78-81,91-97` · `test_일시_실패…` 다섯 | 닫음 |
| T01 | spec §2 | 409 말고 다른 4xx 는 바로 실패 | `request_sync.py:98-101` · `_NoRedirect` · `test_비밀값이_틀리면…` · `test_실제_요청_리다이렉트…` | 닫음 |
| T01 | spec §2 | 다시 요청할 때마다 그 시점의 main 최신 커밋을 보낸다 · 못 알아내면 이 실행의 커밋 | `request_sync.py:36-45,73` · `test_첫_요청은…` · `test_다시_요청할_때…` · 커밋 `5215d1dd` | 닫음 |
| T01 | spec §2 | 비밀값은 출력 · 요약 · 오류 메시지 어디에도 찍히지 않는다 | `request_sync.py:24-33`(세 꼴 · 가린 뒤 자름) · `SecretTest` 넷 | 닫음 |
| T01 | spec §2 | 시도마다 한 줄 · 끝에 결과 한 줄을 실행 요약에 | `request_sync.py:85-109,155-176` · `test_시도마다…` · 실제 HTTP 테스트의 시각 assert | 닫음 |
| T01 | spec §2 | 워크플로: concurrency(묶음 하나 · 진행 중은 취소하지 않음) · 시간 상한 350분 · 비밀값은 환경 변수로만 · User-Agent 와 HTTP/1.1 은 지금 그대로 | `sync.yml:9-11,17,20-23` · `request_sync.py:17`(UA) · 실제 HTTP 테스트가 HTTP/1.1 확인 | 닫음 |
| T01 | spec §2 | 워크플로: 수동 실행(workflow_dispatch) · 얕은 checkout | `sync.yml:8,19`(checkout 의 기본 깊이 1) | 닫음 |
| T01 | spec §2 | 스크립트는 파이썬 표준 라이브러리만(새 의존성 없음) | `request_sync.py:9-10` 의 import | 닫음 |
| T01 | spec §5 | 테스트는 구현자와 다른 워커가 명세에서 출발해 쓴다 · 고장 내기 | 테스트 워커(구현을 열지 않고) 29 + 반영 6 = 35 · 고장 내기 19 + 7(log 21:03 · 21:30) | 닫음 |
| T01 | spec §5 | 기존 테스트 301 · 검사기 그대로 통과 | 메인이 다시 돌림 301 OK(21:03 · 21:30) · 검사기는 이 변경이 닿지 않음 | 닫음 |
| T01 | spec §5 | 스모크: 병합 뒤 실제 실행의 로그에서 시도 줄과 결과 | log 12-12 04:28 · 실행 `48784192368`(202) · `48784453512`(200 skipped) | 닫음 |
| T01 | spec §5 | 반증: 손으로 다시 돌림 · 잇단 병합 · 비밀값이 빈 경우 | 빈 비밀값 = 테스트 · 손으로 다시 돌림 = `workflow_dispatch` + 첫 요청 `run_sha` · 잇단 병합 = `concurrency`(문서의 문장 — 실제 실행은 병합 뒤 스모크에서) | 닫음 |
| T01 | spec §6 | 리뷰: 듀얼 1패스(codex 가 안 돌면 다른 Opus 워커) + 재점검 1회 | Opus ∥ codex(21:10) → 채택 5 fixed → codex 재점검 "새 지적 없음"(21:32 — 첫 시도는 bwrap 오류 · 재시도에서 돎) | 닫음 |

## 고장 내기 (테스트 코드가 있는 작업 — `playbooks/testing.md` §2. 불변식과 테스트 이름의 짝은 명세 ② 표)

| 불변식 | 테스트 | 고장 낸 곳(file:line · 바꾼 내용) | 실패 메시지 첫 줄 | 되돌린 뒤 통과 |
|--------|--------|-----------------------------------|-------------------|----------------|
| | | | | |

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

- review packet: base `c67fbcf1` / 리뷰한 `b89a5499` / `$OUT`=/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/sync-ci/review / mirror=/tmp/claude-1000/-home-jun-project-deploy-study-note/e79bd2ff-e7e5-490b-8eec-d6558416aba2/scratchpad/sync-ci/mirror (재점검: `b89a5499..5215d1dd`)

| id | task | first_seen_loop | source | 근거(file:line) | repro | impact | need | disposition | status | fixed_in_loop |
|----|------|-----------------|--------|-----------------|-------|--------|------|-------------|--------|---------------|
| F1 | T01 | 1 | opus(R4) | `request_sync.py:33-39,67` | 가짜 `latest` 가 옛 값 · 200 skipped → exit 0(테스트로) | 데이터 | 반드시 필요 | 채택 | fixed | 1 |
| F2 | T01 | 1 | codex(R1) · opus(참고) | `request_sync.py:24-30` | 비밀값 `a\"b` 를 JSON 본문으로 되돌림 → 로그에 이스케이프 꼴(테스트로) | 보안 | 하면 좋다 | 채택 | fixed | 1 |
| F3 | T01 | 1 | opus(R1) | `request_sync.py:106-112` | `build_opener()` 로 바꿔도 전부 통과(고장 내기) | 검증 | 반드시 필요 | 채택 | fixed | 1 |
| F4 | T01 | 1 | opus(R3) | `request_sync.py:24-30` | 자르기를 앞으로 옮겨도 통과 | 검증 | 하면 좋다 | 채택 | fixed | 1 |
| F5 | T01 | 1 | codex(R3) · opus(R2) | `request_sync.py:152-153` · `test_request_sync.py:349` | 시각을 빼도 통과 | 검증 | 하면 좋다 | 채택 | fixed | 1 |
| F6 | T01 | 1 | codex(R2) | `request_sync.py:119` | 느리게 흘리는 가짜 서버(실행하지 않음) | 가용성 | 있으면 좋다 | 후보 | open | |
| F7 | T01 | 1 | opus(R5) | `.github/workflows/notes-check.yml:15-16` | 스크립트를 고장 낸 PR 이 초록 | 검증 | 하면 좋다 | 채택(사용자 21:3x) | fixed | 1 |
| F8 | T01 | 1 | opus(R6) | `workflow/sync/post.md:4` | `grep "Actions: curl"` | 문서 | 하면 좋다 | 채택(사용자 21:3x) | fixed | 1 |

### 후보 (이 작업에서 고치지 않는 지적 — `playbooks/review-triage.md`)

| id | task | 지적 | 멈춘 질문과 근거 | 우선순위(S/A/B) | 목표에 필요 | NEXT |
|----|------|------|------------------|-----------------|-------------|------|
| F6 | T01 | 요청 한 번의 30초 제한이 소켓의 개별 대기에만 걸린다 | 서버가 응답을 아주 느리게 흘릴 때만 · 실행 상한 350분이 끊는다 · 우리 backend 의 응답은 수십 바이트 | B | 아니오 | 예 |
| F7 | T01 | `scripts/sync/tests` 가 어느 CI 에서도 돌지 않는다 | `notes-check.yml` 은 명세 4절의 금지영역 — 사용자에게 병합 때 묻는다 | A | 아니오 | 예 |
| F8 | T01 | 글 저장소 `workflow/sync/post.md:4` 가 옛 동작(curl 한 번)을 적는다 | 명세 4절이 글을 바꾸지 않기로 함 — 사용자에게 병합 때 묻는다 | B | 아니오 | 예 |

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]

## 완료 요약

> 12-13 마감 정리(task `NEXT-정리` — log 의 줄에서 옮김 · 새 사실 없음).

### 무엇이 됐나

- 글 저장소(study-note)의 `sync-wiki` 워크플로가 실패를 드러낸다 — **PR #40 병합**(`a4a43075` · 12-11 21:38). curl 한 번(어떤 응답이든 exit 0) → `scripts/sync/request_sync.py`: 202 · 200 이면 성공 · 409 면 60초 간격으로 5시간 반까지 기다림 · 5xx · 연결 실패는 1분 간격으로 잇달아 10번이면 실패 · 다른 4xx 는 바로 실패 · 첫 요청은 이 실행의 커밋, 다시 요청할 때부터 main 의 최신 커밋 · 비밀값은 어디에도 찍히지 않음 · `concurrency`(진행 중은 취소하지 않음) · 시간 상한 350분.
- 사용자가 넣게 한 작은 것 둘(F7 · F8 — 커밋 `098cf592`): `notes-check.yml` 에서 이 테스트를 돌림 · `workflow/sync/post.md` 의 흐름 그림 두 줄(log 21:40).

### 핵심 diff — before(`a4a43075^1`) / after(`origin/main`) · `.github/workflows/sync.yml` 의 단계

```yaml
# before
      - name: call sync endpoint
        run: |
          curl -sS --http1.1 -A "study-note-sync/1.0" -X POST "https://www.junproject.xyz/api/sync" \
            -H "X-Sync-Secret: ${{ secrets.SYNC_SECRET }}" \
            -H "Content-Type: application/json" \
            -d "{\"commit_sha\": \"${{ github.sha }}\", \"request_id\": \"gh-${GITHUB_RUN_ID}\"}" \
            -w "\nhttp:%{http_code}\n"
# after
concurrency:
  group: sync-wiki
  cancel-in-progress: false
…
    timeout-minutes: 350
…
      - name: call sync endpoint
        env:
          SYNC_SECRET: ${{ secrets.SYNC_SECRET }}
        run: python3 scripts/sync/request_sync.py
```

`scripts/sync/request_sync.py`(after · 84 ~ 90행):

```python
        if status in (200, 202):
            log(f'{head} → 성공')
            log(f'결과: 성공 — {status} (시도 {attempt}번 · 경과 {elapsed:.0f}초)')
            return 0
        if status == 409:
            transient_streak = 0
            interval, kind = BUSY_INTERVAL_SECONDS, '기다림'
```

(글 저장소에서 `git show a4a43075^1:` · `git show origin/main:` 로 읽어 옮김.)

### 확인한 것과 근거

- 테스트 35 통과(구현을 열지 않은 테스트 워커 29 + 반영 6) · 기존 301 통과 · 고장 내기 19 + 7 · 메인이 다시 돌린 고장 내기 둘(log 21:03 · 21:30) · GitHub 러너에서 `Ran 35 tests … OK`(log 21:40).
- 듀얼 1패스(Opus ∥ codex) → 채택 5 · codex 재점검 "새 지적 없음"(log 21:10 · 21:33).
- 병합 뒤 실제 실행: `48784192368` — 409 를 60초마다 142번(2시간 27분) 기다린 뒤 202 · 시도 3 부터 `ls-remote` 의 최신 커밋 · 백엔드 `sync ok` / `48784453512` — `concurrency` 로 뒤에서 돌아 200 `skipped`(log 12-12 04:28).

### 확인하지 않은 것과 알아야 할 위험

- 실제 실행에서 5xx 가 잇달아 10번 나 실패로 끝나는 길 · 다른 4xx 로 바로 실패하는 길은 테스트로만 확인(실제 실행은 409 → 202 · 200 skipped 두 꼴뿐 — log 12-12 04:28).
- 실행 상한 350분 · 대기 상한 5시간 반을 넘는 색인(661파일이 약 220분 — `2026-12-12/indexing-speed/` log 16:45)이 오면 실패로 끝난다(그때는 다시 실행).

### 뺀 것과 다시 더할 조건

- 요청 전체에 걸리는 시간 제한(F6 — 후보): 서버가 응답을 아주 느리게 흘릴 때만 문제 · 실행 상한 350분이 끊는다 — 그런 응답이 관측되면.

### 더 나은 대안

- log 에 적힌 것 없음.

### 이번 변경의 `단순화:` 주석

- log 에 적힌 것 없음(grep 하지 않음).

### 후보

- F6 요청 한 번의 30초 제한이 소켓의 개별 대기에만 걸린다(ledger · 후보 표 — B).

### 남은 열린 줄

- 없음(요구 대조 16줄 모두 `닫음`). 「진행 중 결정」 셋의 사용자 확인 줄은 log 에서 찾지 못했다.
