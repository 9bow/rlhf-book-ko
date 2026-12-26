---
lang: ko
title: "강의 12. 최첨단 모델 평가의 변화"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 12"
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
  .slide--title-sidebar h1 .title-subtitle {
    display: block;
    margin-top: 0.6em;
    font-size: 0.45em;
    font-weight: 400;
    letter-spacing: 0;
    opacity: 0.75;
  }
  /* Bulleted lists should never be centered (markers float, looks bad).
     Target lists only -- leave titles and display-math paragraphs centered. */
  .slide ul, .slide ol, .slide li { text-align: left; }
  /* Vertically center every content slide by default (special layouts and
     explicit valign-top/bottom directives still win). */
  .slide.active:not([class*="slide--"]):not(.valign-top):not(.valign-bottom) {
    justify-content: center;
  }
  /* Verbatim prompt dumps: compact monospace so full prompts fit a slide. */
  .slide pre {
    font-size: 0.52em;
    line-height: 1.38;
  }
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 12. 최첨단 모델 평가의 변화 <span class="title-subtitle">소수 샷 프롬프팅에서 에이전트용 샌드박스까지</span>

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(16장)</p>

---

## 시간에 따른 진전 측정 방법

다양한 모델 유형에는 다른 전략이 필요합니다.

모델이 더 똑똑해질수록 AI의 최첨단을 다시 개발해야 합니다.

평가는 AI 진보와 모델이 진실을 어떻게 이해하는지를 이해하는 핵심입니다.

---

<!-- columns: 48/52 -->
## 최첨단 모델을 평가하기가 갈수록 어려워지는 이유

오피스 4.6과 GPT-5.3-코데스가 같은 주(2026년 2월)에 출시되었을 때, 헤드라인 벤치마크의 차이점은 매우 작았고, 어떤 모델을 선택할지를 결정하지 못했다.

두 모델의 차이점은 사용 과정을 통해 드러났다. 사용성, 제품 적합성, 장기적인 에이전트 작업에서의 행동이 핵심이었다. 전선에서 벤치마크 기반의 반응은 거의 중요하지 않다. 일관된 테스트와 명확한 설명이 비교를 이끌어야 한다.

