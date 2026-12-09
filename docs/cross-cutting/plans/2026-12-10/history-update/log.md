# log — 변천사(`history/`) 갱신: 최신 버전까지 · 없는 갈래 · 학습 기능에 잇기

> 명세: `requirement-spec.md`(인터뷰 뒤) · 저장소: 글 저장소(study-note — `history/`) · 필요하면 backend · front(학습 기능에 잇는 부분) · 앞선 작업: `../../2026-12-07/section-study-process/`(절 단위 학습 — 12-10 닫음) · `../../2026-12-06/learning-path/`(학습 경로 — history 는 "다 읽음" 단추와 설정에 적은 차례)

## 타임라인

| 시각 | 사건 | 결과/결정 |
|------|------|----------|
| 12-08 19:17 | 사용자의 요청(선택 질문의 답으로 남은 것 — 원문의 발화는 대화 기록에서 찾지 못함): 메인의 물음 "'스터디 노트의 히스토리 업데이트'는 무엇을 뜻하시나요? 글 저장소의 history/ (database·java·js·network·python·rust·spring·web, 83편)는 11-18이 마지막 갱신입니다." → 답 "최신 버전까지 내용을 더한다, 없는 갈래를 더한다, 학습 기능에 잇는다" · 차례 = "단계 학습 끝낸 뒤 차례로" | 세 가지: ① 최신 버전까지의 내용 ② 아직 없는 갈래 ③ 퀴즈 · 단계 학습 같은 학습 기능에 잇기 |
| 12-10 05:4x | 절 단위 학습 작업을 닫음 → 사용자: "올려도 돼, 순서대로 진행하자" → 이 작업 폴더를 연다 | 사전 탐색(글의 구조 · 갈래마다 마지막 버전 · 학습 기능과의 접점) 뒤 인터뷰 → 명세 |
| 12-10 05:47 | 사전 탐색 회수(explorer — 읽기만 · Bash 가 없어 backend · front 의 origin/main 과 git 날짜는 못 읽음 → 메인이 보충) | **글**: 8갈래 83편(+ 갈래 README 8) · 모든 편이 `<폴더>/post.md` 한 파일 · `metadata.md` · front matter 없음 · 번호가 있는 갈래 여섯(database · js · network · python · rust · web — `01` ~ `06` + `99`) · 없는 갈래 둘(java 28편 `jdk-1.0` ~ `java-26` · spring 13편) · 길이 138 ~ 994줄(가운데값 약 350) · 절의 구조는 편마다 다름(고정은 "한눈에" · "용어 풀이" · 출처) · **`99-그-뒤` 가 갈래마다 한 편 — 기준일 2026-09-20 의 스냅샷**(문장마다 1차 출처 · 출처 180건) · 본문이 멈춘 곳: java 26(2026-03) · spring Boot 4.0.1(2025-12) · python 3.13 · rust 1.85 · js ES2023 · network 2022-06 · web 2023 · 갱신의 출발점은 각 편의 「출처」 절(`history/README.md:45`). 메인의 보충: 갈래 여덟의 마지막 커밋이 모두 2026-11-18 · 원본 저장소 `~/project/*-history` 는 일곱(database · java · js · network · python · rust · web — spring 의 원본은 없음) · 운영 backend 의 퀴즈 주제 판정 = `(cs|playground)(/[A-Za-z0-9][A-Za-z0-9._-]{0,99}){1,4}`(`QuizService.kt:191` — history 와 한글 폴더 이름은 받지 않음) · 단계 학습의 주제 판정은 퀴즈의 것을 그대로 씀(`StudyService.kt:242`) · front 의 퀴즈 화면은 `cs/` · `playground/` 만(`csTopic.ts`). **학습 기능의 지금**: history 는 학습 경로에 `reading` 주제로 들어 있고 "다 읽음" 단추(`reading_mark` 표)뿐 — 차례는 backend 의 `learning-paths.json` 에 적음(java · spring 은 `orders` 에 직접 · 새 편을 더하면 설정도 고쳐야 함). **없는 갈래의 실마리**: `languages/` 에는 있고 history 에 없는 것 = go · kotlin · ts · c · cpp · csharp · sql · `cs/` 의 os · security · distributed · 컨테이너. 검사기 · CI 는 `history/` 를 보지 않음 · 갈래 README 의 링크가 평면 `.md` 꼴(실제는 `<이름>/post.md` — 사이트에서 어떻게 풀리는지 미확인). 확인하지 못한 것: 2026-09-20 뒤의 실제 릴리스(외부 조회 전) |

## 진행 중 결정 (합의 뒤 기록하고 진행한 것 — 마감 때 사용자 확인)

| 시각 | task | 결정 | 왜 묻지 않았나 | 뒤 task가 기대나 |
|------|------|------|----------------|------------------|

## 요구 대조

<!-- req-check:v1 -->
| task | 원문 위치 | 요구 | 만든 곳 / 넘긴 곳 | 상태 |
|---|---|---|---|---|

## 고장 내기

## 리뷰 ledger

## 생략한 검증

## 완료 요약
