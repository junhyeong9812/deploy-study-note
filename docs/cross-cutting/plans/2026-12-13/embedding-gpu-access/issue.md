# 이슈 — 임베딩 컨테이너 안의 새 프로세스가 GPU 를 잡지 못한다

> 처음 읽는 사람을 위한 한 줄: 운영의 임베딩 서버(글을 벡터로 바꾸는 컨테이너 — 검색과 색인이 쓴다)는 GPU 로 잘 돌고 있는데, **같은 컨테이너 안에서 새로 시작한 프로세스는 GPU 를 못 본다.** 지금은 아무 일도 없지만, 그 서버 프로세스가 한 번 죽어 다시 뜨면 임베딩이 통째로 죽는 상태다.

## 1. 증상 — 본 것 그대로

### 1-1. 처음 눈에 띈 자리(12-12 16:50 — 색인이 왜 느린지 조사하다가)

색인이 느린 까닭으로 "임베딩이 GPU 를 잃고 CPU 로 돌고 있다"는 가설이 나왔다. 확인하려고 컨테이너 안에서 파이썬을 새로 띄워 물었다.

```
$ docker exec backend-embedding python -c "import torch; print('torch', torch.__version__, 'cuda_available', torch.cuda.is_available(), 'count', torch.cuda.device_count())"
  warnings.warn("Can't initialize NVML")
torch 2.3.1 cuda_available False count 0
no gpu in container
```

GPU 가 없다고 나온다. 그런데 호스트에서 보면 GPU 메모리를 쥔 프로세스가 있다.

```
$ nvidia-smi --query-gpu=name,utilization.gpu,memory.used,memory.total --format=csv,noheader
NVIDIA GeForce GTX 1660 SUPER, 0 %, 4903 MiB, 6144 MiB
$ nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader
3071982, /opt/conda/bin/python, 4900 MiB
```

그 프로세스(pid 3071982)가 누구의 것인지 cgroup 으로 따라가 보니 바로 그 임베딩 컨테이너의 서버였다.

```
$ ps -o pid,etimes,pcpu,rss,args -p 3071982
    PID ELAPSED %CPU   RSS COMMAND
3071982 9498114  4.0 312128 /opt/conda/bin/python /opt/conda/bin/uvicorn app:app --host <주소> --port 8080
```

`ELAPSED 9498114` 초 = 약 110일. 8월 24일에 뜬 뒤 한 번도 다시 시작하지 않은 프로세스다.

### 1-2. 가설은 틀렸다 — 서버 프로세스는 GPU 로 돌고 있다

임베딩 서버에 시험 요청 넷을 보내며 GPU 사용률을 1초마다 찍었다.

```
짧은 글 1개 (1, 0.09)
짧은 글 16개 (16, 1.56)
긴 글(약 3000자) 1개 (1, 1.32)
긴 글(약 3000자) 16개 (16, 18.86)
== GPU 표본(초마다 util%, mem MiB)
0, 4903 34, 4903 100, 4903 96, 4903 98, 4903 100, 4903 … 100, 4903 36, 4903 0, 4903
```

요청이 도는 동안 GPU 사용률이 100% 다. 그러니 상태는 이렇다.

```
            임베딩 컨테이너(backend-embedding)
  ┌──────────────────────────────────────────────────────┐
  │  uvicorn 서버 프로세스(110일째)   ── GPU 를 쓴다  ✔  │
  │  지금 새로 띄운 프로세스          ── GPU 를 못 본다 ✘ │
  └──────────────────────────────────────────────────────┘
```

### 1-3. 컨테이너 안의 다른 증거(12-12 19:08)

