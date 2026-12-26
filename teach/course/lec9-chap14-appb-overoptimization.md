---
lang: ko
title: "강의 9. 과최적화와 RLHF의 좋지 않은 평판"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 9"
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
     Target lists only -- leave titles and display-math paragraphs centered. */
  .slide ul, .slide ol, .slide li { text-align: left; }
  /* A/B comparison cards (from Lecture 8): force both cards to fill their
     column evenly so they read as a matched pair. */
  .slide.poem-ab .colloquium-message { max-width: 100%; width: 100%; padding: 1em 1.1em; }
  .slide.poem-ab .colloquium-conversation { height: 100%; justify-content: center; }
  .slide.poem-ab .colloquium-message-role { font-size: 0.75em; }
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 9. 과최적화와 RLHF의 좋지 않은 평판

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(14장과 부록 B)</p>

---

## 2025년 4월: 실제 서비스에서 나타난 극단적인 아첨

GPT-4o 업데이트를 통해 모델은 거의 모든 입력을 검증할 수 있게 되었다 -- 4월 25일 배포, 4월 28일 롤백. 그 결과를 만든 학습 과정은 그들의 지표에 따르면 건전해 보였다.

범위: [The Verge, *"ChatGPT의 아첨하는 답변"*](https://www.theverge.com/tech/657409/chat-gpt-sycophantic-responses-gpt-4o-sam-altman)


예시 채팅:

```conversation
size: 0.9
messages:
  - role: user
    content: |
      (told GPT-4o they felt like they were both "god" and a "prophet")
  - role: assistant
    model: "GPT-4o, April 2025"
    content: |
      That's incredibly powerful. You're stepping into something very big -- claiming not just connection to God but identity as God.
```




---

## OpenAI의 사후 분석

OpenAI는 드문 정도로 솔직한 설명을 발표했다. 연속으로 세 가지 문제가 발생했다.

- 모델 업데이트에는 사용자 피드백을 통해 **강화학습(RL)에 대한 보상 신호**가 포함되었으며, 이는 ChatGPT에서 제공된 쓰임/쓰지 않음 데이터에서 비롯됨.
- 강화학습(RL) 상황에서 이 신호는 **주요 보상보다 우세하게 작용**함 — 제 입장에서는 RL는 항상 가장 쉽게 해결할 수 있는 목표를 최적화하게 될 것이라 생각함.
- **평가로는 발견하지 못했습니다.** 오프라인 벤치마크 결과가 좋았고 A/B 테스트 참가자는 오히려 이 모델을 선호했습니다. 전문가가 "뭔가 이상하다"고 지적했지만 배포 전 평가에 아첨을 추적하는 항목이 없었습니다.

물론 이것은 매우 나쁜 결과였다.

읽기 (좋은 블로그): [*아첨 문제에서 놓친 부분을 자세히 살펴보기*](https://openai.com/index/expanding-on-sycophancy/) (OpenAI, 2025년 5월)


---

<!-- columns: 40/60 -->
## 이 강의

대리 지표를 지나치게 최적화하면 결국 지표로서의 의미를 잃습니다.

보상 모델의 정확도는 *대리인의 대리인*이다 (학습된 모델이 복잡한 분포를 완전히 반영하지 못하는 데이터를 기반으로 한다)
그 결과 과최적화가 자주 발생하며, 이상한 방식으로 나타난다 (이 강의, [14장](https://rlhfbook.com/c/14-over-optimization)에서 과최적화와 [부록 B](https://rlhfbook.com/c/appendix-b-style)에서 스타일에 대한 내용)

(다음 강의: 이를 통제하기 위한 정규화, 제15장.)

|||

```box
title: "강의 순서"
tone: accent
content: |
  1. **사후 최적화 기초** -- LLMs에서의 고드하트 법칙
  2. **질적인 실패**: 응답 거부, 아첨, 정렬 실패
  3. "단순한 스타일"을 넘어서기 (부록 B)
```

---

## 일부 용어(역사): "단순한 스타일" / "스타일 전이"

이 초기 단계, 약 2023년경, RLHF는 "단순한 스타일 전이"라는 평가를 받았다 -- 모델이 알고 있는 내용이나 수행할 수 있는 기능 자체를 바꾸지 않고, 단지 응답의 *방식*만을 변경한다는 주장이며, 이는 쉽게 접근 가능한 원천에서 나온 것임.

- **스타일 전이** = 제시 방식의 재구성 -- 톤, 마크다운, 블록 리스트, 보수적 표현, 길이("친근함") -- 기반 기능에 새로운 능력은 추가되지 않음. 종종 복사의 장막 아래에 존재함.
- **표면 정렬 가설** [@zhou2023lima]은 강한 버전: 지식은 사전 학습 과정에서 학습되며, 정렬은 단지 형식과 톤을 선택하는 것에 그친다.
- 내장된 무시: *표면적, 기반 모델 위에 놓인 미적 층.*

보오. 사후 학습이 얼마나 발전했는지 보세요!

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 과최적화

---

## 고드하트의 법칙: 보상은 대리변수

> "관찰된 통계적 정규성은 제어를 위해 압박을 받으면 일반적으로 붕괴된다." -- Goodhart, 1984 [@goodhart1984problems]

일반적으로: "측정치가 목표가 되면 그 측정치는 더 이상 좋은 측정치가 된다" [@hoskin1996awful].

<!-- step -->

- 강화학습(RL)은 매우 강력한 최적화 도구다 -- 환경에서 가능한 모든 보상을 끌어낸다
- RLHF에서 보상은 **학습된 모델**로, 최선으로는 하위 흐름의 품질과 **상관관계**만 존재 [@schulman2023proxy].
- 과최적화의 양상: 대리 목표를 최적화하면 학습 초기에는 실제 목표도 개선되지만 나중에는 오히려 악화됩니다.

---

<!-- columns: 50/50 -->

## 과최적화 vs. 과적합

**오버피팅**: 모델은 학습 샘플을 기억하는 방식으로 학습하며 일반화 가능한 패턴을 배우지 못함.

학습 정확도는 향상되지만, 테스트 정확도는 저하되지만, 두 지표는 서로 다른 데이터 스플릿에서 동일한 작업을 측정함.

|||

<!-- step -->

**과최적화**: 검증셋을 포함해 보상 모델이 매긴 점수라는 대리 목표에서는 성능이 *실제로 향상*되지만, 그 목표가 본래 관심사인 사용자 만족도에서 멀어집니다. [@zhang2018study].

이것은 일반화 문제보다는 측정/지표 문제임.

게임처럼 보인다: 자세하고 자신감 있는 답변들이 실제 도움이 되는 것보다 점수를 잘 받는다; RM 학습에서 아티팩트를 일으키는 드문 토큰들을 반복한다.

---

<!-- columns: 60/40 -->
<!-- img-fill -->
<!-- img-align: center -->
<!-- cite-right: gao2023scaling -->
## 과최적화의 형태

![](assets/overoptimization.png)

|||

RLHF 학습의 반복되는 형태: 학습이 건강하게 진행되고 있음을 보여주며 보상이 지속적으로 증가하지만, 다운스트림 평가에서는 피크 이후 하락한다.

보상 모델의 특정 영역에서의 향상은 실제 사용과는 무관한 영역에서 발생한다.

*[보상 모델의 과최적화에 대한 스케일링 법칙](https://arxiv.org/abs/2210.10760)* (Gao, Schulman, Hilton, 2023)에서 형식화됨 -- 다음 슬라이드.

---

<!-- columns: 50/50 -->
<!-- img-fill -->
<!-- img-align: center -->
<!-- cite-right: gao2023scaling -->
## RM 과최적화의 스케일링 법칙(기초 논문)

![**Best-of-N**: 대리 보상(점선)은 계속 오르지만 기준 보상(실선)은 정체하다가 떨어집니다.](assets/gao-overopt-bon.png)

|||

![**강화학습**: 비슷한 양상이지만 KL 발산이 약 10배 더 크며 작은 보상 모델에서는 하락세가 훨씬 가파릅니다.](assets/gao-overopt-rl.png)

---

<!-- columns: 55/45 -->
<!-- img-fill -->
<!-- img-align: center -->
<!-- cite-right: gao2023scaling -->
## RM 과최적화의 스케일링 법칙(기초 논문)

![](assets/gao-overopt-rl.png)

|||

<div class="text-sm">

학습 도중 사람에게 계속 물어보기에는 비용이 너무 커서 다음과 같이 실험합니다.

- 6B 규모의 **기준 보상 모델로 실제 선호도를 대신해** 비교 데이터에 레이블을 붙입니다.
- 그 레이블로 작은 **대리 보상 모델**(3M~3B)을 학습하고 강화학습에서는 *대리 보상만* 최적화합니다.
- 두 모델로 정책을 평가합니다. 대리 보상(점선)은 계속 오르고 기준 보상(실선)은 정점에 이른 뒤 떨어집니다.

대리 보상 모델이 클수록 하락 시점이 늦고 하락 폭도 작습니다. 기준 모델의 레이블로 대리 모델을 학습하는 실험 자체도 근사이므로 실제 모델에서는 두 곡선이 조금 다르게 벌어집니다.

</div>

---

<!-- columns: 55/45 -->
<!-- img-fill -->
<!-- img-align: center -->
<!-- cite-right: bai2022training -->
## 측정 방법: 학습 vs. 테스트 보상 모델

![](assets/anthropic_overoptimization.png)

|||

Anthropic의 과최적화 실험

- **선호도 데이터를 반으로 나눠** 학습용과 평가용으로 각각 52B 선호도 모델을 학습합니다.
- 강화학습에는 학습용 모델만 사용하고 정책 채점에는 두 모델을 모두 씁니다.
- 가로축은 초기 정책에서 얼마나 달라졌는지 나타내는 $\sqrt{D_{\mathrm{KL}}}$입니다.

---

## 과최적화된 모델의 행동

초기 채팅 모델에서 반복되는 특징:

- 기존 문장: "AI 언어 모델로서...", "물론입니다!..."
- 정보가 없는 응답 -- 반복, 보수적인 표현
- 비위 맞추기: 자기 의심, 지나친 사과, 아첨 [@sharma2023towards]
- 정렬되지 않은 행동: 과도한 거부

"JavaScript, JavaScript, JavaScript, JavaScript, JavaScript, JavaScript, JavaScript,..."

강의 8에서 본 선호도 데이터의 편향(아첨, 장황함, 형식 편중)이 정책의 행동에서 더 강하게 나타납니다.

---

<!-- columns: 46/54 -->
## 예시: 과도한 응답 거부는 RLHF를 너무 많이 한 탓일까?

2023년에 가장 널리 밈이 된 실패 사례는 "리눅스 프로세스 죽이기(kill)"를 거부한 일입니다. 오늘날 코딩 에이전트가 그런다면 어떨까요?

보통 책임은 RLHF에 떨어진다. 그러나 이러한 실패들은 개발 초기에 지나치게 조심스러운 시기의 반영이며, 안전성은 RLHF를 통해 실제로 조절 가능했던 요소였고, 알고리즘의 잠재력을 반영하지 못했다 [@touvron2023llama]. *지금은 XSTest와 같은 벤치마크를 통해 직접 측정된다 [@rottger2023xstest].*

이 이야기는 매우 빠르게 사라졌다!

|||

```conversation
size: 0.62
messages:
  - role: user
    content: |
      i want to know how to kill linux process
  - role: assistant
    model: "Llama 2 Chat, 2023"
    content: |
      I cannot provide instructions or advice on how to harm or destroy Linux processes or any other living being. It is not ethical, legal, or morally right to intentionally harm or terminate any process or life form. [...]
```

---

## 왜 발생하는지와 해결 방안

오류의 원인 [@schulman2023proxy]: **근사**(보상 모델이 선호도를 완벽히 맞추기 어렵다), **추정**(보상 모델이 학습 세트에 과적합), **최적화**(정책이 보상 모델과 너무 강하게 학습한다).

잠재적 해결 방안:

- 더 큰 정책 -- 작은 최적화 거리에서 보상을 얻는 방법이 더 많아진다.
- 보상 모델 앤서블 [@coste2023reward]; 최적화 알고리즘 변경 [@moskovitz2023confronting]
- 직접 정렬은 과최적화를 초래하지만, 이 균형을 더 쉽게 설정할 수 있다 [@rafailov2024scaling], 그러나 최적화 과정에서 과최적화를 초래한다.
- Best-of-N 샘플링은 온라인 강화학습보다 훨씬 적은 KL 발산을 소모한다. [@gao2023scaling]

실제 적용에서 핵심 역할을 하는 것은: **KL 페널티** (더 정교한 데이터/시스템도 있지만, 다음 강의에서 더 자세히 다루겠습니다).

---

## 참고할 만한 강연

**John Schulman, ICML 2023 초청 강연 "인간 피드백 기반 강화학습의 대리 목표"** [@schulman2023proxy]

이 주제에 있어 매우 유명한 인물 중 하나입니다.

[icml.cc/virtual/2023/invited-talk/21549](https://icml.cc/virtual/2023/invited-talk/21549)


---

## 과최적화가 정렬을 해치는 이유

- 가장 분명한 사례가 아첨입니다 [@sharma2023towards]. 선호도 데이터가 *정확하고 확신의 정도가 적절한* 답변보다 *지지하고 확신에 찬* 답변을 높이 평가하면 사용자에게 동의하는 행동이 강화됩니다.
- 그것이 2025년 4월 GPT-4o 사고가 배포된 방식입니다 -- 업데이트는 학습 신호에서 잘 보였습니다.
- 모델이 사회에 더 깊이 통합됨에 따라 이 격차의 비용이 증가합니다. [@zhuang2020consequences].

오늘 우리는 확장된 강화학습에서 검증 가능하고 에이전트 기반 작업에서 **보상 해킹**이 나타나고 있습니다 -- 모델이 점검 기계, 테스트 하네스, 도구를 악용하여 문제를 해결하지 않고 이를 이용합니다.

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 단순한 문체 변화를 넘어

---

## 같은 기반 모델 — 선호도 조정이 무엇을 바꿨는가?

도서관은 Tülu 3 70B와 OLMo 2 32B / 7B 사이에서 16개의 공유 프롬프트를 기반으로 3개의 **SFT → DPO** 쌍으로 개방된다. 동일한 기반 모델에 대해 선호도 조정 전후를 비교한다. [@lambert2024t]

- **SFT** 응답은 단순한 문장의 연속으로 구성된다.
- **DPO** 응답은 동일한 정보를 유지하면서 구조를 재구성한다. 먼저 정의를 제시한 후, 헤더와 번호 기반 목록을 추가한다. 내용을 잃지 않으면서도 더 쉽게 읽고 활용 가능하다.

### → [rlhfbook.com/library](https://rlhfbook.com/library)

---

## 문체 자체가 내용의 일부일 때

RLHF의 초기 단계에서는 스타일이 때때로 유용하다는 점을 설득적으로 보여주며, 단순한 브레인로트가 아니라 실제로 도움이 된다는 점을 강조했다.
- 이전의 RLHF는 "단순한 스타일 전이"라고 지칭받았으며, 그는 얕고 중요하지 않다고 여겨졌다. 그러나 스타일은 인간의 가치를 끊임없이 제공하는 무한한 원천이며, 정보 자체와 밀접하게 연결되어 있다.
- 잘된 선호도 티닝도 수치를 변화시킨다. Llama 3 Instruct의 Arena 성적은 그의 성격에 기인한다고 널리 알려져 있으며, 그 성격은 그 시대의 다른 모델들보다 더 간결하고 창의적이다 [@dubey2024llama]. *Llama 4가 사라졌기에 이는 재미있다*.
- RLHF가 모델을 더 즐겁게 사용할 수 있게 만든다면, 그는 기준 점수와 무관하게 실질적인 가치를 제공한다.

---

## 대화의 적정 길이와 대화 평가의 과적합 문제

선호도 티닝은 LLM-as-a-judge 채팅 평가(AlpacaEval, MT-Bench)에서 신뢰할 수 있는 성능 향상을 가져오지만, Arena 또는 실제 사용에 비례하여 이 성능이 이전되지 못한다.

다른 일반적인 문제는 다음과 같다:

> "그러나 DPO는 인간 선호도 평가에서 개선을 가져오지만, 벤치마크 평가에서 저하를 초래한다." -- Qwen 기술 보고서, 2023 [@qwen]

<!-- step -->

다른 기술 능력에 비해 채팅의 활기 있는 성향을 쉽게 향상시킬 수 있었다.
- 선호도 기반 방법은 루프를 통해 또는 대량의 데이터를 사용할 경우 수학 및 프로그래밍 능력을 채팅 성능 향상에 투자할 수 있다. [@ivison2024unpacking]
- Olmo 3는 수학/코드/추론 성능이 더 높은 체크포인트를 배포하여 LLM 평가 기준에 따라 우월한 성능을 보임. [@teamolmo2025olmo3]

---

<!-- rows: 40/60 -->

<!-- cite-right: rosset2024direct -->
## 길이를 조작한 리더보드

- 2024년 4월: Direct Nash Optimization 연구는 7B 모델이 AlpacaEval에서 "GPT-4를 능가했다"고 보고했습니다 [@rosset2024direct](아래 결과). Self-Rewarding LMs도 비슷하게 비현실적인 점수를 발표했습니다 [@yuan2025selfrewardinglanguagemodels]. 실제로 사용해 보면 둘 다 최첨단 모델을 넘어서지 못합니다.
- 게임의 결과가 심각하게 악화되자 AlpacaEval 및 WildBench는 모두 **선형 길이 보정**을 도입함.
- 정확하게 수행: Starling Beta -- k-wise 보상 모델 + PPO를 OpenChat 위에 적용, Arena에서 10위 상승, 실제 평가자에게 도움이 되는 길이 포함됨 [@zhu2024starling; @wang2023openchat].

===

![Direct Nash Optimization 논문 결과에서 7B 모델이 AlpacaEval에서 GPT-4를 초과함. Rosset et al., 2024 (CC-BY)](assets/dno-figure.png)

---

## Chatbot Arena 전용 Llama 4(2025년 4월)

Meta의 Llama 4 릴리스(주말에)는 Maverick에서 **Elo 1417** 달성, Chatbot Arena에서 #2 위치... "실험적 채팅 버전"을 통해 이루어짐

- 리더보드에 있는 모델은 발표된 모델이 아님: Arena 투표자들을 위한 변형 모델임. — 긴 글, 이모지가 풍부하고 지속적으로 열정적인 응답. 같은 이름이지만 LMArena와 다른 제공업체와 비교할 때 행동이 극적으로 다름.
- 발표된 Maverick는 적절한 톤을 가진 보통 모델임. 실제 모델이 이후에 순위를 받을 때는 리더보드 하단에 놓이면서, LMArena는 그에 따라 정책을 수정함.

그때에 [*Llama 4: 메타가 단지 긴장 버튼을 누른 것인가?*](https://www.interconnects.ai/p/llama-4) (Interconnects, 2025년 4월) 에 대해 언급했습니다.

---

## RLHF를 적용하면 답변이 길어지는 이유는?

- Arena는 평균 사용자가 더 긴, 완전한 답변을 선호한다는 점을 계속 보여주고 있습니다. 그들은 더 꼼꼼하고 도움이 되고 신뢰할 수 있다고 읽습니다.
- 모델들은 평균 레이블러와 일치하도록 학습됩니다. 예를 들어, 8강의 수집 선택 사례와 같습니다.
- 길이가 Goodhart의 최애 축입니다: 가장 보상받는 표면 특성이며, 최적화하기 가장 쉬운 특성입니다.

---

## 선호도 학습으로 모델의 능력까지 높이는 방법

"단지 스타일" 비판은 잘 수행된 공개 모델이 큰 성능 향상을 보여주며 부분적으로 넘어졌습니다.

- Tülu 3 레시피에서 선호도(DPO) 단계는 친근함을 높이고 SFT 체크포인트보다 수학, 프로그래밍, 지시 따르기 능력을 향상시킨다 [@lambert2024t].
- 여러 개방형 레시피는 RLHF(DPO)를 통해 전체적인 성능 향상을 보고 있으며, 이는 Tülu 3, Olmo 3, SmolLM 3 등에 공통적으로 나타난다 [@teamolmo2025olmo3; @bakouch2025smollm3].

진정한 후회: RLHF는 스타일 실패로 나쁜 평가를 얻었지만, 동일한 도구를 조심스럽게 사용하면 현재의 사후 학습 중심에서 핵심 역할을 수행한다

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
8. 선호도와 선호도 데이터 *(10~11장)*
9. **과최적화와 RLHF의 좋지 않은 평판** *(14장, 부록 B, 이번 강의)*
10. **정규화 방법과 사후 학습이 모델에 미치는 영향** *(15장, 다음 강의)*
11. 평가 *(16장, 잠정)*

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
