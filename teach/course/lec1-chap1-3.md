---
lang: ko
title: "강의 1. 학습 개요"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 1"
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
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 1. 학습 개요

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(1~3장)</p>

---

<!-- columns: 45/55 -->
## 언어 모델이란 무엇인가?

핵심 특성:
- 언어 모델은 텍스트에 확률을 할당한다.
- 단어들의 조각들은 **토큰**으로 나뉘며, 이는 모델의 내부 표현이다.
- 이전 토큰들을 기반으로 다음 토큰을 예측한다. 이를 반복하면 단계별로 응답을 생성한다(이것을 **자기회귀**이라고 한다).

|||

![트랜스포머의 원본 모델 아키텍처 다이어그램. 2017년.](assets/transformer.webp)
<!-- cite-right: Vaswani2017AttentionIA -->

---

<!-- columns: 45/55 -->
## 오늘날의 언어 모델이란?

현대 언어 모델:
- 수백억에서 수천억의 파라미터를 가진다.
- Transformer 아키텍처의 주요 후계자로서, **self-attention** 메커니즘과 완전한 밀집 레이어를 통합한 방식을 제안함.
- 텍스트를 넘어서 예측 및 작업: Gemini와 ChatGPT는 이미지, 오디오, 비디오 등 다양한 모달리티와 함께 작동함.

|||

![트랜스포머의 원본 모델 아키텍처 다이어그램. 2017년.](assets/transformer.webp)
<!-- cite-right: Vaswani2017AttentionIA -->

---

<!-- columns: 45/55 -->
## 2017년: 트랜스포머의 등장

- **2017년:** Transformer가 탄생함

|||

![트랜스포머의 원본 모델 아키텍처 다이어그램. 2017년.](assets/transformer.webp)
<!-- cite-right: Vaswani2017AttentionIA -->

---

<!-- columns: 45/55 -->
## 2018년: GPT-1, ELMo, BERT의 등장

- 2017년: Transformer가 탄생함
- **2018년:** GPT-1, ELMo, BERT가 발표됨

|||

![GPT-1의 언어 모델 아키텍처. 2018년.](assets/gpt-1.png)
<!-- cite-left: radford2018gpt, peters2018elmo, devlin2018bert -->

---

<!-- rows: 30/70 -->
## 2019: GPT-2와 스케일링 법칙

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- **2019:** GPT-2와 스케일링 법칙

===

![유명한 스케일링 법칙 플로트. 2020년.](assets/scaling-laws.png)
<!-- cite-right: radford2019gpt2, kaplan2020scaling -->

---

<!-- columns: 45/55 -->
## 2020: GPT-3의 놀라운 능력

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- 2019: GPT-2와 스케일링 법칙
- **2020:** GPT-3의 놀라운 능력

|||

![GPT-3는 컨텍스트 내 학습과 소수 샘플 프롬프팅 개념을 확장하는 데 유명했습니다. 논문 스크린샷.](assets/few-shot.png)
<!-- cite-left: brown2020gpt3 -->

---

<!-- columns: 45/55 -->
## 2021년: 확률적 앵무새

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- 2019: GPT-2와 스케일링 법칙
- 2020: GPT-3의 놀라운 능력
- **2021:** 확률적 파리트

|||

![](assets/stochastic-parrots.png)
<!-- cite-right: bender2021stochastic -->

---

<!-- columns: 45/55 -->
## 2022: ChatGPT

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- 2019: GPT-2와 스케일링 법칙
- 2020: GPT-3의 놀라운 능력
- 2021년: 확률적 앵무새
- **2022:** ChatGPT

|||

![](assets/chatgpt.webp)
<!-- cite-right: openai2022chatgpt -->

---

<!-- columns: 45/55 -->
## 2023년: GPT-4와 최첨단 모델의 규모

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- 2019: GPT-2와 스케일링 법칙
- 2020: GPT-3의 놀라운 능력
- 2021년: 확률적 앵무새
- 2022: ChatGPT
- **2023:** GPT-4와 프론틱 스케일

|||

![NVIDIA 최고경영자 제인슨 흩의가 GPT-4가 약 2T 파라미터의 MoE 모델임을 유출한 이미지](assets/jensen-gpt4.jpeg)
<!-- cite-right: openai2023gpt4 -->

---

<!-- columns: 45/55 -->
## 2024: o1과 추론 모델

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- 2019: GPT-2와 스케일링 법칙
- 2020: GPT-3의 놀라운 능력
- 2021년: 확률적 앵무새
- 2022: ChatGPT
- 2023년: GPT-4와 최첨단 모델의 규모
- **2024:** o1 및 추론 모델

|||

![OpenAI의 o1 발표에서 공개한 테스트 시간 확장 플롯](assets/o1-test-time.png)
<!-- cite-right: openai2024o1 -->

---

<!-- columns: 45/55 -->
## 2025년: o3, Claude Code와 에이전트

- 2017년: Transformer가 탄생함
- 2018년: GPT-1, ELMo, BERT가 발표됨
- 2019: GPT-2와 스케일링 법칙
- 2020: GPT-3의 놀라운 능력
- 2021년: 확률적 앵무새
- 2022: ChatGPT
- 2023년: GPT-4와 최첨단 모델의 규모
- 2024: o1과 추론 모델
- **2025:** o3, Claude Code 및 에이전트

|||

![](assets/claude-code.png)
<!-- cite-right: openai2025o3, anthropic2025claudecode, openai2025agents -->

---

<!-- columns: 50/50 -->
## 사전 학습: 다음 토큰 예측

- 웹, 책, 코드, 문서에서의 수천억 토큰 텍스트를 학습
  - 모델들은 일반적으로 5~50 이상 수천억 토큰을 학습
  - 1T의 텍스트 토큰은 약 3~5TB의 데이터에 해당함
  - 실험실은 모델 학습에 사용되는 데이터보다 10~20배 더 많은 데이터를 수집하고 필터링함
  - 모델 개발을 위한 총 데이터 흐름은 페타바이트 수준에 도달함
- 목표: 각 시퀀스에서 다음 토큰을 예측하는 것
- 결과: 유연하고 유용한 모델

|||

![](assets/pretraining_next_token_tikz.png)

---