```
$ docker exec backend-embedding sh -c "ls -l /dev/nvidia*; nvidia-smi | head -4"
crw-rw-rw- 1 root root 234,   0 Jul 31 07:12 /dev/nvidia-uvm
crw-rw-rw- 1 root root 234,   1 Jul 31 07:12 /dev/nvidia-uvm-tools
crw-rw-rw- 1 root root 195,   0 Jul 31 07:12 /dev/nvidia0
crw-rw-rw- 1 root root 195, 255 Jul 31 07:12 /dev/nvidiactl
Failed to initialize NVML: Unknown Error
```

장치 파일(`/dev/nvidia0` 따위)은 컨테이너 안에 **있다.** 그런데 그 파일을 열어 쓰려는 `nvidia-smi` 는 실패한다. "파일은 보이는데 열 수 없다" — 권한 쪽의 문제라는 신호다.

## 2. 진단 — 무엇을 어떤 차례로 봤나

```
① 서버의 꼴을 본다 ─▶ ② 알려진 문제인지 공식 문서에서 찾는다 ─▶ ③ 문서가 말한 원인이
   (버전 · 드라이버)       (NVIDIA Container Toolkit 문제 해결)        이 서버에서 실제로 보이는가
                                                                              │
        ⑤ 고치는 길이 이 서버에서 듣는지 ◀── ④ 무엇이 그것을 일으켰나 ◀──────┘
           시험 컨테이너 둘로 견준다            (패키지 설치 이력)
```

### ① 서버의 꼴

```
cgroup=systemd v2   도커 29.1.3   runc version 1.3.4
NVIDIA Container Toolkit CLI version 1.19.1   드라이버 535.309.01
Ubuntu 24.04.3 LTS   부팅 2026-07-31 07:12:02
컨테이너 시작 2026-08-24T09:26:30Z   restart=unless-stopped   runtime=runc
devices=null reqs=[{"Driver":"nvidia","Count":-1,"DeviceIDs":null,"Capabilities":[["gpu"]],"Options":null}]
```

낯선 낱말 풀이:
- **cgroup**: 리눅스가 프로세스 묶음마다 쓸 수 있는 자원 · 장치를 정해 두는 장치. 컨테이너 하나가 cgroup 하나다. "이 묶음은 어느 장치 파일을 열어도 되는가"도 여기서 정한다.
- **systemd 드라이버**: 도커가 그 cgroup 을 직접 만지지 않고 systemd(리눅스의 서비스 관리자)에게 맡기는 방식. 컨테이너마다 `docker-<id>.scope` 라는 systemd 단위가 생긴다.
- **`reqs=[{"Driver":"nvidia",…}]`**: compose 파일의 `deploy.resources.reservations.devices` 가 만든 "GPU 를 달라"는 요청. `devices=null` 은 장치 파일을 하나하나 이름으로 요청하지는 않았다는 뜻이다 — 이것이 뒤에서 열쇠가 된다.

### ② 공식 문서

NVIDIA Container Toolkit 의 문제 해결 문서에 같은 제목의 절이 있다 — "Containers losing access to GPUs with error: Failed to initialize NVML: Unknown Error"(https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/troubleshooting.html — 12-13 에 읽음). 문서가 말하는 것:

- 원인: GPU 를 컨테이너에 붙이는 일을 runc(컨테이너를 실제로 만드는 낮은 층의 프로그램)가 아니라 NVIDIA 의 훅(끼어드는 작은 프로그램)이 한다. 훅은 **runc 모르게** 컨테이너의 cgroup 에 "NVIDIA 장치를 열어도 된다"를 더한다.
- 방아쇠: cgroup 을 systemd 가 관리하는 시스템에서는 `systemctl daemon-reload`(systemd 가 설정을 다시 읽는 명령) 한 번이면 컨테이너의 cgroup 이 다시 써지고, 그때 **runc 가 아는 장치만** 남는다. 훅이 몰래 더한 NVIDIA 장치는 빠진다.
- 되살리기: "You need to delete the container after the issue occurs. When it is restarted … it regains access to the GPU." — 컨테이너를 지우고 다시 만들어야 한다.
- 막는 길 셋: (가) 도커의 cgroup 드라이버를 cgroupfs 로 바꾼다 (나) 컨테이너를 띄울 때 GPU 의 장치 파일을 **이름으로 요청**한다(`--device`) (다) CDI(장치를 컨테이너 설정에 적어 넣는 표준)로 붙인다.