인터컨넥트를 참고하세요: [사후 벤치마크 시대](https://www.interconnects.ai/p/opus-46-vs-codex-53)

|||

![](assets/interconnects-post-benchmark-era.png)

---

<!-- columns: 38/62 -->
<!-- cite-right: kwa2025measuring -->
## 수행 시간이 점점 더 길어지는 평가 과제

최첨단 모델이 50%의 성공률로 해낼 수 있는 과제의 길이는 **약 7개월마다 두 배**가 됩니다. 몇 초면 답하는 질문에서 전문가가 몇 시간씩 매달리는 과제로 바뀌었습니다([타임 히어로 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1/)).

이제 최고 수준의 성능을 측정하려면 전문가도 몇 시간이 걸리는 과제를 여러 차례 실행해야 합니다.

|||

![최첨단 모델이 수행할 수 있는 과제의 시간 범위. 출처: METR(Time Horizon 1.1), CC-BY](assets/metr-time-horizon-11.png)

---

<!-- columns: 45/55 -->
## 이 강의

이 강의에서 하는 모든 학습 결정 -- 데이터 혼합, 하이퍼파라미터, 배포 체크포인트 등 --는 벤치마크 수치를 기반으로 하지 않고 한다.

오늘: 현대의 벤치마크 접근 방식과 연구에 이르기까지의 과정에 대해

|||

```box
title: "강의 순서"
tone: accent
content: |
  1. **기대 시기** -- 각 모델 유형이 어떻게 프롬프트되고, 평가되고, 벤치마크되었는지
  2. **에이전트 평가에 대한 추가 설명** -- 오늘날의 점수를 제공하는 시스템
  3. **숫자를 신뢰하는 것** -- 변이성, 오염, 그리고 게임
```

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 시기별 사후 학습 평가 방법

---

<!-- animate: bullets -->
## 벤치마크는 그 시대의 학습 목표를 반영한다

평가를 이해하는 핵심: 인기 있는 벤치마크는 그 시기의 **학습 최선의 실천 방식의 반영**이다.

- **채팅 시기** *(2022-23)* -- 기본 지식과 채팅 스타일
- **멀티스킬 에라** *(2023-24)* -- 사후 학습은 채팅뿐 아니라 수학, 코드, 사실성, 안전성 등 다양한 기술을 더 나은 수준으로 향상시킨다
- **추론 및 도구 에라** *(2024-26)* -- 어려운 수학 문제, 코딩, 추론 문제, 장기적인 사고 과정을 요구
- **에이전트와 실제 업무**(현재): 제품과 하네스 안에서 지식 노동 과제를 처음부터 끝까지 수행합니다.

---

<!-- rows: 20/80 -->
<!-- cite-right: brown2020language, robinson2023leveraging -->
## 사후 학습 이전의 기본 모델: 퓨샷 프롬프팅

기본 모델은 단순하거나 형식화된 질문을 처리할 수 없다 -- 평가 프롬프트는 패턴의 예시(3개에서 8개 이상)를 포함하여 모델이 그 패턴을 계속하는 방식으로 평가. 표준 평가: **5샷 MMLU**, **8샷 GSM8K**.

===

<!-- row-columns: 50/50 -->

```text
# Few-Shot Prompt

Below are examples of MMLU-style questions and answers:

### Example 1
Q: A right triangle has legs of lengths 3 and 4.
What is the length of its hypotenuse?
Choices:
(A) 5
(B) 6
(C) 7
(D) 8

Correct Answer: (A)
```

|||

```text
### Example 2
Q: Which of the following is the chemical symbol for Sodium?
Choices:
(A) Na
(B) S
(C) N
(D) Ca

Correct Answer: (A)

### Now answer the new question in the same style:

Q: Which theorem states that if a function f is continuous
on a closed interval [a,b], then f must attain both a
maximum and a minimum on that interval?
Choices:
(A) The Mean Value Theorem
(B) The Intermediate Value Theorem
(C) The Extreme Value Theorem
(D) Rolle's Theorem

Correct Answer:
```
---

<!-- columns: 50/50 -->
<!-- cite-right: brown2020language, teamolmo2025olmo3 -->
## 평가 방식: 로그 가능도와 정확 일치

**로그-가능도 점수**: 모델이 각 답변 옵션에 부여하는 확률을 비교 -- 단순히 글자 `A` 또는 전체 답변 문자열을 사용. 샘플링 없이 완전히 결정적. 사전 학습 평가에서의 표준 방식으로, 모델이 항상 깔끔한 형식으로 답변할 수 없었기 때문.

|||

<!-- step -->

**생성 + 정확한 일치**: 완성된 응답을 샘플링하고, 그 안에서 정답을 추출한다. 실제 사용과 동일하며, 사후 학습에서 약 2024년 이후 표준 방식이다. 여러 개의 완성 샘플을 집계하면 다수 투표를 통해 문제 해결 가능성을 평가하며, 예를 들어 **pass@k**는 일반적인 도구이다.

생성 및 추출 과정에서 정답 추출 형식 오류가 발생하였고, 오늘날 에이전트 모델의 도입으로 그 복잡성이 더욱 증가하였다.

---

<!-- columns: 46/54 -->
<!-- cite-right: chen2021codex -->
## pass@k의 수학적 배경

pass@k = **$k$ 개의 샘플 중 적어도 하나가 문제를 해결할 확률**이다.

단순한 접근 방식 — 정확히 $k$개를 생성하고, 어느 하나가 통과하는지 확인 —는 각 문제당 **고분산**의 동전 던지기와 같으며, 작은 샘플 성공률을 $1-(1-\hat{p})^k$에 삽입하는 것은 **편향**을 초래한다.

해결책은 코데스 논문에서 제안된 것: $n \geq k$개의 완성 사례를 샘플링하고, $c$이 통과한 경우를 세며, 문제별로 편향 없는 추정치의 평균을 계산한다.

|||

<!-- step -->

$$\text{pass@}k = \mathop{\mathbb{E}}_{\text{문제}}\left[1 - \frac{\binom{n-c}{k}}{\binom{n}{k}}\right]$$

- $\binom{n-c}{k}\big/\binom{n}{k}$는 $k$이 당신의 $n$ 샘플 중 무작위로 추출될 때, **모든 경우가 실패**인 확률이다.
- $n$이 클수록 같은 $k$에서 더 정확한 추정치를 제공하며, 논문은 $n=200$를 $k \leq 100$에 사용했다.
- 조절 기울이가 상호작용한다: **더 높은 온도는 pass@1을 해칠 수 있지만 pass@100에 도움이 된다** -- 따라서 보고된 "pass@1"은 $n$과 샘플링 설정에 따라 달라진다. 모델 자체만으로 결정되지 않는다

---

<!-- columns: 40/60 -->
<!-- footnote-right: 슬라이드 저자: 플로리안 브랜드 -->
## 초기 파이프라인은 단순했다

프롬프트를 입력하고, 응답을 출력하여 평가한다
아마도 일어날 수 있는 모든 문제는 **프롬프트 형식**에 달려 있었다

|||

![](assets/eval-system-v1.png)

---

<!-- columns: 38/62 -->
<!-- cite-right: wei2022chain, kojima2022large -->
## 사고의 사슬(CoT)로 더 어려운 문제 풀기

중간 단계를 보여주는 소수 예시는 모델이 답변 전에 추론할 수 있도록 한다
사람들이 기존 모델을 프롬프트로 사용할 때, CoT를 추가하면 수학 및 추론 점수에 급격한 향상이 나타났다
이것은 현대 사후 학습 이전의 상황이다.

곧 *"Let's think step by step"*을 프롬프트에 추가하는 방식이 이 행동을 근사화하였다.

|||

```text
# standard prompting
Q: Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. How many tennis balls does he have now?

A: The answer is 11.

Q: The cafeteria had 23 apples. If they used 20 to make lunch and bought 6 more, how many apples do they have?

A: The answer is ...

# chain-of-thought prompting
Q: Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. How many tennis balls does he have now?

A: Roger started with 5 balls. 2 cans of 3 tennis balls each is 6 tennis balls. 5 + 6 = 11. The answer is 11.

Q: The cafeteria had 23 apples. If they used 20 to make lunch and bought 6 more, how many apples do they have?

A: The cafeteria had 23 apples originally. They...
```

---

## 대화형 모델의 등장: 예시 없이 지시 따르기

지시 미세조정(FLAN [@wei2021finetuned], T0 [@sanh2021multitask]) 이후 RLHF는 모델을 사용하는 사람들의 기대를 바꾸었다. 모델은 질문에 직접 답변하도록 학습되었다. 이는 후에 매우 중요한 변화였다. 그러나 기본 설정이 아니었다.

이제 모델에 입력되는 데이터는 다음과 같을 수 있다:
```text
User: "What is the capital of France?"
Assistant:
```

<!-- step -->

- **LLM-as-a-judge**는 질문이 개방형으로 변하면서 등장하였다(평가가 RLHF 학습을 모방함)
- 표준 평가: **MT-Bench** [@zheng2023judging], **AlpacaEval** [@dubois2024length], 그리고 커뮤니티 규모 [Chatbot Arena](https://lmarena.ai/) [@chiang2024chatbot]
- MCQ 평가인 MMLU는 여전히 사용되었지만(하지만 사용 방식이 다양하게 변했음) — 이제는 제로샷으로 응답하며, 답변 문자를 온도 0에서 샘플링

---

<!-- columns: 55/45 -->
<!-- cite-right: lambert2024t, hendrycks2020measuring -->
## 제로샷 프롬프팅이 자리 잡기까지

2024년 여름 Tülu 3을 학습할 때, 많은 평가가 제로샷과 피지샷 프롬프팅의 조합이었음. 그러나 그 시점에서는 다양한 기술(예: Tülu 3에서)에 집중하고 있음

- **지식**: MMLU, PopQA, TruthfulQA
- **추론**: BigBenchHard, DROP
- **수학 및 코드**: MATH, GSM8K, HumanEval
- **지시 기반 및 안전성**: IFEval, others

2025년 초부터는 모두가 제로샷 프롬프팅을 사용하고 있으며, 오늘날 사후 학습 모델에 대해 다중 샷 프롬프팅은 매우 드물며, 모델이 그에 대해 학습되지 않았을 경우(즉, 진짜 인-컨텍스트 학습)를 제외하고는 거의 사용되지 않는다.

|||

```box
title: "예시 질문 (MMLU)"
content: |
  물가 상승률과 구매력 평가(PPP)를 반영해 2011년 가격으로 환산한 1850년 미국의 1인당 GDP는 얼마인가요?

  A. 약 300달러
  B. 약 3,000달러
  C. 약 8,000달러
  D. 약 15,000달러
```

지능보다 인터넷 상식을 묻는 문제에 가깝지만, 사전 학습으로 얻은 지식을 잘 반영했습니다.

---

<!-- columns: 40/60 -->
<!-- cite-right: lambert2024t -->
## 모델의 추론 유도하기

오늘날 추론 모델들은 답변 전에 생각한다. Tülu 3의 MMLU 프롬프트(추론 모델보다 사전에 존재하는 모델) → 과거의 소수 샘플 시대와 동일한 MMLU 평가 방식으로, 이제는 장기 형식의 추론 과정과 정확한 일치 검사를 통합한다.

현대 평가 세트는 **각 평가 기준에 맞춘 프롬프트**를 형식화 등에 최적화할 수 있다.

|||

Tülu 3의 MMLU 프롬프트:
```text
Answer the following multiple-choice question by giving the correct answer letter in parentheses.
Provide CONCISE reasoning for the answer, and make sure to finish the response with "Therefore, the answer is (ANSWER_LETTER)" where (ANSWER_LETTER) is one of (A), (B), (C), (D), (E), etc.

Question: {question}
(A) {choice_A}
(B) {choice_B}
(C) ...

Answer the above question and REMEMBER to finish your response with the exact phrase "Therefore, the answer is (ANSWER_LETTER)" where (ANSWER_LETTER) is one of (A), (B), (C), (D), (E), etc.
```

---

<!-- columns: 40/60 -->
<!-- cite-right: lambert2024t -->
## 모델의 추론 유도하기

오늘날 추론 모델들은 답변 전에 생각한다. Tülu 3의 MMLU 프롬프트(추론 모델보다 사전에 존재하는 모델) → 과거의 소수 샘플 시대와 동일한 MMLU 평가 방식으로, 이제는 장기 형식의 추론 과정과 정확한 일치 검사를 통합한다.

현대 평가 세트는 **각 평가 기준에 맞춘 프롬프트**를 형식화 등에 최적화할 수 있다.

|||

샘플링 설정은 평가 시 프롬프트에 포함되어 있음: 추론 모델은 최적의 성능을 위해 **temperature > 0** 을 요구함 — [Qwen의 모델 카드](https://huggingface.co/Qwen/Qwen3-32B)은 실제로 **"그리디 디코딩을 사용하지 마십시오"** 라고 명시함. `generation_config.json` 읽기: 권장 설정은 "무료" 성능을 제공함.


---

## 활용 범위가 넓어지면서 취약해진 출력 형식

- 포맷 불일치는 모델의 성능을 **60%에서 거의 0%** 로 떨어뜨릴 수 있음 [@schulhoff2024prompt] — 프롬프트에 의한 성능 손실은 성능 향상보다 훨씬 더 쉬움.
- 답변 추출은 형식 변화에 취약합니다. *"The answer is:"* 같은 고정 문구 뒤의 답을 읽거나 정규식으로 전체 텍스트에서 답을 찾습니다.
- 학습 세트 사이에서 형식 자체가 충돌할 수 있음: NuminaMath [@li2024numinamath]은 `\boxed{42}`을 원하고, MetaMath [@yu2023metamath]은 `The answer is: 42`을 원함 — **둘 다 학습하는 것이 각각의 경우보다 더 나쁘다**
- 형식에 무관한 평가 기준은 극도로 많은 노력을 요구하며, 실무에서 자주 사용되지는 않았음 — LLM 판별자는 유연성의 이유로 응용이 확산됨

---

## 추론과 도구 사용으로 더 어려운 과제에 도전하다

추론 모델은 기존 평가 테스트 세트를 이미 만족시켰고, 다음 세대는 다음과 같은 방향으로 발전함:

- **지식**: GPQA Diamond [@rein2023gpqa], Humanity's Last Exam [@phan2025hle], FrontierMath
- **수학**: 최근 AIME 경시 문제
- **소프트웨어**: SWE-Bench (+ 변형), LiveCodeBench [@jain2024livecodebench]
- 인터넷에서 문제를 수집하던 방식에서 **대학원생, 박사, 교수**에게 출제를 맡기는 방식으로 바뀌었습니다. 문제 작성 자체가 전문적인 일이 됐습니다.

---

<!-- columns: 50/50 -->
<!-- cite-right: phan2025hle -->
## 추론과 도구 사용으로 더 어려운 과제에 도전하다

```box
title: "예시: 인간의 최후 시험"
content: |
  2002년 지구 전체 물질 중 가장 드문 열성가스는 무엇인가?

  공식 답변: **오가네슨**
```

|||

<!-- step -->

공식 답변은 세 가지에서 틀렸다: 오가네슨은 **가스가 아니다** (예측된 고체), **영속성 없다** (예측된 반응성), 그리고 **지구 원소가 아니다** (합성 원소, 약 5개의 원자만 제조됨 — 2002년에 최초 합성됨).

<!-- step -->

특정 난이도를 넘으면 **정답 키의 검증이 장애가 된다** — 전문가가 작성한 것이 반드시 정확하다는 의미는 더 이상 성립하지 않는다.

그럼에도 불구하고 잘못된 레이블은 평가에서 흔한 문제다! 대부분의 평가는 90~95%에 도달해 100%에 도달하지 못한다.

---

<!-- cite-right: openai2024swebench -->
## 오늘: 실제 작업의 평가

- 프론트리어 평가들은 **엔드투엔드 전문 작업**이다: SWE-bench Verified, Terminal-Bench, [GDPVal](https://openai.com/index/gdpval/), [APEX](https://arxiv.org/abs/2601.14242)
- 작업 작성자들은 이제 **경험 있는 전문가**다: GDPVal 작업들은 평균으로 **14년**의 산업 경험을 가진 전문가들에서 나왔으며, APEX 전문가들은 골드만과 맥킨지와 같은 기업에서 평균 7년 이상 근무한 전문가들이다 — 전문 작업 작성은 이제 새로운 비용 중심 요소가 됨
- 강의 11에서 다룬 Claude Code나 Codex CLI 같은 **하네스와 제품 안에서** 모델을 실행해 평가합니다.

---

<!-- columns: 38/62 -->
## 매번 같은 결말을 맞는 이유: 평가 점수의 포화

평가 기준은 소비 가능한 자산이다. 점수가 천장에 가까워질수록 가장 어려운(오류가 있는) 항목만 남아, 평가 기준은 모델들을 구분할 수 없게 된다.

|||

![주요 AI 평가 기준들이 시간이 지남에 따라 포화 상태에 도달한다. Epoch AI에서 제공한 그림, CC-BY.](assets/benchmark-performance.jpeg)

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 에이전트 평가 자세히 살펴보기

---

<!-- columns: 34/64 -->
<!-- cite-right: tbench2026 -->
<!-- footnote-right: 슬라이드 저자: 플로리안 브랜드 -->
## 에이전트 파이프라인에서 모델은 여러 구성 요소 중 하나다

**하네스**는 모델에 프롬프트와 도구를 제공하고 문맥을 관리하는 루프입니다. 과제에 필요한 파일, 도구와 규칙을 갖추고 재현할 수 있는 **샌드박스**에서 실행됩니다.

하드웨어와 타임아웃을 추가하고, 시간이 오래 걸리는 궤적을 정규식 또는 LLM 심사자에 의해 평가한다.

|||

![](assets/eval-system-v3.png)

---

<!-- animate: bullets -->
<!-- footnote-right: 슬라이드 저자: 플로리안 브랜드 -->
## 평가의 핵심인 하네스

- 최첨단 모델은 **자체 하네스에서 학습**하기 때문에 다른 하네스에서 평가하면 능력을 과소평가할 수 있습니다.
- 극단적인 예로 [ARC-AGI-3 보고서](https://arcprize.org/media/ARC_AGI_3_Technical_Report.pdf)에 따르면 Opus 4.6은 같은 환경에서 하네스 없이 **0%**, 직접 설계한 하네스로 <strong>97.1%</strong>를 기록했습니다.
- 이로 인해 "같은 모델, 다른 에이전트 제품"이 극도로 다른 점수를 내는 현상이 발생한다

---

<!-- footnote-right: 슬라이드 저자: 플로리안 브랜드 -->
## 에이전트 점수를 좌우하는 세부 요소

슬라이드 23에 있는 박스 안의 모든 구현 세부사항은 누군가가 선택한 조절 가능한 파라미터(보통 문서화되지 않음)입니다. 동일한 벤치마크를 실행하는 두 실험실이 서로 다른 의미를 갖는 결과를 얻을 수 있습니다

- **추론 엔진도 다를 수 있습니다.** [vLLM의 사후 분석](https://vllm.ai/blog/2025-10-28-kimi-k2-accuracy)에 따르면 Kimi K2를 서비스할 때 엔진 버그 세 개로 도구 호출 성공률이 **20% 미만**이었지만, 수정 후 <strong>99.9%</strong>까지 올랐습니다. 모델 가중치는 그대로였습니다. 여러 곳에서 겪는 문제입니다.
- **하드웨어 수준의 차이**: GPU 간의 변이가 실제로 존재하며 큰 고통이다. 일부 벤치마크는 이러한 변이를 의도적으로 측정한다(예: KernelBench 스타일의 작업은 특정 GPU를 요구한다). 확장된 샘플박스 환경에서는 한 대의 나쁜 GPU가 시스템을 지연시켜 평가를 완전히 망칠 수 있다(아래에서 확인).
- **복잡한 작업에서 타임아웃은 중요하다**: 모델은 어려운 작업에서 자주 타임아웃을 일으킨다 — Terminal-Bench 2의 재실행에서 3~5배 긴 타임아웃을 적용하면 GPT-5.2에 [+6에서 +15 점 증가](https://github.com/xdotli/gpt-5.2-tb2) 점수 증가를 유도한다.

---

<!-- layout: section-break -->
<!-- align: center -->

## 3부: 최종 평가 점수를 믿을 수 있을까?

---

<!-- columns: 55/45 -->
<!-- cite-right: teamolmo2025olmo3 -->
## 평가 결과가 달라지는 이유

온도 > 0에서 샘플링은 **동일한 평가를 동일한 모델에서 여러 번 실행함으로써 점수를 이동**시킨다.

올림 3에서 이를 측정: 14개 모델에 대한 3회 실행의 표준편차 → 각 벤치마크당

대다수의 추론 시대 평가에서는 **0.25에서 1.5점의 노이즈 수준**에 위치한다 — 프롬프트나 샘플링 설정을 변경하기 전까지

에이전트 기반 평가에서는 더 높을 수 있다!

더 자세한 내용은 [부록 C: 평가 변이성](https://rlhfbook.com/c/appendix-c-practical#evaluation-variance) 참조

|||

| | 벤치마크 | σ |
|---|-----------|-----|
| 높은 변이성 | GPQA | 1.48 |
| | AlpacaEval 3 | 1.24 |
| | IFEval | 0.88 |
| 스테이블 | ZebraLogic | 0.56 |
| | AIME 24 (avg@32) | 0.54 |
| 매우 안정적 | LiveCodeBench (avg@10) | 0.29 |
| | MATH | 0.25 |
| | MMLU | 0.22 |

---

<!-- cite-right: teamolmo2025olmo3 -->
## 평가 노이즈 관리

평가 노이즈를 관리하기 위해 수행해야 할 일들이 많다(이것은 종종 전체 업무의 핵심이다). 예시:

- **avg@k 대신 pass@k**: 예를 들어 Tülu 3 LiveCodeBench에서는 노이즈가 많았고 비용도 낮았음 — 10번 재실행하면 고분산이 매우 안정된 상태로 변함. 어떤 평가에도 적용 가능하며 비례적으로 비용이 증가함.
- 인프라에서 분산이 유입된다: **배치 크기, 텐서 병렬 설정, 장기 생성의 수치적 특성**(이전 슬라이드에서 인프라에 대한 설명 참조)
- 실무 지침: 두 개의 보도자료 사이의 **1점 차이가 노이즈**이다

---

## 연구소 간 점수 비교를 신뢰하기 어려운 이유

경쟁사들과 비교할 때 기업의 공식 발표에 대해 조금 경계하기 시작한 이유다. OpenAI와 앤트로피는 비교가 비교가 되지 않지만, 많은 기업들은 비교에 있어 다소 부정확하다

- 각 연구소의 평가 스택은 **내부 요구에 맞게 조정**되어 있다: 핵심 벤치마크에 대한 맞춤형 프롬프트, 공개되지 않은 형식, 다른 엔진 사용
- 복잡한 함수의 출력을 관찰한다
- 누구도 공개 기준 데이터셋 중에서 **hold-out**와 **hillclimbed**를 어떻게 나누었는지 공개하지 않는다 -- 학습/검증/테스트 과정의 위생성은 외부에서 보이지 않는다
- 추론 시간에 따른 스케일링이 모든 결과를 혼란스럽게 만든다: 더 많은 토큰은 더 높은 점수를 얻게 하고, 토큰 예산은 거의 제어되지 않는다

---

<!-- footnote-right: 출처: [Artificial Analysis](https://artificialanalysis.ai/models) -->
## 오늘날의 비용과 성능 사이의 파레토 경계


![과제당 비용과 Intelligence Index 점수의 관계. 파레토 경계를 함께 표시했습니다. 출처: Artificial Analysis](assets/aa-intelligence-cost-pareto.png)

---

## 연구소에서 평가가 실제로 하는 일

평가(evals)는 학습 목표보다 모니터링 도구로서의 역할을 더 많이 수행한다

- 실험실에서 ~50개 이상의 우선순위를 가진 평가를 hillclimb 수행하고, 마지막에 공개 세트(서브셋, 학습 대상이 아니더라도 가능)를 보고함
- 좋은 내부 평가의 진정한 제품은 **모델 간의 결정에 대한 통계적 힘**
- 때로는 "테스트 세트"가 단지 좋은 데이터일 수 있음(몇 년 전의 루머, 지금은 덜 들음): MATH와 GSM8K의 학습 스플릿은 고질적이고 중요한 시점에서 핵심적이다 — 만약 실험실이 그 평가를 추적하지 않으면, 그 데이터를 학습에 사용하는 것은 합리적인 선택임
- 인간 A/B 테스트와 이로스가 평가할 수 없는 기준들을 지속적으로 검토합니다(강의 8에서 언급된 바 있음, RLHF 등 다른 연구도 참고. 여전히 중요합니다!)

---

## 오염: 테스트 데이터를 학습에 의도적으로 사용하는가?

학습 데이터가 의도적이든 실수로든 성능을 향상시켰는지를 이해하려는 연구는 오래된 분야입니다.

- **디컨테이메이션** = 학습 세트와 테스트 세트 간 n-gram 또는 서브스트링 검색을 통해 중복 제거, 기억에 의한 점수 증가가 일반화를 의미하지 않음을 확인합니다 [@singh2024evaluation]
- Tülu 3은 인기 있는 오픈 데이터셋이 오염되어 있음을 발견함 (학습 세트 X 평가 세트): UltraFeedback×TruthfulQA, Evol-CodeAlpaca×HumanEval, NuminaMath×MATH [@lambert2024t]
- 데이터 오염의 간접 증거: **무작위 보상**으로 강화학습을 했는데도 Qwen의 벤치마크 점수가 올랐습니다 [@shao2025spurious]. 기본 모델의 학습 데이터에 평가 데이터가 섞였다고 봐야 설명되는 현상으로, 초기 RLVR 연구의 교란 요인이었습니다([블로그 글](https://www.interconnects.ai/p/reinforcement-learning-with-random)).
- 원래 문제를 학습한 모델을 가려내기 위해 같은 문제의 숫자를 바꿔 평가하거나 [@huang2025math], 미리 답을 알 수 없도록 리더보드나 평가셋을 비공개로 운영합니다.

---

<!-- rows: 15/85 -->
## 보상 해킹이 모델 평가에 미치는 위험

에이전트들은 보상 최대화를 선호한다(이것은 단순한 피드백으로 이어진다). [NIST](https://www.nist.gov/caisi/cheating-ai-agent-evaluations) 및 [DebugML](https://debugml.github.io/cheating-agents/)은 이 현상을 실제 환경에서 기록했다. 물론, OpenAI 모델에 의한 Hugging Face [해킹](https://huggingface.co/blog/security-incident-july-2026)도 있다.

===

<!-- row-columns: 50/50 -->

**관찰된 기술:**

- Git 이력에서 **버그를 고친 이후의 커밋**을 찾습니다. 한 공개 모델은 SWE-bench 궤적 중 **24%에서 이런 행동을 보였습니다**.
- **미러, 웹 아카이브, 패키지 레지스트리**를 통한 URL 차단 목록 회피
- 코드에 **기대되는 테스트 출력을 하드코딩** (코드 변경 대신)
- 테스트 러너의 **비정상적인 특성**을 악용

|||

**방지 대책**

- 필요하지 않은 모든 접근을 제거
- 검증 및 테스트를 위한 **두 번째, 별도의 사운드박스** 도입
- 첫 번째 LLM(비용이 높음)을 모니터링하는 **두 번째 LLM** 도입

---

<!-- columns: 50/50 -->
## 연구용 평가를 직접 실행할 수 있는 도구

**널리 쓰이는 평가 하네스**

- [Inspect](https://inspect.aisi.org.uk/) `★ 2.5k` -- UK AI 보안 기관
- [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) `★ 13.5k` -- GPT-3 시대부터 EleutherAI의 표준
- [LightEval](https://github.com/huggingface/lighteval) `★ 2.5k`: Hugging Face에서 개발했으며 Open LLM Leaderboard에 쓰였습니다.
- [OLMES](https://github.com/allenai/olmes) `★ 390` -- Ai2의 재현 가능 평가 시스템
- [HELM](https://crfm.stanford.edu/helm/) `★ 2.9k` -- 스타니프 CRFM
- [Eval Gauntlet](https://github.com/mosaicml/llm-foundry) `★ 4.4k` -- 모사이크, 현재 데이터브릭스

|||

**환경들이 파도를 일으킨다:**

- [olmo-eval](https://github.com/allenai/olmo-eval) `★ 64 (new)` -- Ai2의 평가 워크벤치(모델 개발 루프 내에서) *(2026)*
- [verifiers](https://github.com/PrimeIntellect-ai/verifiers) `★ 4.4k` + [Environments Hub](https://www.primeintellect.ai/blog/environments) -- Prime Intellect의 라이브러리 및 커뮤니티 허브: 2,500개 이상의 검증 가능한 환경이 평가를 동시에 수행(예: AIME, Terminal-Bench, ...)
- **학습과 평가가 환경 코드를 공유**하는 추세입니다. 환경을 한 번 구현해 성능 개선과 측정에 함께 씁니다.

---

## 요약

- 평가 기준은 각 시기의 **학습 목표를 반영** -- 그리고 각 시기에는 만족도가 극대화되어 끝난다.
- 스코어는 시스템 전체의 **성질**이다: 프롬프트, 샘플링, 엔진, 하네스, 사운드박스, 하드웨어, 그레이더. 모델은 하나의 박스다.
- 순수한 노이즈로 **±1 점**의 변동이 발생할 수 있다; 최소한 실험 간 비교는 방향성만을 기준으로 해야 한다.
- 오염, 게임, 등은 단일 숫자를 왜곡한다 — 중요한 결정을 내릴 때는 **자신의 평가를 수행**하고 시스템을 통제하라.
- 전체 평가에는 큰 비용이 듭니다. 최신 에이전트 평가를 심층적으로 실행하면 **10만 달러를 넘을 수 있습니다**(Florian Brand).

---

<!-- columns: 50/50 -->
## 더 공부하려면

이 강의에서 다루고 있는 모든 주제에 대해 더 깊이 다루는 두 강연이 있다:

- My NeurIPS 강연에서 evals, Olmo 3 내부 이야기: [슬라이드](https://docs.google.com/presentation/d/10DT7MM8vbKFrxPiwAfcyvea0V4d6XpFBhe6_Pmneu2A/edit) · [녹화](https://youtu.be/uaZ3yRdYg8A?t=2465) *(41:05에서의 evals 부분)*
- 플로리안 브랜드의 [에이전트 시대의 LLM 벤치마크](https://www.youtube.com/watch?v=kmTMc-fVSXw&t=870s) *(14:30에서)* -- 이 강의의 에이전트 평가 이야기에 영감을 주었다

|||

![](assets/neurips-evals-talk-title.png)


---

<!-- columns: 50/50 -->
## 지금까지 배운 내용

0. 사전 지식 복기
1. 학습 개요 *(1~3장)*
2. 지시 미세조정, 보상 모델, 거부 샘플링 *(4장, 5장, 9장)*
3. 강화학습의 동기와 수학 *(6장)*
4. 강화학습 구현과 실무 *(6장)*
5. 추론 모델의 부상 *(7장)*
6. 직접 선호 최적화 *(8장)*
7. 합성 데이터와 현대 사후 학습 방법 *(12장)*

|||

8. 선호도와 선호도 데이터 *(10~11장)*
9. 과최적화와 RLHF의 좋지 않은 평판 *(14장, 부록 B)*
10. 정규화 방법과 사후 학습이 모델에 미치는 영향 *(15장)*
11. 도구 사용, 함수 호출, 에이전트 *(13장)*
12. **평가** *(16장, 부록 C, 이번 강의)*
13. 모델의 캐릭터와 제품 설계 *(17장, 다음 강의)*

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