## 이어질 내용을 생성하는 기본 모델

사전 학습만 마친 모델은 정교한 자동 완성기에 가깝습니다. 다음 예시를 보세요.^[중간 학습과 더 나은 데이터 조합 덕분에 기본 모델도 점점 유연해지고 있습니다.]

<div class="colloquium-spacer-md"></div>

```conversation
messages:
  - role: user
    content: "The president of the United States in 2006 was"
  - role: assistant
    model: "Llama 3.1 405B Base"
    content: "George W. Bush, the governor of Florida in 2006 was Jeb Bush, and John McCain was an Arizona senator in 2006..."
```

---

## 사후 학습을 거쳐 챗봇처럼 응답하는 모델

초기 사후 학습 모델(RLHF로 조정한 모델 포함)은 앞의 글을 이어 쓸 때 항상 질문에 답하는 형식을 따르도록 학습했습니다.
초기 대화형 모델의 예를 살펴봅시다.

<div class="colloquium-spacer-md"></div>

```conversation
messages:
  - role: user
    content: "The president of the United States in 2006 was"
  - role: assistant
    model: "Tülu 3 405B"
    content: "George W. Bush was the president of the United States in 2006. He served two terms in office, from January 20, 2001, to January 20, 2009."
```

---

## 학습 단계에 대한 직관

다른 학습 단계가 모델에 미치는 영향:

- **사전 학습**: 세계에 대한 지식과 유창한 언어 능력, 다양한 과제를 수행할 기초 역량을 기릅니다.
- **지시 미세조정 / SFT**: 모델이 질문-응답 형식으로 응답하도록 가르치며, 특정 토큰 시퀀스를 반복하도록 가르치기도 한다.
- **선호도 티닝/RLHF**: 전체 응답을 대비하여 대립 손실을 사용하여 수정함으로써 모델의 깊이와 유연성을 높임
- **RLVR**: 검증 가능 질문에 대한 모델의 능력을 향상시켜 더 복잡하고 에이전트 기반의 행동을 가능하게 함

---

## 학습 단계에 대한 직관

다른 학습 단계가 모델에 미치는 영향:

- **사전 학습**: 세계에 대한 지식과 유창한 언어 능력, 다양한 과제를 수행할 기초 역량을 기릅니다.
- **지시 미세조정 / SFT**: 모델이 질문-응답 형식으로 응답하도록 가르치며, 특정 토큰 시퀀스를 반복하도록 가르치기도 한다.
- **선호도 티닝/RLHF**: 전체 응답을 대비하여 대립 손실을 사용하여 수정함으로써 모델의 깊이와 유연성을 높임
- **RLVR**: 검증 가능 질문에 대한 모델의 능력을 향상시켜 더 복잡하고 에이전트 기반의 행동을 가능하게 함

이것이 사후 학습에 미치는 의미는:
- 강화학습 기반 사후 학습은 모델에 더 풍부하고 응답 수준의 대비 피드백을 제공하여 유연하고 흥미로운 성향을 만듦
- SFT는 최대 성능을 달성하기 위한 기초로서 여전히 필요함

---

<!-- columns: 40/60 -->
## ChatGPT의 등장: RLHF로 모델을 쓰기 쉬워지다

모델의 응답은 빠르게 다음 특성들을 가지게 됨:
- 더 나은 **형식**: 직접적이고 대화형 답변
- 더 나은 **스타일**: 도움이 되고, 간결하며, Markdown 등
- 더 나은 **제품**: 사람들이 매일 실제로 사용할 수 있어야 함

|||

```conversation
size: 0.775
messages:
  - role: user
    content: "I'm giving a talk on RLHF tomorrow. Can you help me structure it?"
  - role: assistant
    content: |
      Absolutely — here's a simple structure:

      **1. Start with the basics**
      - What a language model is
      - Why next-token prediction is not enough

      **2. Explain post-training**
      - Instruction tuning
      - Preference tuning / RLHF
      - RLVR for verifiable tasks

      **3. End with why it matters**
      - Better products like ChatGPT
      - Better reasoning in models like o1
      ...
```

---
<!-- layout: section-break -->

## 그렇다면 인간 피드백 기반 강화학습(RLHF)이란 무엇인가?

---

<!-- cite-right: sutton2018reinforcement -->
<!-- columns: 65/35 -->

## 전통적인 강화학습(RL)

강화학습 문제는 일반적으로 **마르코프 결정 과정(MDP)** 으로 표현됨:
- 상태 공간 $\mathcal{S}$, 행동 공간 $\mathcal{A}$
- 전이 동역학 $P(s_{t+1}\mid s_t, a_t)$
- 보상 함수 $r(s_t, a_t)$ 및 할인율 $\gamma$
- 궤적에 걸친 누적 보상을 최적화합니다

$$\begin{gathered}
\text{MDP } (\mathcal{S}, \mathcal{A}, P, r, \gamma) \\[6pt]
J(\pi) = \mathbb{E}_{\tau \sim \pi}\!\left[\sum_{t=0}^{T} \gamma^t r(s_t, a_t)\right]
\end{gathered}$$

|||

![](assets/rl.png)

---

<!-- columns: 65/35 -->
<!-- cite-right: sutton2018reinforcement -->
## 쉽게 풀어 본 강화학습

강화학습 기본:
- 강화학습은 **시도하고 실수하는 학습**입니다
  장기 보상을 위한 탐색과 수익 균형 유지
- **상태**: 에이전트가 현재 위치한 상황
- **행동**: 에이전트가 다음에 수행할 행동
- **보상**: 그 행동이 얼마나 좋은지를 나타내는 신호
- **정책**: 행동 선택을 위한 전략
- **궤적**: 상태, 행동, 보상의 시퀀스: $\tau = (s_0, a_0, r_0, s_1, a_1, r_1, \ldots)$
- **궤적 확률**:
  $P(\tau\mid\pi) = p(s_0)\prod_{t=0}^T \pi(a_t\mid s_t)\,p(s_{t+1}\mid s_t,a_t)$

|||

![](assets/rl.png)

---

<!-- rows: 60/40 -->
<!-- cite-right: sutton2018reinforcement -->

<!-- row-columns: 50/50 -->

## 간단한 강화학습 예시: 온도 조절기