### ③ 이 서버에서 실제로 보이는가 — 보인다

컨테이너의 systemd 단위가 지금 허용하는 장치 목록을 읽었다.

```
$ systemctl show docker-<컨테이너 id>.scope -p DevicePolicy -p DeviceAllow
DevicePolicy=strict
DeviceAllow=block-* m
DeviceAllow=char-* m
DeviceAllow=/dev/char/1:3 rwm
DeviceAllow=/dev/char/1:5 rwm
DeviceAllow=/dev/char/1:7 rwm
DeviceAllow=/dev/char/1:8 rwm
DeviceAllow=/dev/char/1:9 rwm
DeviceAllow=/dev/char/5:0 rwm
DeviceAllow=/dev/char/5:1 rwm
DeviceAllow=/dev/char/5:2 rwm
DeviceAllow=/dev/char/10:200 rwm
DeviceAllow=char-136 rwm
```

읽는 법: `DevicePolicy=strict` = "목록에 있는 장치만 열 수 있다". 목록의 `1:3` · `5:0` 같은 수는 장치 번호(주 번호:부 번호)다. NVIDIA 의 장치는 주 번호 **195**(`/dev/nvidia0` = 195:0 · `/dev/nvidiactl` = 195:255)와 **234**(`/dev/nvidia-uvm`)인데 — **목록에 195 도 234 도 없다.** 문서가 말한 그대로, 훅이 더했던 허용이 지워진 상태다.

이미 떠 있던 서버 프로세스가 멀쩡한 까닭도 이것으로 풀린다. 장치를 "열 때" 허용을 검사하므로, **이미 열어 둔** 프로세스는 계속 쓰고 **새로 여는** 프로세스만 막힌다.

```
8-24  컨테이너 시작 ── 훅이 cgroup 에 "195 · 234 허용"을 더함 ── 서버가 GPU 장치를 엶 ✔
 …    (어느 날) systemd 가 설정을 다시 읽음 ── cgroup 이 runc 가 아는 목록으로 다시 써짐
                                              ── "195 · 234 허용"이 사라짐
 지금  서버 프로세스: 이미 열어 둔 장치를 계속 씀 ✔      새 프로세스: 열려다 거절 ✘
```

### ④ 무엇이 일으켰나

`systemctl daemon-reload` 는 사람이 치지 않아도 패키지를 설치 · 갱신할 때 따라 돈다. 이 서버의 패키지 작업 이력(컨테이너가 뜬 8-24 이후 — 날짜별 횟수):

```
      2 2026-11-18      1 2026-11-19      1 2026-11-20      8 2026-11-25
      2 2026-11-26      8 2026-11-27      1 2026-12-01     10 2026-12-02
      7 2026-12-04      6 2026-12-08     13 2026-12-10      4 2026-12-12
$ systemctl is-enabled unattended-upgrades
enabled
```

11-18 부터 거의 며칠마다 패키지 작업이 있었고, 자동 갱신(`unattended-upgrades`)도 켜져 있다. **어느 날의 어느 작업이 처음 허용을 지웠는지는 특정하지 못했다**(systemd 의 기록 넉 달 치를 훑는 조회가 2분 넘게 끝나지 않아 그만뒀다). 원인의 종류는 확인됐고 날짜는 모른다.

### ⑤ 고치는 길이 듣는가 — 시험 컨테이너 둘

같은 이미지로 5분짜리 컨테이너 둘을 띄웠다. 하나는 지금의 방식(GPU 요청만), 하나는 장치 파일을 이름으로도 요청했다. 모델은 올리지 않았다(운영의 GPU 메모리를 건드리지 않으려고).

