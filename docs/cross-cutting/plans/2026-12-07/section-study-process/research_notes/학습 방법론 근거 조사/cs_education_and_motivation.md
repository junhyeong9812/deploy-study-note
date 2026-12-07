# CS 교육 방법과 자기 진도 학습의 동기·지속 — 근거 조사 노트

조사일 2026-12-07. 대상 맥락: 성인 1인이 교사·동료 없이 OS·네트워크·DB·분산 시스템 개념을 공부하는 사이트(요약 글 + 서술형 퀴즈 + 1→3→7일 복습 + "밀린 복습을 끝내야 새 절이 열린다(하루 상한 있음)" + "예측 단계는 건너뛸 수 없다" 규칙 계획).

**검증 표시 (모든 항목에 붙였다)**

- `[열람]` — 원문(PDF 본문 또는 해당 페이지)을 이번 조사에서 직접 열어 읽고 수치를 확인했다.
- `[검색 요약]` — 검색 결과에 나온 초록·발췌만 보았다. 원문 본문은 열지 못했다(수치는 초록 수준).
- `[미확인]` — 이번 조사에서 출처를 열지 못했다. 조사자의 기억에 따른 서지·수치이므로 인용 전에 원문 확인이 필요하다.

열지 못한 주요 원문(시도했으나 실패): Kulik, Kulik & Bangert-Drowns 1990(본문 PDF 추출 실패), Kizilcec et al. 2020 PNAS(PMC 봇 차단·PNAS 403), Sailer & Homner 2020 · Huang et al. 2020(Springer 인증 리다이렉트), Tullis & Goldstone 2020(다운로드 실패).

---

## 1. 근거가 있는 CS 교육 방법 — 혼자서 할 수 있는 것은 무엇인가

### Takeaway
입문 프로그래밍 영역에서는 Parsons problems(학습 이득·풀이 속도), 코드 tracing/예측, subgoal labels, PRIMM의 Predict 단계에 대해 실험·준실험 근거가 있고, 이들은 대부분 동료 없이도 수행할 수 있는 개인 과제다. Peer Instruction은 "토론"에서 오는 이득이 실증되어 있어 혼자서는 그 부분을 재현할 수 없고, "먼저 답을 정한다"는 단계만의 효과를 분리한 근거는 이번 조사에서 찾지 못했다.

### Cited Findings