에이전트는 여러 에피소드를 거치며 언제 난방기를 켜고 꺼야 할지 학습합니다.
- **상태**: 현재 방 온도
- **행동**: 난방기를 켜거나 끄기
- **보상**: 목표 온도에 가까운 상태에서 얻어지면 양수됨
- **정책**: 다음에 무엇을 할지 결정하는 규칙

|||

예시 정책:

$$
\pi(a_t = \text{on} \mid s_t) =
\begin{cases}
1 & \text{조건: } s_t < 70^\circ\text{F} \\
0 & \text{그 외}
\end{cases}
$$

===

![온도 조절기 예시에서 특정 궤적이 나타날 확률](assets/thermostat_equation.png)

---

<!-- columns: 45/55 -->
<!-- cite-right: sutton2018reinforcement -->
## CartPole: 대표적인 강화학습 과제

- **상태**: 카트 위치, 속도, 막대 각도, 각속도
$$s_t = (x_t,\; \dot{x}_t,\; \theta_t,\; \dot{\theta}_t)$$

- **행동**: 카트를 왼쪽 또는 오른쪽으로 밀기
$$a_t \in \{\text{왼쪽},\; \text{오른쪽}\}$$

- **보상**: 막대가 수직으로 유지되는 한 단계마다 +1
$$r(s_t, a_t) = \begin{cases} 1 & |\theta_t| < 12° \text{ 이고 } |x_t| < 2.4 \\ 0 & \text{그 외(에피소드 종료)} \end{cases}$$

|||

![](assets/cartpole.png)

---

<!-- columns: 45/55 -->
<!-- cite-right: sutton2018reinforcement -->
## CartPole: 시스템 동역학

각 행동은 시스템의 물리적 특성을 변경한다. 전체 상태 업데이트:

$$\begin{aligned}
\ddot{x}_t &= \frac{F + m_p l (\dot{\theta}_t^2 \sin\theta_t - \ddot{\theta}_t \cos\theta_t)}{m_c + m_p} \\[6pt]
\ddot{\theta}_t &= \frac{g \sin\theta_t - \cos\theta_t \cdot \ddot{x}_t}{l}
\end{aligned}$$

$m_c$은 카트 질량, $m_p$은 나무 질량, $l$은 나무 길이, $g$은 중력, $F$은 적용된 힘이다.

이유는 클래식 강화학습이 **다단계 제어 문제**이기 때문이다 — 각 행동은 다음 상태를 변경하고, 보상은 궤적 내에서 누적된다.

|||

![](assets/cartpole.png)

---

<!-- cite-right: christiano2017, ziegler2019fine, ouyang2022training -->
## RLHF는 왜 등장했을까?

클래식 강화학습에서는 보상 함수가 알려져 있다. CartPole에서는 단계당 +1 보상을 제공한다. 그러나 많은 작업에서는 보상이 **직접 작성하기 어려우며**

- 좋은 시가 무엇인지 판단하기는 쉽지만, 완성된 마스터피스를 작성하는 것은 어렵다.
- 도움이 되는 답변은 쉽게 알아볼 수 있지만, "도움이 된다"는 것을 수식으로 정의하는 것은 어렵다
- 사전 학습은 **다음 토큰 예측**을 최적화한다 — 가장 가능성이 높은 연속이 항상 가장 유용한 것은 아니다

RLHF는 우리가 **평가할 수 있는 행동**에 대해 최적화할 수 있게 해준다. 그러나 그 보상을 쉽게 **정의할 수 없다**는 점에서 유리하다

---

<!-- columns: 50/50 -->
<!-- cite-right: christiano2017 -->
## 어느 쪽이 뒤로 공중제비를 더 잘 돌았을까?

![](assets/christiano-backflip-human.webp)

|||

![](assets/christiano-backflip-reward.webp)

---

<!-- columns: 40/60 -->
<!-- cite-right: christiano2017 -->
## 언어 모델에 적용되기 전의 RLHF

- **TAMER** (Knox & Stone, 2008) — 인간이 에이전트의 행동을 점수로 평가하여 보상을 학습한다
- **Christiano et al. 2017** — Atari 궤적 선호도에 대한 RLHF 적용
- **Ziegler et al. 2019** — 언어 모델에 대한 첫 번째 RLHF 적용

|||

![Christian et al. 2017의 시스템 다이어그램을 재현한 것](assets/rlhf_schematic_tikz.png)

---

<!-- columns: 50/50 -->
<!-- cite-right: christiano2017 -->
## 왼쪽은 사람의 피드백, 오른쪽은 직접 설계한 보상 함수

![](assets/christiano-backflip-human.webp)

|||

![](assets/christiano-backflip-reward.webp)

---

<!-- rows: 60/40 -->
## 오늘날의 RLHF가 등장하기까지

![](assets/rlhf_timeline_tikz.png)

===

<!-- row-columns: 50/50 -->

- **Ziegler 등(2019)** [@ziegler2019fine]: 언어 모델에 RLHF를 처음 적용
- **InstructGPT** [@ouyang2022training] — ChatGPT의 핵심 RLHF 프로토콜
- **헌법 기반 AI**(Constitutional AI) [@bai2022constitutional]: Claude에 적용한 초기 AI 피드백 방식

|||

- **DPO** [@rafailov2024direct] — 보상 모델 없이 선호도를 직접 최적화하는 방법
- **Llama 3** [@dubey2024llama] 및 **Tülu 3** [@lambert2024t] — 현대적인 다단계 프로토콜
- **DeepSeek R1** [@guo2025deepseek] — RLVR를 널리 알게 만든 모델

---

## 주목할 만한 초기 언어 모델 RLHF 연구

- **Stiennon et al. 2020** [@stiennon2020learning] — 인간 피드백을 기반으로 한 요약 학습. PPO를 사용한 장문 요약에 대한 Ziegler et al.의 확장
- **WebGPT** [@nakano2021webgpt]: 웹을 탐색하고 출처를 인용해 질문에 답하도록 RLHF로 학습
- **Anthropic HH** [@bai2022training] — 도움이 되고 위험하지 않은 어시스턴트를 학습하기 위한 RLHF 도입. "HH" 데이터셋이 개방 연구에서 널리 사용됨
- **GopherCite** [@menick2022teaching] — 언어 모델이 검증된 인용을 통해 답변을 지원하도록 교육함 (DeepMind)
- **Sparrow** [@glaese2022improving]: 특정 기준에 따른 사람의 판단으로 대화 에이전트의 정렬을 개선한 DeepMind 연구입니다. RLHF에 규칙 기반 제약을 추가했습니다.
- **InstructGPT** [@ouyang2022training] — ChatGPT를 구동한 전형적인 3단계 RLHF 레시피

