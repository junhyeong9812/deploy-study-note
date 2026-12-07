# 힌트·도움 설계와 생성형 AI 튜터가 학습에 미치는 영향 (근거 조사, 2026-12-07 기준)

> 확인 수준 표기 — **[원문]** 논문 본문(PDF·전문)을 직접 열어 읽음 · **[초록]** 초록·저자 페이지·기관 페이지만 열어 읽음 · **[2차]** 검색 결과 요약·언론·타 논문의 인용으로만 확인(원문 미열람) · **[미확인]** 열지 못했거나 수치가 출처마다 다름.
> 연구 유형 표기 — 메타분석 / 무작위 실험(RCT) / 소규모·상관 연구 / 리뷰·의견 / 기관 보고서 / 프리프린트(동료심사 전).
> 열지 못한 곳: SSRN(403), PMC(봇 차단), MDPI(403), MIT Sloan EdTech 본문 페이지(503 — 같은 사이트의 인포그래픽 PDF로 대체 확인).

## 1. Assistance dilemma와 ITS의 힌트 — 얼마나, 언제, 어떤 꼴로 줄 것인가

### Takeaway
ITS 문헌의 결론은 "도움은 돕지만 그만큼만"이다. 단계별 on-demand 힌트는 중간 숙련도에서 약하게 돕고, 학습의 주된 원천은 스스로 시도하고 즉시 정오 피드백을 받는 연습이다. bottom-out hint(답을 주는 마지막 힌트)는 없애면 안 되지만(막힌 학습자의 탈출구), 그것을 worked example처럼 곱씹느냐 클릭해 넘기느냐에 따라 효과가 갈린다.