**Parsons problems**
- Ericson, Denny, Prather, Duran, Hellas, Leinonen, Miller, Morrison, Pearce & Rodger (2022), "Parsons Problems and Beyond: Systematic Literature Review and Empirical Study Designs", ITiCSE-WGR 2022, pp. 191–234. 연구 유형: 체계적 문헌 리뷰(메타분석 아님 — 통합 효과 크기 없음). 1,000편 넘는 글을 검토했고 최종 분석 대상은 141편이다. `[열람]` — [Aalto 저장소 PDF](https://acris.aalto.fi/ws/portalfiles/portal/131069230/Parsons_Problems_and_Beyond_-_Systematic_Literature_Review_and_Empirical_Study_Designs_.pdf) / [DOI](https://doi.org/10.1145/3571785.3574127)
- 같은 리뷰 4.4.1절: 학습 이득(learning gains) 근거를 제시한 논문은 22편. 기본형·faded·adaptive·distractor 포함형 모두에서 학습 이득이 보고되었고 리뷰는 이 범주의 근거를 "high quality"로 평가했다. 단 여러 편은 Parsons를 다른 연습과 섞어 써서 Parsons만의 기여를 분리하지 못했다. `[열람]` — [같은 PDF](https://acris.aalto.fi/ws/portalfiles/portal/131069230/Parsons_Problems_and_Beyond_-_Systematic_Literature_Review_and_Empirical_Study_Designs_.pdf)
- 같은 리뷰 4.4.5절: 속도 근거 11편. Parsons 풀이가 튜토리얼 완료, 오류 있는 코드 고치기, 코드 직접 쓰기, 블록 조립보다 유의하게 빨랐다. 예외: Haynes & Ericson은 해답이 학생들의 흔한 풀이와 다르면 직접 쓰기보다 빠르지 않다고 보고했다. `[열람]` — [같은 PDF](https://acris.aalto.fi/ws/portalfiles/portal/131069230/Parsons_Problems_and_Beyond_-_Systematic_Literature_Review_and_Empirical_Study_Designs_.pdf)
- 같은 리뷰 5.1절: 연구 대부분이 대학 CS1·CS2의 기초 개념(반복·조건·변수·배열·함수)에 몰려 있고 고급 과목·고급 주제에서의 사용은 드물다 — 저자들이 명시한 연구 공백이다. 참가자 수 중앙값은 약 102명. `[열람]` — [같은 PDF](https://acris.aalto.fi/ws/portalfiles/portal/131069230/Parsons_Problems_and_Beyond_-_Systematic_Literature_Review_and_Empirical_Study_Designs_.pdf)
- 후속 ITiCSE 2023 working group(Ericson et al.)이 다기관 연구를 수행했고, swap 같은 흔한 알고리즘 학습에 도움이 되며 distractor가 흔한 오류를 알아보고 고치는 데 도움이 된다는 결과를 보고했다. 연구 유형: 다기관 실험. `[검색 요약]` — [Duke Scholars 레코드](https://scholars.duke.edu/publication/1616038)

**Code tracing · "출력 예측" · 설명 → 작성의 위계**
- Lister et al. (2004), "A multi-national study of reading and tracing skills in novice programmers", ITiCSE working group report, SIGCSE Bulletin 36(4), pp. 119–150. 7개국 학생에게 짧은 코드의 출력 예측과 tracing을 시켰고 다수가 기대에 크게 못 미쳤다. 연구 유형: 다국가 기술(記述) 연구(개입 없음). `[검색 요약]` — [보고서 PDF](https://www.cs.auckland.ac.nz/~j-hamer/ITiCSE04-wg.pdf)
- Lopez, Whalley, Robbins & Lister (2008), "Relationships between reading, tracing and writing skills in introductory programming", ICER'08. 학기말 시험 응답의 회귀 분석: tracing 점수 단독은 작성(writing) 점수 분산의 15%, 설명(explaining) 단독은 7%, 둘을 합치면 46%를 설명했다. 연구 유형: 상관 연구(단일 시험) — 인과가 아니다. 위계 해석(tracing → explaining → writing)은 "널리 쓰이지만 보편적으로 받아들여지지는 않는다"는 평가가 있고 Fowler 등의 재현 연구가 있다. `[검색 요약]` — [UTS 저장소(검색 결과에 나온 링크, 열어 확인하지 못함)](https://opus.lib.uts.edu.au/bitstream/10453/10806/1/2008001530.pdf)

**PRIMM**
- Sentance, Waite & Kallia (2019), "Teaching computer programming with PRIMM: a sociocultural perspective", Computer Science Education 29(2–3), pp. 136–176. 13개 학교, 11–14세 493명, 8–12주, 통제 집단을 둔 혼합 방법 연구. PRIMM 집단이 사후 검사에서 통제 집단보다 높았다. 연구 유형: 준실험(학교 단위, 무작위 배정 여부 미확인). 효과 크기는 확인하지 못했다. `[검색 요약]` — [QMUL 저장소 레코드](https://qmro.qmul.ac.uk/xmlui/handle/123456789/57800)
- 주의: 대상이 중학생 교실이고 "사회문화적" 관점(대화·교사 매개)을 전제로 한다. Predict 단계만의 효과를 분리한 설계가 아니다. `[검색 요약]` — [같은 레코드](https://qmro.qmul.ac.uk/xmlui/handle/123456789/57800)

**Subgoal labels · worked examples**
- Margulieux, Morrison & Decker (2019), Java CS1 전체 과정에 subgoal-labeled worked examples를 넣은 파일럿: subgoal 집단이 개념의 초기 적용 과제에서 더 잘했고 성적 분산이 작았으며 과목 지속률이 높았다. 발표 자료에는 퀴즈 점수에서 "medium effect size", 시험에서는 더 작은 효과라고 되어 있다. 연구 유형: 준실험(강좌 단위). 정확한 수치는 확인하지 못했다. `[검색 요약]` — [NSF PAR(검색 결과 링크)](https://par.nsf.gov/servlets/purl/10171483) / [Raspberry Pi 세미나 자료](https://www.raspberrypi.org/app/uploads/2020/07/Using-subgoal-labels-to-reduce-cognitive-load-in-introductory-programming.pdf)
- Decker, Margulieux & Morrison (2019): 한 학기 Java CS1에서 "어떻게 풀지 plain English로 설명하라"는 문항에 대해 subgoal 집단의 답이 퀴즈 4회 중 3회에서 복잡도·질 평가가 높았다(SOLO taxonomy 기준). 연구 유형: 준실험. `[검색 요약]` — [NSF PAR(검색 결과 링크)](https://par.nsf.gov/servlets/purl/10171487)

**Peer Instruction과 "먼저 답을 정한다" 단계**
- Porter, Bailey Lee, Simon & Zingaro (2011), "Peer Instruction: Do Students Really Learn from Peer Discussion in Computing?", ICER'11. 개인 투표 → 조별 토론 → 동형(isomorphic) 후속 문항 설계. 컴퓨터 구조·계산 이론 과목에서 "potential learners"의 85–89%가 토론에서 이득을 얻었다. 연구 유형: 교실 내 준실험(통제 집단 없음). `[검색 요약]` — [논문 PDF](https://danielzingaro.com/icer11.pdf)
- Tullis & Goldstone (2020), "Why does peer instruction benefit student learning?", Cognitive Research: Principles and Implications. 토론 뒤 정답률이 토론 전보다 높다는 것, 그리고 교수자들이 흔히 개인 투표나 토론 단계를 빼는 식으로 변형한다는 관찰을 정리한다. 리뷰 문헌은 개인 투표를 "효과에 결정적인 단계"로 서술하지만, 이는 개인 투표 유무를 무작위로 비교한 결과로 제시된 것이 아니다. 연구 유형: 실험 + 문헌 정리. `[검색 요약]` — [Springer](https://link.springer.com/article/10.1186/s41235-020-00218-5)
- Webb & Taylor (2014)의 OS 과목 자료에서 PI 문항 하나는 개인 응답 78% → 토론 후 100%였지만, 간접 포인터 문항은 개인 44% → 토론 후 39%로 오히려 내려갔다. 토론이 항상 정답률을 올리는 것은 아니다. 연구 유형: 소규모 기술 연구. `[열람]` — [논문 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)

**예측(prediction) 일반**
- Brod (2021), "Predicting as a learning strategy", Psychonomic Bulletin & Review. 예측을 생성형 학습 전략으로 정리한 리뷰. 예측은 의미 지식의 능동 인출을 요구하고, 학습 전에 답하게 하면 오류가 많이 나온다("errorful generation"). 인출 시도만으로도 정답 학습이 촉진될 수 있다는 연구(Potts et al. 2019; Seabrooke et al. 2021)를 인용한다. 연구 유형: 서술적 리뷰(통합 효과 크기 미확인). `[검색 요약]` — [Springer](https://link.springer.com/10.3758/s13423-021-01904-1)

### Inferences
- 혼자서 그대로 할 수 있는 것: 출력·동작 예측 후 확인(PRIMM의 Predict–Run), tracing, Parsons식 재배열, subgoal label이 붙은 풀이 예제 읽기와 자기 말로 단계 이름 붙이기, "plain English로 설명하기". 이들은 모두 개인 과제로 연구되었거나 개인 단계가 포함된 설계다.
- 혼자서 재현할 수 없는 것: Peer Instruction의 토론 이득(Porter 2011의 85–89%는 토론에서 나온 것). 사이트의 "예측 후 해설 대조"는 PI의 개인 투표 단계에 해당하지만, 그 단계만으로 PI의 효과가 난다는 근거는 없다.
- Lopez 2008의 위계는 상관 근거이므로 "tracing 연습을 먼저 시키면 작성이 는다"는 인과 주장으로 쓰면 안 된다. 다만 문항 유형을 예측/추적 → 설명 → 생성으로 배열하는 설계의 참고 근거로는 쓸 수 있다.
- 위 근거의 대부분은 입문 프로그래밍(코드가 있는 과제)에서 나왔다. 개념 위주의 시스템 주제로 옮길 때는 근거의 전이를 가정하는 것이지 확인된 것이 아니다(2절).

### Gaps
- `[미확인]` Crouch & Mazur (2001, American Journal of Physics, "Peer Instruction: Ten years of experience and results")와 Smith et al. (2009, Science)은 원문을 열지 못했다. Smith 2009는 Porter 2011을 인용한 검색 요약으로만 확인했다.
- `[미확인]` 자기 설명(self-explanation) 메타분석 Bisra, Liu, Nesbit, Salimi & Winne (2018, Educational Psychology Review; 조사자 기억으로는 g ≈ .55)은 검색에 잡히지 않아 확인하지 못했다.
- `[미확인]` Margulieux & Catrambone 계열의 초기 실험(2012 ICER 등)과 Morrison, Margulieux & Decker (2020)의 탈락·낙제율 결과는 수치를 확인하지 못했다.
- "먼저 답을 정한다" 단계를 동료 없이 수행했을 때의 효과를 PI 맥락에서 분리 검증한 실험은 찾지 못했다(Nielsen, Hansen-Nygård & Stav 2012는 인용으로만 등장).
- notional machine, 오개념 중심 수업, debugging/장애 진단 연습, deliberate practice에 대한 효과 크기 근거는 이번 조사에서 출처를 열지 못했다. 이 주제들은 근거 없음으로 처리해야 한다.
- PRIMM의 효과 크기와 무작위 배정 여부는 본문 미열람으로 미확인.

---

## 2. 개념적 시스템 주제(OS·네트워크·DB·분산)에 특화된 근거

### Takeaway
시스템 과목에 대한 학습 효과 근거는 입문 프로그래밍보다 훨씬 얇다. 확인된 것은 OS concept inventory 예비 연구 한 편 수준이고, 거기서 나온 가장 쓸모 있는 발견은 "학생들은 세부를 외울 수는 있어도 글로 서술된 시나리오에서 trade-off를 분석해 해법을 고르는 데 실패한다"는 것이다.

### Cited Findings
- Webb & Taylor (2014), "Developing a Pre- and Post-Course Concept Inventory to Gauge Operating Systems Learning", SIGCSE'14. 4개 강좌(수강 인원 21 / 133 / 133 / 9명)에서 사전·사후 객관식 검사. 연구 유형: 소규모 사전·사후 기술 연구(통제 집단 없음, 검사 도구는 저자 스스로 "preliminary"라 하고 타당화 전). `[열람]` — [논문 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)
- 같은 논문: 강좌 B·C·D의 평균 정답 수는 사전 3.3개 → 사후 5.5개(10문항), 강좌 A는 2.7개 → 5.0개(9문항). `[열람]` — [같은 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)
- 같은 논문: 과목을 마친 뒤에도 정답률이 낮게 남은 세 주제는 indirection(44%), I/O — polling 대 interrupt(50%), synchronization — bounded buffer(16%)다. bounded buffer 문항은 모든 강좌에서 가장 낮았다. `[열람]` — [같은 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)
- 같은 논문의 결론: 학생들은 경쟁하는 접근법의 세부를 외우는 데는 문제가 없지만 특정 접근을 추천하고 그 함의를 분석하는 데서 막힌다. 특히 (코드가 아닌) 글로 서술된 시나리오에서 trade-off를 분석하라는 문항에서 가장 자주 틀린다. `[열람]` — [같은 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)
- 같은 논문: 사전 검사에서는 오답이 넓게 퍼졌으나 사후에는 오답이 "가장 매력적인 distractor" 하나로 몰렸다. LRU 교체는 사전 검사에서도 정답률이 높아 이미 직관이 있는 개념으로 분류되었다. 문항에는 "이 용어를 모른다/모르겠다" 선택지(E)를 두어 찍기를 줄였다. `[열람]` — [같은 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)
- 온라인 OS 수강생의 질적 연구: interrupt 개념에서 오개념이 나타났고 낱말의 일상적 의미가 이해를 방해했다. 연구 유형: 질적 연구. `[검색 요약]` — [CORE 레코드](https://core.ac.uk/works/51743914)
- CS concept inventory는 CS1/CS2, 컴퓨터 구조, OS, 사이버보안에 만들어져 있고 더 이론적·고급 주제에서는 개발이 부족하다는 정리가 있다. `[검색 요약]` — [arXiv 2411.14655](https://arxiv.org/html/2411.14655v1)
- 네트워크 과목: QoS에 대한 선개념을 저부담 사전 검사로 조사한 ASEE 연구(개입 효과는 후속 과제로 남김), top-down 대 bottom-up 과정 설계 비교 연구가 있다. 연구 유형: 소규모 기술·비교 연구. `[검색 요약]` — [ASEE 26238](https://peer.asee.org/26238.pdf) / [ASEE 29835](https://peer.asee.org/29835.pdf)
- Parsons 리뷰의 공백 지적(1절)은 여기에도 해당한다 — 고급 과목에서의 근거가 드물다. `[열람]` — [Aalto PDF](https://acris.aalto.fi/ws/portalfiles/portal/131069230/Parsons_Problems_and_Beyond_-_Systematic_Literature_Review_and_Empirical_Study_Designs_.pdf)

### Inferences
- 시스템 주제의 서술형 퀴즈는 정의 회상보다 "글로 된 시나리오를 주고 어느 해법이 맞는지와 그 대가를 말하게 하는" 문항이 실제 약점을 건드린다(Webb & Taylor의 결론에서 직접 도출). indirection·synchronization·polling/interrupt는 오개념이 남기 쉬운 주제로 표시해 둘 만하다.
- 사후에 오답이 한 distractor로 몰린다는 관찰은, 학습자의 오답을 유형별로 기록해 두면 "가장 매력적인 오답"이 드러난다는 뜻이다. 오개념 추적 설계의 간접 근거다(7절과 연결).
- "모르겠다"를 명시적 선택지로 두는 것은 예측 단계를 강제할 때 찍기와 진짜 예측을 구분하는 장치로 옮겨 쓸 수 있다.

### Gaps
- 시스템 동작 예측, 장애 시나리오 진단, 요청을 계층별로 추적하기, 기억으로 다이어그램 그리기 각각에 대해 학습 이득을 측정한 통제 연구는 찾지 못했다. 이 네 유형의 근거는 일반 인지심리(인출 연습·예측)와 입문 프로그래밍 연구에서 빌려 오는 것이다.
- 분산 시스템과 데이터베이스에 대한 concept inventory나 오개념 연구는 검색에서 나오지 않았다.
- Webb & Taylor의 검사 도구는 타당화 전이고 강좌 간 교수법(PI 대 강의)이 섞여 있어 사전·사후 차이를 특정 교수법의 효과로 읽을 수 없다.

---

## 3. Mastery learning — 효과 크기, 기준선, 시간 비용, 관문(gating)

### Takeaway
Bloom의 "2 sigma"는 과장으로 정리되었고, 완전학습 자체의 효과는 약 0.5 SD(Kulik 등), 넓은 범위의 표준화 검사에서는 더 작다. 2 sigma 실험에서 효과의 절반가량은 개인 교습이 아니라 "기준 미달 시 교정하고 새 문항으로 재시험"에서 나왔는데, 이는 혼자서도 구현할 수 있는 부분이다. 자기 진도 과정에서 관문이 중도 탈락에 미치는 영향은 무작위 실험 근거를 찾지 못했다.

### Cited Findings
- von Hippel (2024), "Two-Sigma Tutoring: Separating Science Fiction from Science Fact", Education Next 24(2). 연구 유형: 원자료를 다시 읽은 비판적 리뷰(의견 + 문헌 근거). `[열람]` — [Education Next](https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/)
- 같은 글: 2 sigma의 근거는 Bloom의 학생 Anania와 Burke의 소규모 박사 논문 실험이다. 4·5·8학년, 3주, 확률·지도학 단원이며 사후 검사는 실험에서 다룬 내용만 물었다. `[열람]` — [같은 글](https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/)
- 같은 글: 교습 집단은 기준(Anania 80%, Burke 90%)에 못 미치면 교정을 받고 새 문항으로 두 번째 퀴즈를 쳤다. 일반 수업 집단에는 재시험이 없었다. 교습 없이 피드백·재시험만 받은 mastery learning 집단이 일반 수업보다 약 1.1 SD 높았고, 저자는 2 sigma의 절반가량이 피드백과 재시험으로 설명되며 나머지 약 0.9 SD가 교습 몫이라고 본다. `[열람]` — [같은 글](https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/)
- 같은 글: Cohen, Kulik & Kulik (1982) 메타분석에서 교습 효과는 연구자가 만든 좁은 검사에서 0.84 SD, 넓은 표준화 검사에서 0.27 SD였고 전체 평균은 약 0.33 SD였다. 2 sigma 수준을 보고한 연구는 1972년 박사 논문(32명) 하나뿐이다. Nickow, Oreopoulos & Quan (2020) 메타분석의 교습 평균 효과는 0.37 SD. Bloom의 표는 교습 2.00, 강화 1.20, mastery learning 1.00 SD로 적었다. `[열람]` — [같은 글](https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/) / [Nickow et al. NBER w27476](https://www.nber.org/papers/w27476.pdf)
- 같은 글의 결론: 2 sigma 주장은 "exaggerated and oversimplified"이고, 잘 설계된 집중 프로그램이 넓은 검사에서 내는 전형적 효과는 약 1/3 SD다. `[열람]` — [같은 글](https://www.educationnext.org/two-sigma-tutoring-separating-science-fiction-from-science-fact/)
- Kulik, Kulik & Bangert-Drowns (1990), "Effectiveness of Mastery Learning Programs: A Meta-Analysis", Review of Educational Research 60(2), pp. 265–299. 통제 평가 108건의 메타분석으로 시험 성적에 긍정적 효과. 평균 0.52 SD라는 수치는 제3자 요약 페이지에서만 보았고 본문에서 확인하지 못했다. 선행 리뷰 Guskey & Gates (1985)는 LFM에서 평균 0.78 SD를 보고했다. 연구 유형: 메타분석. `[검색 요약]` — [Academia.edu 사본](https://www.academia.edu/81783373/Effectiveness_of_Mastery_Learning_Programs_A_Meta_Analysis)
- VanLehn (2011), "The Relative Effectiveness of Human Tutoring, Intelligent Tutoring Systems, and Other Tutoring Systems", Educational Psychologist. 무교습 대비 사람 교습 d = 0.79, step-based 지능형 교습 시스템 d = 0.76, answer-based 시스템 d = 0.31. 통념(사람 교습 2.0)을 확인하지 못했다. substep-based 수치는 2차 출처끼리 엇갈린다(0.40 대 0.76). 연구 유형: 리뷰·메타분석적 정리. `[검색 요약]` — [ERIC EJ946764](https://eric.ed.gov/?id=EJ946764)
- Matayoshi, Cosyn, Uzun & Kurd-Misto (2025), "Using a Randomized Experiment to Compare Mastery Learning Thresholds", Journal of Educational Data Mining 17(1), pp. 308–336. 적응형 학습 시스템(ALEKS)에서 두 mastery 기준을 무작위 A/B 비교. 높은 기준으로 배운 학생이 배운 지식을 덜 잊었으나 그 이점은 시간이 지나며 줄었고, 효과는 학습 중 고전한 정도와 과목에 따라 달랐다. 연구 유형: 무작위 실험. 기준 값·표본 크기·추가 연습 시간은 초록 페이지에 없어 확인하지 못했다. `[열람 — 초록 페이지만]` — [JEDM](https://jedm.educationaldatamining.org/index.php/JEDM/article/view/900)
- Fleming et al. (2018): mastery 기반 온라인 형식 U-Pace를 다른 조건과 비교한 무작위 통제 실험이 Online Learning 저널에 있다. 결과 수치는 확인하지 못했다. `[검색 요약]` — [Online Learning Journal](https://olj.onlinelearningconsortium.org/index.php/olj/article/download/1317/414/6535)

### Inferences
- 사이트가 구현할 수 있는 mastery learning의 핵심은 "기준 미달 → 교정 → 새 문항으로 재시험" 고리다. von Hippel의 분해에 따르면 이 고리가 Bloom 실험 효과의 절반가량을 차지했다. 다만 그 수치(약 1.1 SD)는 3주짜리 좁은 검사 결과라 장기·넓은 범위로는 훨씬 작을 것으로 보아야 한다(좁은 검사 0.84 대 넓은 검사 0.27).
- 기준선은 80–90%가 원 실험의 값이고, 더 높은 기준이 망각을 줄이되 이점이 시간에 따라 줄어든다(Matayoshi 2025)는 것까지가 확인된 범위다. "몇 %가 최적"이라는 결론은 근거가 없다.
- 1→3→7일 복습과 관문을 결합한 설계의 직접 근거는 없다. mastery 관문은 "단원 통과"에 대한 것이고 "누적 복습 완료"를 새 내용의 조건으로 거는 것은 다른 개입이다.

### Gaps
- Kulik 1990의 세부(PSI 대 LFM 효과, 저성취 학생 효과, 요구 기준 수준별 효과, 수업 시간 증가, 자기 진도 PSI 과정의 수료율 변화)는 본문 추출에 실패해 확인하지 못했다. `[미확인]` 조사자 기억으로는 이 메타분석이 자기 진도 PSI 과정에서 수료율이 낮아지는 경향과 수업 시간 증가를 보고하는데, 이 설계에 가장 직결되는 수치이므로 원문 확인이 필요하다.
- `[미확인]` Bloom (1968, "Learning for Mastery") · Bloom (1984, Educational Researcher, "The 2 Sigma Problem") 원문은 열지 않았다. von Hippel의 서술로만 확인했다.
- 자기 진도 온라인 과정에서 "숙달·복습을 끝내야 다음이 열린다"는 관문의 유무를 무작위로 비교해 이탈률을 본 연구(Khan Academy, ASSISTments 포함)는 찾지 못했다.
- mastery learning의 시간 비용에 대한 수치는 확인된 출처가 없다.

---

## 4. Self-determination theory — 자율 대 강제 구조, 건너뛸 수 없는 단계, 이탈 요인

### Takeaway
선택권은 내재 동기를 소폭 올리지만(d ≈ 0.30–0.36) 성인에서는 효과가 더 작고, 지속(persistence)과 가장 강하게 연결되는 것은 "개인적 가치를 인정해서 하는" identified regulation이다. 보상·처벌 회피로 움직이는 external regulation은 성과·지속과 관련이 없고 안녕감만 낮춘다. 필수 단계가 지속을 떨어뜨리는지 직접 검증한 실험은 찾지 못했다 — 이론이 예측하는 것은 "규칙을 누가 정했고 왜 있는지를 학습자가 받아들이는가"가 관건이라는 점이다.

### Cited Findings
- Howard, Bureau, Guay, Chong & Ryan (2021), "Student Motivation and Associated Outcomes: A Meta-Analysis From Self-Determination Theory", Perspectives on Psychological Science 16(6), pp. 1300–1323. 344개 표본, 223,209명, 26개 결과 변수. 연구 유형: 메타분석(상관 연구의 통합 — 인과 아님). `[검색 요약 — 초록]` — [Ewha 연구 포털 레코드](https://pure.ewha.ac.kr/en/publications/student-motivation-and-associated-outcomes-a-meta-analysis-from-s/)
- 같은 논문 초록: intrinsic motivation은 학업 성공·안녕감과 관련. identified regulation(개인적 가치)은 지속과 특히 강하게 관련. introjected regulation(자아 관여적 동기)은 지속·수행 목표와 정적 관련이지만 ill-being 지표와도 정적 관련. external regulation(보상 획득·처벌 회피)은 성과·지속과 관련이 없고 안녕감 저하와 관련. amotivation은 나쁜 결과와 관련. `[검색 요약 — 초록]` — [같은 레코드](https://pure.ewha.ac.kr/en/publications/student-motivation-and-associated-outcomes-a-meta-analysis-from-s/)
- Patall, Cooper & Robinson (2008), "The Effects of Choice on Intrinsic Motivation and Related Outcomes: A Meta-Analysis of Research Findings", Psychological Bulletin 134(2), pp. 270–300. 41개 연구. 연구 유형: 실험 연구의 메타분석. `[열람]` — [논문 PDF](https://selfdeterminationtheory.org/wp-content/uploads/2019/10/2008_PatallCooperRobinson_PsychBulletin.pdf)
- 같은 논문: 선택 제공이 내재 동기에 미치는 가중 평균 효과는 고정 효과 모형 d = 0.30 (95% CI 0.25–0.35), 무선 효과 모형 d = 0.36 (95% CI 0.27–0.46). 개별 효과는 −0.39에서 1.56까지 퍼져 있고 이질성이 유의하다(Q(45) = 146.30, p < .001). `[열람]` — [같은 PDF](https://selfdeterminationtheory.org/wp-content/uploads/2019/10/2008_PatallCooperRobinson_PsychBulletin.pdf)
- 같은 논문: 지각된 유능감에 대한 효과 d = 0.59 (FE 95% CI 0.42–0.76; trim-and-fill 보정 후 0.47). 압박감·긴장에 대한 효과는 유의하지 않았다(FE d = −0.03). `[열람]` — [같은 PDF](https://selfdeterminationtheory.org/wp-content/uploads/2019/10/2008_PatallCooperRobinson_PsychBulletin.pdf)
- 같은 논문 초록의 조절 변수: 내재 동기 효과는 (a) 수업과 무관한(instructionally irrelevant) 선택일 때, (b) 연속 선택이 2–4회일 때, (c) 선택 조작 뒤 보상이 없을 때, (d) 가장 통제적인 통제 집단과 비교할 때, (e) 성인보다 아동에서 더 컸다. `[열람]` — [같은 PDF](https://selfdeterminationtheory.org/wp-content/uploads/2019/10/2008_PatallCooperRobinson_PsychBulletin.pdf)
- Kizilcec & Halawa (2015) 설문: MOOC 참여를 그만둔 이유로 응답자의 65%가 마감을 따라가지 못해서, 45%가 과정이 시간을 너무 많이 잡아먹어서, 25%가 너무 어려워서를 들었다. 연구 유형: 설문(응답률이 낮다는 한계). 원문이 아니라 이를 인용한 논문에서 확인했다. `[검색 요약 — 2차 인용]` — [AERA Open 인용 논문](https://journals.sagepub.com/doi/full/10.1177/2332858416657002)
- MOOC 이탈 요인 리뷰들: 모호한 과정 설계, 상호작용 부족, 시간 관리, 과정 언어 숙달 등이 지속에 영향(2022 리뷰); 심리·사회·개인·과정·시간 요인과 숨은 비용으로 분류(2023 계량서지 리뷰). 연구 유형: 체계적·계량서지 리뷰. `[검색 요약]` — [RPTEL 2022](https://link.springer.com/doi/10.1186/s41039-022-00181-3) / [Emerald 2023](https://emerald.com/insight/content/doi/10.1108/LHT-06-2022-0306/full/html)
- Kizilcec, Reich, Yeager et al. (2020), "Scaling up behavioral science interventions in online education", PNAS. Harvard·MIT·Stanford의 247개 과정, 약 25만 명에게 plan-making 등 개입을 시험. 저자들은 중간~큰 효과를 기대했으나 결과가 이를 지지하지 않았다. 계획 세우기 개입은 처음 몇 주의 참여를 올렸지만 과정이 진행되며 효과가 줄었다. 선행 연구(3개 과정, n = 2,053)에서는 수료율이 14% → 18%(29% 증가)였다. 연구 유형: 대규모 무작위 현장 실험. `[검색 요약]` — [PMC7334459](https://pmc.ncbi.nlm.nih.gov/articles/PMC7334459) / [Cornell 보도](https://news.cornell.edu/node/319503)

### Inferences
- 사이트의 필수 규칙(복습 관문, 예측 단계 강제)은 SDT 용어로 "통제적 구조"가 될 수도 "자율을 지지하는 구조"가 될 수도 있다. 이 학습자는 규칙을 스스로 정하는 1인 학습자이므로, 규칙의 이유를 자신이 인정한 상태(identified)라면 Howard 2021이 지속과 가장 강하게 연결한 동기 유형에 해당한다. 반대로 규칙이 "안 하면 막힌다"는 처벌 회피로만 체감되면 external regulation — 지속과 무관하고 안녕감만 낮추는 유형 — 으로 기운다. 이것은 메타분석의 상관 결과에서 끌어낸 추론이지 관문의 효과를 실험한 결과가 아니다.
- Patall 2008에 따르면 성인은 선택의 효과가 아동보다 작고, 효과가 큰 것은 학습 내용과 무관한 선택이다. 따라서 필수 규칙을 유지하면서 순서·시간대·오늘 볼 절 같은 주변 선택을 남겨 두는 설계는 근거와 어긋나지 않는다. 필수 단계를 넣는다고 내재 동기가 크게 깎인다고 예측할 근거는 약하다(평균 효과 자체가 d ≈ 0.3).
- 자기 진도 학습의 이탈 사유 1·2위가 "따라가지 못함"과 "시간"이다(설문 근거). 복습 관문은 밀릴수록 새 내용 접근이 막히는 구조라 이 두 사유를 직접 건드릴 수 있다 — 하루 상한이 이를 완화하는 장치라는 해석이 가능하다(5·6절).
- 계획 세우기 같은 가벼운 개입의 효과는 대규모에서 작고 초반에만 나타났다. 사이트 설계에서 "한 번의 다짐"보다 지속적 구조에 기대는 편이 근거에 맞는다.

### Gaps
- "단계를 건너뛸 수 없다" 대 "건너뛸 수 있다"를 무작위로 비교해 지속·이탈을 측정한 연구는 찾지 못했다. 이 설계의 핵심 질문에 대한 직접 근거는 없다.
- Howard 2021의 효과 크기(상관 계수)와 조절 분석은 본문 미열람으로 확인하지 못했다.
- Kizilcec 2020의 개입별 수료율 수치는 원문 접근 실패(PMC 봇 차단, PNAS 403)로 확인하지 못했다. `[미확인]` Kizilcec et al. (2017, Science)도 열지 못했다.
- 온라인 학습에서 autonomy-supportive 설계와 강제 구조를 비교한 SDT 실험은 이번 검색에 잡히지 않았다.

---

## 5. Gamification과 streak

### Takeaway
gamification의 학습 효과는 메타분석에서 작은 편(인지 g = .49, 동기 g = .36)이고 엄격한 연구로 좁히면 동기·행동 효과는 불안정하다. streak는 온전할 때 참여를 올리고 끊겼다고 강조되면 참여를 낮추며, 끊긴 것이 자기 탓일수록 더 낮추고 복구 기회가 있으면 완화된다. 내용이 재미있는 과제에 유형 보상을 걸면 내재 동기가 깎인다는 메타분석(d = −0.28 ~ −0.40)이 있다.

### Cited Findings
- Sailer & Homner (2020), "The Gamification of Learning: a Meta-analysis", Educational Psychology Review 32(1), pp. 77–112. 무선 효과 모형: 인지적 학습 결과 g = .49 (95% CI 0.30–0.69, k = 19, N = 1,686), 동기적 결과 g = .36 (95% CI 0.18–0.54, k = 16, N = 2,246). 행동적 결과의 조절 변수는 game fiction 포함과 사회적 상호작용. 방법론이 엄격한 연구만 보면 인지 효과는 안정적이었으나 동기·행동 효과는 덜 안정적이었다. 연구 유형: 메타분석. `[검색 요약 — 초록]` — [Springer](https://link.springer.com/article/10.1007/s10648-019-09498-w) / [Augsburg 저장소](https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/docId/109056)
- Huang et al. (2020), 형식 교육 환경의 gamification 메타분석, Educational Technology Research and Development 68(4), pp. 1875–1901. 설계 요소별 효과를 따로 분석했다. 전체 효과 크기 수치는 확인하지 못했다. 비교: Bai, Hew & Huang (2020)은 g = 0.504를 보고했고 장기 효과 연구의 필요를 지적했다. 연구 유형: 메타분석. `[검색 요약]` — [Springer](https://link.springer.com/10.1007/s11423-020-09807-z) / [ECNU 레코드](https://pure.ecnu.edu.cn/en/publications/the-impact-of-gamification-in-educational-settings-on-student-lea/)
- Silverman & Barasch, "On or Off Track: How (Broken) Streaks Affect Consumer Decisions", Journal of Consumer Research. 실험 7건, 참가자 4,000명 이상(대학 피트니스 프로그램 자료 1건 + 운동·언어 학습·게임 앱 모의 실험). 연구 유형: 무작위 실험(대부분 모의 상황). 원 논문이 아니라 INSEAD Knowledge 기사(2022-06-22)로 확인했다. `[열람 — 2차 요약 기사]` — [INSEAD Knowledge](https://knowledge.insead.edu/marketing/consumer-streaks-are-motivating-key-keeping-them-alive)
- 같은 기사: 끊긴 streak가 강조되면 행동을 이어갈 가능성이 낮아진다. 근력 운동 연구에서 다음 운동에 참여한 비율이 streak 유지 66.23% 대 끊김 57.86%. 포르투갈어 학습 연구에서도 끊긴 streak가 강조될 때 지속이 낮았다. `[열람 — 2차 요약 기사]` — [같은 기사](https://knowledge.insead.edu/marketing/consumer-streaks-are-motivating-key-keeping-them-alive)
- 같은 기사의 조절 변수: 끊긴 원인이 자기 책임이라고 느낄 때 효과가 더 크고(앱 오작동 같은 외부 원인이면 약함), streak를 복구할 기회를 주면 효과가 줄었다. 조절 효과의 수치는 기사에 없다. `[열람 — 2차 요약 기사]` — [같은 기사](https://knowledge.insead.edu/marketing/consumer-streaks-are-motivating-key-keeping-them-alive)
- (저자가 "허가 없이 인용 · 배포하지 말 것"이라 적은 2026년 작업 논문 초안 한 편 — streak 강조의 현장 무작위 실험 — 은 이 공개 저장소에 싣지 않는다. 요지: 끊긴 뒤 더 오래 떠난다는 증거가 없었다.)
- 같은 논문: 통제 집단에서 한 번이라도 접속한 학생은 5.3%뿐이었다. 한 번이라도 접속할 확률은 개인화 알림 +3.8%p, streak 강조 +2.8%p. 접속한 학생의 접속 주 비율은 streak 강조 +9.4%p, 개인화 알림 +6.9%p — streak는 "이미 하는 사람이 더 꾸준히 하게" 만드는 쪽에 강했다. `[열람]` — [같은 논문](https://www.ipr.northwestern.edu/documents/working-papers/2026/wp-26-05.pdf)
- 같은 논문: 처치를 합치면 종료 직후 수학 검사에서 0.10–0.12 SD, streak 강조 집단은 통제 대비 약 0.13–0.17 SD 높았다. 다만 검사 응시자는 약 1,500명(약 2.3%)뿐이고 응시율 자체가 처치에 따라 달라 저자들도 학습 효과를 조심해서 해석하라고 적었다. 다른 처치 집단과의 차이는 유의하지 않았다. `[열람]` — [같은 논문](https://www.ipr.northwestern.edu/documents/working-papers/2026/wp-26-05.pdf)
- 같은 논문: streak가 끊긴 뒤 동기가 떨어지는지 보려고 연속 미접속 주 수를 비교했는데, streak 집단이 개인화 알림 집단보다 더 오래 떠나 있다는 증거는 찾지 못했다. `[열람]` — [같은 논문](https://www.ipr.northwestern.edu/documents/working-papers/2026/wp-26-05.pdf)
- Duolingo 블로그 (Osman Mansur, 2022-01-31), "The habit-building research behind your Duolingo streak". 연구 유형: 회사 내부 A/B 실험과 상관 수치의 자사 보고(동료 심사 없음, 표본·기간·방법 미공개). streak 애니메이션은 신규 학습자의 7일 뒤 잔존을 +1.7% 올렸다. Streak Freeze를 2개까지 장착하게 하자 일일 활성 학습자가 상대적으로 +0.38% 늘었다. 7일 streak에 도달한 학습자는 과정을 끝낼 가능성이 3.6배(상관 — 인과 아님). 2일→3일은 길이 50% 증가지만 200일→201일은 0.5% 증가라는 설명. `[열람]` — [Duolingo 블로그](https://blog.duolingo.com/how-duolingo-streak-builds-habit)
- Deci, Koestner & Ryan (1999), "A meta-analytic review of experiments examining the effects of extrinsic rewards on intrinsic motivation", Psychological Bulletin 125(6), pp. 627–668. 128개 연구. 참여 조건부·완료 조건부·수행 조건부 보상이 자유 선택 내재 동기를 각각 d = −0.40, −0.36, −0.28만큼 깎았다. 이 결과는 Cameron & Pierce (1994)의 "효과 미미" 메타분석에 대한 반박으로 나왔고 논쟁이 있었다. 연구 유형: 실험 연구의 메타분석. `[검색 요약 — PubMed 초록]` — [PubMed 10589297](https://pubmed.ncbi.nlm.nih.gov/10589297/)

### Inferences
- streak는 "유지 중일 때의 끌림"과 "끊겼을 때의 이탈"을 함께 갖는 장치다. 1인 학습 사이트에서 끊김은 거의 항상 자기 책임으로 귀인될 것이므로(외부 탓을 할 앱 오류가 없다) Silverman & Barasch의 조절 효과상 가장 불리한 조건이다. streak를 쓴다면 복구 수단(freeze·유예일)을 함께 두고, 끊긴 사실을 화면에서 강조하지 않는 쪽이 근거에 맞는다.
- 현장 실험(페루)에서는 끊긴 뒤 더 오래 떠난다는 증거가 없었으므로 "streak가 끊기면 그만둔다"는 예측은 모의 실험에서는 지지되고 현장에서는 확인되지 않은 상태다. 두 연구는 대상(성인 소비자 모의 상황 대 초등학생 여름 과제)과 streak 단위(일 대 주)가 달라 직접 충돌로 보기는 어렵다.
- Deci 1999의 결과는 "원래 재미있는 과제 + 유형 보상"에 대한 것이다. 점수·배지 같은 상징적 보상이나 진행 표시에 그대로 적용된다고 볼 근거는 이번 조사에 없다. 다만 예측·복습을 "보상을 얻기 위한 일"로 틀 지우는 설계는 피할 이유가 된다.
- gamification 메타분석의 효과는 작고, 연구 기간이 대체로 짧다. 수개월~수년을 혼자 공부하는 맥락에서 효과가 유지된다는 근거는 없다.

### Gaps
- Silverman & Barasch 원 논문(JCR, 게재 연도는 뒤의 작업 논문이 2023으로 인용)은 열지 못했다. 효과 크기와 조절 효과의 통계치는 미확인.
- Sailer & Homner의 행동적 결과 효과 크기는 초록 발췌가 잘려 확인하지 못했다. `[미확인]` 조사자 기억으로는 g = .25다.
- Huang et al. 2020의 전체 효과(`[미확인]` 기억으로는 g ≈ .46)와 leaderboard·badge 등 요소별 효과는 확인하지 못했다.
- `[미확인]` overjustification의 원 실험(Lepper, Greene & Nisbett 1973)과 gamification의 새로움 효과 감소를 다룬 Hanus & Fox (2015, Computers & Education)는 검색에 잡히지 않아 열지 못했다.
- Duolingo의 streak·freeze에 대한 동료 심사 논문은 찾지 못했다. 공개된 것은 자사 블로그 수치뿐이다.
- 성인 자기 주도 학습자에서 streak가 끊긴 뒤의 장기 이탈을 추적한 현장 연구는 찾지 못했다.

---

## 6. Spaced repetition 지속 — 복습 부채, 하루 상한, 세션 길이, 습관 형성

### Takeaway
"밀린 복습(review backlog)이 이탈을 부른다"는 것은 사용자 경험담으로는 널리 퍼져 있지만, 이를 측정한 연구는 이번 조사에서 한 편도 찾지 못했다. 확인된 인접 근거는 (1) 복습 시간과 새 내용 도입이 서로 경쟁한다는 교실 연구의 문제 제기, (2) 습관 자동화에 평균 66일(18–254일)이 걸리고 한 번 빠뜨리는 것은 큰 영향이 없다는 것, (3) if-then 계획의 효과가 d = .65라는 메타분석이다.

### Cited Findings
- Lindsey, Shroyer, Pashler & Mozer (2014), 중학교 스페인어 수업에서 개인화 복습 스케줄러를 한 학기 운영한 연구(Psychological Science). 저자들은 옛 내용을 다시 공부하는 시간 요구가 새 내용을 꾸준히 도입해야 한다는 요구와 경쟁한다고 문제를 설정했다. 개인화 스케줄러는 학기말 파지를 몰아 공부하기 대비 16.5%, 일률적 간격 복습 대비 10.0% 올렸다. 연구 유형: 교실 내 무작위(문항 단위) 실험. `[검색 요약]` — [논문 PDF](https://home.cs.colorado.edu/~mozer/Research/Selected%20Publications/reprints/LindseyShroyerPashlerMozer2014.pdf)
- 의대생 Anki 연구들: 더 꾸준히 쓴 학생의 USMLE Step 1 점수가 높다는 상관, 매일 사용이 Step 1과는 상관이 있으나 Step 2와는 없다는 결과, 사용자와 제한적 사용자 사이에 유의한 차이가 없다는 파일럿이 섞여 있다. 연구 유형: 코호트·상관 연구(자기 선택 편향). 이 연구들은 사용 중단·밀린 카드 수를 보고하지 않는다. `[검색 요약]` — [PMC10403443](https://pmc.ncbi.nlm.nih.gov/articles/PMC10403443) / [Medical Science Educator 2023](https://link.springer.com/article/10.1007/s40670-023-01826-8)
- 실제 수강 자료 연구: 능력이 높고 과정 활동을 더 잘 끝내는 학생일수록 간격을 두고 공부하는 경향이 있었다 — 간격 학습 참여 자료에는 선택 효과가 있을 수 있다. 연구 유형: 관찰 연구. `[검색 요약]` — [PMC8759977](https://pmc.ncbi.nlm.nih.gov/articles/PMC8759977)
- Lally, van Jaarsveld, Potts & Wardle (2010), "How are habits formed: Modelling habit formation in the real world", European Journal of Social Psychology 40, pp. 998–1009. 학부생 96명이 하루 한 번의 신호에 묶은 새 행동을 84일간 반복. 자기 보고 자동성이 최대치에 이르는 데 평균 66일, 개인별로 18일에서 예측치 254일까지(다수가 84일 안에 고원에 이르지 못해 외삽). 한 번의 기회를 놓친 것은 습관 형성 과정에 유의한 영향이 없었으나, 수행이 매우 들쭉날쭉한 사람은 습관을 만들지 못했다. 연구 유형: 소규모 종단 관찰 연구(자기 보고). 원 논문이 아니라 UCL 요약으로 확인했다. `[검색 요약 — 기관 요약]` — [UCL 뉴스](https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit) / [UCL 블로그](https://blogs.ucl.ac.uk/bsh/2012/06/29/busting-the-21-days-habit-formation-myth/)
- Gollwitzer & Sheeran (2006), "Implementation Intentions and Goal Achievement: A Meta-analysis of Effects and Processes", Advances in Experimental Social Psychology 38, pp. 69–119. 94개 독립 검증(2차 출처에 따르면 8,000명 이상)에서 목표 달성에 d = .65. 자기 조절 문제가 클 때, 그리고 강한 목표 의도가 받쳐 줄 때 효과가 컸다. 연구 유형: 메타분석. `[검색 요약]` — [Konstanz KOPS](https://kops.uni-konstanz.de/entities/publication/2e749bfb-8533-437c-8203-7e788c910c5f) / [NCI 요약](https://cancercontrol.cancer.gov/brp/research/constructs/implementation-intentions)
- 대조 근거: 온라인 과정에서 계획 세우기 개입을 대규모로 시험했을 때 효과는 초반 몇 주에 그쳤다(Kizilcec et al. 2020 — 4절 참조). `[검색 요약]` — [PMC7334459](https://pmc.ncbi.nlm.nih.gov/articles/PMC7334459)
- Duolingo의 Streak Freeze 실험(+0.38% 일일 활성)은 "하루 빠져도 기록이 유지되는 유예"가 참여를 소폭 올린다는 자사 보고다(5절). `[열람]` — [Duolingo 블로그](https://blog.duolingo.com/how-duolingo-streak-builds-habit)

### Inferences
- 복습 관문 + 하루 상한의 조합에 대해 문헌이 말해 주는 것은 방향뿐이다. 복습과 새 내용은 같은 시간을 두고 경쟁하고(Lindsey 2014), 자기 진도 학습의 이탈 사유 상위가 "따라가지 못함·시간"이다(4절). 따라서 밀린 양이 눈덩이처럼 불어 관문이 며칠씩 닫히는 상태가 가장 위험한 시나리오라는 추론은 타당하지만, 그 위험의 크기나 적정 상한 값을 정해 주는 자료는 없다.
- Lally 2010은 "하루 빠뜨리는 것은 괜찮고 들쭉날쭉한 것이 문제"라고 말한다. 하루 빠졌다고 불이익이 크게 쌓이는 설계(끊긴 streak 강조, 밀린 양 전부를 다음 날 요구)는 이 결과와 어긋나고, 상한으로 밀린 양을 여러 날에 나눠 갚게 하는 설계는 부합한다.
- 습관 자동화까지 평균 두 달 남짓이므로 처음 2–3개월은 "언제·어디서 복습한다"는 if-then 신호를 고정하는 것이 근거에 맞는다. 다만 대규모 온라인 실험에서 계획 프롬프트의 효과가 사그라든 점을 보면 if-then 계획 하나에 지속을 맡길 수는 없다.
- Anki 상관 연구는 "꾸준히 한 사람이 성적이 좋다"까지만 말한다. 꾸준함을 강제하면 성적이 오른다는 인과 근거는 아니다.

### Gaps
- 복습 부채(밀린 복습의 양)와 사용 중단의 관계를 측정한 연구는 Anki·Duolingo·기타 앱 어느 쪽에서도 찾지 못했다. 이 주제는 "신뢰할 출처 없음"으로 처리해야 한다.
- 하루 복습 상한의 적정 값, 새 카드 도입 속도와 이탈의 관계에 대한 실증 연구도 찾지 못했다.
- 최적 세션 길이·time-on-task에 대한 출처는 이번 조사에서 열지 못했다.
- Lally 2010과 Gollwitzer & Sheeran 2006은 원문이 아니라 기관 요약·저장소 초록으로만 확인했다.
- 1→3→7일이라는 특정 간격 일정의 근거는 이 노트의 범위 밖이다(다른 조사자 담당 영역으로 가정).

---

## 7. 목표·진행 표시와 자기 오류 기록(error log · 성찰)

### Takeaway
목표에 가까워질수록 노력이 빨라지고(goal-gradient) 미리 채워 준 "가짜 진행"도 완료를 앞당긴다는 소비자 현장 실험이 있다. 반면 시험 뒤 자기 오류를 돌아보게 하는 exam wrapper류 개입은 성적에 대한 효과가 없거나 작다는 결과가 많다 — 오류 기록이 나중 학습을 개선한다는 강한 근거는 찾지 못했다.

### Cited Findings
- Kivetz, Urminsky & Zheng (2006), "The Goal-Gradient Hypothesis Resurrected: Purchase Acceleration, Illusionary Goal Progress, and Customer Retention", Journal of Marketing Research 43, pp. 39–58. 커피 적립 카드 현장 실험: 도장 2개가 미리 찍힌 12칸 카드(실제 필요 구매 10회)를 받은 고객이 일반 10칸 카드 고객보다 빨리 채웠다(완료 중앙값 10일 대 15일). 저자들은 매몰 비용 같은 경쟁 설명을 과정 실험으로 배제했다고 보고한다. 연구 유형: 현장 실험(소비자 행동 — 학습 아님). `[검색 요약]` — [Columbia PDF](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf) / [Columbia 요약](https://business.columbia.edu/faculty/research/goal-gradient-hypothesis-resurrected-purchase-acceleration-illusionary-goal)
- Nunes & Drèze (2006)는 세차 적립 카드로 endowed progress effect를 제안했다. `[검색 요약 — 2차 서술]` — [Wikipedia: Goal pursuit](https://en.wikipedia.org/wiki/Goal_pursuit)
- Duolingo 블로그의 관찰: streak 2일→3일은 50% 증가로 체감되지만 200→201일은 0.5%다 — 진행 표시의 체감 크기가 길이에 따라 줄어든다는 설계상의 문제 제기(자사 서술, 실험 결과 아님). `[열람]` — [Duolingo 블로그](https://blog.duolingo.com/how-duolingo-streak-builds-habit)
- Exam wrapper 연구들: 컴퓨팅 교육 연구 한 편은 세 종류의 wrapper 모두 시험 점수에 유의한 효과가 없었다고 보고했다(학생들은 과거 행동을 돌아보고 공부 전략이 나아졌다고 자기 보고). 공학 역학 과목 연구도 시험 성적에 유의한 영향이 없었다. 여러 STEM 과목 연구는 wrapper 사용과 학점 사이에 작지만 유의한 정적 관계를 보고했으나 상관이다. 연구 유형: 소규모 준실험·상관 연구. `[검색 요약]` — [ASEE 37120](https://peer.asee.org/37120.pdf) / [ASEE 32772](https://peer.asee.org/32772.pdf) / [NSTA JCST 2020](https://www.nsta.org/journal-college-science-teaching/journal-college-science-teaching-septemberoctober-2020/effect-exam)
- 2025년 문헌 리뷰(30편)는 exam wrapper가 자기 효능감과 학습에 가능성이 있다고 보면서 설계 개선 연구를 요청한다. 통합 효과 크기는 확인하지 못했다. 연구 유형: 문헌 리뷰. `[검색 요약]` — [AALHE](https://aalhe.scholasticahq.com/article/129036.pdf)
- Webb & Taylor (2014): 과목 뒤 오답이 "가장 매력적인 distractor" 하나로 몰린다 — 오답의 유형이 무작위가 아니라 특정 오개념으로 수렴한다는 관찰. `[열람]` — [논문 PDF](https://www.cs.oberlin.edu/~ctaylor/pubs/OSCI14.pdf)

### Inferences
- 진행 표시는 "끝이 가까운 작은 단위"로 쪼갤수록 goal-gradient를 자주 일으킨다. 과목 전체 진행률 하나보다 절·장 단위 진행을 보여 주는 편이 이 근거와 맞는다. 단 근거는 커피 쿠폰이지 학습이 아니므로 전이는 가정이다.
- 자기 오류 기록의 효과는 "쓰게 하는 것"만으로는 나오지 않는다고 보는 편이 안전하다(exam wrapper의 무효과 결과). 기록이 다음 문항 선택이나 복습 내용에 실제로 연결될 때만 의미가 있을 것이라는 것은 조사자의 추론이며 검증된 주장이 아니다.
- 오답이 특정 오개념으로 수렴한다는 관찰은 오류를 자유 서술로만 쌓지 말고 "어떤 오개념이었는가"로 분류해 두면 반복 패턴이 보인다는 설계 근거가 된다.

### Gaps
- 자기 추론 오류를 장기간 기록(error log, misconception tracking)한 것이 이후 학습을 개선하는지 검증한 통제 연구나 메타분석은 찾지 못했다. 학습 일지·자기 조절 학습 일지의 메타분석도 검색에 잡히지 않았다.
- 학습 맥락에서 진행 막대가 완료율에 미치는 효과를 본 실험은 찾지 못했다.
- `[미확인]` "small wins"(Amabile & Kramer의 progress principle)는 검색하지 못했다. 조사자 기억으로는 직장인 일기 연구에 기반한 것으로 학습 실험 근거가 아니다.
- 목표 설정 이론(Locke & Latham)의 학습 맥락 효과 크기는 이번 조사에서 다루지 못했다.

---

## 부록: 계획된 두 필수 규칙에 대해 문헌이 말하는 것과 말하지 않는 것

이 절은 위 일곱 절의 Inferences를 설계 질문 기준으로 다시 묶은 것이며 새 근거는 없다.

| 규칙 | 지지하는 근거 | 경고하는 근거 | 직접 근거의 유무 |
|---|---|---|---|
| 예측 단계를 건너뛸 수 없다 | 예측은 능동 인출을 요구하는 생성형 전략(Brod 2021, 검색 요약) · PRIMM 집단의 사후 검사 우위(Sentance 2019, 검색 요약) · PI에서 개인 투표가 결정적 단계로 서술됨(Tullis & Goldstone 2020, 검색 요약) | 선택 제거는 내재 동기를 소폭 낮출 수 있음(Patall 2008, d ≈ 0.30–0.36, 성인은 더 작음, 열람) · 강제 시 찍기 가능성 — "모르겠다" 선택지로 구분(Webb & Taylor 2014, 열람) | 필수 대 선택을 비교한 실험 없음 |
| 밀린 복습을 끝내야 새 절이 열린다(하루 상한) | 기준 미달 시 교정·재시험 고리가 Bloom 실험 효과의 절반가량(von Hippel 2024, 열람) · 높은 기준이 망각을 줄임(Matayoshi 2025, 초록 열람) | 이탈 사유 상위가 "따라가지 못함·시간"(Kizilcec & Halawa 2015, 2차 인용) · 복습과 새 내용의 시간 경쟁(Lindsey 2014, 검색 요약) · external regulation은 지속과 무관(Howard 2021, 초록) | 복습 관문의 이탈 효과를 본 실험 없음 · 복습 부채와 이탈의 관계를 측정한 연구 없음 |