```
$ docker run -d --rm --name gpuprobe-plain   --gpus all --entrypoint sleep embedding-embedding:latest 300
$ docker run -d --rm --name gpuprobe-devices --gpus all \
    --device /dev/nvidia0 --device /dev/nvidiactl --device /dev/nvidia-uvm --device /dev/nvidia-uvm-tools \
    --entrypoint sleep embedding-embedding:latest 300

-- gpuprobe-plain: nvidia-smi
NVIDIA GeForce GTX 1660 SUPER
-- gpuprobe-plain: torch
True
-- gpuprobe-plain: scope 의 nvidia 장치 허용
(없음)
-- gpuprobe-devices: nvidia-smi
NVIDIA GeForce GTX 1660 SUPER
-- gpuprobe-devices: torch
True
-- gpuprobe-devices: scope 의 nvidia 장치 허용
DeviceAllow=/dev/char/234:1 rwm DeviceAllow=/dev/char/234:0 rwm DeviceAllow=/dev/char/195:255 rwm DeviceAllow=/dev/char/195:0 rwm
```

두 가지가 드러난다.

1. **새로 만든 컨테이너는 둘 다 GPU 를 잡는다** — 운영 컨테이너도 다시 만들면 되살아난다(문서의 말과 같다).
2. **지금 방식의 컨테이너는 갓 만든 때에도 systemd 의 목록에 NVIDIA 장치가 없다.** 지금은 훅이 몰래 더해 둔 허용으로 돌고 있을 뿐이라, 다음 `daemon-reload` 에 또 잃는다. 장치를 이름으로 요청한 컨테이너는 목록에 195 · 234 가 **들어 있다** — systemd 가 cgroup 을 다시 써도 남는다.

시험 컨테이너 둘은 지웠다(남은 것 0). 이 서버에서는 암호 없이 `sudo` 를 쓸 수 없어 `systemctl daemon-reload` 를 직접 쳐서 "잃는 순간"을 재현하지는 않았다 — 목록에 들어 있는지로 판단했다.

## 3. 원인 — 한 문단

GPU 를 `deploy.resources.reservations.devices`(= `--gpus all`)로만 요청하면, NVIDIA 의 훅이 runc 를 거치지 않고 컨테이너 cgroup 에 장치 허용을 더한다. 이 서버는 cgroup 을 systemd 가 관리하므로, 패키지 설치 · 자동 갱신이 부르는 `systemctl daemon-reload` 때 컨테이너의 장치 허용 목록이 runc 가 아는 것만으로 다시 써지고 NVIDIA 장치(195 · 234)가 빠진다. 이미 장치를 열어 둔 프로세스는 계속 돌고 새 프로세스만 `Failed to initialize NVML: Unknown Error` 로 막힌다.

## 4. 지금 무엇이 위험한가

| 일어나는 일 | 결과 |
|---|---|
| 서버 프로세스가 죽음(메모리 부족 · 예외) → 컨테이너의 `restart: unless-stopped` 가 **같은 컨테이너 안에서** 다시 띄움 | 새 프로세스는 GPU 를 못 잡는다 → 임베딩이 죽는다 → 검색은 글자 맞춤만으로 물러나고 색인은 실패한다 |
| 호스트를 다시 부팅 | 컨테이너가 새 cgroup 으로 다시 뜬다 — 이때는 살아난다(7-31 의 일은 다른 까닭이었다) |
| 컨테이너를 지우고 다시 만듦 | 살아난다 — 그러나 지금 방식 그대로면 다음 `daemon-reload` 에 또 같은 상태가 된다 |

헬스 체크는 이것을 잡지 못한다: `/health/deep` 은 살아 있는 서버 프로세스에게 추론을 시켜 보는 것이라, 그 프로세스가 도는 한 `healthy` 다.

## 5. 고치는 길 — 고른 것과 고르지 않은 것

문서의 세 길을 이 서버에 놓고 견줬다.