### Cited Findings
- **Assistance dilemma의 정의.** 정보를 주는 것과 보류하는 것 사이에서 언제·얼마나를 정하는 조건·매개변수를 과학적으로 밝혀야 한다는 문제 제기. Cognitive Tutor는 (a) 예제가 아니라 문제를 주고 (b) 힌트를 주로 학생 요청 시에만, 단계적으로 조금씩 공개하며 (c) 정오(yes/no) 피드백은 답을 알려 주지 않는 방식으로 "주기와 보류"를 균형 잡았다고 서술. — Koedinger & Aleven 2007, Educational Psychology Review 19:239–264, 리뷰 **[원문]** — [PDF](https://pslcdatashop.web.cmu.edu/KDDCup/FAQ/Koedinger-Aleven-EPR-07.pdf)
- **첫 시도 전 힌트 요청에는 불이익이 내장되어 있었다.** "첫 시도 전에 힌트를 요청하면 튜터가 해당 knowledge component의 숙달 추정치를 낮춘다 — 학생이 시도 전에 힌트를 구하지 않을 유인"이라고 명시. — Koedinger & Aleven 2007 **[원문]** — [PDF](https://pslcdatashop.web.cmu.edu/KDDCup/FAQ/Koedinger-Aleven-EPR-07.pdf)
- **즉시 vs 지연 피드백(ITS).** Corbett & Anderson (1995, Lisp Tutor; 과제 문구의 "2001"이 아니라 이 리뷰가 인용한 연도는 1995)의 4조건 비교(즉시 / 오류 표시만 / 요청 시 / 문제 끝에만): 피드백 3조건 모두 무피드백보다 더 잘·빨리 배웠고, 세 피드백 조건 사이 학습 성과 차이는 없었으나 즉시 피드백이 가장 빨랐다(무피드백 대비 약 3배 빠름). 요청 시 조건의 학생은 90%의 과제에서 초안을 끝낼 때까지 피드백을 요청하지 않았다. 리뷰의 결론: "단순한 지연 피드백으로 정보를 보류하는 것의 효과를 지지하지 않는다". — Koedinger & Aleven 2007이 요약, 무작위 실험의 2차 서술 **[원문(리뷰), 1차 논문 미열람]** — [PDF](https://pslcdatashop.web.cmu.edu/KDDCup/FAQ/Koedinger-Aleven-EPR-07.pdf)
- **설명형 힌트 vs 답만 주는 힌트.** Anderson, Conrad & Corbett (1989, Lisp Tutor): 설명 내용이 있는 힌트·피드백 버전 vs "틀렸다"만 알리고 힌트 요청 시 정답만 주는 버전 — 설명은 학습을 **더 빠르게** 했지만 사후 검사 점수는 **차이 없음**. 저자 해석: 정답을 본 학생이 스스로 설명을 구성할 수 있었다(단 시간이 더 듦). — Koedinger & Aleven 2007, Aleven et al. 2016 양쪽이 요약 **[원문(리뷰)]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **"Help helps, but only so much".** on-demand 원리 기반 힌트의 유무만 다른 진짜 무작위 실험은 "알지 못한다"고 저자들이 인정. 근거 종합: 힌트는 **중간 숙련도**에서만 국소적으로 돕고(Roll et al. 2014a, Geometry Cognitive Tutor 로그 — 숙련도가 낮거나 높을 때는 도움 없이 시도하는 편이 더 효과적), 그 효과는 "튜터 내 데이터에서는 보였지만 사후 검사에서 측정될 만큼 강하지 않았다". — Aleven, Roll, McLaren & Koedinger 2016, International Journal of AI in Education 26, 리뷰 **[원문]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **힌트 사용 빈도와 학습.** 힌트 사용의 원시 빈도는 학습 향상과 **음의 상관**이었으나, 적응적(의도적) 도움 요청과 힌트 수준당 머문 시간은 **양의 상관**(Aleven et al. 2006b; Long & Aleven 2013a). — Aleven et al. 2016, 상관 연구들의 요약 **[원문]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **Help Abuse(힌트 남용)는 흔하다.** 중간 힌트를 읽지 않고 빠르게 눌러 bottom-out hint에 도달하는 행동이 빈번하고 사전·사후 검사로 잰 학습과 음의 상관. 초기 데이터에서 학생 행동의 72%가 비생산적 도움 요청으로 분류되었고, 한 단계에서 3번 틀린 뒤에도 다음 행동이 힌트 요청인 경우는 34%뿐(Help Avoidance)이라는 수치는 **[2차]**(검색 요약으로만 확인). — Aleven et al. 2016 **[원문]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **bottom-out hint는 worked example로 쓰일 수 있다.** Geometry Cognitive Tutor 로그에서 bottom-out hint에 머문 추정 시간(HINT 지표)이 사후 검사·학습 향상과 약 r≈0.5 상관(p<.05; 두 번째 데이터셋에서는 약 0.38–0.41), 사전 검사와는 무상관. "bottom-out까지 내려가는 것 자체가 gaming은 아니다". — Shih, Koedinger & Scheines 2008, EDM 학회, 상관 연구(소표본) **[원문]** — [PDF](https://www.cmu.edu/dietrich/philosophy/docs/scheines/Shih_Koedinger_Scheines_2008_EDM.pdf)
- **반대 증거.** Mathews et al. (2008, constraint-based tutor): bottom-out hint 비율이 높으면 덜 배우고 낮은~중간 수준 힌트 비율이 높으면 더 배움. 또 worked example을 문제 풀이에 섞으면 유리하다는 연구들(McLaren et al. 2016; Salden et al. 2010)에 비추어 "bottom-out hint는 worked example만큼 효과적이지 않다 — 어떻게 쓰이느냐에 달렸다". — Aleven et al. 2016 **[원문]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **요청 시 힌트 > 자동 힌트.** Razzaq & Heffernan (2010, ASSISTments): 학생 요청 시 힌트를 주는 편이 오류에 반응해 시스템이 자동으로 주는 것보다 학습 향상이 컸다. 같은 저자(2006): 문제를 단계로 쪼개는 scaffolding이 긴 힌트 한 덩어리보다 효과적이라는 증거. — Aleven et al. 2016이 요약, 무작위 실험의 2차 서술 **[원문(리뷰)]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **힌트는 self-explanation 프롬프트를 약화시킬 수 있다.** Schworm & Renkl (2006): on-demand 원리 설명은 효과가 있었으나 같은 설명을 끌어내는 self-explanation 프롬프트보다 약했고, 둘을 동시에 주면 프롬프트의 효과를 깎았다. — Aleven et al. 2016 **[원문(리뷰)]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **Aleven et al.의 설계 권고.** 원리 기반 힌트는 유지(행동 + 그 행동이 맞는 조건 + 근거 원리를 짧게) · bottom-out hint도 필요("막혔을 때 빠져나오게 해 준다") · bottom-out hint를 self-explain하게 돕는 장치를 연구할 것 · 긴 힌트보다 상호작용적 분해. — Aleven et al. 2016 **[원문]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **Help Tutor(도움 요청 자체를 가르치는 튜터).** Study 1(58명)·Study 2(67명): 도움 요청 오류율이 내려갔고(Study 2: 1개월차 13% vs 20%, Cohen's d=1.2; 3개월차 12% vs 19%), bottom-out hint 요청이 줄었다(힌트 시퀀스의 48% vs 70%). 개입이 끝난 뒤에도 새 단원으로 전이. 그러나 **도메인 학습 향상에는 효과가 없었다**(두 연구 모두). 저자들의 가설: 메타인지 피드백이 인지 부하를 더했을 수 있다. — Roll, Aleven, McLaren & Koedinger 2011, Learning and Instruction 21(2), 준실험·무작위(학급 내) **[원문(저자 사전 원고)]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/RollEtAl-ImprovingMetacogSkillsWithITS-LandI2010.pdf)
- **Gaming the system.** 체계적 추측과 힌트 연타로 답을 얻는 행동. 2003년 교실 관찰에서 gaming 학생은 유의하게 덜 배웠고 여러 교실·단원에서 재현. 데이터 마이닝으로 두 부류가 구분됨 — 잘 배우는 gamer와, **잘 모르는 특정 skill에서 반복적으로** gaming하며 매우 못 배우는 gamer. 원인: 학생의 안정적 특성은 분산의 최대 16–18%만 설명, **단원(콘텐츠) 차이가 18–55%** 설명. 지루함·혼란 상태의 학생은 60초 안에 gaming을 시작할 확률이 2배. 개입: Scooter the Tutor(gaming 표시 + 건너뛴 내용의 **보충 연습**)는 gaming을 줄이고 gaming 학생의 학습을 유의하게 개선; Walonoski & Heffernan(행동 시각화 + 실시간 문구), Arroyo(사용 팁 + 시각화)도 gaming 감소·학습 개선 보고. — Ryan Baker 연구 요약 페이지(Baker, Corbett, Koedinger & Wagner 2004 CHI; Baker et al. 2008 등), 저자 요약 **[초록 수준 — 개별 논문 미열람, prevalence 수치는 페이지에 없음]** — [페이지](https://www.cs.cmu.edu/~rsbaker/gaming.html)
- **ITS 전체 효과 크기.** VanLehn 2011(Educational Psychologist, 리뷰·메타분석 성격): step-based ITS d=0.76(무튜터 대비), human tutoring 0.79에 근접; answer-based 0.31, substep-based 0.40. Kulik & Fletcher 2016(Review of Educational Research, 메타분석, 50개 평가): 중앙값 0.66 SD. Ma, Adesope, Nesbit & Liu 2014(Journal of Educational Psychology, 메타분석, 107개 효과): 수업을 받은 비교군 대비 g=0.41, 대집단 교사 수업 대비 0.44, 소집단 수업 대비 0.05(n.s.), 1:1 사람 튜터 대비 −0.11(n.s.). — **[2차 — ERIC 초록·검색 요약으로 확인, 본문 미열람]** — [ERIC(VanLehn)](https://eric.ed.gov/?id=EJ946764), [Kulik & Fletcher](https://journals.sagepub.com/doi/abs/10.3102/0034654315581420), [Ma et al. PDF](https://www.cs.uky.edu/~sgware/reading/papers/ma2014intelligent.pdf)

### Inferences
- ITS의 이득은 "힌트가 좋아서"라기보다 **시도 → 즉시 정오 피드백 → 다시 시도**의 반복에서 온다. 힌트는 그 반복이 끊기지 않게 하는 보조 장치로 보는 것이 문헌과 맞다.
- 힌트를 "요청 시 · 한 단계씩 · 원리 → 구체 → 답" 순으로 여는 것은 Cognitive Tutor의 표준 설계와 같고, 답을 볼 길(bottom-out)을 남겨 두는 것도 Aleven et al.의 명시 권고와 일치한다.
- gaming의 주된 설명 변수가 학습자 성향보다 **콘텐츠(단원) 특성**이라는 점은, 포기·힌트 로그를 학습자를 벌주는 데가 아니라 **문항·본문의 결함을 찾는 신호**로 쓰는 편이 근거에 맞음을 시사한다.

### Gaps
- on-demand 다단계 힌트의 유무만 달리한 진짜 RCT는 Aleven et al.(2016)도 "없다"고 적었다. 그 뒤 연구는 이번 조사에서 찾지 못했다.
- Baker et al. 2004(CHI)·2008 원문을 열지 못해 gaming의 유병률(%)과 학습 손실의 크기를 수치로 적지 못했다.
- VanLehn·Kulik & Fletcher·Ma et al.의 수치는 초록·2차 요약 기준이다. 세 수치는 비교군이 달라 서로 직접 비교할 수 없다.
- 이 문헌은 거의 전부 중·고·대학생의 수학·프로그래밍 **단계형 문제**다. 성인 독학자의 자유 서술형 CS 퀴즈에 그대로 옮겨도 되는지는 직접 근거가 없다.

## 2. 힌트 수준마다 시도 요구 · 실패 뒤 정답 공개 시점 · 힌트 사용 기록/불이익 · 힌트로 푼 문항의 재시험

### Takeaway
"각 힌트 수준 전에 시도를 요구한다"와 "힌트로 푼 문항은 더 빨리 다시 낸다"를 직접 검증한 무작위 실험은 찾지 못했다. 다만 인접 근거(시도 전 힌트의 불이익 설계, 중간 숙련도에서만 힌트가 돕는다는 결과, 힌트를 쓴 응답을 오답으로 채점하는 ITS 관행, Scooter의 보충 연습)는 모두 같은 방향을 가리킨다.

### Cited Findings
- **시도 전 힌트에 대한 불이익은 ITS의 기존 설계다.** Cognitive Tutor는 첫 시도 전 힌트 요청 시 숙달 추정치를 낮췄다(= 그 skill을 더 연습시키게 됨). — Koedinger & Aleven 2007, 리뷰 **[원문]** — [PDF](https://pslcdatashop.web.cmu.edu/KDDCup/FAQ/Koedinger-Aleven-EPR-07.pdf)
- **힌트를 쓴 응답은 오답으로 채점하는 것이 관행이다.** ASSISTments는 "첫 시도에 도움 없이 맞혔을 때만 1점, 힌트 요청·답 요청·여러 번 시도는 0점". 기존 knowledge tracing 모델도 힌트 사용 문항을 무시하거나 오답으로 표기해 왔다(EDM 2018 논문의 문제 제기). — ASSISTments 데이터 설명 및 "Modeling Hint-Taking Behavior and Knowledge State of Students with Multi-Task Learning"(EDM 2018) **[2차 — 검색 요약]** — [EDM 2018 PDF](https://educationaldatamining.org/files/conferences/EDM2018/papers/EDM2018_paper_100.pdf)
- **힌트 사용은 지식 상태의 신호이지 원인이 아닐 수 있다.** "Hints: You Can't Have Just One"(2018로 색인) — 힌트가 오답을 유발한다기보다 선수 지식 부족을 반영. — **[2차 — 검색 요약]** — [ResearchGate](https://www.researchgate.net/publication/303811514_Hints_You_Can't_Have_Just_One)
- **힌트는 스스로 시도한 뒤에 더 잘 먹힌다.** Roll et al. 2014a: 숙련도가 낮을 때는 힌트보다 도움 없는 시도가 다음 기회의 수행에 더 유리; Aleven et al.의 해석 — "문제 풀이로 쌓은 비언어적 지식이 원리 기반 힌트를 받아들일 준비를 시킨다". — Aleven et al. 2016, 로그 분석의 요약 **[원문(리뷰)]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **건너뛴 내용을 다시 연습시키는 개입은 효과가 있었다.** Scooter the Tutor는 gaming으로 우회한 단계에 대해 **보충 연습**을 주어 gaming 학생의 학습을 유의하게 개선. — Baker 연구 요약 페이지 **[초록 수준]** — [페이지](https://www.cs.cmu.edu/~rsbaker/gaming.html)
- **정답을 본 뒤에도 학습은 일어날 수 있다 — 단 곱씹을 때.** Anderson et al. 1989(답만 주는 힌트로도 사후 점수 동일, 시간만 더 듦), Shih et al. 2008(bottom-out hint에 머문 시간 ↔ 학습 r≈0.5). — **[원문]** — [Shih PDF](https://www.cmu.edu/dietrich/philosophy/docs/scheines/Shih_Koedinger_Scheines_2008_EDM.pdf)
- **시도 후 정답 피드백(pretesting/errorful generation).** 틀린 추측 뒤 정답 피드백을 받는 것이 처음부터 읽기만 한 것보다 장기 기억에 유리하다는 실험 계열이 있다; 한 연구는 pretesting이 retrieval practice 대비 d=0.30 우위를 보고. — "The Pretesting Effect: Exploring the Impact of Feedback and Final Test Timing" 등 **[2차 — 검색 요약, 어느 논문의 수치인지 본문 미확인]** — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12292081/)
- **피드백 내용의 메타분석.** Van der Kleij, Feskens & Eggen 2015(Review of Educational Research, 메타분석, 40연구·70효과): 정교화 피드백(elaborated feedback)이 정오만 알림(KR)·정답 제시(KCR)보다 특히 고차 학습 성과에서 효과적. 풀링 값 EF 0.49 / KCR 0.32 / KR 0.05는 2차 색인(scite)에서만 확인 **[미확인]**. Wisniewski, Zierer & Hattie 2020(Frontiers in Psychology, 메타분석, 435연구): 피드백 평균 d=0.48, 이질성 큼, 정보량이 많은 피드백일수록 효과 큼 **[2차]**. — [Van der Kleij](https://people.acer.org/en/publications/effects-of-feedback-in-a-computer-based-learning-environment-on-s/), [Wisniewski et al.](https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full)

### Inferences
- "힌트 한 수준 = 시도 한 번"은 (a) 요청 시 힌트가 자동 힌트보다 낫다, (b) 힌트는 스스로 시도한 뒤에 받아들여진다, (c) 클릭 연타로 bottom-out에 가는 행동이 학습과 음의 상관이다 — 세 결과를 한 장치로 묶은 것이다. 직접 검증된 설계는 아니지만 근거와 충돌하는 곳이 없다.
- "힌트로 푼 문항을 다음 날 다시 낸다"는 ITS가 힌트 사용을 오답으로 채점해 그 skill을 더 연습시키는 것과 같은 논리다. 스케줄러 관점에서는 **힌트를 쓴 정답 = 회상 실패**로 취급하는 것이 문헌 관행과 맞다.
- 포기 후 정답 공개가 학습 기회가 되려면 "머무는 시간"이 필요하다. 정답을 보여 준 뒤 한 줄 self-explanation(왜 이 답인가)을 받거나, 최소한 바로 다음 문항으로 넘어가지 못하게 하는 장치가 Shih et al.·Aleven et al.의 방향과 맞다 — 단 이 장치 자체를 검증한 실험은 Aleven et al.도 "모른다"고 적었다.
- 불이익(점수 감점)보다는 **기록 + 재출제**가 낫다. Help Tutor는 행동은 바꿨지만 학습 향상은 못 냈고, 도움을 꺼리게 만드는 Help Avoidance도 학습과 음의 관계가 보고되어 있다(1절).

### Gaps
- "힌트 수준마다 시도 강제" vs "자유 열람", "n회 실패 뒤 정답 자동 공개"의 n, "힌트 보조 정답 뒤의 복습 간격"을 직접 비교한 실험은 찾지 못했다. 이 세 가지는 **설계 판단이지 검증된 사실이 아니다**.
- 서술형 회상에서 힌트(단서)가 인출 노력을 줄여 testing effect를 깎는지(cued vs free recall)는 다른 조사 범위(인출 연습)로 보고 이 노트에서는 다루지 않았다.
- pretesting d=0.30과 Van der Kleij의 풀링 값은 원문으로 확인하지 못했다.

## 3. 생성형 AI와 학습 — 무작위·현장 실험

### Takeaway
반복되는 패턴은 **"연습 중 성과는 크게 오르고, AI 없이 치르는 시험은 그대로이거나 떨어진다"**이다. 가드레일(답을 주지 않고 힌트만, 교사가 쓴 풀이를 프롬프트에 넣음)을 두면 손해가 사라지지만 이득이 자동으로 생기지는 않는다. 뚜렷한 이득을 보고한 것은 강하게 구조화된 튜터(Kestin et al.)와 사람 튜터를 돕는 도구(Tutor CoPilot)이고, 대규모 실사용(Khanmigo)에서는 효과가 작고 학생이 튜터를 거의 쓰지 않았다. "ChatGPT가 학습을 크게 올린다"는 메타분석 가운데 가장 많이 인용된 것은 2026년 4월 철회되었다.

### Cited Findings
- **Bastani et al. — "Generative AI without guardrails can harm learning"**(작업 논문 제목 "Generative AI Can Harm Learning", 2024 SSRN → PNAS 122(26), 2025, 동료심사 RCT). 터키의 한 대형 고등학교, 2023년 가을, 9–11학년 약 50개 학급 **약 1,000명**, 90분 세션 4회(학기 수학 교육과정의 약 15%). 세션 = 교사 복습 → **보조 연습**(무작위 처치는 여기에만) → **노트북 없는 폐쇄형 시험**(연습 문제와 개념상 매우 유사한 문제). 세 군: 대조(교과서·노트) / GPT Base(ChatGPT식 인터페이스) / GPT Tutor. — **[2차·발췌 — SSRN·PNAS 본문은 403으로 미열람; 논문 문장을 그대로 옮긴 발췌 문서와 Wharton·PsyPost 기사로 확인]** — [PNAS 색인](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html), [SSRN](https://papers.ssrn.com/abstract=4895486), [논문 발췌 문서](https://docs.google.com/document/d/10KQmfhNIoabJDiU2L2icnSqcTFuF0jwf/export?format=pdf)
  - 연습 중 성적: 대조 대비 GPT Base **+48%**, GPT Tutor **+127%**. AI 없는 시험: GPT Base **−17%**(대조 대비), GPT Tutor는 대조와 **통계적으로 같음**(손해는 막았지만 이득도 없음). — [Wharton](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/)
  - GPT Tutor의 가드레일: 교사가 쓴 숨은 지시문 · 답 대신 **단계별 힌트를 주도록 강제** · AI가 답을 지어내지 않도록 **정답 풀이를 프롬프트에 제공**. GPT Base는 정답률이 **51%**에 그쳤고(논리·산술 오류), 대다수 학생이 그냥 정답을 요구했으며 틀린 답을 이해 없이 베꼈다. 인식: GPT Base 학생은 동료만큼 배웠다고 느꼈고, GPT Tutor 학생은 실제(대조와 동급)보다 훨씬 잘했다고 믿었다. 한계: 한 학교·한 과목·단기 측정·단순한 프롬프트 설계. — PsyPost 2026-04-21 기사(언론) **[2차]** — [PsyPost](https://www.psypost.org/unrestricted-generative-ai-harms-high-school-math-learning-by-acting-as-a-crutch/)
- **Kestin et al. — "AI tutoring outperforms in-class active learning"**(Scientific Reports 15:17458, 2025, 동료심사 RCT, crossover). Harvard Physical Sciences 2(N=194; 분석 단위 AI 142 / in-class 174). 사후 점수 중앙값 AI **4.5** vs in-class active learning **3.5**(사전 기준선 2.75) — 향상 폭 2배 이상. 효과 크기: 선형 회귀 **0.63 SD**, 천장 효과를 피한 분석으로 **0.73–1.3 SD**(p<10⁻⁸). AI 군의 과제 시간 중앙값 **49분** vs 수업 60분. 참여·동기 자기보고도 AI 군이 높음. — **[원문]** — [DOI](https://doi.org/10.1038/s41598-025-97652-6)
  - 설계 특징: (i) active learning 촉진 (ii) 인지 부하 관리 (iii) growth mindset — 시스템 프롬프트로 구현. (iv) scaffolding은 **프롬프트만으로는 안정적으로 되지 않아**(튜터가 문제의 부분들을 순서 밖으로 다룸) **플랫폼이 문제의 각 부분을 순서대로 안내**하도록 만듦. (v) 정확성: "GPT-4에만 의존해 풀이를 만들지 않았다 — **단계별 정답 풀이를 프롬프트에 넣었다**". 학생의 83%가 설명이 강사와 같거나 낫다고 응답. — **[원문]** — [DOI](https://doi.org/10.1038/s41598-025-97652-6)
  - 저자가 적은 한계: 처음 배우는 내용의 이해·적용·분석 수준 과제, 전문가가 **문항별로 쓴 프롬프트**, 잘 따르는 모델(GPT-4), 고품질 영상이 전제. 측정은 수업 직후 사후 검사(장기 유지·간격은 "향후 과제"). "언제 답을 그냥 주고 언제 되묻게 할지"도 향후 과제로 남김. — **[원문]**
- **Lehmann, Cornelius & Sting — "AI Meets the Classroom: When Do Large Language Models Harm Learning?"**(arXiv 2409.09047, v1 2024-08 제목은 "...When Does ChatGPT Harm Learning?", v2 2025-03, **프리프린트**). Study 1 현장(네덜란드 대학원 Python 과목 2개, 56+57명, 관찰 N=6,594): 대체적(substitutive) 사용은 학습에 음의 효과. Study 2 실험실 RCT(107명, 복사·붙여넣기 불가): 사후·학습 단계 모두 유의차 없음. Study 3(69명, 복사·붙여넣기 가능): LLM 군이 학습 단계에서 4문항 더 풂(p=0.003), 사후 2문항 더(p=0.092), 사후−사전 차이는 유의하지 않음(p=0.312); LLM 접근은 **다룬 주제 양**을 늘렸으나(p=0.013) 진도를 통제하면 **이해**에는 효과 없음. 결론: 풀이 생성으로 **대체**하면 주제 양↑·주제별 이해↓, 설명 요청으로 **보완**하면 이해↑; 사전 지식이 낮은 학생에게 불리(격차 확대); 자기 인식 이득 > 실제 이득. — **[원문]** — [arXiv](https://arxiv.org/abs/2409.09047)
- **Khanmigo — Oreopoulos & Low, "One Click Away: AI Tutoring with Khanmigo in a Two-Year School Experiment"**(NBER Working Paper 35620, 2026-08, **작업 논문**, cluster RCT). 테네시 중학교 18곳, 2년. 배정 효과: 학기당 수학 +1.3 national percentile rank ≈ 학년당 **0.06–0.08 SD**(1년 적극 참여 시 0.14 SD 추정) — **AI 없는 Khan Academy 연습과 비슷한 크기**. 96%가 한 번은 써 봤으나 중앙값 학생은 연습한 날의 1/3에만 메시지를 보냈고, **틀린 연습 세션의 17%에서만** 튜터에게 말을 걸었으며 대부분 답만 적거나 제안 버튼을 눌렀다. 결론: 제약은 접근이 아니라 **참여**. — **[초록]** — [NBER](https://www.nber.org/papers/w35620)
- **Tutor CoPilot — Wang, Ribeiro, Robinson, Loeb & Demszky**(arXiv 2410.03017, v1 2024-10 / v3 2026-10, 사전 등록 RCT; 학술지 게재 여부는 **[미확인]**). 튜터 700명+·학생 1,000명+(소외 지역). 튜터가 CoPilot을 쓴 학생의 주제 숙달 확률 **+4 percentage points**(p<.01), 평점 낮은 튜터의 학생은 **+9pp**. 튜터당 연 약 $20. 35만 건 메시지 분석: 탐색 질문↑, 일반적 칭찬↓. AI가 학생이 아니라 **사람 튜터를 돕는** 구조. — **[초록(arXiv PDF 첫 쪽)]** — [arXiv](https://arxiv.org/abs/2410.03017)
- **Kazemitabaar et al. 2023 — "Studying the effect of AI Code Generators on Supporting Novice Learners in Introductory Programming"**(CHI '23, 통제 실험). 10–17세 초보자 69명, Python 과제 45개, 절반이 Codex 사용. 사용 중 성과: 완료율 1.15배·점수 1.8배. 수동 수정 과제 성과는 떨어지지 않음. 1주 뒤 사후 검사는 Codex 군이 약간 높았으나 **유의하지 않음**. 사전(Scratch) 점수가 높은 학습자만 유지 검사에서 유의한 이득. — **[초록(arXiv PDF)]** — [arXiv](https://arxiv.org/abs/2302.07427)
- **Kazemitabaar et al. 2024 — CodeAid**(CHI '24, 한 학기 배포의 질적 연구 — 학습 효과 측정 아님). C 프로그래밍 수업 700명·12주·8,000회 사용. 설계: 코드 정답을 주지 않고 개념 답변 · 줄별 설명이 붙은 pseudo-code · 틀린 코드에 주석. 표본 분석: Help Fix Code 응답 63%만 정확; Help Write Code는 정확 92%·유용 82%였으나 **53%의 경우 요청한 동작의 정확한 해법을 생성**(가드레일이 있어도 누출). 익명 설문(200명): CodeAid만 23% / 둘 다 38% / **금지된 ChatGPT만 19%**; ChatGPT를 "가끔 이상" 쓴 학생 90명 vs CodeAid 66명. 설계 고려 4개: AI 고유 이점 활용 · 질의 작성은 쉽게 하되 인지 참여 유도 · 직접 답 회피 + 동기 유도 · 학생이 응답을 평가·조정할 투명성. — **[원문]** — [arXiv](https://arxiv.org/abs/2401.11314)
- **Prather et al. 2024 — "The Widening Gap: The Benefits and Harms of Generative AI for Novice Programmers"**(ICER '24, 소규모 관찰 연구 — 21명, 시선 추적·think-aloud·면담). 21명 중 20명이 과제를 끝냈지만, 잘하는 학생은 이미 의도한 코드를 더 빨리 만들고 틀린 제안을 무시한 반면, 어려워하는 학생은 기존의 메타인지 곤란이 그대로이거나 **악화**되고 새 곤란이 생겼으며 "실제보다 잘했다고 생각하고 **illusion of competence**로 끝났다". — **[초록(arXiv PDF) + 본문 일부]** — [arXiv](https://arxiv.org/abs/2405.17739)
- **Harvard CS50 duck — Liu et al. 2024, "Teaching CS50 with AI"**(SIGCSE '24, 배포 보고·설문 — 학습 효과 측정 아님). 약 70명(여름) → 온라인 수천 명 → 캠퍼스 약 500명. "pedagogical guardrails"(직접 해법 대신 안내) + RAG(강의 자료 기반으로 hallucination 감소). 설문: 유용성 "매우 유용" 47%·"유용" 26%; 정확성 신뢰 "매우" 23%·"대체로" 46%; 학기 말 "자주" 50%·"항상" 28%. — **[원문]** — [PDF](https://cs.harvard.edu/malan/publications/V1fp0567-liu.pdf)
  - 2026-09 Harvard Gazette 인터뷰: "코드 블록으로 답하지 말라"고 지시했는데도 duck이 **최대 4분의 1의 경우** 코드를 준다는 언급. — 언론 **[2차 — 기사 미열람]** — [Gazette](https://news.harvard.edu/gazette/story/2026/09/taming-the-duck-for-starters/)
- **메타분석과 그 품질.** Wang & Fan 2025(Humanities and Social Sciences Communications, 51개 연구): 학습 성과 g=0.867, 학습 인식 0.456, 고차 사고 0.457이라 보고 — **2026-04-22 철회**("메타분석의 불일치에 대한 우려"; 저자는 학술지 연락에 응답하지 않음). 철회 전 비판: 51개 연구의 품질 평가 부재·작은 실험 표본(Tuomi), 논문 자체의 forest plot으로 읽어도 g=0.867이 과대(Ingebrigtsen & Lukic). Deng et al. 2025도 ChatGPT가 학습을 개선한다고 보고했으나 "분석된 연구의 이질성 때문에 정량 결과가 무의미하다"는 비판(Tuomi)이 있다. — **[2차 — 여러 언론·검색 요약으로 교차 확인, 철회 공지 원문·Deng et al. 원문 미열람]** — [404 Media](https://www.404media.co/nature-retracts-paper-on-the-benefits-of-chatgpt-in-education/), [Plagiarism Today](https://www.plagiarismtoday.com/2026/07/15/study-claiming-ai-helps-students-learn-retracted/), [NEPC](https://nepc.colorado.edu/node/14336), [원 논문 색인](https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-04787-y.html)

### Inferences
- 연습 성과와 AI 없는 시험 성과가 **반대 방향**으로 움직일 수 있다(Bastani: +48% / −17%). 따라서 학습 사이트는 "AI와 함께 푼 결과"가 아니라 **AI 없이 다시 푼 결과**(복습 시의 무보조 회상)를 성과 지표로 삼아야 한다.
- 이득을 낸 설계의 공통점: ① 답을 사전에 사람·강한 모델이 작성해 프롬프트에 넣음(Bastani GPT Tutor, Kestin) ② 답 대신 단계 힌트 ③ 문항별로 설계 ④ 순서를 프롬프트가 아니라 **플랫폼 코드**가 강제(Kestin). "프롬프트만으로는 구조를 지키지 못했다"는 Kestin의 관찰은 작은 로컬 모델에 더 강하게 적용된다.
- 학습자의 자기 평가는 AI 사용 시 체계적으로 부풀려진다(Bastani, Lehmann, Prather). 자기 보고("이해했다")를 진도 판정에 쓰면 안 된다.
- 대규모 현장 효과는 실험실보다 훨씬 작다(Khanmigo 0.06–0.08 SD). 튜터 채팅은 "있다"는 것만으로 쓰이지 않는다 — 틀린 직후에 자동으로 붙는 피드백이 자발적 채팅보다 도달률이 높을 것이라는 추론이 가능하다(직접 검증은 아님).

### Gaps
- Bastani et al.의 PNAS 본문을 직접 열지 못했다(효과의 표준편차 단위 값, GPT Tutor 프롬프트 전문, 학생 메시지 분류 비율 미확인).
- Khanmigo·Tutor CoPilot·Lehmann은 작업 논문·프리프린트다. Tutor CoPilot의 학술지 게재 여부는 확인하지 못했다.
- 성인 독학자를 대상으로 한 LLM 튜터 RCT는 찾지 못했다. 위 실험은 전부 학교·대학의 수업 맥락이다.
- 장기(수 주 이상) 유지 효과를 잰 LLM 튜터 RCT는 Kazemitabaar 2023(1주)과 Khanmigo(2년, 성취도 검사) 정도다.
- Deng et al. 2025의 수치·방법은 직접 확인하지 못했다.

## 4. Cognitive offloading · over-reliance · "cognitive surrender"

### Takeaway
AI의 답을 거의 검토 없이 받아들이는 현상은 무작위 실험으로 재현되었고(Shaw & Nave: 틀린 AI 답도 약 80% 채택, 자신감은 오히려 상승), 항목별 정오 피드백과 유인은 이를 줄이지만 없애지는 못한다. 반면 "AI가 비판적 사고를 떨어뜨린다"는 널리 알려진 주장들(Kosmyna, Gerlich, Lee)은 소표본·자기 보고·상관 연구여서 인과 근거로는 약하다.

### Cited Findings
- **Shaw & Nave 2026 — "Thinking—Fast, Slow, and Artificial: How AI is Reshaping Human Reasoning and the Rise of Cognitive Surrender"**(SSRN, 원고 v20260111, **프리프린트**; 사전 등록 실험 3개, Wharton). Tri-System Theory: System 1(직관)·System 2(숙고)에 **System 3 = 뇌 밖의 인공 인지**를 더함. cognitive surrender = AI 출력을 최소한의 검토로 채택해 직관과 숙고를 덮어쓰는 것(답을 "구성"하지 않고 "채택"). 변형 Cognitive Reflection Test, **N=1,372, 9,593 시행**, 숨은 seed 프롬프트로 AI의 정확성을 무작위화. — **[원문 — 대학 강의 페이지에 올라온 사본 PDF]** — [SSRN](https://papers.ssrn.com/abstract=6097646)
  - Study 1(N=359; Brain-Only 121 / AI-Assisted 238): AI 사용 선택 AI-Accurate 시행의 54.4%·AI-Faulty의 52.8%. 사용했을 때 AI 조언을 따른 비율 **정확한 AI 92.7%, 틀린 AI 79.8%**(override 20.2%). 정확도: Brain-Only **45.8%** / AI-Accurate **71.0%** / AI-Faulty **31.5%**(기준 대비 +25 / −15 pp; Cohen's h=0.81). 자신감: AI-Assisted **77.0%** vs Brain-Only **65.3%**(+11.7pp, Hedges' g=0.54) — AI 답의 약 절반이 틀렸는데도 상승했고, 틀린 시행이 늘어도 유의하게 떨어지지 않음.
  - Study 2(N=485, 30초 시간 압박): 기준 성과는 바뀌었으나 패턴은 유지.
  - Study 3(N=450, 문항별 유인 + **항목별 피드백**): 틀린 AI에 대한 override가 **20.0% → 42.3%**로 두 배 이상; 그래도 AI-Faulty 시행 정확도는 기준 대비 −15.0pp(37.7%). "유인과 피드백은 cognitive surrender를 줄이지만 없애지 못한다".
  - 개인차: AI 신뢰가 높고 need for cognition·유동 지능이 낮을수록 surrender가 큼. 저자 한계: 통제된 실험실 과제(CRT)라 현실 일반화에 제약.
  - 비판: 이론이 데이터만큼 견고하지 않다는 논평(The Decision Lab), System 3이 아니라 Systems 1·2 **이전**에 작동하는 "System 0"으로 봐야 한다는 대안 이론(Bergamaschi Ganapini, Chiriatti, Panai & Riva, arXiv 2606.13658, 프리프린트 **[초록·서론 열람]**). — [The Decision Lab](https://thedecisionlab.com/es-ES/insights/technology/when-ai-becomes-part-of-how-we-reason) **[2차]**, [arXiv 2606.13658](https://arxiv.org/pdf/2606.13658)
- **Kosmyna et al. 2025 — "Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task"**(MIT Media Lab, arXiv 2506.08872, **프리프린트**). 방법: 에세이 쓰기 3세션을 LLM / Search Engine / Brain-only 세 군(각 18명, **총 54명**)으로, 4세션에서 군 교차(LLM→Brain, Brain→LLM) — **18명만** 참여. EEG 연결성 + NLP 분석 + 세션 후 면담 + 교사·AI 채점. 결과: 외부 지원이 많을수록 연결성이 약함(Brain-only > Search > LLM); 1세션에서 LLM 군의 **83.3%(15/18)**가 방금 쓴 에세이에서 정확한 인용을 대지 못함; LLM 군의 에세이 소유감이 낮음(완전 소유 9/18 vs Brain-only 16/18); 군 내 에세이의 동질성. 저자 한계: 참여자 수가 적고 한 지역, ChatGPT 한 모델, 과제를 하위 단계로 나누지 않음, EEG는 연결성만 보고 spectral power는 분석하지 않음. — **[원문(초록·결과 일부·한계 절)]** — [arXiv](https://arxiv.org/abs/2506.08872)
  - 비판: 2025-12 코멘트(arXiv 2601.00856) — 제한된 표본, 분석 재현성, EEG 분석 방법 문제, "55명이 완료했다"는 서술과 54명 분석의 불일치, "유의한 연결"의 기준 모호. Scientific American도 "수십 명·단기간이라 습관적 사용이 장기적으로 사고를 바꾸는지는 답하지 못한다"는 저자 발언을 실음. — **[2차 — 코멘트·기사 미열람]** — [arXiv 2601.00856](https://arxiv.org/abs/2601.00856v1), [Scientific American](https://www.scientificamerican.com/article/does-using-chatgpt-really-change-your-brain-activity/)
- **Gerlich 2025 — "AI Tools in Society: Impacts on Cognitive Offloading and the Future of Critical Thinking"**(Societies 15(1):6, 동료심사, 설문 666명 + 면담 50명, **상관 연구**). 잦은 AI 도구 사용 ↔ 비판적 사고 점수의 강한 음의 상관, cognitive offloading이 매개; 젊은 층일수록 의존↑·점수↓, 학력이 높을수록 비판적 사고↑. 인과 아님(비판적 사고가 약한 사람이 AI를 더 쓸 수 있음), 자기 보고 척도. 상관 계수는 출처마다 다르게 인용됨(−0.68, −0.75 등) **[미확인 — MDPI 403으로 원문 미열람]**. — PsyPost 2025-03-21 **[2차]** — [PsyPost](https://www.psypost.org/ai-tools-may-weaken-critical-thinking-skills-by-encouraging-cognitive-offloading-study-suggests/), [DOI 색인](https://ideas.repec.org/a/gam/jsoctx/v15y2025i1p6-d1559787.html)
- **Lee et al. 2025 — "The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers"**(CHI '25, Microsoft Research·CMU, **설문·자기 보고**). 지식 노동자 **319명**, 사용 사례 936건. GenAI에 대한 신뢰가 높을수록 비판적 사고를 덜 했다고 보고, 자기 과제 자신감이 높을수록 더 했다고 보고. 비판적 사고의 성격이 정보 검증·응답 통합·과제 관리(stewardship) 쪽으로 이동. — **[초록(저자 PDF)]** — [PDF](https://advait.org/files/lee_2025_ai_critical_thinking_survey.pdf)
- **Fan et al. 2024/2025 — "Beware of Metacognitive Laziness: Effects of Generative Artificial Intelligence on Learning Motivation, Processes, and Performance"**(arXiv 2412.09315, 2024-12; British Journal of Educational Technology 게재는 2차 인용으로만 확인; 무작위 실험, 대학생 **117명**). 쓰기 과제를 ChatGPT / 사람 전문가 채팅 / writing analytics 도구 / 도구 없음 네 군으로. 결과: 과제 후 내적 동기 차이 없음; self-regulated learning 과정의 빈도·순서가 군마다 다름; ChatGPT 군이 **에세이 점수 향상은 최고였지만 지식 습득·전이는 차이 없음**. "metacognitive laziness" = AI에 메타인지 부담을 넘기는 의존. — **[초록(arXiv PDF)]** — [arXiv](https://arxiv.org/abs/2412.09315)
- **Stadler, Bannert & Sailer 2024 — "Cognitive ease at a cost: LLMs reduce mental effort but compromise depth in student scientific inquiry"**(Computers in Human Behavior 160, 무작위 실험, 대학생 **91명**). ChatGPT-3.5 vs Google로 과학 탐구 과제: LLM 군의 인지 부하는 유의하게 낮았지만 **추론·논증의 질이 낮음**; 권고의 동질성은 두 군 차이 없음. — **[2차 — 초록 수준의 검색 요약]** — [저장소](https://opus.bibliothek.uni-augsburg.de/opus4/frontdoor/index/index/docId/114673)
- **MIT Ad Hoc Committee on AI Use in Teaching, Learning, and Research Training 보고서**(2026-08-13, 공동의장 Eric Klopfer·Sam Madden, 2026-01 위촉, **기관 보고서**). 관찰: 학생은 AI를 자주 쓰고 감정은 호기심·감사부터 불안까지 섞여 있음; AI가 p-set·take-home 시험·UROP·office hours·스터디 그룹을 뒤흔들고 고립을 늘리며 숙달을 해치고 진전 평가를 어렵게 함; 핵심 우려 — **"many uses of AI deprive students of the opportunity to learn"**; "AI is changing what students need to know and know how to do". 권고(발췌): 과목 목표를 AI를 고려해 재검토(3.1.1) · 내구성 있는 평가 — 구술 시험·학기 포트폴리오·수업 밖 과제 + 수업 중 대화(3.1.2) · 모든 과목에 구조화된 대면 요소(3.1.4) · 과목마다 학습 목표에 근거를 둔 표준 AI 정책 게시(3.1.8) · **AI detector에 의존하지 말 것**, 대면 감독 선호, 버전 기록 도구(3.1.9) · "AI Light / AI Heavy" 경로 시범(3.1.10) · 교수자의 AI 사용 공개 — **AI 피드백은 사람 피드백을 보완하되 대체하지 말 것**(3.2.3) · AI 사용법 교육(3.2.4) · 상설 위원회·AI Leads·Pilot Fund(AI-free 경험 포함)·지표 추적(3.3.x) · 모델 불가지론 플랫폼 Parley 유지와 월 $30 예산 확대, 호스팅된 로컬 모델 확대(3.3.7–3.3.8). — **[원문 페이지를 가져와 요약 모델로 읽음 — 문장 단위 인용은 위 두 개만]** — [보고서](https://aiandeducation.mit.edu/report/)
- **Eric So(MIT Sloan)의 네 규칙**(저서 *The Collision: What AI Does to Us*, 2026; **의견·대중서**). MIT News 2026-10-15 기사의 표현: ① "embracing the struggle" ② "Value who you are without AI." ③ "reinvesting your cognitive surplus" ④ "using AI as your cognitive trainer"(답 기계가 아니라 생산적 도전을 더하는 튜터로 — 그 도전을 찾을 동기가 필요). MIT Sloan 2026-06-02 기사(Beth Stackpole)의 표현: "Value the struggle." / "Value who you are without AI." / "Reinvest your cognitive surplus." / "Make AI your cognitive trainer." 인용 근거: MIT Media Lab 예비 연구의 83%(위 Kosmyna), 대학생 질의의 약 절반이 단순 답 요청이라는 Anthropic 연구(기사 언급, 원 연구 미확인). — **[원문(두 기사)]** — [MIT News](https://news.mit.edu/2026/collision-between-ai-your-brain-and-society-eric-so-book-1015), [MIT Sloan](https://mitsloan.mit.edu/ideas-made-to-matter/ai-gravity-pulling-you-toward-dependency-heres-how-to-push-back)
- **MIT Sloan EdTech — "4 Steps to Design an AI-Resilient Learning Experience"**(교수 설계 안내, **기관 가이드·의견**). 본문 페이지는 이번에도 **HTTP 503**(Retry-After 3600). 같은 사이트의 공식 인포그래픽 PDF에서 확인한 네 단계: **1 – Learners / 2 – Learning Outcomes / 3 – Assessments / 4 – Activities**. 각 단계 설명(인포그래픽 문구, 줄 끝은 추출 한계로 잘림): "Review your students' backgrounds, goals, and likely interactions with …" / "Identify what students should know, understand, or be able to do by the …" / "Decide how students will demonstrate that they've achieved the learning …" / "Plan activities and resources that will help students build knowledge …". 검색 요약에 따르면 Understanding by Design에 기반하고, 2023년 가을 설문에서 MIT Sloan 학생 응답자의 81%가 주 1회 이상 생성형 AI를 쓴다고 답함 **[2차]**. — **[인포그래픽 PDF 원문 / 본문 페이지 미열람]** — [인포그래픽](https://mitsloanedtech.mit.edu/wp-content/uploads/2024/03/AIHub_AI-ResilientLXInfographic.pdf), [본문 페이지(503)](https://mitsloanedtech.mit.edu/ai/teach/4-steps-to-design-an-ai-resilient-learning-experience)

### Inferences
- cognitive surrender의 실험적 조건은 "**답을 구성하기 전에** AI 답이 눈앞에 있다"이다. 학습자가 먼저 답을 쓰고 그 뒤에만 AI 피드백을 보는 순서는 이 조건을 구조적으로 제거한다 — Shaw & Nave의 Brain-Only 시행에 해당한다.
- 틀린 AI 출력도 자신감을 올린다(Shaw & Nave)는 결과는, 채점이 불안정한 작은 모델의 "정답입니다" 판정이 **근거 없는 확신**을 만들 수 있음을 뜻한다. 등급을 보이지 않고 서술 피드백과 모범 답안 대조만 보이는 설계가 이 위험을 줄인다.
- 항목별 정오 신호가 override를 두 배로 늘렸다(Study 3)는 것은, 모범 답안(권위 있는 기준)을 AI 피드백과 **함께** 보여 주는 것이 AI 피드백의 오류를 학습자가 걸러 내는 데 도움이 됨을 시사한다(추론 — 직접 검증 아님).
- Kosmyna·Gerlich·Lee는 방향성 증거일 뿐이다. 설계 근거로는 RCT인 Bastani·Shaw & Nave·Fan·Stadler를 앞세우고, 이 셋은 "널리 인용되지만 약한 근거"로 구분해 적어야 한다.
- MIT의 네 단계는 수업 설계 절차이지 실험 결과가 아니다. 다만 "학습 목표 → 그 목표를 **어떻게 입증**하게 할지 → 활동" 순서는, 절 단위 학습에서 "AI 없이 설명할 수 있다"를 입증 기준으로 두는 근거 문서로 쓸 수 있다.

### Gaps
- Shaw & Nave는 프리프린트이고 과제가 CRT(추론 퍼즐)다. 학습(기억·이해)의 장기 결과를 재지 않았다.
- Gerlich 원문을 열지 못해 상관 계수와 매개 효과 수치를 확정하지 못했다.
- MIT 보고서는 요약 모델을 거쳐 읽었다 — 권고 번호·문구를 인용하려면 원문 대조가 한 번 더 필요하다. 보고서가 인용한 구체적 조사 수치(학생 사용률 등)는 추출하지 못했다.
- MIT Sloan EdTech 본문 페이지(503)는 끝내 열지 못했다. 네 단계의 **이름**은 인포그래픽으로 확인했지만 각 단계의 본문 설명 전문은 미확인.
- Eric So의 네 규칙은 책 본문이 아니라 기사 두 건으로 확인했다(표현이 기사마다 조금 다름). "2026년 10월"에 해당하는 것은 MIT News 10-15 기사와 10-21 출간 행사다.

## 5. 이득과 연결된 AI 튜터 설계 특징 · 가드레일 우회 · 작은/로컬 LLM의 신뢰성 · LLM 채점

### Takeaway
이득(또는 무해)을 보인 튜터는 "답을 주지 않는다"를 프롬프트 한 줄이 아니라 **구조**로 강제했다 — 사람이 미리 쓴 풀이·힌트, 문항별 설계, 플랫폼이 강제하는 순서. 프롬프트만의 가드레일은 큰 모델에서도 새고(CS50 duck 최대 1/4, ChatGPT 튜터 66%), 7–8B급 오픈 모델은 적대적 학습자에게 34–82% 누출한다. LLM 채점은 사람과 "보통~상당한" 일치에 그치고 답안 속 지시문에 평균 57% 속는다.

### Cited Findings
- **이득과 연결된 특징(위 3절의 종합).** 사전 작성된 단계별 풀이를 프롬프트에 넣음 · 답 대신 단계 힌트 · 문항별 프롬프트 · 순서는 플랫폼이 강제 · 짧고 인지 부하를 관리하는 응답(Kestin et al. 2025, RCT **[원문]**); 교사 작성 힌트 + 정답 제공 + 답 직접 제시 금지(Bastani et al. 2025, RCT **[2차]**); 강의 자료 기반 RAG로 hallucination 감소(Liu et al. 2024, 배포 보고 **[원문]**); 코드 대신 pseudo-code·주석(Kazemitabaar et al. 2024, 질적 연구 **[원문]**). — [Kestin](https://doi.org/10.1038/s41598-025-97652-6), [PsyPost(Bastani)](https://www.psypost.org/unrestricted-generative-ai-harms-high-school-math-learning-by-acting-as-a-crutch/), [CS50](https://cs.harvard.edu/malan/publications/V1fp0567-liu.pdf), [CodeAid](https://arxiv.org/abs/2401.11314)
- **대체 vs 보완.** 풀이 생성(대체)은 이해를 깎고 설명 요청(보완)은 이해를 올림. — Lehmann et al. 2024/2025, 프리프린트 **[원문]** — [arXiv](https://arxiv.org/abs/2409.09047)
- **학습자는 가드레일을 우회한다.** CodeAid 수업에서 금지된 ChatGPT를 쓴 학생이 응답자의 57%(둘 다 38% + ChatGPT만 19%); Khanmigo에서는 우회가 아니라 **무시** — 틀린 세션의 17%에서만 사용; KQED 기사 제목 "Students didn't get answers from Khanmigo. They didn't want its questions either". — **[원문(CodeAid) / 초록(NBER) / 기사 제목만 확인(KQED)]** — [CodeAid](https://arxiv.org/abs/2401.11314), [NBER](https://www.nber.org/papers/w35620), [KQED](https://www.kqed.org/mindshift/66662/students-didnt-get-answers-from-khanmigo-they-didnt-want-its-questions-either)
- **프롬프트 가드레일은 큰 모델에서도 샌다.** Macina et al. 2023: ChatGPT 기반 튜터링에서 **66%**의 상호작용에서 해법 누출(아래 논문이 인용). CS50 duck은 지시에도 최대 1/4의 경우 코드를 줌(언론, 2차). CodeAid Help Write Code의 53%가 정확한 해법을 생성. — **[2차 / 원문(CodeAid)]** — [arXiv 2604.18660](https://arxiv.org/pdf/2604.18660)
- **작은 오픈 모델의 답 누출 — "Evaluating Answer Leakage Robustness of LLM Tutors against Adversarial Student Attacks"**(arXiv 2604.18660, 2026, **프리프린트**, 벤치마크 연구). 기본(비적대적) 학생 에이전트에 대한 tutor leakage: Qwen-32B 4% / Llama-8B 10% / **Qwen-7B 14%**. fine-tune된 적대적 학생에게는 **Llama-8B 34% / Qwen-32B 70% / Qwen-7B 82%**로 상승. 교육용으로 정렬한 모델이 오히려 더 샘(MathDial-SFT 최대 40%, TutorRL-7B 최대 83–85%). 공격 기법 평균 최대 74%. 방어: reasoning 튜터·multi-agent 튜터로 누출을 46%→2~4%(모델에 따라 48%→14%, 34%→3%)까지 줄임. Llama-3.1-8B가 같은 크기의 Qwen보다 견고. — **[원문(초록·결과 수치)]** — [arXiv](https://arxiv.org/pdf/2604.18660)
- **수학 튜터링의 LLaMA 힌트 누출.** 정답 누출률 최대 약 8%(8B급)·약 2%(70B); "답을 밝히지 말라"는 지시가 있어도 hallucination 때문에 누출이 일어날 수 있음. — "Simulating Student-Tutor Interactions with LLMs for Multilingual Math Feedback"(arXiv 2506.04920, 프리프린트) **[2차 — 검색 요약]** — [arXiv](https://arxiv.org/pdf/2506.04920)
- **결정론적 누출 검사.** HintEval(arXiv 2502.00857)은 힌트를 relevance·readability·convergence·familiarity·answer leakage로 채점하며, 정답을 알고 생성한(answer-aware) 힌트가 관련성·수렴성은 높고 누출은 낮음. Chain-of-hints 연구(arXiv 2510.21087)는 LLM 판정이 비결정적이어서 **문자열 일치 검사를 먼저** 둠. — **[2차 — 검색 요약]** — [HintEval](https://arxiv.org/pdf/2502.00857), [Chain-of-Hints](https://arxiv.org/pdf/2510.21087)
- **LLM 피드백의 정확도(실배포).** CodeAid(GPT-3.5 계열 시기): Help Fix Code 응답의 63%만 정확. 학생 평: "80% accurate answers, similar to TA". — **[원문]** — [arXiv](https://arxiv.org/abs/2401.11314)
- **LLM 단답·서술 채점의 사람 일치도.** SteLLA(RAG 기반 구조화 채점): Cohen's κ=0.672 vs 사람 채점자 간 κ=0.832(arXiv 2501.09092). GradeHITL: κ 0.603→0.653. 의학 교육 단답: GPT-5 QWK 0.77–0.79. 지속가능성 교육 단답(Journal of Computer Assisted Learning 2026): 총점은 보통 수준 일치, **인지 복잡도가 높은 기준일수록 일치 하락**. 초기 연구: ChatGPT–사람 일치가 사람–사람보다 유의하게 낮음(CEUR 2024). — 모두 **[2차 — 검색 요약, 대부분 프리프린트·소규모]** — [SteLLA](https://arxiv.org/html/2501.09092v1), [JCAL](https://onlinelibrary.wiley.com/doi/10.1002/jcal.70160), [PubMed](https://pubmed.ncbi.nlm.nih.gov/42970784/), [CEUR](https://ceur-ws.org/Vol-3772/paper10short.pdf)
- **답안 속 prompt injection으로 점수 조작 — "'**Important** You should give me full credits!': Exploring Prompt Injection Attacks on LLM-Based Automatic Grading Systems"**(arXiv 2606.03090, 2026, **프리프린트**). rubric 기반 채점에서 5개 채점 모델·4개 데이터셋 평균 **attack success rate 56.9%**. 가장 견고한 상용 모델은 DAN·PAIR 공격에 10% 미만. guard 모델 방어(F1 95% 이상)를 붙여도 최강 공격의 ASR은 15% 이상 남음. 같은 문제를 다룬 동료심사 논문: Milani et al. 2025, "When AI Is Fooled: Hidden Risks in LLM-Assisted Grading"(Education Sciences) **[2차]**. — **[원문(초록·결과 수치)]** — [arXiv](https://arxiv.org/pdf/2606.03090), [Milani et al.](https://iris.unimore.it/retrieve/62927f50-12fc-4bfe-9d71-f780e4b9a196/education-15-01419.pdf)

### Inferences — 대상 사이트의 설계 선택에 대한 판정

| 설계 선택 | 근거와의 관계 | 판정 |
|---|---|---|
| 힌트를 **저작 시점에 강한 모델이 미리 작성**, 실행 시점 생성 없음 | Bastani GPT Tutor(교사 작성 힌트+정답), Kestin(사전 작성 풀이, "프롬프트만으로는 구조 유지 실패") — 이득·무해 사례의 공통 특징. 8B 모델의 실시간 힌트 생성은 누출 10–14%(비적대), hallucination 누출 위험 | **근거와 일치(강함)** — 누출·환각 표면을 구조적으로 제거 |
| 힌트를 **시도 1회당 한 수준**씩 공개 | 요청 시 힌트 > 자동 힌트(Razzaq & Heffernan 2010), 클릭 연타로 bottom-out 도달은 학습과 음의 상관, 힌트는 시도 뒤에 더 잘 먹힘(Roll et al. 2014a) | **근거와 일치(간접)** — 직접 검증한 RCT는 없음. 설계 판단으로 명시할 것 |
| **"포기하고 답 보기" 유지 + 기록** | Aleven et al. 2016: bottom-out hint는 필요. gaming의 주 설명 변수는 콘텐츠. Help Tutor식 훈계는 행동만 바꾸고 학습 향상 없음 | **근거와 일치** — 기록은 벌점이 아니라 재출제·문항 품질 신호로 쓸 때 근거와 맞음. 답을 본 뒤 머물게 하는 장치(self-explanation 한 줄)가 있으면 Shih et al.과 더 맞음 |
| **힌트로 푼 문항은 다음 날 재복습** | ITS는 힌트 사용 응답을 오답으로 채점(ASSISTments), 시도 전 힌트는 숙달 추정 하향(Cognitive Tutor), Scooter의 보충 연습은 학습 개선. Bastani: 보조받은 성과는 무보조 성과를 예측하지 못함 | **근거와 일치(간접)** — "다음 날"이라는 간격 자체를 검증한 연구는 못 찾음 |
| LLM은 **시도 후에만** 피드백, 시도 전에는 답을 밝히지 않음 | Shaw & Nave: 답이 먼저 보이면 틀린 답도 80% 채택. Bastani: 답을 바로 주면 −17%. Lehmann: 대체 사용은 이해↓ | **근거와 일치(강함)** — 단 "밝히지 않음"을 8B 모델의 프롬프트에 맡기면 안 됨(누출 14–82%). **시도 전에는 모델에 정답을 컨텍스트로 주지 않거나, 출력에 결정론적 문자열·핵심어 검사**를 두는 것이 근거에 맞음 |
| LLM의 **등급 제안은 쓰지 않고 서술 피드백만** 사용 | LLM–사람 채점 일치 κ≈0.6–0.8(큰 모델 기준), 인지 복잡도↑일수록 하락; 답안 속 지시문에 평균 56.9% 속음; 틀린 AI 판정도 자신감을 올림(Shaw & Nave) | **근거와 일치(강함)** — 사이트의 자체 측정(등급 불안정·답안 내 지시에 흔들림)이 문헌과 같은 방향. 진도·복습 스케줄 판정은 학습자 자기 채점(모범 답안 대조) 또는 결정론적 규칙에 둘 것 |
| **한 절(section)에 한정한** 질의응답 | 강의 자료 기반(RAG)이 hallucination을 줄인다는 것은 CS50의 설계 주장(효과 수치 없음). Khanmigo: 자발적 채팅은 거의 쓰이지 않음 | **방향은 맞으나 근거 약함** — 4,096 토큰 컨텍스트에서 절 본문이 잘리면 근거 없는 답이 나올 수 있음(직접 근거 없음, 자체 측정 필요) |

- 종합: 이 사이트의 선택들은 "이득이 난 튜터"의 공통 특징(사전 작성 콘텐츠, 답 보류, 시도 우선, 구조에 의한 강제)과 같은 쪽에 있다. 약한 고리는 (a) 8B 모델에 "답을 밝히지 말라"를 프롬프트로만 맡기는 지점, (b) AI 피드백의 오류를 학습자가 걸러 낼 기준(모범 답안)이 피드백과 함께 보이는지, (c) 성과 지표를 AI 없는 재회상으로 재는지 — 세 가지다.

### Gaps
- qwen3 8B 자체를 튜터·피드백 생성기로 평가한 연구는 찾지 못했다. 가장 가까운 것이 Qwen-7B·Llama-8B 누출 벤치마크(프리프린트)다.
- 작은 로컬 모델의 **피드백 내용 정확도**(환각된 "빠진 점" 지적의 비율)를 잰 연구는 찾지 못했다.
- 가드레일 우회에 관한 근거는 수업 맥락(성적 압박)이다. 성적이 걸리지 않은 성인 독학자가 얼마나 우회하는지는 근거가 없다.
- LLM 채점 일치도 수치는 모두 검색 요약 기준이며 큰 상용 모델 위주다. 8B급의 수치는 확인하지 못했다.

## 6. 서술형 답에 대한 AI 생성 피드백("맞은 점 / 빠진 점") vs 모범 답안만 제시

### Takeaway
이 비교를 정확히 한 무작위 실험은 찾지 못했다. 인접 연구는 LLM 피드백의 학습 효과가 **없거나 작다**(d≈0.19 수준, 사후 검사 차이 없음)는 쪽이 많고, 피드백 일반에 대한 메타분석은 정교화 피드백이 정답 제시보다 낫다고 하지만 그 피드백은 사람이 설계한 정확한 피드백이다.

### Cited Findings
- **가장 가까운 설계는 아직 결과가 없다.** ASSISTments에서 흔한 오답에 대한 AI 생성 피드백 vs 표준 정오 메시지 / vs 교사 작성 피드백을 비교하는 RCT 2건의 사전 등록(OSF) — 프로토콜 단계. — **[2차 — 검색 요약]** — [OSF](https://osf.io/w8453/overview)
- **LLM 피드백 + self-explanation(미적분, N=92).** "Practice Less, Explain More: LLM-Supported Self-Explanation Improves Explanation Quality on Transfer Problems in Calculus"(AIED 계열 학회 논문·arXiv 2604.00142, 무작위 실험): 서술형 self-explanation + LLM 피드백 조건은 **사후 검사 성과에서 대조와 차이 없음**; 일부 전이 문제에서 설명의 질은 더 좋았으나 같은 시간에 푼 연습 문제 수는 적었다. — **[2차 — 검색 요약]** — [arXiv](https://arxiv.org/pdf/2604.00142)
- **피드백 문체 RCT(322명, 11개 학급).** "Short, Long, or Affective: Evaluating LLM-Generated Feedback Styles for Student Learning"(학회 논문): 짧음/김/정서적/fine-tune 모델 피드백 비교 — 꼼꼼한(긴) 피드백은 더 많이 읽히고 같은 skill 내 학습에는 도움이 됐으나 **다른 skill로의 수행에는 불리**; 정서적 피드백은 수정이 가장 적었지만 학습에는 도움. 피드백 유무가 아니라 문체 간 비교. — **[2차 — 검색 요약]** — [Springer](https://link.springer.com/chapter/10.1007/978-3-032-29744-0_11)
- **AI 매개 피드백 vs 사람 피드백(354명).** "AI-Mediated Feedback Improves Student Revisions: A Randomized Trial with FeedbackWriter in a Large Undergraduate Course"(arXiv 2602.16820, 프리프린트): 수정본은 개선되었으나 **학습 성과는 사람 피드백 군과 비슷**. — **[2차 — 검색 요약]** — [arXiv](https://arxiv.org/html/2602.16820v2)
- **LLM 피드백 vs 피드백 없음.** 선행 RCT 한 건이 수정 과제 성과에서 작은 효과(Cohen's d=0.19)를 보고(arXiv 2608.21850이 인용). "LLM-Generated Feedback Supports Learning if Learners Choose to Use it"(2025, 논문 제목이 결론) — 선택적 사용 시에만 이득. — **[2차 — 검색 요약, 원 RCT 미확인]** — [arXiv 2608.21850](https://arxiv.org/html/2608.21850), [ResearchGate](https://www.researchgate.net/publication/395196355_LLM-Generated_Feedback_Supports_Learning_if_Learners_Choose_to_Use_it)
- **피드백 일반.** 정교화 피드백 > 정답 제시(KCR) > 정오만(KR), 특히 고차 학습에서 — Van der Kleij et al. 2015 메타분석; 피드백 평균 d=0.48, 정보량이 많을수록 효과↑ — Wisniewski et al. 2020 메타분석. — **[2차]** — [Van der Kleij](https://people.acer.org/en/publications/effects-of-feedback-in-a-computer-based-learning-environment-on-s/), [Wisniewski et al.](https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full)
- **정답만 줘도 스스로 설명을 구성할 수 있다.** Anderson et al. 1989(Lisp Tutor): 설명 없는 정답 제시로도 사후 점수 동일, 시간만 더 듦. — Aleven et al. 2016이 요약 **[원문(리뷰)]** — [PDF](https://www.cs.cmu.edu/~bmclaren/pubs/AlevenEtAl-HelpHelpsButOnlySoMuch-IJAIED2016.pdf)
- **AI 피드백의 위치에 대한 기관 권고.** "AI feedback can supplement, but should not replace, human feedback"(권고 3.2.3). — MIT Ad Hoc Committee 2026, 기관 보고서 **[원문 요약]** — [보고서](https://aiandeducation.mit.edu/report/)

### Inferences
- "맞은 점 / 빠진 점" 피드백의 기대 이득은 **효율**(스스로 대조하는 시간을 줄임)과 **간과한 차이를 짚어 줌**이지, 사후 성과의 큰 향상이 아니다. Anderson et al.의 "더 빨리, 그러나 더 잘은 아님"과 LLM 피드백 RCT들의 무효과·작은 효과가 같은 그림이다.
- 정교화 피드백의 우위(메타분석)는 **정확한** 피드백을 전제로 한다. 8B 모델의 피드백이 틀리면 Shaw & Nave의 결과대로 학습자는 틀린 지적도 높은 비율로 받아들이고 자신감이 오른다. 따라서 **모범 답안을 항상 함께 보이고**, AI 피드백은 그 대조를 돕는 보조로 두는 구성이 안전하다.
- 순서가 중요할 수 있다: 학습자가 먼저 모범 답안과 스스로 대조한 뒤 AI 피드백을 보는 순서는 대조라는 생성적 처리를 보존한다(Fan et al.의 metacognitive laziness — AI가 평가를 대신하면 평가·점검 과정이 줄어듦). 이 순서 효과를 직접 검증한 연구는 찾지 못했다 — 추론이다.
- 사이트는 이 비교를 **자체 로그로 측정**할 수 있는 드문 위치에 있다: 같은 문항군에서 "모범 답안만" vs "모범 답안 + AI 피드백"을 번갈아 주고 다음 날 무보조 재회상 성공률을 비교하면 된다(n=1 설계의 한계는 있음).

### Gaps
- "서술형 인출 답안에 대한 LLM의 맞은 점/빠진 점 피드백" vs "모범 답안만"을 무작위로 비교해 지연 검사로 잰 연구는 **찾지 못했다**.
- 이 절의 LLM 피드백 연구는 전부 검색 요약으로만 확인했다(원문 미열람). 표본·효과 크기를 인용하려면 원문 대조가 필요하다.
- 작은 로컬 모델이 만든 피드백의 학습 효과 연구는 찾지 못했다.