---

<!-- rows: 30/70 -->
## RLHF 비교 데이터의 형태

인간(또는 AI) 애너토가 동일한 프롬프트에 대한 두 응답 중 더 좋은 것을 선택 — 이 선호도 쌍은 보상 모델의 학습 데이터가 됨

===

<!-- row-columns: 50/50 -->

```conversation
size: 0.85
messages:
  - role: user
    content: "Explain why the sky is blue in one sentence."
  - role: assistant
    model: "Response A ✓"
    content: "The sky is blue due to Rayleigh scattering, where shorter blue wavelengths of sunlight are scattered more by atmospheric molecules than longer wavelengths."
```

|||

```conversation
size: 0.85
messages:
  - role: user
    content: "Explain why the sky is blue in one sentence."
  - role: assistant
    model: "Response B"
    content: "The sky appears blue because of the way light interacts with the atmosphere and stuff, it's basically just physics."
```

---

<!-- columns: 50/50 -->
<!-- cite-right: christiano2017, ouyang2022training -->
## 전통적인 RL과 RLHF의 차이

<div class="text-sm">

**전통적인 강화학습**
- 에이전트는 환경 내에서 상태 $s_t$에 대한 행동 $a_t$을 취함
- 보상은 단계당 환경에서 알려진 함수 $r(s_t, a_t)$로 제공됨
- 궤적(전체 스텝 수 $T$)에 대한 누적 수익 최적화

$$J(\pi) = \mathbb{E}_{\tau \sim \pi}\!\left[\sum_{t=0}^{T} \gamma^t r(s_t, a_t)\right]$$

<div class="colloquium-spacer-md"></div>

**RLHF**
- 환경 없음 — 프롬프트는 데이터셋에서 샘플링
- 사람의 선호도를 바탕으로 보상을 **학습**합니다(대리 지표).
- **응답 수준** 보상 (밴드이형, 토큰 단위가 아님)
- **KL 페널티**를 정규화하여 기본 모델에 가까이 유지

$$J(\pi) = \mathbb{E}\left[ r_\theta(x, y) \right] - \beta \, D_{\text{KL}}\!\left(\pi \| \pi_{\text{ref}}\right)$$

</div>

|||

![](assets/rlhf.png)

---

<!-- cite-right: ouyang2022training -->

## InstructGPT의 3단계 RLHF 레시피


![InstructGPT에서 제시한 3단계 RLHF 프로세스 그림이 수년간 RLHF의 표준 접근 방식이 되었다.](assets/instructgpt.jpg)


---

<!-- columns: 45/55 -->
<!-- cite-right: ouyang2022training -->
## 단계 1/3: 지시 미세조정(IFT)

사후 학습의 기반. 또한 **지도 미세조정**(SFT)이라고도 함:
- 사전 학습된 언어 모델에서 시작합니다.
- 희망되는 어시스턴트 행동의 사례들을 수집합니다.
- 프롬프트-응답 쌍에 기반한 표준 초과 학습으로 학습합니다.
  (다른 배치 크기, 학습률 등)
- 이제 질문에 답할 수 있습니다.
  다양한 도메인에 빠르게 적응할 수 있는 IFT를 쉽게 사용할 수 있습니다.

$$
\mathcal{L}_{\mathrm{SFT}}(\theta)
=
- \sum_{(x, y^\star)} \sum_{t=1}^{|y^\star|}
\log \pi_\theta \!\left(y^\star_t \mid x, y^\star_{<t}\right)
$$

|||

```conversation
size: 0.9
messages:
  - role: system
    content: "You are a helpful, harmless assistant. A system message like this can be used to steer the model to specific personas or behaviors."
  - role: user
    content: "Write me a short poem about an optimistic goldfish."
  - role: assistant
    content: "Bright little goldfish\nFinds a sunrise in each wave\nSmall bowl, endless hope"
```

---

<!-- columns: 45/55 -->
<!-- cite-right: christiano2017, ouyang2022training -->
## 단계 2/3: 보상 모델링

요약:
- 동일한 프롬프트에 대한 두 모델 출력 간의 **비교**를 수집합니다
- RLHF는 완성 간의 *인간* 피드백을 수집하여 이름을 얻었지만, 현재는 대부분 AI 피드백을 사용합니다
- 보상 모델 $r_\phi(x, y)$을 학습하여 선호되는 응답에 더 높은 점수를 부여합니다

|||


확률 모델에 따르면, 보상 점수가 높은 응답이 이긴다:

$$
P(y_w \succ y_l \mid x)
=
\sigma \!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
$$

학습은 선호되는 응답이 거절된 응답을 넘는 것을 최소화하는 부호 로그-가능도를 최소화합니다:

$$
\mathcal{L}_{\mathrm{RM}}(\phi)
=
- \log \sigma \!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
$$

기호:
- $x$은 프롬프트입니다
- $y_w$는 **승리**한 응답입니다
- $y_l$는 **패배**한 응답입니다
- $r_\phi(x, y)$는 학습된 보상 모델입니다

---

<!-- columns: 45/55 -->
<!-- cite-right: christiano2017, ouyang2022training -->
## 단계 2/3: 보상 모델링

```box
title: "핵심 아이디어"
tone: accent
content: |
  RLHF는 여러 응답을 비교할 때 주어진 응답이 선택될 확률을 예측하는 모델로 보상을 정합니다.
```

|||


확률 모델에 따르면, 보상 점수가 높은 응답이 이긴다:

$$
P(y_w \succ y_l \mid x)
=
\sigma \!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
$$

학습은 선호되는 응답이 거절된 응답을 넘는 것을 최소화하는 부호 로그-가능도를 최소화합니다:

