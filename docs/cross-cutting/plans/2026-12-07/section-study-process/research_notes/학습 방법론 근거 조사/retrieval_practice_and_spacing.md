# Retrieval practice(testing effect)와 spaced repetition — 근거 조사 노트

> 조사일 2026-12-07. 대상 맥락: 성인 독학자용 CS 학습 사이트, 서술형 질문("왜…", "예측…", "이 장애를 진단…") + 모범답안을 본 뒤 정답/부분/오답 자가 채점, 현재 일정 = 1일 → 3일 → 7일 → mastered(오답·부분은 1일로 리셋).
>
> **확인 수준 표기** (모든 항목 끝에 붙임)
> - `[전문]` = 논문 본문(PDF/HTML)을 직접 열어 해당 수치를 읽음
> - `[초록]` = 초록만 직접 읽음(Europe PMC API·출판사 페이지)
> - `[검색요약]` = 검색 결과가 인용한 초록·본문 조각만 봄(원문 미개봉) — 수치는 재확인 필요
> - `[미확인]` = 원문을 열지 못함. 내 사전 지식에 의한 서술이므로 **근거로 쓰기 전 재확인 필수**
>
> 접근 실패: PubMed(쿠키 요구), SAGE·ACM·PNAS(403), Springer(로그인 리다이렉트), colorado.edu(인증서 오류). 이 때문에 Adesope 2017·Latimier 2021·Agarwal 2021·van Gog & Sweller 2015·Karpicke & Aue 2015·Kang 2014·Rawson & Dunlosky 2022·Ye et al. 2022의 **본문**은 열지 못했다.

---

## 1. Testing effect — 효과 크기, 조절 변인, 전이, 복잡한 자료

### Takeaway
인출 연습은 재학습(restudy) 대비 실험실 g ≈ 0.50, 교실 g ≈ 0.50 수준의 중간 크기 효과이고, 파지 간격이 1일 이상일 때·피드백이 있을 때·recall 형식일 때 더 크다. 새 문항으로의 전이는 평균 d ≈ 0.40이지만 조건(정답 일치·정교화된 인출)이 없으면 d ≈ 0.2로 줄어든다 — 서술형 + 모범답안 피드백이라는 이 사이트의 형식은 효과가 큰 쪽 조건에 해당한다.