| 길 | 무엇을 바꾸나 | 대가 | 판단 |
|---|---|---|---|
| (가) 도커의 cgroup 드라이버를 cgroupfs 로 | `/etc/docker/daemon.json` + 도커 다시 시작 | 이 서버의 **모든 컨테이너**(백엔드 · 검색 엔진 · 관측 · DB)가 한꺼번에 내려갔다 올라온다 · `sudo` 가 필요하다 · systemd 가 cgroup 을 맡는 우분투의 기본에서 벗어난다 | 고르지 않음 — 닿는 범위가 너무 넓다 |
| (나) **장치 파일을 이름으로 요청** | 백엔드 저장소의 `docker-compose.yml` 에서 임베딩 서비스에 `devices:` 네 줄 | 임베딩 컨테이너 하나만 다시 만든다(모델을 다시 올리는 몇 분 동안 검색이 글자 맞춤으로 물러난다) | **고름** — 시험 컨테이너로 이 서버에서 듣는 것을 확인(⑤) |
| (다) CDI 로 붙임 | compose 의 장치 요청을 CDI 꼴로 | 이 서버에 CDI 명세(`/var/run/cdi/nvidia.yaml`)는 있다 · 그러나 compose 에서의 문법과 이 도커 판에서의 동작을 확인하지 않았다 | 고르지 않음 — (나)로 충분하고 확인된 길이 있다 |

(나)의 변경(기존 ↔ 변경):

```
기존                                        변경
embedding:                                  embedding:
  image: embedding-embedding:latest           image: embedding-embedding:latest
  container_name: backend-embedding           container_name: backend-embedding
  expose:                                     expose:
    - "8080"                                    - "8080"
                                              devices:                      ← 더함
                                                - /dev/nvidia0
                                                - /dev/nvidiactl
                                                - /dev/nvidia-uvm
                                                - /dev/nvidia-uvm-tools
  deploy:                                     deploy:                       ← 그대로(라이브러리를
    resources:                                  resources:                    넣어 주는 것은 여전히
      reservations:                               reservations:               이 요청이다)
        devices:                                    devices:
          - driver: nvidia                            - driver: nvidia
            count: all                                  count: all
            capabilities: [gpu]                         capabilities: [gpu]
```

## 6. 고친 뒤 확인할 것

1. 컨테이너를 다시 만든 뒤 `healthy` · 컨테이너 안의 **새 프로세스**에서 `nvidia-smi` 와 `torch.cuda.is_available()` 이 된다.
2. `systemctl show docker-<id>.scope -p DeviceAllow` 에 195:0 · 195:255 · 234:0 · 234:1 이 있다.
3. 임베딩 요청이 GPU 로 돈다(시험 요청의 시간이 고치기 전과 같다 — 긴 글 1개 약 1.3초) · 검색이 벡터를 쓴다(`dense=true`).
4. 다음 패키지 작업(자동 갱신)이 지나간 뒤에도 1번이 그대로다 — 며칠 뒤 다시 본다.

## 7. 배경 — 일반 원칙

- **"파일이 보인다"와 "열 수 있다"는 다르다.** 컨테이너 안에 장치 파일이 있어도 cgroup 의 장치 허용 목록에 없으면 열 수 없다. `ls` 로는 정상으로 보인다.
- **몰래 더한 설정은 주인이 다시 쓸 때 사라진다.** cgroup 의 주인(systemd)이 모르는 채로 다른 프로그램(훅)이 더한 허용은, 주인이 상태를 다시 맞출 때 지워진다. 주인이 아는 자리(컨테이너 설정)에 적어야 남는다.
- **살아 있는 프로세스를 통한 헬스 체크는 "다시 떴을 때도 되는가"를 말해 주지 않는다.** 오래 뜬 프로세스가 쥐고 있는 자원(열어 둔 장치 · 연결)은 환경이 바뀌어도 한동안 남는다.