$$
\mathcal{L}_{\mathrm{RM}}(\phi)
=
- \log \sigma \!\left(r_\phi(x, y_w) - r_\phi(x, y_l)\right)
$$

기호:
- $x$은 프롬프트입니다
- $y_w$는 **승리**한 응답입니다
- $y_l$는 **패배**한 응답입니다
- $r_\phi(x, y)$는 학습된 보상 모델입니다

---

<!-- columns: 50/50 -->
<!-- cite-right: ouyang2022training -->
<!-- footnotes: right -->
## 3단계: 보상 모델을 활용한 강화학습

모든 요소가 여기서 만나 (그리고 RLHF의 이름이 유래됨):
- 데이터셋 $\mathcal{D}$에서 프롬프트 배치 $x_i$을 샘플합니다
- $y_i \sim \pi_\theta(\cdot \mid x_i)$를 학습 중인 모델에서 생성합니다
- 보상 모델로 $r_\phi(x_i, y_i)$을 점수화합니다
- 정책이 SFT 모델(참조 모델)과 가깝게 유지되도록 **KL 페널티**를 추가합니다.^[KL 발산은 현재 정책이 참조 모델과 얼마나 다른지 측정합니다. 이산 출력의 경우 $D_{\mathrm{KL}}(\pi \,\|\, \pi_{\mathrm{ref}})=\mathbb{E}_{y \sim \pi}\!\left[\log \pi(y \mid x)-\log \pi_{\mathrm{ref}}(y \mid x)\right]$입니다. 흔히 "KL 거리"라고 부르지만 수학적으로 거리 함수는 아닙니다.]
- 정책 그래디언트 강화학습 알고리즘(인스트럭트GPT 및 ChatGPT에서 사용하는 프록시멀 정책 최적화, PPO)을 사용하여 정책을 업데이트합니다

$$
J(\pi)
=
\mathbb{E}\!\left[r_\phi(x, y)\right]
- \beta D_{\mathrm{KL}}\!\left(\pi \,\|\, \pi_{\mathrm{ref}}\right)
$$

|||

![](assets/rlhf-overview.png)

---

<!-- rows: 35/65 -->
<!-- title: center -->

## 구체적인 RLHF 목적 함수

$$
\max_{\pi} \;
\mathbb{E}_{x \sim D,\; y \sim \pi(\cdot \mid x)}
\underbrace{r_\phi(x, y)}_{\text{보상 최대화}}
- \underbrace{\beta D_{\mathrm{KL}}\!\left(\pi(\cdot \mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot \mid x)\right)}_{\text{모델의 변화 폭 제한}}
$$


===


<!-- row-columns: 50/50 -->

<div style="text-align: left;">

<!-- Prompts $x$ come from a dataset, not an environment.

정책 $\pi_\theta(y \mid x)$이 전체 응답 $y$을 생성하면, 보상 모델 $r_\phi(x, y)$가 사람이 이 응답을 얼마나 선호할지 점수로 나타냅니다. -->

</div>

|||

<div style="text-align: left;">

참조 모델 $\pi_{\mathrm{ref}}$은 정책을 SFT 모델에 기반하여 고정한다.

$D_{\mathrm{KL}}\!\left(\pi(\cdot \mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot \mid x)\right)$은 프롬프트 $x$에서 새로운 정책이 참조 모델과 얼마나 멀어지는지를 측정한다.

$\beta$는 행동 개선과 기존 지식에 가까이 유지하는 사이의 균형을 제어한다.

</div>

---

<!-- rows: 27/73 -->
<!-- cite-right: rafailov2024direct -->
## 이것을 더 직접적으로 최적화할 수 있을까?

$$
\max_{\pi} \;
\mathbb{E}_{x \sim D,\; y \sim \pi(\cdot \mid x)}
r_\phi(x, y)
- \beta D_{\mathrm{KL}}\!\left(\pi(\cdot \mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot \mid x)\right)
$$

===

<!-- row-columns: 60/40 -->

**직접 선호 최적화(DPO)**

- 위 방정식의 최적해를 향하는 그래디언트 $\pi^*$를 유도했습니다.
- 사후 학습을 위한 별도의 보상 모델을 필요로 하지 않게 하기 위해 은닉 보상 모델을 학습함
- 프롬프트($x$)에 대한 선호도($y_w$)와 거부($y_l$)된 응답에 대해 직접 학습

$$
\mathcal{L}_{\mathrm{DPO}}(\theta)
=
- \log \sigma \!\left(
\beta \log \frac{\pi_\theta(y_w \mid x)}{\pi_{\mathrm{ref}}(y_w \mid x)}
- \beta \log \frac{\pi_\theta(y_l \mid x)}{\pi_{\mathrm{ref}}(y_l \mid x)}
\right)
$$

|||

---

<!-- rows: 27/73 -->
<!-- cite-right: rafailov2024direct -->
## 이것을 더 직접적으로 최적화할 수 있을까?

$$
\max_{\pi} \;
\mathbb{E}_{x \sim D,\; y \sim \pi(\cdot \mid x)}
r_\phi(x, y)
- \beta D_{\mathrm{KL}}\!\left(\pi(\cdot \mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot \mid x)\right)
$$

===

<!-- row-columns: 60/40 -->

**직접 선호 최적화(DPO)**

- 위 방정식의 최적해를 향하는 그래디언트 $\pi^*$를 유도했습니다.
- 사후 학습을 위한 별도의 보상 모델을 필요로 하지 않게 하기 위해 은닉 보상 모델을 학습함
- 프롬프트($x$)에 대한 선호도($y_w$)와 거부($y_l$)된 응답에 대해 직접 학습

$$
\mathcal{L}_{\mathrm{DPO}}(\theta)
=
- \log \sigma \!\left(
\beta \log \frac{\pi_\theta(y_w \mid x)}{\pi_{\mathrm{ref}}(y_w \mid x)}
- \beta \log \frac{\pi_\theta(y_l \mid x)}{\pi_{\mathrm{ref}}(y_l \mid x)}
\right)
$$

|||

```box
title: "DPO는 그 자체로 매우 인기가 많았음"
tone: accent
content: |
  - 구현이 훨씬 간단함
  - 실행 비용이 훨씬 저렴함
  - 최종 성능의 약 80% 이상을 달성함
  - Zephyr-Beta, Tülu 2/3, Olmo 2/3 등 모델들을 구축하는 데 사용함
```