### Cited Findings
- **Rowland (2014)**, *Psychological Bulletin* 140(6), meta-analysis. 인출 vs 재학습 전체 효과 **g = 0.50 (95% CI [0.42, 0.58])**, 이질성 큼(I² = 84.35). `[전문]` — [Rowland 2014 PDF](https://courseware.epfl.ch/assets/courseware/v1/fdde2f0aa590bf3b1324077a6bf1540c/asset-v1%3AEPFL%2BDEMO%2B2020%2Btype%40asset%2Bblock/Rowland2014-meta-analysis.pdf) · [DOI](https://doi.org/10.1037/a0037559)
  - 파지 간격: **1일 이상 g = 0.69 [0.56, 0.81]** vs 1일 미만 g = 0.41 [0.31, 0.51]. `[전문]` — 같은 PDF
  - 피드백: **피드백 있음 g = 0.73 [0.61, 0.86]** vs 없음 g = 0.39 [0.29, 0.49]. 피드백이 없어도 효과는 유의. `[전문]`
  - 피드백 시점: 지연 피드백 g = 1.38 (k = 6) vs 즉시 g = 0.66 (k = 46), p = .02 — 저자 스스로 "k가 작고 파지 간격과 교락되어 주의해서 해석"하라고 명시. `[전문]`
  - 초기 인출 성공률(피드백 없는 연구만): **≤50% → g = 0.03 [-0.21, 0.27] (효과 없음)**, 51–75% → g = 0.29, >75% → g = 0.56. 피드백이 있으면 성공률과 무관하게 g = 0.73. `[전문]`
  - 초기 시험 형식: recall 계열이 recognition(g = 0.36 [0.19, 0.52])보다 큼 — 초록도 "initial recall tests yielding larger testing benefits than recognition tests"라고 요약. `[전문]`(recognition 수치) / `[초록]` — [Europe PMC](https://europepmc.org/article/MED/25150680)
- **Yang, Luo, Vadillo, Yu & Shanks (2021)**, *Psychological Bulletin* 147(4), 교실 연구 meta-analysis. 222개 독립 연구·48,478명, **g = 0.499**. 조절 변인: 통제 조건의 학습 전략, 시험 형식 일치, 자료 일치, **교정 피드백 제공**, 시험 반복 횟수, 시행 장소·시점, 처치 기간, 실험 설계. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/33683913) · [DOI](https://doi.org/10.1037/bul0000309)
- **Adesope, Trevisan & Sundararajan (2017)**, *Review of Educational Research* 87(3), meta-analysis. 초록: 연습 시험이 재학습 및 모든 비교 조건보다 유리, 효과는 시험 특성·참가자·결과 구성개념 등에 의해 조절. `[초록]` — [WSU repository](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Rethinking-the-Use-of-Tests-A/99900601154801842) · [DOI](https://doi.org/10.3102/0034654316689306)
  - 규모 118편·272 효과 크기·15,472명, "객관식이 단일 형식 중 가장 효과적", "피드백 효과는 일관되지 않음" — 2차 요약에서만 확인. `[검색요약]`
  - 전체 g = 0.61, 객관식 g ≈ 0.70, 단답 g ≈ 0.48 등의 수치는 흔히 인용되지만 **이번에 원문에서 확인하지 못함**. `[미확인]`
- **Roediger & Karpicke (2006)**, *Psychological Science* 17(3), 무작위 실험 2개(산문, 피드백 없는 free recall). 5분 뒤 시험에서는 반복 학습이 우세, **2일·1주 뒤에는 시험 조건이 우세**(학습조건×파지간격 상호작용 Exp1 ηp² = .35, Exp2 ηp² = .18). 반복 학습 집단이 기억에 대한 자신감은 더 높았음. `[전문]`(통계치) / `[초록]` — [PDF](http://learninglab.psych.purdue.edu/downloads/2006/2006_Roediger_Karpicke_PsychSci.pdf) · [Europe PMC](https://europepmc.org/article/MED/16507066)
- **Karpicke & Blunt (2011)**, *Science* 331, 무작위 실험 2개(과학 텍스트). 1주 뒤 단답 시험(verbatim + inference)에서 인출 연습 M = 0.67 vs concept mapping M = 0.45, **d = 1.50**; Exp 2에서 d = 1.07, 최종 시험이 concept map 작성일 때도 d = 1.01. 학습자는 이 이득을 예측하지 못함. `[전문]` — [PDF](http://learninglab.psych.purdue.edu/downloads/2011/2011_Karpicke_Blunt_Science.pdf) · [DOI](https://doi.org/10.1126/science.1199327)
  - 반론: Mintzes et al. (2011) *Science* comment — 방법론·인식론적 근거로 결론에 이의. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/22034416)
- **Pan & Rickard (2018)**, *Psychological Bulletin* 144(7), 전이 meta-analysis. 192 효과 크기·122 실험·67편(N = 10,382). 전이 전체 **d = 0.40 [0.31, 0.50]**. 전이가 큰 곳: 시험 형식 간, **application·inference 문항**, 의학 진단 문제. 약한 곳: 재배열된 자극-반응 항목, 초기 학습 때 봤지만 시험 안 한 자료, worked example 문제. 조절: 초기·최종 시험의 정답 일치(response congruency) 없으면 d = 0.28, 있으면 0.58; **정답 일치 + elaborated retrieval practice 둘 다 있으면 d = 0.78, 둘 다 없으면 d = 0.21**. 조절 변인을 모두 뺀 PEESE 절편 d = 0.015(= 아무 조건도 없으면 전이 없음). 훈련 반복 1회당 d +0.13(단, 동시 모형에서는 유지되지 않음). `[전문]` — [PDF](https://sc-pan.github.io/pdf/PR_2018.pdf)
- **Agarwal, Nunes & Blunt (2021)**, *Educational Psychology Review* 33, 교실 연구 systematic review. 약 2,000개 초록 스크리닝, 50개 실험·49 효과 크기·n = 5,374, **57%가 중간 이상 효과**; 교육 수준·과목·최종 시험 지연·시험 형식·피드백 시점에 걸쳐 이득; 비-WEIRD 국가 실험은 6%. `[초록]`(같은 논문의 2019 preprint 초록) — [PsyArXiv](https://doi.org/10.31234/osf.io/xe9kv) · [출판본 DOI](https://doi.org/10.1007/s10648-021-09595-9)
- **Dunlosky, Rawson, Marsh, Nathan & Willingham (2013)**, *Psychological Science in the Public Interest* 14(1), review. 10개 학습 기법을 학습 조건·학습자·자료·준거 과제 네 축에서 평가. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/26173288). practice testing과 distributed practice만 "high utility"로 분류했다는 결론은 널리 인용되나 초록에는 없음. `[미확인]`
- **van Gog & Sweller (2015)**, *Educational Psychology Review* 27, 247–264, 의견/선택적 review: element interactivity가 높은 복잡한 자료(특히 worked example 기반 문제 풀이)에서 testing effect가 줄거나 사라진다고 주장. **Karpicke & Aue (2015)**, 같은 호 317–326, 반론: 자료·학습 활동·평가의 복잡도를 혼동했고 element interactivity에 정량 척도가 없으며, 인용된 연구들도 작지만 양(+)의 효과를 보였다고 주장. `[검색요약]`(두 편 모두 본문 미개봉) — [van Gog & Sweller](https://doi.org/10.1007/s10648-015-9310-x) · [Karpicke & Aue](https://doi.org/10.1007/s10648-015-9309-3)

### Inferences
- 이 사이트의 형식(서술형 free-text → 모범답안 제시)은 Rowland의 조절 변인 기준으로 유리한 조합이다: recall 형식, 피드백 있음, 파지 간격 ≥ 1일.
- 질문이 "왜/예측/진단" 유형이면 Pan & Rickard의 "elaborated retrieval practice"와 "application·inference 전이"에 가깝다. 다만 같은 질문을 그대로 반복하면 전이는 d ≈ 0.2 수준으로 예측되므로, 복습 때 **질문 변형(같은 개념, 다른 상황)** 을 섞는 쪽이 근거에 맞다.
- van Gog–Sweller 논쟁과 Pan & Rickard의 "worked example 문제에는 전이가 약함"을 합치면, 절차적 문제 풀이(예: 실제 장애 재현·디버깅 절차)는 질문 회상만으로 충분하지 않을 수 있다 — 직접 실습이 별도로 필요하다는 쪽으로 읽는 것이 안전하다.

### Gaps
- Adesope 2017의 형식별·피드백별 g 수치는 원문 미확인.
- 성인 독학·CS 개념·자가 채점 조합을 직접 다룬 무작위 실험은 찾지 못했다(대부분 대학생·단어쌍·산문·교실).
- 자가 채점의 정확도(서술형 답을 스스로 과대평가하는 경향)에 대한 1차 문헌(Dunlosky & Rawson 2012 "Overconfidence produces underachievement" 등)은 이번에 열지 못했다. `[미확인]`

---

## 2. 피드백 — 즉시 vs 지연, 정답 vs 설명, 인출 실패 시

### Takeaway
피드백은 testing effect를 거의 두 배로 키우고(g 0.39 → 0.73), 특히 **틀렸거나 못 떠올린 항목**에서 결정적이다. 설명형 피드백은 반복 문항에서는 정답 피드백과 같지만 새 문항 전이에서는 더 낫다. 즉시 vs 지연의 우열은 근거가 약하다.

### Cited Findings
- 피드백 유무·시점: 위 Rowland (2014) — 있음 g = 0.73 vs 없음 0.39; 지연 1.38(k = 6) vs 즉시 0.66(k = 46), 교락 경고. `[전문]` — [PDF](https://courseware.epfl.ch/assets/courseware/v1/fdde2f0aa590bf3b1324077a6bf1540c/asset-v1%3AEPFL%2BDEMO%2B2020%2Btype%40asset%2Bblock/Rowland2014-meta-analysis.pdf)
- **Pashler, Cepeda, Wixted & Rohrer (2005)**, *JEP: LMC* 31(1), 무작위 실험(N = 258, 단어쌍, 1주 뒤 시험). **오답 뒤 정답 제시가 최종 파지를 494% 높임**; 정답 뒤 피드백은 (확신 여부와 무관하게) 거의 차이 없음. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/15641900)
- **Kornell, Hays & Bjork (2009)**, *JEP: LMC* 35(4), 무작위 실험 6개. 답을 맞힐 수 없게 설계한 질문에서도 **실패한 인출 시도 뒤 정답을 보는 것이 그냥 읽는 것보다 학습이 좋음**. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/19586265)
- **Butler & Roediger (2008)**, *Memory & Cognition* 36(3), 무작위 실험. 객관식 뒤 즉시·지연 피드백 모두 무피드백 대비 지연 cued recall 정답률을 높이고 lure 침입을 줄임. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/18491500)
- **Butler, Godbole & Marsh (2013)**, *J. Educational Psychology* 105(2), 무작위 실험. 정답 피드백과 설명 피드백은 반복 문항에서 동등, **새 전이 문항에서는 설명 피드백이 우세**. `[검색요약]` — [DOI](https://doi.org/10.1037/a0031026)
- **Karpicke & Roediger (2010)**, *Memory & Cognition* 38(1), 무작위 실험 2개(텍스트). 피드백 있는 시험(지문 재학습)이 없는 시험보다 1주 뒤 파지가 좋음. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/19966244)
- **Wisniewski, Zierer & Hattie (2019)**, *Frontiers in Psychology* 10, meta-analysis(435 연구, k = 994, N > 61,000). 피드백 전체 **d = 0.48**, 이질성 큼, 전달하는 정보 내용이 효과를 크게 좌우. Hattie & Timperley (2007)의 재검증. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/32038429)
- **Mullet, Butler, Verdin, von Borries & Marsh (2014)**, *JARMAC*, 교실 연구: 지연 피드백이 새 문제 전이에 유리했지만 학생은 즉시 피드백을 선호. `[검색요약]` — [WUSTL profile](https://profiles.wustl.edu/en/publications/delaying-feedback-promotes-transfer-of-knowledge-despite-student-/)

### Inferences
- "모범답안을 본 뒤 자가 채점"은 정답 + 설명 피드백을 겸하므로 근거와 일치한다. 모범답안에 **이유(왜 그런가)** 가 들어 있어야 전이 이득(Butler et al. 2013)을 기대할 수 있다.
- 오답·부분 정답일 때 피드백의 가치가 가장 크다(Pashler 2005). 맞힌 항목은 모범답안을 길게 읽게 할 필요가 적다.
- 피드백 없이 성공률이 50% 이하면 testing effect가 사라지므로(Rowland), 모범답안 제시는 선택이 아니라 필수 요소다.

### Gaps
- **Kornell, Bjork & Garcia (2011)** "Why tests appear to prevent forgetting: A distribution-based bifurcation model" (*J. Memory and Language* 65) 원문을 열지 못했다. Rowland 초록이 bifurcation model을 "viable framework"로 언급한 것만 확인. 모형의 요지(피드백 없는 시험은 인출에 성공한 항목만 강화하고 실패한 항목은 그대로 둔다)는 `[미확인]`.
- **Hattie & Timperley (2007)** *RER* 77(1), **Shute (2008)** *RER* 78(1) 원문 미개봉 — 효과 크기(전자의 평균 d ≈ 0.79 등)와 권고는 `[미확인]`.
- Butler, Karpicke & Roediger (2007)의 지연 피드백 결과는 확인 못 함.

---

## 3. Spacing effect — 최적 간격, 망각 곡선, "3–7일" 주장, 1→3→7→mastered 평가, expanding vs equal

### Takeaway
최적 복습 간격은 고정 값이 아니라 **기억을 유지하려는 기간에 비례**한다(1주 유지면 1일, 5–10주면 11–21일, 1년이면 약 3주; 비율로 20–40% → 5–10%). "3–7일 반복하면 익숙해진다"는 주장의 실증 근거는 찾지 못했다. 1→3→7일 일정은 **몇 주 단위 파지**에는 맞지만 그 뒤 복습을 끊으면 수개월 파지는 보장되지 않는다. expanding과 equal 간격의 차이는 없다(g = 0.034) — 중요한 것은 간격의 모양이 아니라 **분산 자체와 복습을 계속하는 기간**이다.

### Cited Findings
- **Cepeda, Pashler, Vul, Wixted & Rohrer (2006)**, *Psychological Bulletin* 132(3), meta-analysis. 184편·317 실험·839 평가. ISI(학습 간격)와 파지 간격이 함께 작용 — **최대 파지를 내는 ISI는 파지 간격이 길수록 길어짐**. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/16719566)
- **Cepeda, Vul, Rohrer, Wixted & Pashler (2008)**, *Psychological Science* 19(11), 무작위 실험(1,354명, 사실 학습, gap 최대 3.5개월, 시험 지연 최대 1년). `[전문]`(preprint PDF) — [eScholarship](https://escholarship.org/uc/item/0kp5q19x) · [초록](https://europepmc.org/article/MED/19076480)
  - 모든 시험 지연에서 gap을 늘리면 성적이 올랐다가 완만히 내려감(비단조).
  - **RI 7 / 35 / 70 / 350일의 최적 gap(실험에 포함된 값 중) = recall 기준 1 / 11 / 21 / 21일**, recognition 기준 1 / 7 / 7 / 21일.
  - 최적 gap은 gap 0 대비 최종 recall **+64% (d = 1.1)**, recognition +26% (d = 1.5). RI별 최적 vs 0일 gap 차이: 7일 d = 0.7, 35일 1.5, 70일 1.7, 350일 2.1.
  - 비율: 1주 지연에서 최적 gap ≈ 지연의 20–40%, 1년 지연에서 5–10%(모형 적합 기준 RI 350일의 최적 gap 23일 = 7%).
  - 저자 결론: "최적 간격은 권장할 수 있는 절대량이 아니라 파지 간격에 크게 의존하는 양" — 얼마나 오래 기억하려는지를 먼저 정해야 한다.
- **Murre & Dros (2015)**, *PLOS ONE* 10(7), 단일 피험자 재현(70시간, 104음절 목록 70개, 20분·1시간·9시간·1일·2일·31일). Ebbinghaus 곡선을 대체로 재현. 31일 savings는 Dros 0.041(학습 시간 증가 보정 시 0.137)로 다른 세 곡선의 "0.20 근처"보다 낮음. **24시간 지점에서 곡선이 위로 튀는 현상**(수면 의존 응고화로 추정하나 미확정). `[전문]` — [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0120644)
  - 주의: 이 곡선은 **무의미 음절, 1회 기준 학습, 복습 없음**의 savings 값이다. 의미 있는 개념 자료에 그대로 옮길 수 없다(추론).
- **Latimier, Peyre & Ramus (2021)**, *Educational Psychology Review* 33, 959–987, meta-analysis(29 연구). **spaced vs massed 인출 연습 g = 0.74**(39 효과 크기), **expanding vs uniform g = 0.034, 유의하지 않음**(54 효과 크기). 이질성 I² ≈ 49%(후속 리뷰의 기술). `[검색요약]`(검색 결과가 인용한 초록 문장) — [DOI](https://doi.org/10.1007/s10648-020-09572-8)
- **Karpicke & Roediger (2007)**, *JEP: LMC* 33(4), 무작위 실험 3개(단어쌍). expanding은 10분 뒤에는 유리(Landauer & Bjork 1978 재현)하지만 **2일 뒤에는 equal 간격이 우세**. 핵심 요인은 간격의 확장이 아니라 **첫 인출을 늦춰 어렵게 만드는 것**. `[전문]`(초록·첫 쪽) — [Europe PMC](https://europepmc.org/article/MED/17576148)
- **Karpicke & Roediger (2010)**, *Memory & Cognition* 38(1), 무작위 실험 2개(텍스트): 1주 뒤 expanding과 equal 사이 **차이 없음**, 반복 인출 자체는 유익. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/19966244)
- **Kang, Lindsey, Mozer & Pashler (2014)**, *Psychonomic Bulletin & Review* 21, 무작위 실험(외국어 어휘, 4주 훈련, 훈련 8주 뒤 최종 시험). 최종 시험 성적은 expanding = equal. 그러나 **expanding이 훈련 기간 전체의 평균 회상률을 훨씬 높게 유지**. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/24744260)
- **Landauer & Bjork (1978)**: expanding 우위를 처음 주장한 원 논문. 직접 열지 않았고 위 Karpicke & Roediger 2007·Kang 2014 초록의 기술로만 확인. `[미확인]`

### 1일 → 3일 → 7일 → mastered 일정에 대한 판정

- 구조: 첫 학습 후 +1일, +4일, +11일에 복습하고 끝. 세 번의 성공적 분산 인출은 포함하지만 **총 기간이 11일**이다.
- Cepeda 2008 기준으로 gap 1–7일은 RI 7–35일에 맞는 범위(최적 1일 → 11일)이고, RI 70일 이상에는 gap ≈ 21일이 최적이었다 `[전문]`. 따라서 이 일정은 **약 1–5주 파지에 맞춰진 일정**이다.
- 비교 가능한 실측(자료는 개념 정의·단답 회상, 대학생):
  - Rawson et al. (2013): successive relearning으로 공부한 개념은 시험 24일 뒤 **60% 이상** 회상 vs 스스로 공부한 개념 20% 미만. `[전문]`(Dunlosky et al. 챕터가 요약) — [UNH PDF](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-successive-relearning-dunlosky-greve-badali-wissman-rawson.pdf)
  - 같은 챕터: relearning 세션 3회를 마친 학생은 **한 달 뒤 약 60%** 회상. `[전문]` — 같은 PDF
  - Rawson et al. (2018): 세 번의 분산 세션에서 각 1회 정답 → 1주 뒤 68% vs 한 세션에서 3회 정답 → 26%. `[검색요약]` — [Rawson & Dunlosky 2022](https://journals.sagepub.com/doi/full/10.1177/09637214221100484)
- **1개월 뒤 예측(추론)**: 위 수치와 구조가 비슷하므로(3회 분산 relearning) 마지막 복습 후 1개월에 **대략 절반~2/3 수준**의 회상이 문헌과 맞는 범위다. 단, 이 사이트의 서술형 "왜/진단" 질문에 대한 직접 측정치는 없다.
- **6개월 뒤 예측(추론)**: 직접 대응하는 수치를 찾지 못했다. Rawson & Dunlosky (2011)가 1–4개월 뒤 파지를 측정했다는 것(초록)까지만 확인했고, 6개월 수치는 없다. 방향만 말할 수 있다 — gap이 RI의 5–10%여야 하는 6개월(≈ 9–18일 이상 간격의 복습이 계속 필요)에 비해 이 일정은 11일째에 복습을 끊으므로, 1개월 수치보다 **뚜렷이 낮아질 것**으로 예측된다. 숫자를 대는 것은 근거 없는 추측이다.
- "3회 성공 후 영구 종료"를 지지하는 문헌은 찾지 못했다. Rawson & Dunlosky (2011)의 권고도 "3회 정답 + **넓게 벌린** relearning 3회"이며 `[초록]`, FSRS·Anki·SM-2는 모두 간격을 계속 늘리며 복습을 유지한다(4절).

### "3–7일 반복해야 익숙해진다"는 주장

- 이 주장을 뒷받침하는 1차 문헌은 **찾지 못했다**. Cepeda 2008은 반대로 "권장할 수 있는 절대적 간격은 없다"고 결론짓는다 `[전문]` — [eScholarship](https://escholarship.org/uc/item/0kp5q19x).
- 가까운 실증적 사실은 둘뿐이다: (a) 1주 파지가 목표면 최적 gap이 1일 `[전문]`, (b) 24시간 지점의 savings 상승(수면 가설) `[전문]` — [Murre & Dros](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0120644). 어느 것도 "3–7일이면 충분"을 뜻하지 않는다.

### Inferences
- 1 → 3 → 7이라는 expanding 형태 자체는 문제가 아니다(expanding ≈ equal, Kang 2014에 따르면 훈련 중 평균 회상률은 expanding이 더 높다). 문제는 **7일 뒤 종료**다.
- 최소 수정안: 7일 뒤에 약 3주, 2개월, 6개월 정도의 긴 간격 복습을 추가(Cepeda의 "수개월~1년 파지에는 약 3주 gap"과 일치). 정확한 숫자는 민감하지 않다(최적 근처에서 곡선이 완만하고, 너무 짧은 쪽이 너무 긴 쪽보다 손해가 크다 — Cepeda 2008 초록의 "at first increased, and then gradually reduced").
- 오답·부분 정답 → 1일 리셋은 "첫 인출을 늦춰 어렵게"(Karpicke & Roediger 2007) 원칙과 충돌하지 않으며 successive relearning의 기준 재도달과 같은 역할이다.

### Gaps
- Ebbinghaus 원 수치(20분 58% → 31일 21% savings)는 이번 추출에서 표를 읽지 못해 `[미확인]`.
- Latimier 2021의 조절 변인(파지 간격·피드백·자료)과 신뢰구간은 본문 미개봉으로 확인 못 함.
- Bahrick 계열의 수년 단위 파지 연구(예: Bahrick et al. 1993, 14·28·56일 간격)는 조사하지 못했다.

---

## 4. 스케줄링 알고리즘 — SM-2, Anki, Leitner, HLR, FSRS/DSR, MEMORIZE

### Takeaway
적응형 알고리즘이 고정 일정보다 **회상 확률을 더 정확히 예측한다**는 근거는 강하지만(HLR MAE 0.128 vs Leitner 0.235; FSRS·RNN 계열의 log loss 우위), **학습 성과를 더 높인다**는 무작위 실험 근거는 거의 없다. 소규모·저빈도 서술형 문항에는 파라미터 학습이 필요 없는 단순 규칙(Leitner/SM-2 식 배수 간격 + 실패 시 리셋)으로 충분하다.

### Cited Findings
- **Settles & Meeder (2016)**, ACL 2016, pp. 1848–1858 (Duolingo). `[전문]` — [ACL Anthology PDF](https://aclanthology.org/P16-1174.pdf)
  - 모형: p = 2^(−Δ/h), ĥ = 2^(Θ·x) (h = half-life, Δ = 마지막 연습 후 경과 시간). Leitner·Pimsleur는 고정 가중치를 쓴 특수한 경우.
  - Leitner 변형: 1·2·4·8·16일 상자, 정답이면 승급, 오답이면 강등.
  - 과거 로그(1,290만 인스턴스) 예측: **MAE — HLR 0.128, Leitner 0.235, Pimsleur 0.445, logistic regression 0.211, 상수 예측(p̄ = 0.859) 0.175**. AUC는 Leitner 0.542가 최고(HLR 0.538). "Leitner 대비 MAE 45% 이상 감소".
  - 무작위 사용자 실험 I(약 100만 명, 6주, HLR vs Leitner): 일일 retention(다음 날 복귀) any +0.3%, lesson +0.3%(둘 다 비유의), **practice −7.3%(유의)**. 실험 II(330만 명, 2주, HLR-lex vs HLR): any **+12.0%**, lesson +1.7%, practice +9.5%(모두 유의).
  - 중요: 측정한 것은 **참여(다음 날 복귀)** 이지 기억 성과가 아니다. 초록의 "engagement 12% 개선"은 HLR의 한 변형 대 다른 변형의 비교다.
- **Tabibian, Upadhyay, De, Zarezade, Schölkopf & Gomez-Rodriguez (2019)**, *PNAS* 116(10), MEMORIZE. 복습 강도를 현재 회상 확률의 함수로 두는 최적 제어 해. 근거는 **무작위가 아닌 natural experiment**: Duolingo 2주 로그(약 1,200만 세션, 약 520만 (사용자, 단어) 쌍)에서 각 일정(MEMORIZE / threshold / uniform)을 가장 가깝게 따른 상위 25% 쌍을 우도로 골라 비교, 지표는 정규화한 경험적 망각률. MEMORIZE 쪽이 유의하게 낮음(Mann–Whitney U, p < 0.05), 본문에 상대 개선 %는 없음. 저자가 인정한 한계: 실제 개입 없음, 2주짜리 데이터, 항목 독립 가정. `[전문]`(Europe PMC full text) — [PMC6410796](https://pmc.ncbi.nlm.nih.gov/articles/PMC6410796/) · [DOI](https://doi.org/10.1073/pnas.1815156116)
- **FSRS / DSR 모형** (Ye 등, open-spaced-repetition). 세 변수: R(retrievability, 회상 확률), **S(stability, R이 100%에서 90%로 떨어지는 간격)**, D(difficulty, 1–10). 성공(Hard/Good/Easy) 시 S는 줄지 않으며 증가폭은 D가 낮을수록·현재 S가 작을수록·**R이 낮을수록(망각 직전에 복습할수록)** 큼. Hard·Easy는 증가폭에 배수로 들어감. 실패(Again) 시 S' = min(S, S_fail). 최신 FSRS-7은 파라미터 34개, 장·단기 stability 2개. 이전 판(FSRS-4.5)은 I(r, S) = (S/FACTOR)·(r^(1/DECAY) − 1)로 간격 계산. `[전문]`(프로젝트 wiki — 1차 문서지만 peer review 아님) — [awesome-fsrs wiki: The Algorithm](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm)
- **SRS benchmark** (open-spaced-repetition). Anki 사용자 약 1만 명·3.5억 리뷰(당일 복습 제외) 예측 정확도. Log loss: RWKV 0.277, LSTM 0.333, **FSRS-7 0.340, FSRS-6 0.346, FSRS-4.5 0.363, HLR 0.469**, 평균 예측(AVG) 0.395. 즉 HLR은 상수 예측보다 나쁨. **이 벤치마크는 예측 정확도만 재며 학습 성과는 재지 않는다.** SM-2·Leitner 행은 표 본문에서 확인하지 못함. `[전문]`(프로젝트 README — 비 peer review) — [srs-benchmark](https://github.com/open-spaced-repetition/srs-benchmark)
- **Anki 매뉴얼**: starting ease 기본 2.50(Good이면 간격 약 2.5배), lapse 뒤 new interval 기본 0(간격 리셋), FSRS desired retention 기본 90%("90% 위로는 작업량이 급증, 97% 위는 감당 불가"). FSRS는 "같은 시간에 더 많이 기억"하게 한다고 기술. `[전문]` — [Anki manual: deck options](https://docs.ankiweb.net/deck-options.html). FAQ는 "같은 retention에 기본 알고리즘보다 적은 복습"이라고 기술. `[검색요약]` — [Anki FAQ](https://faqs.ankiweb.net/what-spaced-repetition-algorithm)
- FSRS vs SM-2 **무작위 비교 실험은 찾지 못함**. 근거는 로그 기반 벤치마크·시뮬레이션과 개인 사례뿐이며, 포럼에는 "항상 Good을 누르면 FSRS가 SM-2보다 복습이 많다"는 반례 보고도 있음. `[검색요약]` — [Anki forum](https://forums.ankiweb.net/t/has-anyone-done-a-live-comparison-of-fsrs-and-sm2-as-implemented-in-anki-it-looks-like-no-so-can-anyone-help-me-set-it-up/34996/16)
- expanding vs equal 차이 없음(g = 0.034, 3절 Latimier 2021)은 "간격의 정확한 형태가 성과를 크게 좌우하지 않는다"는 간접 근거. `[검색요약]` — [DOI](https://doi.org/10.1007/s10648-020-09572-8)

### Inferences — 서술형 CS 질문 + 자가 채점에 맞는 최소 일정
- 근거가 지지하는 것은 (a) 분산 (b) 인출 + 피드백 (c) 실패 항목의 재학습 (d) 복습을 수개월까지 이어가는 것이다. 간격의 미세 조정은 지지 근거가 약하다. 따라서 **학습형(파라미터 최적화) 알고리즘은 과하다** — 문항 수가 수백 개 수준이고 리뷰 로그가 적으면 FSRS 최적화의 이점(개인화 파라미터)을 얻기 어렵다(추론).
- 제안(추론, 직접 검증된 일정 아님):
  - 정답: 다음 간격으로 승급 — **1일 → 3일 → 7일 → 21일 → 60일 → 180일** (대략 ×2.5–3, SM-2/Anki 기본 배수 2.5와 Cepeda의 "장기 파지엔 약 3주 gap"에 맞춤). 180일 뒤에도 "mastered"로 영구 제외하지 말고 긴 간격(예: 연 1회)으로 남기거나 사용자가 명시적으로 은퇴시키게 한다.
  - 부분 정답: 승급하지 않고 **같은 간격 반복 또는 한 단계 강등** (FSRS의 Hard = 성공이지만 stability 증가폭 축소에 대응). 현재의 "부분 → 1일 리셋"은 더 보수적인 선택이며 해롭다는 근거는 없으나 복습량을 늘린다.
  - 오답: 1일로 리셋(Anki 기본 lapse 동작과 동일). 같은 세션 안에서 모범답안을 본 뒤 **한 번 더 스스로 답해 보게** 하면 successive relearning의 "기준 도달"에 해당한다(5절).
- 적응형이 고정형보다 "얼마나" 나은가: 예측 오차로는 큰 차이(MAE 0.128 vs 0.235), 학습 성과로는 **정량 근거 없음**.

### Gaps
- **Ye, Su & Cao (2022)** KDD "A Stochastic Shortest Path Algorithm for Optimizing Spaced Repetition Scheduling" 및 Su et al. (2023) IEEE TKDE 원문 미개봉(ACM 403). 흔히 인용되는 "기존 대비 12.6% 개선" 수치와 측정 방식은 `[미확인]`.
- SM-2 원 문서(Woźniak 1990)와 SuperMemo 측 비교 자료는 열지 않았다. SM-2의 EF 갱신식·초기 간격(1일, 6일)은 `[미확인]`.
- Lindsey, Shroyer, Pashler & Mozer (2014, *Psychological Science*) — 개인화 복습이 학기말 파지를 높였다는 교실 무작위 실험으로 알려져 있으나 이번에 확인하지 못함. `[미확인]` 적응형 > 고정형의 가장 직접적인 성과 근거일 가능성이 있어 후속 확인 가치가 높다.

---

## 5. Successive relearning (Rawson & Dunlosky)

### Takeaway
"한 세션에서 기준(정답 회상)에 도달 + 며칠~주 간격의 재학습 세션 반복"은 단일 세션 학습 대비 d = 1.5–4.2의 큰 이득을 낸다. 첫 세션에서 기준을 높이는 것(3회 정답)의 이득은 재학습이 쌓이면 사라지므로(relearning override), 시간은 **첫 세션의 반복보다 뒤의 분산 세션에** 쓰는 것이 효율적이다.

### Cited Findings
- **Rawson & Dunlosky (2011)**, *JEP: General* 140(3), 무작위 실험 3개(533명, 개념 자료, 단답 회상 10만 건 이상 수기 채점). 초기 기준 1–4회 정답 × 재학습 세션 1–5회, 1–4개월 뒤 cued recall·재학습 속도 측정. 초기 기준과 재학습의 효과는 **subadditive**(재학습이 늘수록 초기 기준 효과 감소). 재학습은 적은 추가 시행으로 장기 파지를 크게 높임. 권고: **초기 3회 정답 + 넓게 벌린 재학습 3회**. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/21707204) · [DOI](https://doi.org/10.1037/a0023956)
- **Vaughn, Dunlosky & Rawson (2016)**, *Memory & Cognition* 44, 무작위 실험 2개(단어쌍, 초기 기준 1–7회, 1주 간격 재학습 4–5회). 높은 초기 기준의 이득은 재학습 세션을 거치며 사라짐(1개월 뒤에도). 결론: 재학습을 할 것이라면 **초기 기준을 높이는 데 시간을 쓰는 것은 비효율적**. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/27027887)
- **Rawson, Vaughn, Walsh & Dunlosky (2018)**, *JEP: Applied* 24(1), 무작위 실험 2개. successive relearning vs 단일 세션 **d = 1.52–4.19**. 초기 lag의 효과는 재학습 전 d = 1.07–1.87 → 재학습 후 d = −.20–.38. `[초록]` — [Europe PMC](https://europepmc.org/article/MED/29431462)
- **Dunlosky, Greve, Badali, Wissman & Rawson**, "Successive relearning" 챕터(*In Their Own Words*). `[전문]` — [UNH PDF](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-successive-relearning-dunlosky-greve-badali-wissman-rawson.pdf)
  - Rawson et al. (2013): 실제 수업에서 시험 성적 약 **+10%p**; Janes et al. (2020) biopsychology에서도 약 10%.
  - 시험 24일 뒤 회상: successive relearning **60% 이상** vs 자율 학습 20% 미만.
  - relearning 3회 뒤 한 달 후 약 60% 회상. 초기 세션에서 1회 정답까지 항목당 약 3분, 재학습 세션에서는 더 빨라짐.
  - 한계: 새로운 확률 문제 풀이(전이)에서는 효과가 작음(**d = .28**), 성적도 50% 이하.
- **Rawson & Dunlosky (2022)**, *Current Directions in Psychological Science* 31(4), review. 세 번의 분산 세션 각 1회 정답 → 1주 뒤 68% vs 한 세션 3회 정답 → 26%(Rawson et al. 2018). `[검색요약]` — [DOI](https://journals.sagepub.com/doi/full/10.1177/09637214221100484)
- 비판: 2023년 *Educational Psychology Review* 논문은 successive relearning 효과가 **자료 노출량과 교락**되는 경우가 많다고 지적. `[검색요약]` — [DOI](https://doi.org/10.1007/s10648-023-09809-2)

### Inferences
- 현재 설계(1일 → 3일 → 7일, 실패 시 리셋)는 사실상 "재학습 세션 3회"로, Rawson & Dunlosky 2011의 **세션 수** 권고와 일치한다. 다른 점은 (a) 간격이 "widely spaced"보다 짧고 (b) 세션 안에서 틀린 항목을 정답이 나올 때까지 다시 시도하는 **기준 도달 절차**가 없다는 것.
- relearning override에 따르면 초기 3회 정답은 필수가 아니다. 세션당 "틀리면 모범답안 확인 → 같은 세션 끝에 한 번 더 시도해 1회 정답"이면 충분하다는 쪽이 최근 근거다.
- 문제 풀이 전이는 d = .28로 작다 — 1절의 "절차적 실습은 별도 필요"와 같은 방향.

### Gaps
- Rawson & Dunlosky 2011의 조건별 파지 수치(1–4개월 뒤 %)와 "widely spaced"의 구체 간격은 본문 미개봉으로 확인 못 함.
- 2022 review 본문 미개봉(403).

---

## 6. 복습 중 힌트·답 보기의 영향, 도움받은 항목의 재일정

### Takeaway
인출을 **시도한 뒤** 답을 보는 것은 해가 없고 오히려 이득이다. 힌트는 답이 추측 가능해질 정도가 아니면 학습을 줄이지 않는다. 그러나 도움 없이 떠올리지 못한 항목은 "성공한 인출"이 아니므로 승급시키지 않는 것이 문헌과 맞다 — 다만 이를 직접 검증한 일정 실험은 찾지 못했다.

### Cited Findings
- 실패한 인출 시도 + 정답 제시 > 단순 읽기: Kornell, Hays & Bjork (2009). `[초록]` — [Europe PMC](https://europepmc.org/article/MED/19586265)
- 오답 뒤 정답 제시가 최종 파지 +494%, 정답 뒤 피드백은 무차이: Pashler et al. (2005). `[초록]` — [Europe PMC](https://europepmc.org/article/MED/15641900)
- 피드백 없이 초기 성공률 ≤ 50%면 testing effect 없음(g = 0.03): Rowland (2014). `[전문]` — [PDF](https://courseware.epfl.ch/assets/courseware/v1/fdde2f0aa590bf3b1324077a6bf1540c/asset-v1%3AEPFL%2BDEMO%2B2020%2Btype%40asset%2Bblock/Rowland2014-meta-analysis.pdf)
- **Vaughn & Kornell (2019)**, *Cognitive Research: Principles and Implications* 4, 무작위 실험 4개. 힌트를 주면 학습자가 재학습 대신 자가 시험을 더 자주 선택했고, 힌트 있는 인출 조건들은 학습량이 동등하며 모두 단순 제시보다 우수(Exp 3). **단, 정답이 추측 가능해지면 힌트가 시험 시행의 효과를 떨어뜨림**(Exp 4). `[검색요약]` — [DOI](https://link.springer.com/doi/10.1186/s41235-019-0187-y)
- 반례: 고교 어휘 학습 연구(Radboud/MPI)에서 힌트 피드백은 정답 제시 피드백보다 낫지 않았고 반복 오류를 줄이지 못함. `[검색요약]` — [MPI publication](https://mpi.nl/publications/item_3159081)
- FSRS: Hard(어렵게 성공)는 성공으로 처리하되 stability 증가폭에 감쇠 배수, Again은 lapse 처리. 낮은 R에서 성공하면 증가폭이 큼. `[전문]` — [FSRS wiki](https://github.com/open-spaced-repetition/awesome-fsrs/wiki/The-Algorithm)
- successive relearning의 기준은 "정답 회상"이며 틀린 항목은 재학습 후 다시 시험. `[초록]` — [Rawson & Dunlosky 2011](https://europepmc.org/article/MED/21707204)

### Inferences
- 힌트를 보고 맞힌 답 = 도움 없는 인출 성공이 아님 → **"부분"과 같은 등급**으로 취급해 승급하지 않고 더 짧은 간격으로 재일정하는 것이 합리적이다(FSRS의 Hard/Again 구분, successive relearning의 기준 개념과 일치). 직접적 실험 근거는 없음.
- 답을 **시도 전에** 보는 것은 인출 시도 자체를 없애므로 재학습(restudy)과 같아진다 → 리셋(오답 처리)이 맞다.
- 힌트는 "답의 일부"가 아니라 "떠올릴 단서"(관련 개념, 질문 재진술) 수준으로 제한해야 Vaughn & Kornell Exp 4의 손실을 피한다.

### Gaps
- "도움받은 항목을 더 빨리 재일정하면 장기 파지가 좋아지는가"를 직접 조작한 실험은 찾지 못했다.
- Finn & Metcalfe (2010) scaffolded feedback, Kornell & Vaughn (2016) review는 열지 못했다. `[미확인]`

---

## 7. 복습 적체(backlog)와 지속성

### Takeaway
복습 적체가 이탈을 유발하는지, 일일 상한이나 "복습을 끝내야 새 진도" 게이팅이 지속성에 득인지 해인지를 직접 측정한 통제 연구는 **찾지 못했다**. 있는 것은 도구 문서의 권고, 사용 실태 조사, Duolingo의 참여 지표 실험뿐이다.

### Cited Findings
- **Anki 매뉴얼**: 복습 상한에 도달하면 대기 카드가 남아도 그날은 더 보여 주지 않음. "밀린 복습이 있으면 **따라잡을 때까지 새 카드 도입을 멈추라**"고 권고. 기본값은 복습 상한이 새 카드에도 적용됨("New cards ignore review limit" 꺼짐) — 즉 기본 동작이 약한 게이팅. "이미 밀렸는데 새 카드를 계속 넣으면 적체가 악화될 수 있다". 새 카드 20장/일 → 복습 약 200장/일 예시. `[전문]`(도구 문서 = 실무 권고, 실증 연구 아님) — [Anki manual](https://docs.ankiweb.net/deck-options.html)
- **Nour & Harris (2025)**, *Cureus*, 의대 1학년 설문(소규모·상관): 67.9%가 주 5일 이상 Anki 사용, 그러나 **75%가 일일 복습을 "전혀/거의" 따라잡지 못함**. `[검색요약]` — [PMC12662189](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12662189/)
- Anki 사용과 성적의 관계는 혼재: Boonshoft 코호트(2023)는 사용 지표와 시험 성적의 상관이 약함. `[검색요약]` — [PMC10403443](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10403443/)
- **Settles & Meeder (2016)** 무작위 실험: 일정 알고리즘 교체만으로 다음 날 복귀율이 변함(practice −7.3% / 후속 변형 any +12.0%). 사용자들은 "특정 단어가 연습해도 금방 decay한다"는 불만을 제기했고 이것이 수정의 동기. → **복습 요구가 체감과 어긋나면 참여가 떨어진다**는 간접 근거. `[전문]` — [ACL PDF](https://aclanthology.org/P16-1174.pdf)
- FSRS desired retention을 90% 위로 올리면 작업량이 급증. `[전문]` — [Anki manual](https://docs.ankiweb.net/deck-options.html)

### Inferences
- 근거가 없으므로 설계 판단으로 다뤄야 한다. 방향성: (a) 오답·부분 → 1일 리셋은 복습량을 늘리는 주된 원인이므로 적체 시 가장 먼저 완화할 지점, (b) 일일 상한은 적체를 숨길 뿐 줄이지 않으므로(Anki 문서) 상한과 함께 "가장 오래 밀린 것부터" 정렬이 필요, (c) 완전 차단형 게이팅은 근거가 없고 Anki의 기본은 "새 항목이 복습 상한을 공유"하는 약한 형태다.
- 복습을 며칠 미뤄도 간격이 길어지는 것일 뿐이며, Cepeda 2008의 비단조 곡선상 최적보다 긴 gap의 손실은 완만하다 → 적체를 "실패"로 표시하기보다 조용히 재일정하는 쪽이 문헌과 충돌하지 않는다.

### Gaps
- 적체 크기 → 이탈, 일일 상한의 효과, 게이팅의 효과를 다룬 무작위·준실험 연구 없음(검색 1회 기준). 2026년 Anki systematic review([Medical Science Educator](https://link.springer.com/article/10.1007/s40670-026-02643-5))가 검색에 잡혔으나 본문을 열지 못했다. `[미확인]`
- 성인 독학자(비의대)의 SRS 지속률 자료는 찾지 못했다.

---

## 현재 설계(1일 → 3일 → 7일 → mastered, 오답·부분은 1일 리셋)에 대한 종합 판정

| 요소 | 근거와의 일치 | 근거 |
|---|---|---|
| 서술형 인출 + 모범답안 피드백 | 일치 (효과 큰 조건) | Rowland 2014 g = 0.73(피드백), recall > recognition `[전문]` |
| 첫 복습 1일 뒤 | 일치 | Cepeda 2008: 1주 파지의 최적 gap = 1일 `[전문]`; Karpicke & Roediger 2007: 첫 인출 지연이 핵심 `[초록]` |
| expanding 형태(1→3→7) | 중립 | Latimier 2021 g = 0.034 `[검색요약]`; Kang 2014 `[초록]` |
| 재학습 3회 | 대체로 일치 | Rawson & Dunlosky 2011 "3 + 3" `[초록]` |
| **7일 뒤 영구 종료(mastered)** | **불일치** | Cepeda 2008: 70–350일 파지의 최적 gap ≈ 21일 `[전문]`; 어떤 알고리즘·문헌도 3회 성공 후 종료를 지지하지 않음 |
| 오답 → 1일 리셋 | 일치 | Anki 기본 lapse 동작 `[전문]`; successive relearning 기준 재도달 `[초록]` |
| 부분 → 1일 리셋 | 근거 없음(보수적 선택) | FSRS는 Hard를 성공으로 처리 `[전문]` |
| 세션 내 재시도 없음 | 보완 여지 | successive relearning의 기준 도달 `[초록]` |
| 같은 질문 반복 | 전이에 약함 | Pan & Rickard 2018: 조건 없으면 d ≈ 0.21 `[전문]` |
