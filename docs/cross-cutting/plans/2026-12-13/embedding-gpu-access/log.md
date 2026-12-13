# log — 임베딩 컨테이너의 GPU 접근 (embedding-gpu-access)

> 사용자(12-13): "임베팅 컨테이너 문제는 수정해보자. 이슈로 정리하고 해당 문제를 해결하고". 12-12 의 색인 속도 조사에서 드러난 것: 운영 임베딩 컨테이너(`backend-embedding` — `.158`) 안에서 새로 띄운 프로세스가 GPU 를 잡지 못한다.

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-12 16:50 | (색인 속도 조사 중) 컨테이너 안에서 새 파이썬을 띄워 `torch.cuda.is_available()` 을 봄 | `False` · `Can't initialize NVML` — 그런데 3개월째 떠 있는 서버 프로세스는 GPU 메모리 4.9GB 를 쥐고 추론에 GPU 를 100% 쓴다(시험 요청으로 확인) |
| 12-12 19:08 | 읽기만으로 서버를 봄 | Ubuntu 24.04 · 도커 29.1.3 · cgroup v2 + systemd 드라이버 · NVIDIA Container Toolkit 1.19.1 · 드라이버 535 · 부팅 7-31 07:12 · 컨테이너 시작 8-24 · 컨테이너 안 `/dev/nvidia*` 는 있는데 `nvidia-smi` 가 `Failed to initialize NVML: Unknown Error` · 호스트의 `nvidia-smi` 는 정상 |
| 12-13 14:01 | 사용자: "임베팅 컨테이너 문제는 수정해보자. 이슈로 정리하고 해당 문제를 해결하고" → 작업 폴더를 엶 → NVIDIA 의 문제 해결 문서를 읽음(web) → 서버를 읽기만으로 조사 → 5분짜리 시험 컨테이너 둘(같은 이미지 · 모델은 올리지 않음 · 끝나고 지움)로 고치는 길을 견줌 → `issue.md`(원문 출력 포함) · 명세 작성 → 사용자에게 합의와 서버 조작의 확인을 구함 | **원인 확인**: 컨테이너의 systemd 단위(`docker-<id>.scope`)의 `DeviceAllow` 에 NVIDIA 장치(주 번호 195 · 234)가 없다(`DevicePolicy=strict`) — 문서가 말한 그대로: GPU 를 `--gpus`(compose 의 `reservations.devices`)로만 요청하면 훅이 runc 모르게 cgroup 에 허용을 더하고, systemd 가 cgroup 을 관리하는 서버에서는 `systemctl daemon-reload` 때 그 허용이 지워진다 · 이미 장치를 연 프로세스는 계속 쓰고 새 프로세스만 실패. 방아쇠의 종류: 패키지 작업(8-24 이후 11-18 부터 12일 · `unattended-upgrades` 켜짐) — **처음 잃은 날은 특정하지 못함**(저널 넉 달을 훑는 조회가 2분 넘게 끝나지 않아 그만둠 — 그 조회의 `journalctl` 프로세스 하나가 서버에 아직 돌고 있을 수 있다: 읽기만 하는 것이라 두고 끝났는지 뒤에 본다). **시험**: 지금 방식(`--gpus all`)의 새 컨테이너도 갓 만든 때에는 GPU 를 잡지만 `DeviceAllow` 에 NVIDIA 장치가 없다(다음 reload 에 또 잃는다) · `--device` 넷을 더한 컨테이너는 `DeviceAllow` 에 195:0 · 195:255 · 234:0 · 234:1 이 있다. **고르는 길**: compose 에 `devices:` 넷(임베딩 컨테이너 하나만 다시 만듦) — cgroupfs 드라이버(서버의 모든 컨테이너가 내려갔다 올라옴 · `sudo`)와 CDI(compose 에서의 동작 미확인)는 고르지 않음. 이 서버에서 암호 없는 `sudo` 는 안 된다 → reload 를 직접 쳐 재현하지 못함(목록으로 판단). 서버의 백엔드 폴더는 배포가 `main` 에 맞춰 두는 체크아웃(`40d353d`) · compose 가 임베딩을 관리(`embedding backend-embedding Up 3 months`) |
| 12-13 15:28 | 사용자의 답: "이대로 진행"(PR → 병합 · 배포 → 임베딩 컨테이너 재생성 → 확인 · 리뷰는 메인의 diff 확인과 시험 결과로 갈음) → `set-state` · GitHub 이슈 **backend #71** → 구현 워커(Opus · compose 8줄 + README 3줄 · `docker compose config` 통과) → 메인이 diff 를 읽음 → 커밋 `7fa207c` → push 전 검사(파일 2 · 걸린 것 0) → **backend PR #72** → 병합 직전 재확인(색인 없음 · 사이트 200 · head = worktree HEAD) → 병합(`851e58c` · 15:20 배포 success — 백엔드 앱만 다시 뜸 · 임베딩은 그대로) → 서버의 compose 파일에 `/dev/nvidia` 4줄 확인 → **`docker compose up -d --force-recreate --no-deps embedding`**(15:21:02 ~ 15:27:24 KST — 6분 22초 뒤 `healthy`) → 확인 | 시작 시각이 바뀐 컨테이너는 `backend-embedding` 하나(8-24 → 12-13) · 재시작 0. **새 프로세스**: `nvidia-smi` 가 GPU 를 보임 · `torch.cuda.is_available()=True`. **`DeviceAllow`**: `/dev/char/234:1 · 234:0 · 195:255 · 195:0 rwm`. 임베딩 시험 요청: 짧은 글 1개 0.09초 · 16개 1.57초 · 긴 글 1개 1.32초 · 16개 18.77초(고치기 전 0.09 · 1.56 · 1.32 · 18.86 과 같음) · 그동안 GPU 100%. 검색 `dense_used=True` · 의존 헬스 넷 모두 UP. GPU 메모리 4,903MiB → 1,579MiB(오래 뜬 프로세스가 쥐고 있던 것이 풀림). 조사 중 메인이 띄운 `journalctl`(넉 달 치 훑기)이 서버에 남아 PID 로 종료함(부모 셸 포함 · 남은 수 0). **남은 것**: 자동 갱신이 지나간 뒤 새 프로세스의 GPU 를 다시 봄(가정 1 의 실증) |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인, `playbooks/task-units.md` §4)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조 (log에 표 하나 — task는 첫 칸으로 가른다 · core §4)

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|
| GPU-01 | spec | 이슈로 정리(증상 · 진단 · 원인 · 고치는 길 — 원문 출력) | 이 폴더 `issue.md` | 닫음 |
| GPU-01 | spec | compose 의 임베딩 서비스에 장치 넷을 이름으로 요청 · GPU 요청은 그대로 | backend `docker-compose.yml:229-236` · `7fa207c` · PR #72(`851e58c`) | 닫음 |
| GPU-01 | spec | 서버에서 임베딩 컨테이너를 다시 만듦(색인이 돌지 않을 때 · 다른 컨테이너는 그대로) | log 12-13 15:28(15:21 ~ 15:27 · 바뀐 것은 임베딩 하나) | 닫음 |
| GPU-01 | spec | 확인: `DeviceAllow` 에 195 · 234 · 새 프로세스의 GPU · 임베딩 시간 · 검색 `dense=true` · `healthy` | log 12-13 15:28 | 닫음 |
| GPU-01 | spec | 며칠 뒤(자동 갱신이 지나간 뒤) 새 프로세스의 GPU 접근을 다시 봄 | | 열림 |

## 리뷰 ledger (中↑ — 듀얼 리뷰가 돈 작업 필수)

## 생략한 검증 (긴급 경로 빚 — DEBT=1인 동안 정본)

- [ ]