---

## 거부 샘플링: 가장 간단한 선호도 최적화

많은 응답을 생성하고 점수를 부여하여 최고의 결과에 대해 미세조정합니다:

1. **생성**: 현재 모델에서 프롬프트에 대해 $N$개의 응답을 샘플링합니다
2. **평가**: 각 응답을 보상 모델 $r_\phi(x, y)$을 통해 평가합니다
3. **선택**: 가장 높은 점수를 받은 응답(들)을 유지합니다
4. **미세조정**: 정제된 데이터셋에 대해 일반적인 SFT 손실을 적용합니다

$$\mathcal{L}_{\mathrm{RS}} = \mathcal{L}_{\mathrm{SFT}}\!\left(\theta;\; \{(x_i, y_i^{\star})\}\right) \quad \text{단, } y_i^{\star} = y_{i,\, \arg\max_{j} r_\phi(x_i, y_{i,j})}$$

간단하고 안정적이며 일반적으로 사용됨: Llama 2 [@touvron2023llama]과 DeepSeek R1 [@guo2025deepseek] 모두 거부 샘플링 단계를 포함합니다

---

## 선호도 미세조정 기법의 종류

| | 거부 샘플링 | 온라인 강화학습 (PPO) | DPO |
|---|---|---|---|
| **작동 방식** | 필터 후 SFT | 생성, 점수, 정책 업데이트 | 선호도 기반 직접 그래디언트 |
| **보상 모델** | 필요 | 필요 | 암시적 (분리된 보상 모델 없음) |
| **온-정책 데이터** | 예 (현재 모델에서 생성) | 예 (각 단계마다 생성) | 아니오 (고정된 선호도 데이터셋) |
| **복잡성** | 낮음 | 높음 | 낮음 |

세 가지 모두 동일한 기반 목적을 최적화한다 — 차이점은 정책이 더 높은 보상을 가진 응답에 접근하는 **방법**에 있다. 최종 성능에서 어느 것이 가장 좋은지에 대한 논의는 지속되며, 일반적으로 강화학습이 우위를 점유하지만 증거는 혼란스럽다.

---

<!-- cite-right: gao2023scaling -->
## 주의할 점: 대리 목표와 과최적화

보상 모델은 **대리지표**이며, 실제 데이터와는 다름. 잘 학습된 보상 모델도 실제 사용자 만족과는 *상관관계*만 존재한다.

**고드하트의 법칙**: "측정 지표가 목표가 되면 그 지표는 더 이상 좋은 측정 지표가 된다."

실제 적용에서 나타나는 모습:
- **보상 해킹**: 보상 모델의 점수는 계속 오르지만 실제 응답 품질은 떨어집니다.
- **장황 편향**: 더 긴 응답이 더 높은 점수를 받기 때문에 모델은 장황해짐
- **아첨**: 모델이 정확한 답보다 사용자가 듣고 싶어 하는 말을 합니다.
- **무효 거부**: 합법적인 쿼리(예: "리눅스 프로세스를 어떻게 종료할까")에 대해 모델이 거부함

$\beta$ KL 페널티는 주요 방어 수단으로, 정책이 참조 모델과 얼마나 멀어질 수 있는지를 제한함. 그러나 선호도 기반 학습에서 **기본적인 갈등**은 과최적화에 존재함

---

## 학습 방법은 어떻게 달라졌을까?

| | InstructGPT(2022) | Tülu 3 (2024) | DeepSeek R1(2025) |
|---|---|---|---|
| **지시 데이터** | ~10K | ~1M | 100K+ |
| **선호도 데이터** | ~100K | ~1M | 온-정책 |
| **강화학습 단계** | 프롬프트 약 10만 개 | ~10K (RLVR) | N/A |

전체 단계에서 계산량을 훨씬 더 사용하는 추세가 있지만, 그 중 더 많은 부분이 RLVR로 이동하고 있다.

---

<!-- rows: 60/40 -->
## 초기 시기: InstructGPT

![](assets/rlhf-basic.png)

===

초기에는 RLHF가 잘 문서화되었고, 그 방법이 간단했다.
- **InstructGPT**는 전통적인 3단계 레시피를 표준화했다:
  SFT, 보상 모델링, 보상 모델을 활용한 강화학습 순으로 진행합니다. *OpenAI는 초기 ChatGPT에도 이 방식을 썼다고 암시했습니다.*
- 이것은 현대 사후 학습의 핵심 틀이 되었다.

---

<!-- rows: 50/50 -->
## RLHF에서 사후 학습으로의 전환

![](assets/rlhf-complex.png)

===

"RLHF"가 시작된 것처럼 보였지만, 최종 최적 모델(예: Nemotron 4 340B, Llama 3.1)을 도출하기 위해 복잡한 단계들의 시퀀스로 진화하였다.
- 현대 시스템은 여러 최적화 기법을 사용하는 핵심 아이디어를 유지하면서, 더 많은 단계, 더 많은 데이터, 더 많은 필터링을 추가하고 있다.
- 이 추세는 계속되고 있으며, RLVR나 모델 병합과 같은 도구들이 가능하게 하는 작업의 범위를 다르게 확장함에 따라, 레시피는 지속적으로 변화하고 있다.

---

## RLHF에서 "사후 학습"으로의 전환

ChatGPT 이후 시간이 지나며 분야는 여러 개의 구체적인 단계를 거쳤다 (대략적으로):
1. 2023: 더 나은 채팅 봇을 위한 간단한 SFT와 RLHF의 기본 원리 재현 (Alpaca, Vicuna 등)
2. 2024: DPO가 공개 모델에서 주도적 위치를 차지하고 학습 단계가 확장됨 (Zephyr-beta, Tülu 2 등)
3. 2025: RLVR 및 복잡한 레시피 적용 (Tülu 3, Olmo 3, Nemotron  3, R1 등)
4. 2026: 에이전트 기반 학습, 다차원 RL 등

---

## RLHF에서 "사후 학습"으로의 전환

