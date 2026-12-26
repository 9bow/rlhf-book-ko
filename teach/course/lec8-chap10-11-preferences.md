---
lang: ko
title: "강의 8. 선호도의 본질과 선호도 데이터"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 8"
  right: "Lambert {n}/{N}"
custom_css: |
  .slide--section-break { background: #F28482; }
  :root {
    --colloquium-progress-fill: #F28482;
  }
  .slide--title-sidebar h1 {
    font-size: 2.5em;
    letter-spacing: 0;
  }
  /* Bulleted lists should never be centered (markers float, looks bad).
     Target lists only — leave titles and display-math paragraphs centered. */
  .slide ul, .slide ol, .slide li { text-align: left; }
  /* A/B preference comparison: force both answer cards to fill their column
     evenly so they read as a matched pair, not two ragged chat logs. */
  .slide.poem-ab .colloquium-message { max-width: 100%; width: 100%; padding: 1em 1.1em; }
  .slide.poem-ab .colloquium-conversation { height: 100%; justify-content: center; }
  .slide.poem-ab .colloquium-message-role { font-size: 0.75em; }
  /* Full-bleed image: near-edge figure (98% width), vertically centered,
     with the slide title kept in its normal position. */
  .slide.full-bleed { padding: 60px 13px 24px; }
  .slide.full-bleed h2 { margin-left: 47px; }
  .slide.full-bleed .slide-content { min-height: 0; flex: 1; display: flex; align-items: center; justify-content: center; }
  .slide.full-bleed .slide-content img {
    width: 100%; height: 100%;
    max-width: none; max-height: none;
    object-fit: contain;
  }
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 8. 선호도의 본질과 선호도 데이터

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(10~11장)</p>

---

<!-- layout: section-break -->
<!-- align: center -->

## 점수를 매기기 어려운 능력을 어떻게 개선할까?

---

<!-- layout: section-break -->
<!-- align: center -->

## 좋은 예시를 직접 쓰는 일과 좋은 예시를 골라내는 일 중 어느 쪽이 쉬울까?

---

<!-- class: poem-ab -->
<!-- rows: 22/78 -->
## 어느 시가 더 좋을까? 어느 모델이 더 좋을까?

두 frontier 모델(Claude 3.7 손넷과 ChatGPT with GPT-4o, 2025년 2월)에 동일한 프롬프트를 제공: *"optimistic goldfish에 대한 짧은 시를 작성해줘."* 어느 것이 더 우수한지, 그리고 각각의 모델에서 나왔는지?

===

<!-- row-columns: 50/50 -->

```conversation
size: 0.9
messages:
  - role: assistant
    model: "A"
    content: |
      **The Optimistic Goldfish**

      A little goldfish, bright and bold,
      Swam in circles, dreams untold.
      Though the bowl was small and round,
      Endless wonders still abound.

      "The world is vast," she'd always say,
      "I'll find new joys in every day!"
      No walls could dim her hopeful view,
      For in her heart, the ocean grew.
```

|||

```conversation
size: 0.9
messages:
  - role: assistant
    model: "B"
    content: |
      **The Optimistic Goldfish**

      In a bowl of curved glass,
      Swims a goldfish, bright and bold.
      Three seconds of memory, they say,
      Yet each circuit feels brand new and gold.

      "Today might bring fresh flakes,
      Or perhaps a castle tall.
      What adventure awaits beyond this wall?"
      The optimist in golden hue.
```

---

## 선호도가 정확성보다 우선하는 경우

이전까지의 사후 학습(대부분 SFT, RLVR)은 *정답*이라는 개념을 가졌다 — 수학 문제의 답, 시험에 통과, 검증 가능한 보상.
정답이 없는 경우에 우리는 **선호도**를 선택한다.

예: 어느 시가 더 좋을까? 어느 설명이 더 명확할까? 어느 톤이 더 따뜻할까?

*선호도는 RLHF의 핵심이 되었으며, 정렬 커뮤니티는 "인간의 가치"와 같은 복잡한 목표를 최적화하기 위해 이를 도입했다.*

---

<!-- columns: 40/60 -->
## 이 강의

"선호도"가 어디서 비롯되었는지 추적하고, 그 것이 완전한 문제 설정이 아니라는 점을 주장하며, 오늘의 모델에 사용된 **선호도 데이터**(11장)에 대해 탐구한다.

|||

```box
title: "강의 순서"
tone: accent
content: |
  1. 선호도에 대한 간략한 **역사**와 그 것이 완전한 문제 설정이 아니라는 이유 (10장)
  2. **선호도 데이터** -- 실무에서의 실질적인 균형과 제약 (11장)
  3. **개방된 질문** (부분적으로 합성 데이터와 공유됨)
```

---

<!-- columns: 42/58 -->
<!-- cite-right: lambert2023entangled -->
## 이번 강의 전반부의 바탕이 된 논문

![](assets/history-risks-rlhf.png)

|||

*강화학습과 인간 피드백의 역사와 위험* (2023) [@lambert2023entangled]은 RLHF가 도입한 분야들을 따라 역사적 맥락을 탐구하며, 그 과정에서 어떤 부분이 깨지는지를 질문한다.

- **역사:** RLHF는 철학, 경제학, 최적 제어, 강화학습의 교차점이며, 각 분야는 '선호도'를 다른 방식으로 정의한다.
- **위험:** 그는 비용, 보상, 선호도를 서로 교체할 수 있다고 조용히 간주하지만, 실제로는 그렇지 않다.
- 관념: 우리는 강화학습의 최적화 알고리즘과 설정을 물려받지만, 그에 따른 수렴 보장은 함께 물려받지 못한다.

논문은 RLHF/사후 학습이 기반으로 하는 학술 문헌 내에서 제시된 여러 가정과 전제를 상세히 설명한다.

---

<!-- columns: 58/42 -->
## 또 다른 관점: 목표 불일치

사후 학습에서는 실제로 관심 있는 목표를 직접 최적화하기 어려워 **대리 목표**를 최적화하는 경우가 많습니다.

- **모델 기반 강화학습**: 동역학 모델은 제어 성능을 위한 것이 아니라 예측 정확도를 위해 학습된다. 따라서 더 나은 모델이 더 나쁜 정책을 도출할 수 있다. [@lambert2020objective].
- **RLHF:** 보상 모델은 선호도 분류 정확도를 기반으로 학습되며, 다운스트림 정책 품질과는 무관함 — 동일한 불일치, 한 단계 더 높은 수준 [@lambert2023alignment].

RewardBench 방식의 보상 모델 정확도는 대리 지표를 다시 대리하는 지표입니다. *실제로 무엇을 최적화하는지* 계속 질문하세요.

|||

![](assets/alignment-ceiling.png)

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 선호도 측정과 최적화의 간략한 역사

---

<!-- class: full-bleed -->
<!-- img-align: center -->
<!-- cite-right: lambert2023entangled -->
<!-- notes: The integration of subfields into modern RLHF. Solid links are continuous technical developments; arrows are motivations and conceptual borrowings. Philosophy, economics, control theory, and deep learning each arrive with different assumptions about what a "preference" even is. -->
## 여러 분야의 연구가 RLHF로 이어지기까지

![](assets/rlhf-tree.png)

---

<!-- columns: 62/38 -->
<!-- valign: top -->
## 효용: 논리에서 숫자로

선택을 점수로 평가하는 개념은 오래전부터 존재함. 공통된 핵심: 인간의 욕구를 단일 지표로 축소할 수 있다는 생각

- **포트 로열 논리**(1662): 의사결정 품질 = 결과가 그 확률에 비례하여 가중됨 [@arnauld1861port]
- **벤담의 유희 계산식** (1800년대 초): 삶의 모든 요소를 하나의 복잡하지만 일반적인 척도로 평가한다 [@bentham1823hedonic]
- **라미스** *진리와 확률* (1931): 개인이 확률적 결정을 내릴 때 선호도와 믿음 모두를 수치화한 최초의 연구 [@ramsey2016truth]


> "좋은 것에 도달하거나 나쁜 것을 피하기 위해 해야 할 일을 판단하기 위해서는 그 자체의 좋음과 나쁨뿐 아니라 그가 일어나거나 일어나지 않을 확률도 고려해야 한다." -- 포르트 로얄 논리, 1662년

|||

![*라 로지크, 또는 사고의 예술* (포트 로얄 로지크), 1662](assets/port-royal-logic.jpg)

---

<!-- columns: 64/36 -->
## 폰 노이만-모르겐슈테른 효용 정리(1947년)

**폰 노이만과 모르겐슈테른**(1947년): 선호가 완비성, 이행성, 연속성, 독립성 공리를 만족하면 하나의 **효용 함수**로 표현할 수 있습니다. 이때 합리적 선택이란 **기대 효용**을 최대화하는 것입니다. [@von1947theory].

이 정리가 RLHF에서 보상을 스칼라 하나로 학습하는 근거입니다.

<!-- step -->

실제 RLHF에서는 이 가정들이 거의 성립하지 않습니다.

- 선호도는 레이블을 붙이는 도중에도, 그 후에도 **변합니다**.
- **맥락과 질문을 제시하는 방식**에 따라 달라집니다.
- 과제가 복잡하면 **이행성이 깨질 수 있습니다**.
- **여러 차원**의 선호를 숫자 하나로 압축합니다.

|||

![존 폰 노이만(로스앨러모스 출입증 사진, 퍼블릭 도메인)](assets/von-neumann.jpg)

---


## 브래들리-테리(1952): 점수 기반 비교

비교를 점수로 변환하는 통계 모델 -- 보상 모델의 핵심이 되었다 [@BradleyTerry](5장/강의 2 참조):

$$ P(y_w \succ y_l \mid x) = \sigma\!\big(r(x,y_w) - r(x,y_l)\big) = \frac{e^{\,r(x,y_w)}}{e^{\,r(x,y_w)} + e^{\,r(x,y_l)}} $$

인간의 쌍별 비교를 입력으로 주면, 스칼라 보상을 출력한다
이것이 왜 RLHF가 **선호도 데이터**를 필요로 하는지(그리고 그 안에서 결함이 나타난다)

---

## 하나의 스칼라 선호도, 여러 특성

보상 모델은 다음과 같은 모든 것을 하나의 숫자로 압축한다

- 도움이 되는가, 솔직함, 해로함, 톤, 형식, 길이, 맛...
- 평가자의 심리와 문화, 사용한 인터페이스
- 비교의 *프레임*이 그들에게 유도한 방향

우리는 그 숫자에 대해 거의 완전하게 최적화를 수행하지만, 완벽하게 할 수는 없습니다! 항상 트레이드오프가 존재합니다.

---

<!-- columns: 64/36 -->
## 효용 이론의 한계

효용을 수학적으로 정의한 직후부터 사회 선택 이론(여러 사람의 선호를 종합하는 방법을 연구하는 분야)과 경제학에서 그 한계가 드러났습니다.

- **Arrow의 불가능 정리** (1950): 투표 규칙이 개인의 선호를 집단 선호로 집합하는 데 있어 몇 가지 기본 공정성 기준을 만족할 수 없다 [@arrow1950difficulty]
- **Sen**, *행동, 선택 및 가치* (1973): 선택 ≠ 선호; 드러난 선호 이론은 너무 단순하다 [@sen1973behaviour]
- **Hirschman**, *단순성 반대* (1984): 사람들은 자신의 선호에 대한 *선호를 가진다* — 따라서 선호는 측정되지 않을 수 있다 [@hirschman1984against]

|||

![케네스 애로(위키미디어 공용, CC BY 3.0)](assets/kenneth-arrow.jpg)

---

<!-- columns: 58/42 -->
<!-- cite-right: conitzer2024social -->
## 참고: AI 정렬과 사회 선택 이론

만약 선호도를 집계하는 것이 어려운 부분이라면, **사회 선택 이론**은 그 문제를 연구하는 분야이며, 정렬에 자연스러운 관점이다.

*사회 선택은 다양한 인간 피드백을 다루는 AI 정렬에 지도적 역할을 해야 한다*.
- 2024년에 참여한 논문에서는 다양한 인간 피드백을 집계하는 데 사회 선택이 지도적 역할을 해야 한다고 주장함. [@conitzer2024social].
- 누가 선호도를 가지는가? 의견이 달라지는 레이블러들을 어떻게 결합하는가?
- (내가 더 오래 시간을 들였던 한 가지 깊은 문제다.)

|||

![](assets/social-choice-alignment.png)

---

<!-- columns: 64/36 -->
## 선호도는 시간과 맥락에 따라 안정적이지 않다

심리학과 행동 경제학에서:

- 선호도 **드라이프** -- 시간, 감정, 경험에 따라 변화한다 [@pettigrew2019choosing]
- 선택은 내면 순위만이 아니라 상황과 프레임에 의해 형성된다 [@gilbert2022choices]

"라벨을 수집하고 나중에 반복해서 학습"에 대한 문제점

|||

![전망 이론의 가치 함수. *같은* 결과도 기준점에 따라 가치가 달라집니다. 가치는 고정된 순위보다 상황을 제시하는 방식에 좌우됩니다(위키미디어 공용, CC BY-SA 3.0).](assets/prospect-value-function.png)

---

<!-- columns: 62/38 -->
## 또 다른 뿌리: 최적 제어와 강화학습

동시에 보상 최적화를 위한 기계가 성숙하였다

- **벨만** (1957): MDP 및 동적 프로그래밍 [@bellman1957markovian] → "최적 제어"/제어 이론의 기원
- **스UTTON** (1988): 시간차 학습을 통한 신뢰할당 [@sutton1988learning] (많은 과거 데이터를 사용하지 않고)
- **웨이트슨** (1992): Q-학습 [@watkins1992q] (가치 학습)
- **DQN**(2013): 대규모 심층 강화학습 [@mnih2013playing]. **AlphaGo와 AlphaZero**(2017): 자기 대국으로 최고 수준에 도달 [@silver2017mastering]. 강화학습의 효과를 입증했습니다.

참고: 이러한 보장은 **단일, 폐쇄형 보상**을 가정한다!

|||

![이세돌과 AlphaGo의 제4국(2016년, Wikimedia Commons, CC BY-SA 4.0)](assets/alphago-game4.jpg)

---

## 비용 ≠ 보상 ≠ 선호도

이 세 가지는 **본질적으로 다르다**고 할 수 있으며, 현대 사후 학습의 발전을 통해 그들을 교체 가능하게 간주했다 [@lambert2023entangled].

- **비용**은 제어에서 비롯되며, 물리적, 측정 가능하고 주어진 요소이며, 종종 최적성 또는 경계가 명확하다
- **보상**은 심리학적 요소이며, 강화학습의 편의성에 기반하여, 최대화할 수 있는 스칼라 신호를 제공한다
- **선호도**는 인간적이고 관계적이며, 불안정하다 — *명백히 스칼라가 아니라는 점*에서 특히 그렇다

선호도를 보상으로 축소함으로써 최적화 형식을 실현 가능하게 했지만, 이는 RLHF 및 선호도 데이터에서 해결되지 않는 "편향"의 근본 원인 중 하나다.

---

## 비용 ≠ 보상 ≠ 선호도

이 세 가지는 **본질적으로 다르다**고 할 수 있으며, 현대 사후 학습의 발전을 통해 그들을 교체 가능하게 간주했다 [@lambert2023entangled].
심층 강화학습의 이론은 고정된, 닫힌 형태의 보상(MDP)에 존재한다(예: 게임, 제어).

- 학습한 보상 모델은 실제 보상을 근사하는 *잡음이 있고 계속 변하는 대리 지표*입니다.
- 역강화학습(Inverse RL) — 행동에서 보상을 학습하는 것 —은 개념적으로 유사하지만, RLHF 실천에서 이상하게 배제되고 있다. [@ng2000algorithms].
- 따라서 강화학습의 최적화 알고리즘을 물려받되, 그 보장은 물려받지 못한다.


---

## "보상"이란 무엇인가

> *RL 시스템에서의 보상은 주요 보상에 해당하며, 이는 동물에서 번식 성공과 관련이 있는 보상이 진화 과정을 통해 고정되어 있는 것으로 간주된다. … 더불어 가치 함수를 형성하는 RL 시스템들은 효과적으로 조건화된 또는 부가적인 보상 과정을 만든다. 여기서 주요 보상의 예측자가 자체로 보상 역할을 한다. 그 결과, 가치 함수의 지역적 지형은 시스템의 선호 행동을 지도한다. 즉, 더 높은 가치를 가진 상태로의 전이를 유도하는 결정이 내려진다. 가치 함수의 그래디언트는 동기 유도와 매우 유사한 관계를 가진다.*

-- Singh 등(2009) [@singh2009rewards]

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 선호도 데이터 수집의 현실적인 제약과 절충점

---

## 처음으로 돌아가서: 선호도 데이터를 수집하는 이유

좋은 답변을 판단하는 것은 생성하는 것보다 훨씬 쉬움 — 인간(및 모델)은 좋은 답변을 작성하기 전에, 두 답변 중 더 좋은 것을 정확히 판단할 수 있음. 좋은 답변을 생성할 수 없는 경우가 많지만, 어느 것이 더 좋은지에 대한 힌트를 인식할 수 있음.

그러나 이러한 데이터를 수집하고 처리하는 것은 현대 사후 학습 파이프라인에서 가장 투명하지 않은 부분임.

매우 적은 수의 공개 모델이 수집 방법과 함께 인간 선호도 데이터를 완전히 공개함 — 최고의 예는 NVIDIA의 **HelpSteer** 데이터셋 (오픈 Nemotron 모델들에 대한 배경) [@wang2024helpsteer2; @wang2024helpsteer2p; @wang2025helpsteer3].

---

## 예시 데이터 수집 인터페이스


---

<!-- img-align: center -->
<!-- cite-right: bai2022training -->
<!-- img-fill -->
## 인터페이스 1: 연구 데이터 수집 (Anthropic의 초기 Claude 모델)

![Anthropic 연구팀에서 제안한 초기 선호도 수집 인터페이스: 전체 대화를 검토한 후 평가. Bai et al., 2022 (CC-BY).](assets/anthropic-interface.png)

---

<!-- img-align: center -->
<!-- img-fill -->
## 인터페이스 2: 프로덕션에서 A/B 테스트 (ChatGPT 사용자 데이터)

![다른 ChatGPT beta 모델에서 나온 두 응답이 옆으로 배치됨. 응답은 매우 유사함 — 선호도 데이터가 노이즈를 포함하고 정확히 맞추기 어렵다는 점을 다시 상기시킴.](assets/chatgpt-ab-test.jpeg)

---

<!-- img-align: center -->
<!-- cite-right: chiang2024chatbot -->
<!-- img-fill -->
## 인터페이스 3: 무승부를 허용하는 쌍별 비교(Chatbot Arena 공개 평가)

![Chatbot Arena 인터페이스의 초기 버전: 두 개의 비교와 무이점 옵션 포함.](assets/chatbotarena.png)

---

<!-- img-align: center -->
<!-- img-fill -->
## 인터페이스 4: 한 비트로 평가하기(Ai2 데모 등)

![아이2의 연구 디모에서의 상/하 투표 -- 방향성 있는 최소 신호.](assets/up-down-vote.png)

---

<!-- img-align: center -->
<!-- img-fill -->
## 인터페이스 5: 여러 후보 중 하나 선택하기(이미지 모델의 기본 방식)

![생성된 이미지 중 선택 -- 텍스트 외의 선호도 데이터. 모든 인터페이스는 자신이 수집하는 선호도를 형성한다.](assets/midj.jpeg)

---

<!-- rows: 42/58 -->
## 순위 매기기와 점수 매기기

**평점**: 응답 하나를 독립적으로 평가한 점수입니다(예: 1~5점). 메타데이터로 유용합니다.

**순위**: 응답을 상대적으로 비교하며 리커트 척도를 자주 씁니다. 초기 Claude는 8점 척도를 썼고 [@bai2022training], UltraFeedback은 평점이 높은 응답과 낮은 응답을 짝짓습니다. [@cui2023ultrafeedback].

실제로는 대부분 두 응답의 순위를 선호와 비선호로 나눠 브래들리-테리 손실로 학습하고(강의 2, 5장) 평점은 별도로 보관합니다.

===

<!-- row-columns: 50/50 -->

```conversation
size: 0.85
messages:
  - role: user
    content: |
      **Rating:** "Rate this completion 1-5."

      *"Paris is the capital of France, known for the Eiffel Tower."*
  - role: assistant
    model: "Annotator"
    content: |
      **4 / 5**
```

|||

```conversation
size: 0.85
messages:
  - role: user
    content: |
      **Ranking:** "Which response is better?"

      **A:** *"Paris."*  ·  **B:** *"Paris -- the capital since 987, home of the Eiffel Tower."*
  - role: assistant
    model: "Annotator"
    content: |
      **B > A**
```

---

## 리커트 척도란?

**Likert 스케일**은 선호도를 순서가 있는 평가로 기록하며, 단순히 어느 답변이 더 우수한지를 넘어서 **얼마나 더 우수한지**를 평가하고, 대칭적인 스케일에 중립적인 중간 값을 선택할 수 있다. (심리학자 Rensis Likert(1932) 이후 도입된 '강하게 동의 ... 강하게 동의하지 않음' 설문 도구를, 두 항목 간의 선호도 비교에 재사용함)

**5점 스케일에 동의** (LMArena 스타일): 평가자는 "약간 동일하다"고 말할 수 있다.

| 1 | 2 | 3 | 4 | 5 |
|:---:|:---:|:---:|:---:|:---:|
| **매우 더 나은** | 더 나은 | *동의* | B가 더 나음 | **B가 훨씬 더 나음** |

**8점 무제한** (이전 Claude [@bai2022training]): 방향을 강제한다.

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **A>>>B** | | | A>B | B>A | | | **B>>>A** |

점수의 수와 동점 여부는 모두 데이터 수집에 영향을 미치는 설계 선택지다.

---

<!-- class: poem-ab -->
<!-- rows: 62/38 -->
## 구조화된(합성) 선호도 데이터

구조가 있는 도메인에서는 선호 쌍을 자동으로 생성할 수 있다.

- **수학**: 올바른 해 ≻ 잘못된 해.
- **지시 준수 (IFEval 스타일)**: 프롬프트를 두 번 실행 — 제약 조건 포함과 제약 조건 없이 — 제약을 준수하는 것을 선호한다. 제약은 코드로 검증되므로 라벨은 자동으로 생성된다.

이 좁은 영역에서 구조화된 쌍은 품질 평가를 받은 선호도보다 우월할 수 있다 [@lambert2024t].
이것은 단순한 형태의 *합성* 선호도 데이터이다 -- 제12장/강의 7

예시 프롬프트: *"바다를 설명해 보세요. **모든 소문자로 응답하세요.**"*

===

<!-- row-columns: 50/50 -->

```conversation
size: 0.8
messages:
  - role: assistant
    model: "Chosen (sampled with the constraint) ✓"
    content: |
      the ocean covers most of our planet, a restless sheet of salt water...
```

|||

```conversation
size: 0.8
messages:
  - role: assistant
    model: "Rejected (sampled without the constraint) ✗"
    content: |
      The ocean covers most of our planet. It is a restless sheet of salt water...
```

---

## 두 응답의 선호도 비교를 넘어

양쪽 비교는 관례일 뿐 법칙이 아니다. 대안으로:

- **방향성 / 단일비트** 라벨(좋음/나쁨), 카하먼-트버스키 최적화(KTO)를 사용하여 학습 [@ethayarajh2024kto].
- **토큰 수준 / 세부적** 피드백 [@wu2024fine]: 특정 토큰이나 토큰 스피안을 좋거나 나쁘게 라벨링
- **자연어** 피드백 -- 라벨이 아닌 글로 작성된 비판 [@chen2024learning].

더 풍부한 신호, 더 복잡한 수집(실제 적용에서는 자주 사용되지 않음)

---

<!-- columns: 56/44 -->
## 데이터 공급 및 계약

![여러 차례에 걸쳐 사람이 작성한 데이터를 납품받는 일반적인 계약(약 50만 달러)에서는 초기에 목표와 방법을 구체화하면서 첫 납품분의 상당 부분을 버립니다. 더 큰 계약은 양상이 크게 다를 수 있습니다.](assets/pref-data-timeline.png)

|||

접근은 관계 기반: 제조업체는 공급이 제한적이며, 큰 예산과 알려진 브랜드를 선호한다. 수백만 달러가 지출되며 일부는 낭비되며, 소수의 팀만 인간 데이터를 완전히 활용할 수 있는 자원을 가지고 있다. 계약은 이러한 데이터를 공개하는 데 제한을 두는 경우가 많다.

오늘날 산업은 환경 등 여러 요소로 더 복잡해졌지만, 단순한 인간 선호도 데이터를 처리하더라도, 이를 통합할 수 있는 견고하고 기존의 사후 학습 절차가 필요하다.

---

<!-- columns: 56/44 -->
<!-- cite-right: ouyang2022training -->
## 데이터 수집을 위한 라벨러 지침

계약이 체결되면 구매자와 공급자는 각 작업에 대한 **상세한 지시사항**을 합의한다 -- 일반적으로 실험실 외부에서 볼 수 없다.

- 첫 번째 공개 사례 중 하나: OpenAI는 2022년에 전체 **InstructGPT** 라벨링 지시사항을 공개했다 [@ouyang2022training]. 이는 이후 삭제되었지만, 나는 이를 회복하였다.
- 유용하고 진실하며 위험하지 않은 순위를 매기는 데 대한 지침 페이지들 -- 실제로 라벨링을 결정하는 기준이다.
- [**PDF 다운로드**](https://rlhfbook.com/assets/instructgpt-instructions.pdf) (rlhfbook.com에 미러 제공)

|||

![InstructGPT "최종 라벨링 지침" (OpenAI, 2022) -- 공개 배포됨.](assets/instructgpt-instructions.jpg)


---


## 직접 구매한 데이터셋: No Robots

Hugging Face의 **H4 팀**에서 인간 데이터를 동일한 방식으로 수집함(실험실이 수행한 방식과 동일).

- **No Robots** [@no_robots]: InstructGPT의 분포에 맞춰 전문가가 직접 쓴 시범 응답 1만 개입니다. 외부 업체에 비용을 지불해 제작했으며, 위탁 데이터로는 드물게 **공개**했습니다. [hf.co/datasets/HuggingFaceH4/no_robots](https://huggingface.co/datasets/HuggingFaceH4/no_robots)
- **Zephyr** 모델 [@tunstall2023zephyr]과 **Open LLM Leaderboard**를 만든 팀이 같은 시기에 진행한 작업입니다. [@open_llm_leaderboard].

---

<!-- columns: 50/50 -->
<!-- cite-right: arena2026 -->
## 독립적인 사업으로 자리 잡은 선호도 평가

**Arena**(옛 Chatbot Arena, 이후 LMArena 리더보드)는 기업용 A/B 테스트 서비스를 출시한 지 약 8개월 만인 2026년에 **연 환산 매출 약 1억 달러**를 달성했습니다. [@arena2026].

|||

[![](assets/arena-100m-article.png)](https://arena.ai/blog/arena-100m-revenue)

---

<!-- layout: section-break -->
<!-- align: center -->

## 3부: 선호도 데이터에서 아직 풀리지 않은 문제

---

<!-- animate: bullets -->
## 편향: 데이터에서 주의해야 할 점

데이터에서 바로 모델에 이르는 미묘하고 시스템적인 편향은 모델에 직결된다

- **프리픽스 편향** -- 시작 부분이 레이블에 비례적으로 영향을 미친다 [@kumar2025detecting]
- **아첨**: 정답보다 사용자 의견에 동의하는 응답을 선호합니다. [@sharma2023towards]
- **비즈니스성** -- 더 긴 응답이 더 높은 점수를 받는다 [@singhal2023long]
- **포맷팅** -- 목록과 굵은 글씨는 "더 나은" 것으로 평가된다 [@zhang2024lists]
- **자랑 / 부동** -- 장식적인 언어가 점수를 부풀린다 [@bharadwaj2025flatteryflufffogdiagnosing]

<!-- step -->
이러한 편향을 탐지하고 제어하는 것은 고질적인 선호도 데이터 수집에 핵심적이다 -- 그리고 이들은 과최적화를 통해 모델의 행동으로 확대된다 (강의 9).

---

<!-- animate: bullets -->
## 더 복잡한 문제들

- **수집 맥락** -- 직장 내 라벨이 최종 사용자에게 이어지는가? 유료 vs. 자발적 참여? 어노테이터가 지시를 따르는가, 아니면 자신의 가치관을 따르는가?
- **피드백 유형** -- 이 이진 쌍이 실제로 우리가 의미하는 선호도를 반영하는가? 사람들의 실제 비교 방식을 반영하는 구조는 무엇인가?
- **인구 및 인구 통계** -- 누가 라벨을 붙이는가? 불일치는 **노이즈나 신호**인가?
- **모델 내부에서 선호도가 실제로 표현되는가?**

---

## 명세에서 데이터로, 데이터에서 행동으로 옮길 때 생기는 간극

RLHF의 *동기*(인간 선호에 맞추기)는 그 *실천*(모델 효율성 향상)과는 다르게 이동했다.

산업용 RLHF는 닫혀 있어, 학습된 모델이 애너토레이터에게 주어진 스펙을 실제로 반영하는지 확인할 수 없다.
**모델 스펙** [@openai2024modelspec]은 예상되는 행동을 기술하지만, 데이터 → 행동 사이의 연결은 여전히 주로 검토되지 않았다.

이러한 질문들 중 많은 것은 합성 데이터를 통해 이미 제기되었음 (12장 / 7강): 인간/AI 피드백 균형과 온-정책 선호도 데이터.

---

## 선호도의 본질은 RLHF의 지속적인 문제

이 분야에서 가장 해결되지 않은, 가장 인간 중심적인 부분 중 하나입니다. 다양한 자료를 읽고 원문을 참고하세요.
매우 탁월한 학술 문제입니다!

---

## 지금까지 배운 내용

0. 사전 지식 복기
1. 학습 개요 *(1~3장)*
2. 지시 미세조정, 보상 모델, 거부 샘플링 *(4장, 5장, 9장)*
3. 강화학습의 동기와 수학 *(6장)*
4. 강화학습 구현과 실무 *(6장)*
5. 추론 모델의 부상 *(7장)*
6. 직접 선호 최적화 *(8장)*
7. 합성 데이터와 현대 사후 학습 방법 *(12장)*
8. **선호도와 선호도 데이터** *(10~11장, 이번 강의)*
9. **과최적화와 RLHF의 좋지 않은 평판** *(14장, 부록 B, 다음 강의)*
10. 정규화 방법과 사후 학습이 모델에 미치는 영향 *(15장)*

---

<!-- rows: 85/15 -->
## 감사합니다

질문 / 논의

연락처: nathan@natolambert.com

뉴스레터: [interconnects.ai](https://www.interconnects.ai/)

**rlhfbook.com**

===

```builtwith
repo: natolambert/colloquium
```