ChatGPT 이후 시간이 지나며 분야는 여러 개의 구체적인 단계를 거쳤다 (대략적으로):
1. 2023: 더 나은 채팅 봇을 위한 간단한 SFT와 RLHF의 기본 원리 재현 (Alpaca, Vicuna 등)
2. **2024: DPO가 공개 모델에서 주도적 위치를 차지하고 학습 단계가 확장됨** (Zephyr-beta, Tülu 2 등)
3. 2025: RLVR 및 복잡한 레시피 적용 (Tülu 3, Olmo 3, Nemotron  3, R1 등)
4. 2026: 에이전트 기반 학습, 다차원 RL 등

2024년 이후 분야는 사후 학습에 초점을 맞추며, 학습 단계가 InstructGPT 스타일의 레시피를 넘어섰고, DPO가 확산되었으며, 대부분의 경우 RLHF는 단순한 도구(필요하지 않을 수도 있다)로 간주되었다.

---

<!-- columns: 50/50 -->
## "스타일 전이"에 대한 직관
<!-- cite-right: zhou2023lima -->

RLHF의 평가는 최종 언어 모델에서의 기여가 매우 작다는 점이다.

> "모델의 지식과 능력은 사전 학습 동안 거의 완전히 학습되며, 정렬은 사용자와 상호작용할 때 어떤 서브분포의 형식을 사용해야 하는지를 가르친다."

*LIMA: Less Is More for Alignment* (2023)


|||

---


<!-- columns: 50/50 -->
## "스타일 전이"에 대한 직관
<!-- cite-right: zhou2023lima,muennighoff2024olmoe,ai2_olmoe_ios_2025 -->

RLHF의 평가는 최종 언어 모델에서의 기여가 매우 작다는 점이다.

> "모델의 지식과 능력은 사전 학습 동안 거의 완전히 학습되며, 정렬은 사용자와 상호작용할 때 어떤 서브분포의 형식을 사용해야 하는지를 가르친다."

*LIMA: Less Is More for Alignment* (2023)

|||

이러한 정렬(또는 RLHF)의 관점이 '형식'을 가르치는 것으로 보일 때, 사후 학습이 모델에 미미한 변화만을 가져왔다고 생각하게 만들었다. 이는 미세조정을 '*단순한 스타일 전이*'라고 묘사할 수 있다.

웹 텍스트의 수천억 토큰에 기반하여 학습된 기본 모델은 매우 넓은 범위의 예시를 경험하고 배웠다.
이 단계의 모델은 초기 사후 학습 방식이 노출할 수 있었던 것보다 훨씬 더 깊은 잠재력을 지닌다.

질문은 다음과 같습니다: 사후 학습이 이러한 요소들과 어떻게 상호작용하는가?

---

<!-- columns: 50/50 -->
## 사후 학습에 대한 직관
<!-- cite-right: zhou2023lima,muennighoff2024olmoe,ai2_olmoe_ios_2025 -->

RLHF의 평가는 최종 언어 모델에서의 기여가 매우 작다는 점이다.

예시로 **OLMoE** — 동일한 기본 모델 가족을 사용하고 사후 학습만을 통해 업데이트:
- [`OLMoE-1B-7B-0924-Instruct`](https://huggingface.co/allenai/OLMoE-1B-7B-0924-Instruct) (2024년 9월): 평균 평가 점수 **38.44**
- [`OLMoE-1B-7B-0125-Instruct`](https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct) (2025년 1월): 평균 평가 점수 **45.62**

기본 모델들은 *최고 성능*을 결정합니다. 사후 학습의 역할은 이를 **달성하는 것**입니다.

간단한 사후 학습은 특히 성장 속도가 빠를 때 거의 충분한 성능을 도출하지 못합니다.

---

<!-- columns: 50/50 -->
## 사후 학습에 대한 직관
<!-- cite-right: zhou2023lima,vergarabrowne2026operationalising -->

RLHF의 평가는 최종 언어 모델에서의 기여가 매우 작다는 점이다.

> "모델의 지식과 능력은 사전 학습 동안 거의 완전히 학습되며, 정렬은 사용자와 상호작용할 때 어떤 서브분포의 형식을 사용해야 하는지를 가르친다."

*LIMA: Less Is More for Alignment* (2023)

> "표면 정렬 가설(SAH)은 대규모 언어 모델이 사전 학습 동안 대부분의 지식을 학습하며, 사후 학습은 그 지식을 표면적으로 드러내는 과정이라고 주장한다."

*과제 복잡도로 표면적 정렬 가설을 검증하는 방법*(2026년)

|||

두 번째 논문은 3년 후에 나온 것이 내 예상과 일치한다.

```box
title: "이것을 **사후 학습의 유도 이론**(Elicitation Theory)이라고 한다. 이 이론에서는 모델의 가장 유용한 지식을 도출하려는 접근을 제안한다."
tone: accent
```

---


<!-- columns: 50/50 -->
## 사후 학습에 대한 직관
<!-- cite-right: zhou2023lima,vergarabrowne2026operationalising -->

RLHF의 평가는 최종 언어 모델에서의 기여가 매우 작다는 점이다.

> "모델의 지식과 능력은 사전 학습 동안 거의 완전히 학습되며, 정렬은 사용자와 상호작용할 때 어떤 서브분포의 형식을 사용해야 하는지를 가르친다."

*LIMA: Less Is More for Alignment* (2023)

> "표면 정렬 가설(SAH)은 대규모 언어 모델이 사전 학습 동안 대부분의 지식을 학습하며, 사후 학습은 그 지식을 표면적으로 드러내는 과정이라고 주장한다."

*과제 복잡도로 표면적 정렬 가설을 검증하는 방법*(2026년)

|||

두 번째 논문은 3년 후에 나온 것이 내 예상과 일치한다.

```box
title: "이것을 **사후 학습의 유도 이론**(Elicitation Theory)이라고 한다. 이 이론에서는 모델의 가장 유용한 지식을 도출하려는 접근을 제안한다."
tone: accent
```
<br>
사전 학습은 자동차의 프레임을 만든다 — 사후 학습은 그 성능을 최대한 뽑아내는 어려운 작업이다.

---

<!-- columns: 50/50 -->

## 검증 가능한 보상을 활용한 강화학습

정답이 직접 확인 가능할 때 LLM에 동일한 강화학습 알고리즘을 적용한다. 보상 모델을 학습할 필요가 없다:
- 예: 수학 문제 — 최종 답을 확인한다.
  코드 — 테스트를 실행한다.
- 학습한 보상 모델을 쓰지 않으므로 **대리 목표도 없습니다**.
- 추론 작업에 강화학습 계산을 확장할 수 있게 한다
- 사후 학습 시 **inference 시간 확장** 가능: 각 문제당 생성 단계에서 더 많은 컴퓨팅 자원을 사용하면 성능이 컴퓨팅 자원에 로그선형적으로 향상됨
- RLVR은 **Tülu 3** [@lambert2024t]에 의해 명명되었으며, **DeepSeek R1**에 의해 확산됨 [@guo2025deepseek]

|||

![](assets/rlvr-system.png)

---

## 전통적인 강화학습, LLM의 RLHF, RLVR 비교

| | 전통적인 강화학습 | RLHF | RLVR |
|---|---|---|---|
| **보상** | 환경 | 학습한 대리 보상 | 검증 가능한 정확한 보상 |
| **상태 전이** | 예 | No | No |
| **보상 세부성** | 단계당 | 응답당 | 응답당 |
| **주요 도전 과제** | 탐색-이용 균형 | 과최적화 | 과제 일반화 |
| **예시** | CartPole | 대화 스타일 튜닝 | 수학 추론 |

---

<!-- layout: section-break -->

## 기존 선호도 수집을 넘어 사후 학습 규모를 키우는 시대로

---

## OpenAI의 대표적인 스케일링 그래프: o1-preview

<!-- img-align: center -->
<!-- cite-right: openai2024o1 -->

![](assets/o1.webp)

---

## o1: 추론 시 연산량 늘리기

<!-- columns: 2 -->
<!-- cite-right: openai2024o1 -->

추론 계산(생성 토큰 수)과 다운스트림 성능 사이에 로그 선형 관계가 존재한다.

- 이것은 모델의 기본적인 특성으로, RLVR를 통해 일반화된 형태로 열리게 된다.
- 다양한 방법으로 수행 가능: 하나의 장기적 사고(CoT) 시퀀스, 병렬 처리를 통한 여러 에이전트, 또는 이 둘의 조합
- 추론 시간 확장성 향상은 곡선의 그래디언트와 절편을 변화시킨다

|||

![](assets/o1-test-time.png)

---

## o1: 강화학습으로 학습 시 연산량 늘리기

<!-- columns: 2 -->
<!-- cite-right: openai2024o1 -->

o1 릴리스(및 미래의 추론/에이전트 기반 모델)에서 간과된 부분 중 하나
- 강화학습의 컴퓨팅 자원 확대도 성능에 대해 로그-선형한 수익을 제공한다!
- 핵심 질문: 스케일링된 강화학습이 기본 모델에서 더 많은 것을 도출하는 것인지, 아니면 실제로 새로운 능력을 교육하는 것인지?

언어 모델의 학습에 대한 양쪽 방향 확장 지형을 제공함 — 사전 학습과 사후 학습 모두 포함함.
세 번째 확장 지점은 추론 단계에 있음(그곳에서는 가중치 업데이트가 이루어지지 않음).

|||

![](assets/o1-train-time.png)


---

## Cursor Composer 1.5: 강화학습 기반 스케일링

<!-- img-align: center -->
<!-- cite-right: cursor2026composer15 -->

![](assets/cursor-composer-1_5-scaling.png)

---

## DeepSeek-R1-Zero: 강화학습 기반 스케일링

<!-- img-align: center -->
<!-- cite-right: guo2025deepseek -->

![](assets/deepseek-r1-zero-figure1-training.png)

---

<!-- columns: 30/70 -->
## Olmo 3.1: 강화학습 규모 키우기

<!-- cite-right: teamolmo2025olmo3 -->

현재까지 최소한의 "전체 개방형" 대규모 강화학습 실험 중 하나.
- 일반적인 32B 추론 모델을 학습함.
- 전체 강화학습은 **224개 GPU**에서 약 28일 동안 진행됨.
- 성능 향상은 전체 학습 과정 동안 매우 일관되며, 중단할 때까지 계속 증가하고 있었음!

|||

![](assets/olmo31-extended-rl.jpeg)

---

## 여기서 무엇을 배울 수 있을까?

사후 학습과 강화학습(RLHF)이 지금까지보다 더 빠르게 변화하고 있다.
- 이제 언어 모델은 처음부터 도구 사용을 염두에 두고 개발합니다. 가중치뿐 아니라 도구와 하네스(모델에 도구 사용법을 알려 주는 방식)도 중요합니다.
- RLHF와 인간 선호도는 사라지지 않았지만, 산업 중심에서 더 느리게 진화하고 있다.
- 언어 모델 개발과 연구는 코딩 에이전트의 도입으로 빠르게 변화하고 있다.

---

<!-- rows: 50/50 -->
## 강의 1: 개요

<!-- row-columns: 34/33/33 -->

```box
title: "1강"
tone: accent
compact: true
content: |
  1. 서론
  2. 관련 연구 개요
  3. 학습 개요
```

|||

```box
title: "핵심 학습 파이프라인"
tone: muted
compact: true
content: |
  4. 지시 미세조정
  5. 보상 모델
  6. 강화학습
  7. 추론
  8. 직접 정렬
  9. 거부 샘플링
```

|||

```box
title: "데이터 및 선호도"
tone: muted
compact: true
content: |
  10. 선호도란 무엇인가
  11. 선호도 데이터
  12. 합성 데이터 및 CAI
```

===

<!-- row-columns: 34/33/33 -->

```box
title: "실제 고려사항"
tone: muted
compact: true
content: |
  13. 도구 사용
  14. 과최적화
  15. 정규화
  16. 평가
  17. 제품 및 캐릭터
```

|||

```box
title: "부록"
tone: surface
compact: true
content: |
  - A. 정의
  - B. 스타일 및 정보
  - C. 실무 문제
```

|||

```box
title: "코스 홈"
tone: surface
compact: true
content: |
  - rlhfbook.com
  - 공유 참조 및 다음 강의 자료는 여기에 있습니다
```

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
