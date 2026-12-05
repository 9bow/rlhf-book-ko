---
title: "고전 강화학습에서 최전선 LLM까지"
author: "Nathan Lambert"
date: "2026년 12월"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
show_animations: true
footer:
  left: "rlhfbook.com"
  center: "MIT 6.7920"
  right: "Lambert {n}/{N}"
custom_css: talk.css
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 고전 강화학습에서 최전선 LLM까지

<div class="colloquium-title-eyebrow">2026년 12월 1일</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
<p>Trillium Labs 대표</p>
<p><a href="https://rlhfbook.com/mit-2026">rlhfbook.com/mit-2026</a></p>
</div>
---

<!-- class: fig-below -->

## 사후 학습이란?

사후 학습은 다음 토큰을 예측하는 기본 모델이 실제 작업을 더 잘 수행하도록 만드는 여러 기법과 실무 방법을 아우릅니다.

대표적인 최적화 방법은 **지도 미세조정(SFT)**, **선호도 미세조정과 인간 피드백 기반 강화학습(RLHF)**, **검증 가능한 보상을 활용한 강화학습(RLVR)**입니다.

<div class="fig">
<img src="assets/post-training-rounds.png" alt="현대 사후 학습에서는 기본 모델로 합성 응답을 여러 차례 생성한다. 보상 모델이나 LLM 평가자가 응답을 채점하고, DPO, PPO, 거부 샘플링으로 모델을 최적화한다.">
<p class="fig-caption">여러 라운드로 진행하는 현대 사후 학습(<a href="https://rlhfbook.com/c/03-training-overview#canonical-training-recipes">RLHF Book 3장</a>)</p>
</div>

---

## 사후 학습이란?

사후 학습은 다음 토큰을 예측하는 기본 모델이 실제 작업을 더 잘 수행하도록 만드는 여러 기법과 실무 방법을 아우릅니다.

대표적인 최적화 방법은 **지도 미세조정(SFT)**, **선호도 미세조정과 인간 피드백 기반 강화학습(RLHF)**, **검증 가능한 보상을 활용한 강화학습(RLVR)**입니다.


‘사후 학습’은 OpenAI에서 나온 용어입니다. 2023년 GPT-4 출시 때 이 용어가 공개적으로 널리 알려졌습니다.

> “GPT-4는 문서에서 다음 토큰을 예측하도록 사전 학습한 트랜스포머 기반 모델입니다. 사후 학습의 정렬 과정은 사실성과 원하는 행동을 따르는 정도를 평가하는 지표에서 성능을 높입니다.”

---

## 모델 학습의 세 단계

<div class="train-pipeline">
<div class="train-stage">사전 학습</div>
<div class="train-arrow">→</div>
<div class="train-stage">중간 학습 / SFT</div>
<div class="train-arrow">→</div>
<div class="train-stage">RL</div>
<div class="train-note train-note--pre">
<ul>
<li>대규모 웹 텍스트 사용</li>
<li>지식의 토대가 되는 <strong>기본 모델</strong>을 만든다.</li>
</ul>
</div>
<div class="train-note train-note--mid">
<ul>
<li>품질이 높은 웹 텍스트와 사고의 연쇄를 익힐 추론 궤적을 사용한다. 이 단계는 강화학습 규모를 늘릴 때 중요하다.</li>
<li>사후 학습의 첫 단계인 <strong>지도 미세조정(SFT)</strong>과 겹치는 부분이 많다. 강화학습에 앞서 전체 추론 궤적을 학습한다.</li>
<li>사고의 연쇄 능력이 거의 없는 ‘순수한 기본 모델’이 공개 모델이나 연구소 내부에 여전히 있는지는 불분명하다.</li>
</ul>
</div>
<div class="train-note train-note--rl">
<ul>
<li>에이전트 강화학습에 약 100만 개 환경을 쓴다. 큰 규모의 실행에서는 여러 주 동안 GPU 1만 개 이상을 사용한다.</li>
<li>이제 강화학습이 사전 학습보다 더 많은 연산을 쓰며, 상당량은 롤아웃 생성에 든다. <a href="https://reflection.ai/blog/introducing-beam">Beam</a>은 GB300 6,144개로 4주 미만 사전 학습을 하고, GB300 약 10,500개로 4주 동안 강화학습을 하며 롤아웃 1억 개 이상을 생성했다.</li>
</ul>
</div>
</div>

---

## 사후 학습 레시피의 변화

지난 1년 동안 사후 학습 레시피는 그 전 3년을 합친 것보다 더 많이 바뀌었습니다.

- **2022~2023년(InstructGPT)**. SFT → 보상 모델 → 강화학습의 3단계.
- **2024년(Llama 3, Tülu 3 등)**. InstructGPT 레시피가 발전하며 단계가 늘고 RLVR이 추가됨.
- **2025년(DeepSeek R1)**. 추론 모델의 등장으로 대규모 강화학습이 중심이 됨.
- **2026년(MiMo-V2-Flash)**. 여러 전문 모델을 별도로 학습한 뒤 하나로 통합함.

---

<!-- columns: 40/60 -->
<!-- class: fig-right -->

## InstructGPT(2022년 3월)의 표준 3단계

- 사람이 작성한 시범 응답으로 **SFT** 수행
- 사람이 비교한 결과로 **보상 모델** 학습
- 보상 모델이 매긴 점수를 사용해 **PPO** 실행

|||

<div class="fig">
<img src="assets/instructgpt-recipe.png" alt="InstructGPT의 세 단계. 시범 응답으로 지도 미세조정하고, 비교 데이터로 보상 모델을 학습한 뒤 PPO를 실행한다.">
</div>

---

<!-- columns: 46/54 -->
<!-- valign: center -->
<!-- class: fig-right -->

## DeepSeek R1(2025년 1월)과 강화학습의 부상

**학습 레시피**

- **R1-Zero**는 기본 모델에 SFT 없이 강화학습(GRPO)을 적용해, 이후 전체 학습에서 쓸 **추론 행동의 초기 사례**를 만듭니다.
- **R1**은 추론 SFT 또는 중간 학습 → 추론 강화학습 → 거부 샘플링 SFT → 최종 강화학습 순으로 진행합니다.

|||

<div class="fig">
<img src="assets/deepseek-r1-recipe.png" alt="DeepSeek-R1의 다단계 과정. R1-Zero에 이어 콜드 스타트 SFT, 추론 강화학습, 거부 샘플링 SFT, 최종 강화학습을 수행한다.">
</div>

---

<!-- class: fig-below -->

## MOPD(2026). 전문화와 온-정책 증류

1단계에서는 SFT로 추론의 기반을 만듭니다. 2단계에서는 기존 사후 학습 레시피로 분야별 교사 모델을 학습합니다. 3단계에서는 다중 교사 온-정책 증류(MOPD)로 최종 학생 모델 하나를 학습합니다.

MiMo-V2-Flash가 MOPD를 도입했습니다. 이후 DeepSeek V4, Nemotron 3 Ultra, 최신 GPT 모델 등에서도 활용합니다.

<div class="fig">
<img src="assets/mopd-recipe.png" alt="분야별 사후 학습과 MOPD. 공통 SFT 모델에서 여러 분야의 SFT 교사를 만들고, 각각 강화학습으로 학습한 뒤 다중 교사 온-정책 증류로 최종 모델을 만든다.">
<p class="fig-caption">분야별 사후 학습과 MOPD(<a href="https://rlhfbook.com/c/03-training-overview#canonical-training-recipes">RLHF Book 3장</a>) [@mimo2025flash]</p>
</div>

---

<!-- class: project-timeline -->

## 3년간의 사후 학습 프로젝트. RLHF 재현에서 추론의 기초까지

<div class="htl">
<div class="htl-year" style="left: 10.54%"><span>2024</span></div>
<div class="htl-year" style="left: 42.18%"><span>2025</span></div>
<div class="htl-year" style="left: 73.73%"><span>2026</span></div>
<ul>
<li style="--x: 4.67%; --lift: 128px"><span class="tl-date">2023년 10월</span> <strong>Zephyr β</strong> <span class="tl-cite">[@tunstall2023zephyr]</span></li>
<li class="below" style="--x: 6.66%; --lift: 128px"><span class="tl-date">2023년 11월</span> <strong>Tülu 2</strong> <span class="tl-cite">[@ivison2023camels]</span></li>
<li style="--x: 13.22%; --lift: 40px"><span class="tl-date">2024년 2월</span> <strong>OLMo</strong> <span class="tl-cite">[@groeneveld2024olmo]</span></li>
<li class="below" style="--x: 17.37%; --lift: 40px"><span class="tl-date">2024년 3월</span> <strong>RewardBench</strong> <span class="tl-cite">[@lambert2024rewardbench]</span></li>
<li style="--x: 31.81%; --lift: 128px"><span class="tl-date">2024년 9월</span> <strong>OLMoE</strong> <span class="tl-cite">[@muennighoff2024olmoe]</span></li>
<li class="below" style="--x: 38.63%; --lift: 40px"><span class="tl-date">2024년 11월</span> <strong>Tülu 3</strong> <span class="tl-cite">[@lambert2024t]</span></li>
<li style="--x: 39.07%; --lift: 40px"><span class="tl-date">2024년 11월</span> <strong>OLMo 2</strong> <span class="tl-cite">[@olmo20242]</span></li>
<li style="--x: 55.32%; --lift: 40px"><span class="tl-date">2025년 6월</span> <strong>RewardBench 2</strong> <span class="tl-cite">[@malik2025rewardbench]</span></li>
<li class="below" style="--x: 70.1%; --lift: 40px"><span class="tl-date">2025년 11월</span> <strong>Olmo 3</strong> <span class="tl-cite">[@teamolmo2025olmo3]</span></li>
<li style="--x: 79.17%; --lift: 40px"><span class="tl-date">2026년 3월</span> <strong>Olmo Hybrid</strong> <span class="tl-cite">[@merrill2026olmohybrid]</span></li>
<li class="below left" style="--x: 92.05%; --lift: 128px"><span class="tl-date">2026년 6월</span> <span class="htl-row"><strong>TMax</strong> <span class="tl-cite">[@ivison2026tmax]</span></span> <span class="htl-row"><strong>Never Give Up</strong> <span class="tl-cite">[@noukhovitch2026ngu]</span></span> <span class="htl-row"><strong>Context LMs</strong> <span class="tl-cite">[@shao2026clm]</span></span></li>
</ul>
</div>

---

## 최전선 연구소에서는 사후 학습(RL)에 가장 많은 연산을 쓴다

<!-- footnote-right: [OfficeChai을 통해 반분석](https://officechai.com/ai/while-share-of-inference-has-held-steady-over-the-last-2-years-pre-training-compute-has-moved-to-post-training-semi-analysis/) -->

<!-- img-align: center -->

![2024년 1분기부터 2026년 4분기까지 Anthropic과 OpenAI의 합산 연산량을 작업별로 나눈 비중. 후반 분기는 추정치다. 사전 학습의 비중은 67%에서 7%로 줄고, 사후 학습과 RL은 5%에서 55%로 늘었다.](assets/semianalysis-compute-share.png)

---

## 사전 학습과 강화학습의 컴퓨팅 비용 비교

같은 모델에서 강화학습과 사전 학습에 쓴 시간을 GPU 시간 단위로 비교합니다.

<div class="compute-table">

| 모델 | 사전 학습 | RL | RL / 사전 학습 |
|---|---|---|---|
| **DeepSeek R1** <small>2025년 1월<br>총 671B, 활성 37B</small> | **2.66M** <small>H800 GPU 시간 [@deepseekai2025deepseekv3technicalreport]</small> | **0.14M** <small>H800 GPU 시간 [@guo2025deepseeknature]</small> | **~5%** |
| [**Beam**](https://reflection.ai/blog/introducing-beam) <small>2026년 10월<br>총 501B, 활성 23B</small> | **< 4.1M** <small>GB300 6,144개, 4주 미만</small> | **~7.1M** <small>GB300 10.5K개, 4주</small> | **> 1.7×** |
| [**Inkling 2 Small**](https://thinkingmachines.ai/news/inkling-2-small) <small>2026년 11월<br>총 594B, 활성 17B</small> | **~0.11M\\*** <small>GPU 약 1.5K개, 3일 미만</small> | **~0.44M** <small>GPU 2,048개, 9일</small> | **~4×\\*** |

</div>

<div class="compute-note">*추정치. Thinking Machines는 사전 학습 기간만 공개했다. GPU 시간은 사용률을 반영하지 않는다. RL은 샘플링에 시간을 많이 쓰므로 FLOP으로 계산하면 GPU 시간으로 계산한 비중보다 작다.</div>

---

<!-- valign: center -->
## 이 강의에서 다룰 내용

LLM에 강화학습을 적용하는 방법과 최전선 모델에서 마주치는 문제를 살펴봅니다.

최전선 모델의 강화학습은 시스템 구현, 안정성, 처리량이 좌우합니다. 학습 신호 역시 중요하며, 주로 데이터 엔지니어링에서 만들어지지만 이 강의에서는 시스템에 집중합니다.
---

## 이 강의에서 다룰 내용

LLM에 강화학습을 적용하는 방법과 최전선 모델에서 마주치는 문제를 살펴봅니다.

다음 내용을 살펴봅니다.

1. **LLM 코드의 정책 그래디언트.** 로그 확률과 로짓, 대리 손실로 REINFORCE를 PyTorch 몇 줄로 구현합니다.
2. **비동기 강화학습 시스템.** 대규모 LLM에서 강화학습을 수행하는 일반적인 방식을 알아봅니다.
3. **학습과 추론의 불일치.** 최근 강화학습 알고리즘이 해결하려는 공통 과제를 살펴봅니다.

---

## 이 강의에서 사용하는 표기

<div class="notation-table">

| 기호 | 의미 | 책과 강의의 표기 |
|--------|---------|-----------------|
| $x$ | 프롬프트 | $s$ |
| $a = (a_1, \dots, a_T)$ | 토큰을 하나씩 생성한 전체 응답 | $a$ |
| $v \in \mathcal{V}$ | 어휘 집합의 토큰 하나 | $v$ |
| $p_\theta$ | **학습자**. 학습 프레임워크(예: FSDP)의 다음 토큰 분포 | $\pi_\theta^{\text{learner}}$ |
| $q$ | **샘플러**. 추론 엔진(예: vLLM)의 다음 토큰 분포. 이 분포에는 그래디언트 업데이트를 적용하지 않는다. | $\pi_\theta^{\text{sampler}}$ |
| $\boldsymbol{\xi}_v = \nabla_\theta \log p_v$ | 토큰 $v$의 그래디언트 **점수** | $\boldsymbol{\xi}_v$ |
| $A$ | 전체 응답의 이점. 예를 들어 $r - b(x)$ | $A$ |

</div>

$p_v$와 $q_v$는 프롬프트 $x$와 접두 문맥 $a_{<t}$가 주어졌을 때, 해당 위치에서 토큰 $v$가 나올 확률을 줄여 쓴 표기입니다.

---

<!-- layout: section-break -->

## LLM에서 강화학습 기초 구현하기

---


<!-- columns: 50/50 -->
<!-- valign: center -->
## 강화학습 복습. 에이전트와 환경의 상호작용

**고전 강화학습**은 MDP $(\mathcal{S}, \mathcal{A}, P, r, \gamma)$에서 행동하는 에이전트를 다룹니다.

- 각 스텝에서 환경은 정해진 보상 함수에 따라 보상을 줍니다.
- 최적화 목표는 누적 리턴 $J(\pi) = \mathbb{E}_{\tau \sim p_\pi}\!\left[\sum_{t} \gamma^t r(s_t, a_t)\right]$입니다.

|||

![에이전트가 행동을 하고 환경이 상태와 보상을 반환하는 강화학습 루프.](assets/rl.png)

---

## 언어 모델을 에피소드형 MDP로 보기

| MDP 개념 | 언어 모델 |
|-------------|---------------|
| 상태 $s_t$ | 프롬프트와 지금까지 생성한 토큰 $(x, a_{<t})$ |
| 행동 $a_t$ | 다음 토큰 $a_t$ |
| 전이 | 토큰을 확률적으로 뽑고, 뽑은 토큰을 시퀀스에 이어 붙인다. |
| 정책 $\pi_\theta(a_t \mid s_t)$ | 언어 모델의 다음 토큰 분포 |
| 에피소드 | 프롬프트 하나에 대한 응답 하나 |
| 종료 보상 | 보상 모델, 검증기, 평가 모델이 매긴 점수 |
| $\gamma$ | 보통 1.0. 보상을 할인하지 않는다. |

이 MDP를 구현하는 두 관점이 있습니다. PPO와 GAE는 **토큰 수준**에서 각 토큰을 행동으로 봅니다. REINFORCE나 GRPO에서는 전체 응답을 하나의 행동으로 보는 **시퀀스 수준**의 관점이 편리합니다.

---

<!-- class: diagram-md -->
## LLM 강화학습. 검증 가능한 보상을 활용한 강화학습(RLVR)

<!-- img-align: center -->

![생성한 응답을 채점해 검증 가능한 보상으로 정책을 업데이트하는 강화학습 시스템.](assets/rlvr-system.png)

---

<!-- class: diagram-md -->
## LLM 강화학습. 에이전트 강화학습

<!-- img-align: center -->

![도구를 호출하고 환경의 응답을 관찰하며 정책을 학습하는 에이전트 강화학습 루프.](assets/tool_use_rl_loop.png)

---

## 복습. 정책 그래디언트

목적함수와 그 그래디언트는 다음과 같습니다.

$$J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)]$$

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

샘플링한 토큰마다 해당 토큰의 확률을 높이는 매개변수 공간의 방향($\nabla \log \pi$)을 구합니다. 그 값을 행동의 결과가 기대보다 얼마나 좋았는지를 나타내는 $\Psi_t$로 스케일합니다.

---

## 복습. 손실을 계산할 때 로그 확률을 더하는 이유

언어 모델은 토큰을 하나씩 생성하므로 궤적 확률은 다음 토큰 확률의 곱입니다. 다음 상태에는 새 토큰을 이어 붙일 뿐이므로, 환경 전이에서 $\theta$에 의존하는 항은 추가되지 않습니다.

$$p_\theta(\tau) = \prod_{t=0}^{T} \pi_\theta(a_t \mid s_t)$$

<!-- step -->

로그를 취하면 곱이 합이 됩니다. 따라서 그래디언트도 토큰별 항의 합입니다.

$$\nabla_\theta \log p_\theta(\tau) = \nabla_\theta \sum_{t=0}^{T} \log \pi_\theta(a_t \mid s_t) = \sum_{t=0}^{T} \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

---

## 복습. 정책 그래디언트를 얻는 손실 함수

이점 $A_i$를 궤적 전체에서 상수로 놓고, 음의 그래디언트가 정책 그래디언트에 해당하는 손실을 정의합니다.

$$
\begin{aligned}
L(\theta) &= -\frac{1}{N} \sum_{i=1}^{N} A_i \sum_{t} \log \pi_\theta(a_{i,t} \mid s_{i,t}) \\
-\nabla_\theta L(\theta) &= \frac{1}{N} \sum_{i=1}^{N} A_i \sum_{t} \nabla_\theta \log \pi_\theta(a_{i,t} \mid s_{i,t})
\end{aligned}
$$

$L$에 대한 그래디언트 하강은 $J$에 대한 그래디언트 상승에 해당합니다.

**구현할 때는** 손실을 코드로 작성하면 자동 미분이 그래디언트를 계산합니다.

---

## 손실에서 그래디언트 구하기

코드에서는 **로그 확률**을 계산하고 자동 미분으로 그래디언트를 구합니다.

```python
seq_log_probs = (token_log_probs * completion_mask).sum(dim=-1)
loss = -(seq_log_probs * advantages.detach()).mean()
loss.backward()  # fills each parameter's .grad with ∇L
optimizer.step()  # θ ← θ - η ∇L
```

두 번째 줄이 정책 그래디언트를 구현합니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} A \, \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

`loss.backward()`는 역전파로 모든 매개변수에 대해 $\partial L / \partial \theta$를 계산합니다.
`optimizer.step()`은 매개변수를 업데이트합니다.
강화학습의 손실 값은 0을 중심으로 분포하기도 합니다. 사전 학습에서 보는 매끄러운 지표 곡선과 다른 모양을 보일 수 있습니다.
오늘날 사용하는 강화학습 알고리즘 대부분은 이 계산을 변형한 것입니다.

---

## 코드로 보는 REINFORCE 손실

가장 단순한 정책 그래디언트 손실입니다.

```python
# rewards: (B,) — one reward per sequence
# seq_log_probs: (B,) — sum of log-probs over completion tokens

# Baseline: average reward in the batch
baseline = rewards.mean()
advantages = rewards - baseline

# REINFORCE loss (negative because we minimize)
loss = -(advantages * seq_log_probs).mean()
```

이점이 양수이면 확률을 높이고, 음수이면 낮춥니다.

토큰별 손실을 `.mean()`처럼 스칼라 하나로 집계하는 방법도 학습에 영향을 줍니다. [책 6장](https://rlhfbook.com/c/06-policy-gradients#loss-aggregation-tradeoffs)과 [정규 강의](https://www.youtube.com/watch?v=i-AIMpZHgeg&t=2704s)에서 자세히 다룹니다.

---

<!-- layout: section-break -->

## 분산 강화학습의 과제

---

## 분산 강화학습 시스템의 구조

<!-- columns: 50/50 -->

강화학습은 생성과 업데이트라는 두 작업을 수행합니다. 이를 두 GPU 그룹에 나눠 맡깁니다.

- 추론 GPU의 **행위자**는 vLLM 같은 엔진으로 응답을 생성합니다.
- 학습 GPU의 **학습자**는 정책 그래디언트 업데이트를 계산합니다.

Ray 같은 프로세스 관리 라이브러리가 두 그룹의 데이터 흐름을 조율합니다. 일정한 간격으로 학습자의 모델 가중치를 행위자에게 보냅니다.

|||

![프롬프트와 결과를 담은 큐로 학습자 GPU와 행위자 GPU를 연결한 분산 강화학습 시스템.](assets/distributed-rl.png)

---

## 동기 방식. 생성과 학습에 GPU 공유

<!-- cite-right: noukhovitch2024asynchronous -->

기본적인 정책 그래디언트 구현은 **온-정책**으로 동작합니다. 모델을 업데이트하기 전에 해당 모델이 생성한 응답에 점수를 매깁니다.

<!-- img-align: center -->

![같은 GPU에서 생성과 학습을 번갈아 수행하는 동기 방식.](assets/async_v_synch_rl_1.png)

---

## 중간 방식. GPU를 분리한 온-정책 학습

<!-- cite-right: noukhovitch2024asynchronous -->

같은 GPU를 추론과 학습 사이에서 전환할 때마다 상당한 고정 비용이 듭니다.
중간 단계로 GPU를 작업별로 나눠 사용하면 어떨까요?
**이 방식에서도 GPU가 대기하는 시간은 남습니다.**

<!-- img-align: center -->

![GPU를 생성과 학습에 따로 배정하고 서로 기다리는 동기 방식.](assets/async_v_synch_rl_2.png)

---

## 비동기 방식. 오프-정책 학습

<!-- cite-right: noukhovitch2024asynchronous -->

흔히 쓰는 방법은 별도의 GPU 노드에서 추론과 학습을 계속 진행하는 것입니다. **생성 모델이 학습 모델보다 1~N 스텝 뒤처질 수 있습니다.**

<!-- img-align: center -->

![별도 GPU에서 생성과 학습을 동시에 수행하는 비동기 방식.](assets/async_v_synch_rl_3.png)

이 차이는 대개 감당할 수 있지만, 지연이 지나치면 학습에 문제가 생깁니다.

---

<!-- columns: 42/58 -->
## 동기 학습과 비동기 학습

<!-- cite-right: noukhovitch2024asynchronous -->

<div class="col-text-sm">

**이론적인 온-정책 방식**에서는 생성과 업데이트를 번갈아 합니다.

응답 배치에 점수를 매긴 뒤, 한 에폭에서 몇 에폭까지 업데이트에 사용하고 버립니다.

**실제 비동기 방식**에서는 처리량을 높이기 위해 다른 GPU 그룹에서 생성과 학습을 동시에 실행합니다. 생성 모델은 학습 모델보다 1~N 스텝 뒤처질 수 있습니다.

완전히 온-정책으로 동작하면 생성이나 학습 중 한쪽 GPU가 대기합니다. 데이터가 조금 오래된 정도의 오프-정책 편차는 대개 허용할 수 있습니다.

</div>

|||

![동기 학습에서는 GPU가 대기한다. 생성과 학습을 분리해도 온-정책을 유지하려면 대기해야 한다. 비동기 방식은 오프-정책 데이터를 허용해 두 작업을 겹쳐 실행한다.](assets/async_v_synch_rl.png)

---


<!-- columns: 45/55 -->
<!-- valign: center -->
## 오래 걸리는 생성 때문에 대기하는 GPU

<!-- cite-right: teamolmo2025olmo3 -->

**정적 배치 처리**에서는 행위자가 전체 배치를 생성하고, 가장 긴 시퀀스까지 끝나야 결과를 반환합니다.

- 낭비되는 연산 비율은 (최대 길이 − 평균 길이) / 최대 길이입니다.
- Olmo 3는 최대 길이 32K에서 평균 14,628토큰을 생성했습니다. 연산 자원의 최대 **54%**가 낭비될 수 있습니다.
- 에이전트 강화학습에서는 한 궤적이 도구를 2번, 다른 궤적은 200번 호출할 수 있습니다. 도구 실행 때문에 지연과 복잡성이 더 커집니다.

|||

![정적 배치 처리. 분홍은 프리필, 초록은 디코딩, 짙은 초록은 종료 토큰, 회색은 배치가 끝날 때까지 대기하는 구간이다.](assets/olmo3-static-batching.png)

---


<!-- columns: 45/55 -->
<!-- valign: center -->
## 해결책. 생성 중에 추론 모델의 가중치 업데이트

<!-- cite-right: teamolmo2025olmo3 -->

<div class="col-text-sm">

| Olmo 3 강화학습 인프라 | 초당 토큰 수 |
|---|---:|
| Olmo 2 기준 | 881 |
| 연속 배치 처리 추가 | 975 |
| 스레드 처리 개선 | 1,358 |
| 생성 중 가중치 업데이트 추가 | **2,949** |

**연속 배치 처리**는 시퀀스 하나가 끝나자마자 빈 자리에 새 프롬프트를 넣습니다.

**생성 중 가중치 업데이트**는 생성을 멈추거나 KV 캐시를 버리지 않고 새 가중치를 불러옵니다. 처리량이 가장 크게 늘지만, 한 응답 안의 토큰이 서로 다른 가중치에서 생성될 수 있습니다.

</div>

|||

![연속 배치 처리는 끝난 행을 S5~S7처럼 곧바로 채워 빈 슬롯이 대기하는 시간을 없앤다.](assets/olmo3-continuous-batching.png)

---


<!-- columns: 62/38 -->
<!-- valign: center -->
## 생성 중 가중치 업데이트의 대표 사례. PipelineRL

생성 중 가중치 업데이트의 대표 사례는 **PipelineRL**입니다 [@piche2025pipelinerl].

[arxiv.org/abs/2509.19128](https://arxiv.org/abs/2509.19128)

|||

![생성을 멈추지 않고 업데이트를 적용하는 PipelineRL 논문.](assets/pipelinerl-paper-2025.png)

---

## 코드로 보는 학습 스텝 한 번

```python
# 1. Sample completions on the inference engine (pseudocode)
#    Optional: keep the sampler's per-token log-probs (no gradients)
input_ids, completion_mask, sampler_logprobs = sampler.generate(prompts, n=G)

# 2. Score them, then center within each group
rewards = verifier(prompts, input_ids)                  # (B*G,)
advantages = group_center(rewards, G)                   # (B*G,)

# 3. Recompute log-probs on the trainer, this time with gradients
logits = model(input_ids).logits[:, :-1, :]
token_logprobs = logits.log_softmax(-1).gather(
    -1, input_ids[:, 1:].unsqueeze(-1)).squeeze(-1)
seq_logprobs = (token_logprobs * completion_mask[:, 1:]).sum(-1)

# 4. Update, then sync the new weights back to the sampler
(-(advantages * seq_logprobs).mean()).backward()
optimizer.step()
sampler.load_weights(model)
```

---

## 추론에서 학습으로 전달하는 데이터

<div class="handoff-grid">
<div class="handoff-box">
<h3>추론 GPU</h3>
<p class="handoff-sub">vLLM / SGLang &middot; 샘플러 <span class="math inline">q</span></p>
<ul>
<li><code>no_grad</code>에서 페이징 KV 캐시를 사용해 응답을 디코딩한다.</li>
<li>활성값을 저장하지 않으므로 역전파를 할 수 없다.</li>
<li>선택적으로 토큰과 함께 스칼라 <span class="math inline">\log q(a_t)</span> 또는 상위 <span class="math inline">k</span>개 값을 기록한다.</li>
</ul>
</div>

<div class="handoff-arrows">
<div class="handoff-arrow">
<span class="arrow-glyph">⟶</span>
<strong>토큰과 보상</strong><br>
+ 선택 항목 <span class="math inline">\log q</span><br>
<small>(활성값은 보내지 않음)</small>
</div>
<div class="handoff-arrow handoff-arrow--back">
<span class="arrow-glyph">⟵</span>
<strong>갱신한 가중치 <span class="math inline">\theta</span></strong><br>
<small>(주기적으로 또는 생성 중에 NCCL로 전송)</small>
</div>
</div>

<div class="handoff-box handoff-box--train">
<h3>학습 GPU</h3>
<p class="handoff-sub">FSDP / Megatron &middot; 학습자 <span class="math inline">p_\theta</span></p>
<ul>
<li>응답마다 전체 <strong>순전파</strong>를 수행해 자동 미분이 가능한 <strong><span class="math inline">\log p_\theta(a_t)</span>를 다시 계산</strong>한다.</li>
<li>역전파에 필요한 활성값을 다시 만든다.</li>
<li>계산한 <span class="math inline">\log p_\theta</span>와 전달받은 <span class="math inline">\log q</span>를 비교해 오프-정책 보정을 적용한다.</li>
</ul>
</div>
</div>

<div class="handoff-takeaway">
<strong>비동기 강화학습의 두 방식.</strong> (1) <em>재계산만 수행</em>. 토큰 ID와 보상만 전달하므로 구현이 간단하다. 학습자 쪽에서는 가중치 지연과 엔진 차이를 알 수 없다. (2) <em><span class="math inline">\log q</span>를 전달하고 <span class="math inline">\log p_\theta</span>를 재계산</em>. 토큰마다 전송할 값이 조금 늘지만 TIS, MIS, 점수 센터링에 필요한 샘플링 확률을 얻는다.
</div>

---

## 학습과 추론의 불일치 정의

프롬프트 $x$와 접두 문맥 $a_{<t}$가 주어진 한 위치에서, 각 시스템은 다음 토큰 분포를 정의합니다.

$$
\begin{aligned}
p_v &= \pi_{\theta}^{\text{train}}(v \mid x, a_{<t}) && \text{learner: current weights, training engine} \\
q_v &= \pi_{\tilde{\theta}}^{\text{infer}}(v \mid x, a_{<t}) && \text{sampler: synced weights, inference engine}
\end{aligned}
$$

**학습과 추론의 불일치**(TIM)는 $q \neq p$일 때 생깁니다. 원인은 크게 두 가지입니다.

- **가중치 지연**. 마지막 동기화 이후 학습자의 가중치가 바뀌므로 $\tilde{\theta} \neq \theta$입니다.
- **수치 차이**. $\tilde{\theta} = \theta$여도 다른 커널, 정밀도, 병렬화 방식, 양자화 KV 캐시로 인해 $\pi^{\text{infer}} \neq \pi^{\text{train}}$일 수 있습니다. 양자화 KV 캐시는 접두 문맥의 어텐션 키와 값을 더 적은 비트로 저장합니다. [Yao 외](https://fengyao.notion.site/off-policy-rl)와 [@marek2026score]를 참고하세요.


---

## 불일치를 시각화하기

<!-- cite-right: minimax2025minimax_m1 -->

<!-- img-align: center -->

![MiniMax-M1에서 같은 토큰에 부여한 학습 확률과 추론 확률을 보정 전후로 비교했다. 보정한 뒤에는 더 가까워졌지만 차이가 남아 있다.](assets/minimax-m1-logprob-mismatch.png)

---

## 비동기 학습이 실제로 추정하는 값

목표로 삼는 그래디언트는 학습자에서 샘플을 뽑습니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim p_\theta}\left[ A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right]$$

<!-- step -->

실제 구현에서는 샘플러에서 샘플을 뽑고, 학습자에 대해 미분합니다.

$$\hat{g} = \mathbb{E}_{a \sim q}\left[ A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right]$$

<!-- step -->

$q \neq p$이면 두 값이 다릅니다. 토큰 자체와 그 앞에 놓인 접두 문맥이 모두 목표 분포와 다른 곳에서 샘플링되기 때문입니다.

---

## 전통적인 보정 방법. 중요도 샘플링

시퀀스 확률의 비율로 다시 가중하면 목표 그래디언트를 정확히 복원합니다 [@marek2026score].

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim q}\left[ w(a) \, A \sum_{t=1}^{T} \boldsymbol{\xi}_{a_t} \right], \qquad w(a) = \frac{p_\theta(a \mid x)}{q(a \mid x)}$$

<!-- step -->

드문 토큰에서는 $w$가 아주 커질 수 있어 그래디언트의 분산이 커집니다.

절단된 중요도 샘플링 [@ionides2008truncated]은 토큰별 비율에 상수 $C$를 상한으로 둡니다. 정책 그래디언트의 분산을 제한하는 대신 약간의 편향이 생깁니다.

$$w_t = \frac{p(a_t \mid x, a_{<t})}{q(a_t \mid x, a_{<t})}, \qquad \tilde{w}_t = \min(w_t, C)$$

---

## 코드로 보는 절단된 중요도 샘플링

실제 LLM 강화학습 시스템은 TIS를 정책 그래디언트 손실의 토큰별 보정 가중치로 사용합니다.

```python
# Shape: (B*G, L)
C = 2.0  # TIS cap

logratio = learner_logprobs - sampler_logprobs
logratio = logratio.clamp(-10.0, 10.0)              # numerical safety
tis_weight = torch.exp(logratio).clamp(max=C)        # one-sided truncation

# Use as a fixed correction weight on the per-token PG loss
per_token_pg_loss = per_token_pg_loss * tis_weight.detach()
```

VeRL, TRL, OpenRLHF, SkyRL, OAT 등 주요 오픈소스 강화학습 프레임워크가 학습자와 샘플러의 비율에 TIS를 적용합니다. Open Instruct는 $C = 2$를 사용합니다.

---

<!-- class: diagram-sm -->
## 불일치의 원인 줄이기. 라우팅 재현

<!-- cite-right: ma2025r3 -->

전문가 혼합(MoE) 모델에서는 같은 토큰에도 학습자와 샘플러의 라우터가 다른 전문가를 고를 수 있습니다. 롤아웃 라우팅 재현(R3)은 추론에서 고른 전문가를 기록해 학습의 순전파에서 그대로 사용합니다.

<!-- img-align: center -->

![학습과 추론에서 같은 전문가를 사용하도록 라우팅 결정을 기록하고 재현하는 방식.](assets/r3-routing-replay.png)

---

<!-- layout: section-break -->

## 점수 센터링으로 학습과 추론의 불일치 줄이기

---

## 학습과 추론이 어긋나면 학습이 붕괴할 수 있다

<!-- cite-right: marek2026score -->

<!-- img-align: center -->

![샘플러 양자화를 왼쪽에서 오른쪽으로 강하게 적용하면서 Qwen3-30B-A3B-Base를 수학 문제로 강화학습했다. W/A는 가중치와 활성값, KV는 KV 캐시다. FP8 샘플러에서는 기본 정책 그래디언트(PG)가 안정적이다. FP4 KV 캐시에서는 200스텝 안에 붕괴한다. INT8 가중치와 INT4 KV 캐시에서는 점수 센터링(SC)이 정확도 30%, TIS가 12%, 나머지 방법은 5% 미만이다.](assets/score-centering-30b-quantization.png)

---


## 복습. 정책 그래디언트는 점수의 합으로 계산한다

응답 하나의 정책 그래디언트는 다음과 같습니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim p_\theta}\left[ A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right]$$

<!-- step -->

각 항 $\boldsymbol{\xi}_v = \nabla_\theta \log p_\theta(v \mid x, a_{<t})$를 해당 토큰의 [**점수**](https://en.wikipedia.org/wiki/Informant_function)라고 부릅니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim p_\theta}\left[ A \sum_{t=1}^{T} \boldsymbol{\xi}_{a_t} \right]$$

---

## 온-정책에서는 점수의 평균이 0이다

<!-- cite-right: williams1992simple -->

한 위치에서 학습자 분포에 대한 점수의 기댓값을 합으로 나타냅니다.

$$\mathbb{E}_{v \sim p}[\boldsymbol{\xi}_v] = \sum_{v \in \mathcal{V}} p_v \, \nabla_\theta \log p_v$$

<div class="shorthand-note">

$p_v = p_\theta(v \mid x, a_{\lt t})$는 해당 위치에 토큰 $v$가 나올 학습자 확률입니다. 간단히 쓰기 위해 $\theta$를 생략합니다. $\mathcal{V}$는 어휘 집합입니다.

</div>

<!-- step -->

로그 미분 항등식 $p_v \nabla_\theta \log p_v = \nabla_\theta p_v$를 적용합니다.

$$= \sum_{v \in \mathcal{V}} \nabla_\theta p_v$$

<!-- step -->

그래디언트를 합 밖으로 꺼냅니다. 확률의 합은 1입니다.

$$= \nabla_\theta \sum_{v \in \mathcal{V}} p_v = \nabla_\theta 1 = \mathbf{0}$$

<!-- step -->

이 때문에 기준선을 추가해도 기댓값이 바뀌지 않습니다. $\mathbb{E}[b(x) \, \boldsymbol{\xi}_{a_t}] = b(x) \cdot \mathbf{0}$입니다. 기댓값과 점수가 **같은 분포**를 사용한다는 조건이 필요합니다.

---

## 오프-정책에서 점수의 평균이 0에서 벗어난다

이제 토큰은 $q$에서 뽑되, 점수는 여전히 $p$로 계산합니다. 샘플러 분포에서 점수의 기댓값을 정의합니다.

$$\bar{\boldsymbol{\xi}} = \mathbb{E}_{v \sim q}[\boldsymbol{\xi}_v] = \sum_{v \in \mathcal{V}} q_v \, \boldsymbol{\xi}_v$$

<div class="shorthand-note">

샘플러 쪽은 $q_v = q(v \mid x, a_{\lt t})$, 학습자 쪽은 $p_v = p_\theta(v \mid x, a_{\lt t})$로 줄여 씁니다. $\theta$는 표기에서 생략합니다.

</div>

<!-- step -->

앞과 같은 로그 미분 항등식을 적용합니다.

$$\bar{\boldsymbol{\xi}} = \sum_{v \in \mathcal{V}} \frac{q_v}{p_v} \, \nabla_\theta p_v$$

<!-- step -->

가중치가 $1$에서 $q_v / p_v$로 바뀌었으므로 합을 더 이상 $\nabla_\theta 1 = \mathbf{0}$으로 줄일 수 없습니다. $q = p$이면 점수의 기댓값은 0이고, 보통은 0이 아닙니다.

---

## 토큰 하나의 그래디언트 계산

그래디언트 추정식에서 토큰에 대한 합을 기댓값 밖으로 옮깁니다.

$$\hat{g} = \mathbb{E}_{a \sim q}\left[ \sum_{t} A \, \boldsymbol{\xi}_{a_t} \right] = \sum_{t} \mathbb{E}_{a \sim q}\left[ A \, \boldsymbol{\xi}_{a_t} \right]$$

<!-- step -->

시퀀스를 토큰 하나씩 생성하므로 각 항을 접두 문맥에 대한 기댓값과 해당 토큰부터 끝까지에 대한 기댓값으로 나눕니다.

$$\hat{g} = \sum_{t} \mathbb{E}_{a_{<t} \sim q}\Big[ \mathbb{E}_{a_{\geq t} \sim q}\big[ A \, \boldsymbol{\xi}_{a_t} \big] \Big]$$

<!-- step -->

이제 접두 문맥을 고정하고 안쪽 항을 살펴봅니다.
이 항은 $\mathbb{E}_q[A \, \boldsymbol{\xi}_{a_t}]$로 씁니다.
접두 문맥을 고정해도 토큰 $a_t$와 이점 $A$는 여전히 확률 변수입니다.

---

## 그래디언트에서 학습 신호에 해당하는 항

공분산 항등식 $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y] + \text{Cov}(X, Y)$를 사용합니다. 먼저 온-정책에서 그래디언트의 기댓값을 구합니다.

$$
\begin{aligned}
\mathbb{E}_p[A \, \boldsymbol{\xi}_{a_t}] &= \mathbb{E}_p[A] \, \mathbb{E}_p[\boldsymbol{\xi}_{a_t}] + \text{Cov}_p(A, \boldsymbol{\xi}_{a_t}) \\
&= \mathbb{E}_p[A] \cdot \mathbf{0} + \text{Cov}_p(A, \boldsymbol{\xi}_{a_t}) \\
&= \text{Cov}_p(A, \boldsymbol{\xi}_{a_t})
\end{aligned}
$$

<!-- step -->

샘플러 분포에도 같은 항등식을 적용합니다. 이때 $\mathbb{E}_q[\boldsymbol{\xi}_{a_t}] = \bar{\boldsymbol{\xi}}$입니다.

$$
\mathbb{E}_q[A \, \boldsymbol{\xi}_{a_t}] = \mathbb{E}_q[A] \, \mathbb{E}_q[\boldsymbol{\xi}_{a_t}] + \text{Cov}_q(A, \boldsymbol{\xi}_{a_t}) = \underbrace{\mathbb{E}_q[A] \, \bar{\boldsymbol{\xi}}}_{\text{drift}} + \underbrace{\text{Cov}_q(A, \boldsymbol{\xi}_{a_t})}_{\text{signal}}
$$

<!-- step -->

공분산은 어떤 토큰이 어떤 결과로 이어졌는지 반영합니다. 드리프트는 이점의 평균에만 의존합니다.

---

## 드리프트가 학습에 미치는 영향

<!-- cite-right: marek2026score -->

드리프트 $\mathbb{E}_q[A] \, \bar{\boldsymbol{\xi}}$는 이점의 평균에만 의존하므로 어떤 토큰을 뽑아도 가중치를 같은 방향으로 움직입니다.

이 항은 학습자의 가중치를 오래됐거나 양자화된 샘플러 쪽으로 끌어당길 수 있습니다. 그 영향이 누적되면 학습이 불안정해집니다.

---

## 점수 센터링. 점수에서 기준선 빼기

기준선은 보상을 중심화합니다. 점수 센터링은 토큰별 로그 확률의 그래디언트인 점수에서 샘플러 분포에 따른 기댓값을 뺍니다.

$$\tilde{\boldsymbol{\xi}}_{a_t} = \boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}$$

<div class="shorthand-note">

토큰 $v$의 점수 $\boldsymbol{\xi}_v = \nabla_\theta \log p_\theta(v \mid x, a_{\lt t})$는 학습자가 그 토큰에 부여한 로그 확률의 그래디언트입니다.

</div>

<!-- step -->

접두 문맥을 고정하고 어휘 전체를 합한 값이 $\bar{\boldsymbol{\xi}}$입니다. 따라서 어떤 토큰을 샘플링해도 같습니다.

$$\mathbb{E}_q[\tilde{\boldsymbol{\xi}}_{a_t}] = \mathbb{E}_q[\boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}] = \mathbb{E}_q[\boldsymbol{\xi}_{a_t}] - \bar{\boldsymbol{\xi}} = \bar{\boldsymbol{\xi}} - \bar{\boldsymbol{\xi}} = \mathbf{0}$$

<!-- step -->

보정한 점수는 샘플러 분포에서 평균이 0입니다. $q = p$인 온-정책의 경우 $\bar{\boldsymbol{\xi}} = \mathbf{0}$이어서 보정 항이 0입니다.

---

## 보정한 토큰별 그래디언트

센터링한 점수를 사용하면 정책 그래디언트 추정식은 다음과 같습니다.

$$\hat{g}_{\text{centered}} = \mathbb{E}_{a \sim q}\left[ A \sum_{t=1}^{T} \tilde{\boldsymbol{\xi}}_{a_t} \right] = \sum_{t} \mathbb{E}_{a_{<t} \sim q}\Big[ \mathbb{E}_q[A \, \tilde{\boldsymbol{\xi}}_{a_t}] \Big]$$

토큰별 안쪽 항에 공분산 항등식을 적용합니다.

$$
\begin{aligned}
\mathbb{E}_q[A \, \tilde{\boldsymbol{\xi}}_{a_t}] &= \mathbb{E}_q[A] \, \mathbb{E}_q[\tilde{\boldsymbol{\xi}}_{a_t}] + \text{Cov}_q(A, \tilde{\boldsymbol{\xi}}_{a_t}) \\
&= \mathbb{E}_q[A] \, \mathbb{E}_q[\boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}] + \text{Cov}_q(A, \boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}) \\
&= \mathbb{E}_q[A] \left( \mathbb{E}_q[\boldsymbol{\xi}_{a_t}] - \bar{\boldsymbol{\xi}} \right) + \text{Cov}_q(A, \boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}) \\
&= \mathbb{E}_q[A] \left( \bar{\boldsymbol{\xi}} - \bar{\boldsymbol{\xi}} \right) + \text{Cov}_q(A, \boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}) \\
&= \text{Cov}_q(A, \boldsymbol{\xi}_{a_t})
\end{aligned}
$$

<!-- step -->

마지막에는 상수를 빼도 공분산이 같다는 성질 $\text{Cov}(X, Y - c) = \text{Cov}(X, Y)$를 사용합니다.

---

## 점수 센터링 계산 과정 요약

기본 정책 그래디언트는 샘플링한 토큰의 점수를 사용합니다. 점수 센터링은 위치마다 어휘 전체에서 샘플러 확률로 가중한 평균 점수를 뺍니다.

$$\hat{g}_{\text{centered}} = \frac{1}{N} \sum_{i=1}^{N} A_i \sum_{t=1}^{T} \Big( \underbrace{\boldsymbol{\xi}_{a_{i,t}}}_{\text{sampled token}} - \underbrace{\sum_{v \in \mathcal{V}} q_v \, \boldsymbol{\xi}_v}_{\bar{\boldsymbol{\xi}}\text{, all tokens}} \Big)$$

손실로 표현하면 위치마다 항 하나가 추가됩니다. $q$는 그래디언트를 계산하지 않는 상수로 둡니다.

$$\ell_t = -A \Big( \log p_{a_t} - \sum_{v \in \mathcal{V}} q_v \log p_v \Big)$$

- 학습자는 이미 모든 토큰의 $\log p_v$를 계산합니다. 새로 필요한 입력은 샘플러의 $q$입니다.
- 위치마다 $q$의 전체 분포를 저장하기에는 비용이 큽니다. 샘플러의 상위 $k$개 로그 확률(논문에서는 $k = 128$) 또는 $q$에서 뽑은 소수의 토큰(Tinker에서는 8개)으로 합을 근사합니다.

---

## 점수 센터링은 중요도 샘플링과 함께 쓸 수 있다

<!-- cite-right: marek2026score -->

- **점수 센터링**은 학습 신호 없이 정책을 샘플러 쪽으로 끌어당기는 드리프트를 제거합니다.
- 학습 신호는 여전히 샘플러 분포의 $\text{Cov}_q(A, \boldsymbol{\xi}_{a_t})$입니다. 따라서 오프-정책 설정 자체는 유지됩니다.
- **중요도 샘플링**(예: TIS)은 학습자 분포에 맞춰 샘플의 가중치를 조정합니다. 비율을 클리핑하면 드리프트가 일부 다시 생길 수 있습니다.
- 두 방법은 해결하는 문제가 달라 함께 적용할 수 있습니다. 점수 센터링 논문도 함께 쓰기를 권합니다.

---

<!-- class: diagram-xs -->
## 양자화와 가중치 지연

<!-- cite-right: marek2026score -->

- **양자화**. 샘플러의 가중치가 학습자와 같고 정밀도만 낮은 경우, 이 실험에서는 점수 센터링만으로 충분했습니다.
- **가중치 지연**. 학습자가 샘플러와 달라질 때는 점수 센터링과 중요도 샘플링을 함께 적용합니다. 한 배치에서 그래디언트 스텝을 여러 번 수행해도 같은 종류의 지연이 생깁니다.

<!-- img-align: center -->

![Countdown에서 Qwen3-0.6B를 비교했다. 왼쪽은 INT8 샘플러를, 오른쪽은 64스텝마다 갱신하는 샘플러를 사용했다.](assets/score-centering-quant-stale.png)

---


## 최근 알고리즘의 주된 차이. 로그 비율을 클리핑하는 방법

<!-- cite-right: marek2026score -->

<!-- img-align: center -->

![중요도 샘플링 보정 비교표. 토큰 또는 시퀀스별 비율, 클리핑 범위, 범위 밖 처리, 보정하는 이점의 부호를 보여 준다.](assets/score-centering-is-methods-table.png)

---

<!-- layout: section-break -->

## 산업계의 점수 센터링 사례

---

## StableReinforce와 산업계의 점수 센터링

여러 연구소가 GRPO 대신 Tinker가 도입한 [**StableReinforce**](https://tinker-docs.thinkingmachines.ai/tinker/losses/stable-reinforce/)나 이와 비슷한 손실 함수를 사용한다고 알려져 있습니다.

---

## 그래디언트로 손실 함수 역추적하기

<!-- footnote-right: [마렉의 끈](https://x.com/mrtnm/status/2114145574987702525) -->

<!-- columns: 55/45 -->

Tinker는 손실 함수와 ‘안정성 정보’의 내용을 공개하지 않습니다. 업데이트를 한 번 수행한 뒤 가중치를 내려받을 수는 있습니다.

**1단계. 원래 그래디언트 복원.** Tinker에 SGD가 없으므로 Adam에서 $\epsilon = 10{,}000$을 설정합니다. 이 항이 Adam의 2차 모멘트 항보다 훨씬 큽니다.

$$\Delta w \approx -\frac{\text{lr} \cdot g}{\epsilon}$$

**2단계. 로짓 공간에서 읽기.** Qwen3.5-4B의 언임베딩 층에 랭크 1 LoRA 어댑터를 학습합니다. $B$에 대한 그래디언트는 로짓에 대한 그래디언트의 상수배입니다.

|||

![언임베딩 행렬에 랭크 1 LoRA 어댑터를 추가하면 B의 그래디언트가 로짓 그래디언트에 비례한다. Marek의 게시글에서 발췌.](assets/marek-thread-lora.png)

---

## Tinker에서 로짓과 그래디언트 비교

<!-- footnote-right: [마렉의 끈](https://x.com/mrtnm/status/2114145574987702525) -->

<!-- columns: 32/68 -->

토큰 하나로 업데이트했을 때 결과는 다음과 같습니다.

- **Reinforce**에서는 로짓 248,077개 전체의 그래디언트가 0이 아닙니다.
- **StableReinforce**에서는 로짓 8개만 움직입니다.

막대의 높이는 $1/8$의 배수입니다. 세 번째 줄인 점수 센터링을 더한 Reinforce의 결과가 이와 같습니다.

|||

![Reinforce, StableReinforce, 점수 센터링을 추가한 Reinforce에서 한 토큰으로 업데이트했을 때의 로짓 그래디언트. Marek의 게시글에서 발췌.](assets/marek-thread-logit-gradients.jpeg)

---

## Tinker의 점수 센터링 근사. 토큰 샘플링

<!-- class: content-tight -->

<!-- footnote-right: [마렉의 끈](https://x.com/mrtnm/status/2114145574987702525) -->

로짓 공간에서 토큰 $v$의 점수는 $\boldsymbol{\xi}_v = \nabla_z \log p_v = e_v - p$입니다.

토큰 8개 $v_1, \dots, v_8 \sim q$를 뽑아 $\bar{\boldsymbol{\xi}}$를 추정합니다.

$$\bar{\boldsymbol{\xi}} \approx \frac{1}{8} \sum_{i=1}^{8} \boldsymbol{\xi}_{v_i} = \frac{1}{8} \sum_{i=1}^{8} (e_{v_i} - p) = \frac{1}{8} \sum_{i=1}^{8} e_{v_i} - p$$

이를 $\boldsymbol{\xi}_{a_t}$에서 빼면 모든 성분에 들어 있던 $-p$가 상쇄됩니다.

$$\boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}} \approx (e_{a_t} - p) - \left( \frac{1}{8} \sum_{i=1}^{8} e_{v_i} - p \right) = e_{a_t} - \frac{1}{8} \sum_{i=1}^{8} e_{v_i}$$

손실에 맞춰 음수 부호를 붙이면 $a_t$에 $-1$, 보정을 위해 뽑은 토큰마다 $+1/8$이 들어갑니다. 그림과 일치합니다.

---

## 그래디언트가 일치한다

<!-- footnote-right: [마렉의 끈](https://x.com/mrtnm/status/2114145574987702525) -->

REINFORCE에 8개 토큰으로 근사한 점수 센터링을 더해 Tinker의 사용자 정의 손실로 구현했습니다. 모든 층에서 StableReinforce와 수치 정밀도 범위 안에서 일치했습니다.

<!-- img-align: center -->

![StableReinforce의 그래디언트와 점수 센터링을 적용한 Reinforce의 그래디언트를 빼면 모든 층에서 0이다. Marek의 게시글에서 발췌.](assets/marek-thread-gradient-match.png)

---

## 최근 모델의 점수 센터링 적용 사례

<!-- footnote-right: [리큐시브 지능](https://www.ricursive.com/ripple) -->

Ricursive의 공개 가중치 모델 Ripple-65B Preview는 Olmo 3 인프라를 상당 부분 활용했습니다. 이 모델의 사후 학습 설명에 점수 센터링이 나옵니다.

> “혼합 강화학습 레시피에는 절단된 중요도 샘플링, 점수 센터링, 선형 길이 페널티를 사용합니다. 고품질의 장기 과제 합성 환경에서 학습합니다.”

---

<!-- layout: section-break -->
## 마무리

---

## 핵심 정리

산업계에서 강화학습의 난점은 주로 시스템 구현에 있습니다.

언어 모델에 쓰이는 강화학습은 초기 심층 강화학습 알고리즘에서 크게 달라지지 않았습니다.

DeepSeek R1과 GRPO 이후에도 알고리즘의 핵심은 조금씩 바뀌었습니다.

산업계의 강화학습에서는 새 알고리즘보다 더 많은 연산을 투입하는 경우가 흔합니다.


---

<!-- columns: 46/54 -->
<!-- class: fig-right -->

## 지금 고민하는 두 가지

1. **규모.** 최전선 모델의 전체 사후 학습에는 자원이 많이 들어 접근하기가 점점 어렵습니다. 2023년 초의 사전 학습과 비슷합니다. 많은 자금과 지속적인 투자가 필요한 문제입니다.
2. **공개 연구의 공백.** 5년 뒤에도 중요할 사후 학습 아이디어 중에 공개 문헌이 충분히 다루지 않은 것이 많습니다. 수년째 이어지는 연구 기회입니다.

|||

<div class="fig">
<img src="assets/o1-compute-scaling.png" alt="OpenAI o1의 AIME 정확도는 학습에 쓰는 연산량(왼쪽)과 추론에 쓰는 연산량(오른쪽)이 늘어날 때 각각 상승한다.">
<p class="fig-caption">학습 및 추론 연산량에 따른 o1의 AIME 정확도(<a href="https://openai.com/index/learning-to-reason-with-llms/">OpenAI, 2024년 9월</a>)</p>
</div>

---

## 사후 학습의 주요 미해결 문제

- **하네스 설계와 전문화.** LLM을 새로운 방식으로 활용하려면 컨텍스트를 관리하는 환경을 어떻게 설계해야 할까요?
- **캐릭터 학습.** 모델의 성격을 어떻게 만들고, 그 성격이 LLM의 안전성, 신뢰, 확산에 어떤 영향을 미칠까요?
- **공개 강화학습 환경.** 규모를 키울 수 있는 공개 데이터 구축 방법은 무엇일까요?
- **강화학습의 추론 효율.** LLM의 추론 효율을 어떻게 조절할 수 있을까요?
- **강화학습의 스케일링 법칙.** 대규모 사후 학습 실험을 어떤 원칙으로 설계할까요?
- **다중 에이전트 스케일링 법칙.** 여러 LLM이 협력하는 시스템에서 어떤 축을 중심으로 연구해야 할까요?

---

## **Trillium Labs**가 풀고자 하는 사후 학습 과제

새로운 연구 인프라와 레시피를 만드는 목표입니다.
- 강화학습에서 모델 성격을 실증적으로 연구하는 등 새로운 연구 분야를 열기
- Tülu 3의 RLVR처럼 새 현상을 이해하는 데 필요한 용어를 정립하기
- AI 안전 비영리 단체가 활용할 수 있도록 데이터셋이나 모델을 만들기
- LLM의 문제를 바라보는 관점을 바꾸기. 아마도 가장 어려운 목표입니다.

---

<!-- columns: 38/62 -->
<!-- valign: center -->
## 감사합니다

이 주제를 더 깊이 다루는 자료입니다.

- **슬라이드.** [MIT 6.7920 초청 강의](https://rlhfbook.com/mit-2026)
- **강좌.** 정규 강의 14개와 질의응답, 초청 강의가 있습니다. [RLHF Book 강좌](https://rlhfbook.com/course)
- **책.** [RLHF Book 웹판](https://rlhfbook.com), [Manning 인쇄판](https://www.manning.com/books/reinforcement-learning-from-human-feedback)
- **뉴스레터.** [Interconnects](https://www.interconnects.ai/)

nathan@natolambert.com

|||

![RLHF Book의 사후 학습 강좌 영상 썸네일.](assets/post-training-course-thumbnails.jpeg)

---


<!-- after: references -->
<!-- layout: section-break -->

## 추가 슬라이드

---


<!-- after: references -->
## 에이전트 강화학습에서 MDP가 복잡해지는 이유

<div class="mdp-table">

| MDP 개념 | RLVR | 에이전트 강화학습 |
|-------------|------|------------|
| 상태 $s_t$ | 프롬프트와 지금까지 생성한 토큰 | 프롬프트, 토큰, 도구 출력이 담긴 컨텍스트와 파일·서비스·다른 사용자 등 숨은 환경 상태 |
| 행동 $a_t$ | 다음 토큰 | 다음 토큰. 많은 토큰이 도구 호출을 구성한다. |
| 전이 | 뽑은 토큰을 시퀀스에 이어 붙인다. | 환경이 호출을 실행하고 출력을 추가하므로 확률적 요소가 더 많다. |
| 에피소드 | 프롬프트 하나에 대한 응답 하나 | 여러 턴. [Inkling 2 Small](https://thinkingmachines.ai/news/inkling-2-small)의 롤아웃 시간 99백분위수는 4시간이다. |
| 종료 보상 | 검증기가 최종 답을 확인한다. | 환경의 최종 상태를 테스트한다. |
| 손실 | 응답의 토큰을 모두 포함 | 도구 출력 토큰은 제외한다. 모델이 환경의 출력을 예측하도록 학습하지 않는다. |

</div>

수학이나 코드에서 검증 가능한 보상을 쓰려면 프롬프트와 정답 검사기가 필요했습니다. 에이전트 강화학습에서는 컨테이너, 파일 시스템, 서비스, 검증 테스트를 갖춘 **환경**이 필요합니다 [@ivison2026tmax].

---


<!-- after: references -->
## 로그 확률 계산 과정

기본 구성 요소는 정책이 부여한 토큰별 로그 확률입니다.

```python
# Forward pass through the model
logits = model(input_ids).logits              # (B, L, vocab_size)

# Autoregressive shift: logit at position t predicts token at t+1
logits = logits[:, :-1, :]                    # (B, L-1, vocab_size)
labels = input_ids[:, 1:]                     # (B, L-1)
completion_mask = completion_mask[:, 1:]       # (B, L-1)

# Per-token log-probs
log_probs = logits.log_softmax(dim=-1)        # (B, L-1, vocab_size)
token_log_probs = log_probs.gather(dim=-1, index=labels.unsqueeze(-1)).squeeze(-1) # (B, L-1)

# Per-sequence log-prob: sum over completion tokens
seq_log_probs = (token_log_probs * completion_mask).sum(dim=-1)  # (B,)
```

작은 확률을 여러 번 곱하면 수치 언더플로가 생길 수 있어 로그 공간에서 계산합니다.

---


<!-- after: references -->
## Ray에서 분산 강화학습 시스템을 구성하는 방법

Open Instruct, verl, OpenRLHF, SkyRL, slime, ROLL 등 공개 학습 프레임워크는 [Ray](https://docs.ray.io) 위에서 공통된 구조를 사용합니다. 세부 구현은 다음과 같이 달라집니다.

<div class="mdp-table">

| 구성 요소 | 구현 |
|---|---|
| **학습자** | 학습 GPU마다 오래 실행되는 원격 프로세스인 Ray 액터를 하나 띄운다. 그 안에서 FSDP, DeepSpeed, Megatron을 실행한다. |
| **샘플러** | 추론 엔진(vLLM 또는 SGLang)마다 Ray 액터를 하나 띄운다. |
| **배치 위치** | 플레이스먼트 그룹으로 각 액터를 지정된 GPU에 배치한다. |
| **제어기** | Python 루프 하나가 학습을 진행한다. 비동기 모드에서는 별도의 루프가 생성한다. |
| **데이터** | Ray 큐, 객체 저장소, 키-값 저장소, 추론 엔진의 HTTP 인터페이스 등을 사용한다. |
| **가중치** | 보통 Ray를 거치지 않고, 학습자에서 추론 엔진으로 NCCL 브로드캐스트로 전송한다. |
| **가중치 지연** | 큐 크기를 제한하거나 $N$ 스텝보다 오래된 롤아웃을 버린다. 상한을 두지 않는 구현도 있다. |

</div>

Ray가 필수는 아닙니다. PipelineRL과 prime-rl은 일반 프로세스끼리 HTTP, 파일, ZMQ로 통신합니다.

---


<!-- after: references -->
## GRPO와 RLOO 비교

두 방법의 그룹 이점은 비슷합니다. GRPO는 그룹 평균과 표준 편차로 각 보상을 정규화합니다.

$$A_i^{\text{GRPO}} = \frac{r_i - \text{mean}(r_1, \dots, r_G)}{\text{std}(r_1, \dots, r_G)}$$

그룹 기준선을 쓰는 REINFORCE는 보통 RLOO를 씁니다. 각 샘플의 기준선을 계산할 때 그 샘플을 제외합니다.

$$A_i^{\text{RLOO}} = r_i - \frac{1}{G-1} \sum_{j \neq i} r_j = \frac{G}{G-1} \big( r_i - \text{mean}(r_1, \dots, r_G) \big)$$

표준 편차로 나누는 항을 빼면 두 이점은 상수 배율만큼만 다릅니다. 손실에서는 차이가 더 큽니다. GRPO는 보통 이점에 PPO의 클리핑된 비율을 적용하고, REINFORCE는 로그 확률 손실을 사용합니다.

---


<!-- after: references -->
## StableReinforce에서 찾은 추가 단서

<!-- footnote-right: [팅커 도커스](https://tinker-docs.thinkingmachines.ai/tinker/losses/stable-reinforce/) -->

Tinker 문서는 동작을 설명하고, 핵심 손실 함수의 수식은 공개하지 않습니다.

> “내부 사후 학습에서 이 손실 함수는 비동기 강화학습이 온-정책에서 크게 벗어나고 수치 정밀도가 낮을 때도 매우 안정적이었습니다.”

샘플링할 때 `record_stability_info=True`로 추가 정보를 기록해야 한다는 단서가 있습니다.

최전선 모델의 손실은 대개 공개되지 않아 논문의 아이디어가 실제로 쓰이는지 확인하기 어렵습니다. 점수 센터링 논문의 제1저자 Martin Marek은 그래디언트만으로 손실을 알아내려 했습니다.

---

<!-- after: references -->
## 랭크 1 LoRA로 로짓 그래디언트를 읽어낼 수 있는 이유

<!-- footnote-right: [마렉의 끈](https://x.com/mrtnm/status/2114145574987702525) -->

은닉 상태가 $h \in \mathbb{R}^d$이고 언임베딩 행렬이 $W \in \mathbb{R}^{|\mathcal{V}| \times d}$이면 로짓은 $z = W h$입니다. 랭크 1 LoRA는 $B A$를 더하며, $A \in \mathbb{R}^{1 \times d}$, $B \in \mathbb{R}^{|\mathcal{V}| \times 1}$입니다.

$$z = (W + B A) \, h = W h + B \, (A h)$$

$A h$는 스칼라이므로 $c = A h$로 씁니다. 어댑터는 로짓에 벡터 $B$의 $c$배를 더합니다.

$$z = W h + c \, B$$

로짓의 그래디언트를 $g = \partial L / \partial z$라 놓고 연쇄 법칙을 적용합니다.

$$\frac{\partial L}{\partial B} = \frac{\partial L}{\partial z} \, \frac{\partial z}{\partial B} = c \, g$$

따라서 $B$의 그래디언트는 로짓 그래디언트의 $c$배입니다. LoRA는 $B = 0$에서 시작하므로 순전파에는 변화가 없습니다. Adam에 $\epsilon = 10{,}000$을 넣으면 $\Delta B \approx -\text{lr} \cdot c \, g / \epsilon$이어서 한 스텝 뒤의 $B$ 변화량으로 $g$를 알 수 있습니다.

---

<!-- after: references -->
## 토큰 하나에서 불일치 측정하기

샘플링한 토큰에 두 시스템이 부여한 확률의 비율과 그 로그를 구합니다.

$$w_t = \frac{p(a_t \mid x, a_{<t})}{q(a_t \mid x, a_{<t})}, \qquad \delta_t = \log w_t = \log p(a_t \mid x, a_{<t}) - \log q(a_t \mid x, a_{<t})$$

토큰을 $q$에서 뽑으므로 $q$에 대해 기댓값을 구합니다.

$$\mathbb{E}_{a_t \sim q}[\delta_t] = \sum_{v \in \mathcal{V}} q_v \left( \log p_v - \log q_v \right)$$

부호를 바꾸면 KL 발산이 됩니다.

$$\mathbb{E}_{a_t \sim q}[\delta_t] = -\sum_{v \in \mathcal{V}} q_v \log \frac{q_v}{p_v} = -\text{KL}(q_t \,\Vert\, p_t)$$

두 시스템이 일치하면 모든 $\delta_t$가 0입니다. 차이가 있으면 로그 비율은 평균적으로 음수입니다.

---


<!-- after: references -->
## 응답 전체에 누적되는 불일치

전체 응답의 비율은 토큰별 비율의 곱입니다.

$$w(a) = \frac{p_\theta(a \mid x)}{q(a \mid x)} = \prod_{t=1}^{T} w_t, \qquad \log w(a) = \sum_{t=1}^{T} \delta_t$$

$q$에 대한 기댓값을 구하고, 각 위치에 이전 슬라이드의 식을 적용합니다.

$$\mathbb{E}_{a \sim q}[\log w(a)] = \sum_{t=1}^{T} \mathbb{E}_{a_{<t} \sim q}\big[ \mathbb{E}_{a_t \sim q}[\delta_t] \big] = -\sum_{t=1}^{T} \mathbb{E}_{a_{<t} \sim q}\big[ \text{KL}(q_t \,\Vert\, p_t) \big]$$

이 합은 두 시퀀스 분포 사이의 KL 발산 $\text{KL}\big(q(a \mid x) \,\Vert\, p_\theta(a \mid x)\big)$에 해당하므로 길이가 늘면 커집니다.

예를 들어 토큰별 KL이 $0.001$이고 응답이 $10{,}000$토큰이면 시퀀스 KL은 $10$내트입니다. 이때 전형적인 가중치는 $e^{-10} \approx 5 \times 10^{-5}$에 가깝습니다.

---

<!-- after: references -->
## 점수란 무엇인가?

통계학에서 [**점수**](https://en.wikipedia.org/wiki/Informant_function)는 매개변수에 대한 로그 가능도의 그래디언트입니다. 한 위치에서 토큰 $v$의 점수는 다음과 같습니다.

$$\boldsymbol{\xi}_v = \nabla_\theta \log p_\theta(v \mid x, a_{<t})$$

- 매개변수와 같은 크기의 벡터이며, 토큰 $v$의 확률이 증가하는 방향을 가리킵니다.
- 정책 그래디언트는 샘플링한 토큰의 점수를 이점으로 가중해 더한 값입니다.

$$\nabla_\theta J(\theta) = \mathbb{E}\left[ A \sum_{t=1}^{T} \boldsymbol{\xi}_{a_t} \right]$$

---


<!-- after: references -->
## 드리프트가 누적되는 이유

<!-- cite-right: marek2026score -->

**고정된** 교사를 향해 증류하면 학생은 그 교사에 가장 잘 맞는 값으로 수렴합니다.

온라인 강화학습에서는 학생이 바뀌면 교사도 바뀝니다.

- 샘플러는 가중치가 양자화되었거나 오래된 학습자의 복사본입니다.
- 각 스텝에서 학습자는 샘플러가 낸 오차 쪽으로 끌려갑니다.
- 새 가중치를 샘플러에 동기화할 때 오차도 함께 전달됩니다.
- 다음 샘플러도 편향되어 있으므로 오차가 수렴할 대신 누적됩니다.
- 각 접두 문맥의 $\bar{\boldsymbol{\xi}}$는 고정되어 있어서 샘플 수를 늘려 평균해도 편향이 사라지지 않습니다. 직접 보정해야 합니다.

---


<!-- after: references -->
## 그룹 기준선으로도 드리프트를 없앨 수 있을까?

<!-- cite-right: marek2026score -->

그룹 센터링은 **같은 프롬프트의 롤아웃 전체에서** 이점의 합을 0으로 만듭니다.

$$\frac{1}{G} \sum_{i=1}^{G} (r_i - \bar{r}) = 0$$

드리프트는 **각 접두 문맥에서** 생기며, 그 위치의 $\mathbb{E}_q[A \mid x, a_{<t}]$는 일반적으로 0이 아닙니다.

- 정답으로 이어질 가능성이 큰 접두 문맥에서는 기대 이점이 양수입니다.
- 이미 실수를 포함한 접두 문맥에서는 기대 이점이 음수입니다.

보상이 모두 0 이상일 때보다 그룹 센터링을 적용했을 때 드리프트가 줄어듭니다. 논문의 온라인 실험에서 가장 안정적인 보상 설정이었지만 드리프트는 남습니다.

---


<!-- after: references -->
## 업데이트에 대응하는 손실 구하기

<!-- cite-right: marek2026score -->

그래디언트가 $A \, (\boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}})$가 되는 스칼라를 구합니다.

첫째 항 $\boldsymbol{\xi}_{a_t} = \nabla_\theta \log p_{a_t}$는 이미 그래디언트로 표현되어 있습니다. 둘째 항은 다음과 같습니다.

$$\bar{\boldsymbol{\xi}} = \sum_{v \in \mathcal{V}} q_v \, \nabla_\theta \log p_v$$

샘플러 확률은 생성 시 기록한 값입니다. 그래디언트를 차단해 상수로 취급하고, 그래디언트를 합 밖으로 꺼냅니다.

$$\bar{\boldsymbol{\xi}} = \nabla_\theta \sum_{v \in \mathcal{V}} \text{sg}[q_v] \log p_v$$

두 항을 결합하고 $-A$를 곱합니다.

$$L = -A \left( \log p_{a_t} - \sum_{v \in \mathcal{V}} \text{sg}[q_v] \log p_v \right), \qquad -\nabla_\theta L = A \, (\boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}) = A \, \tilde{\boldsymbol{\xi}}_{a_t}$$

---


<!-- after: references -->
## 코드로 보는 점수 센터링

앞서 본 REINFORCE 손실에 보정 항 하나를 더합니다.

```python
# Learner: log-probs over the whole vocabulary, with gradients
learner_vocab_logprobs = logits.log_softmax(-1)              # (B*G, L, V)
learner_logprobs = learner_vocab_logprobs.gather(
    -1, tokens.unsqueeze(-1)).squeeze(-1)                    # (B*G, L)

# Sampler: logged at generation time, so it has no gradient path
sampler_probs = sampler_vocab_logprobs.exp()                 # (B*G, L, V)

# The gradient of `centering` is the expected score, s-bar
centering = (sampler_probs * learner_vocab_logprobs).sum(-1) # (B*G, L)

# advantages: (B*G, 1), broadcast to every token
per_token_loss = -advantages * (learner_logprobs - centering)
loss = ((per_token_loss * mask).sum(1) / mask.sum(1)).mean()
```

비율, 마스킹, 클리핑은 필요하지 않습니다. 온-정책에서는 `centering`의 그래디언트가 0입니다.

---


<!-- after: references -->
## 어휘 전체의 확률을 저장하는 데 드는 비용

<!-- cite-right: marek2026score -->

$\bar{\boldsymbol{\xi}}$를 정확히 계산하려면 모든 위치에서 샘플러의 다음 토큰 분포가 필요합니다.

- Qwen3의 어휘는 152K 토큰입니다. FP32로는 위치 하나당 약 608KB가 필요합니다.
- 각각 32K 토큰인 롤아웃 1,024개를 한 배치에 담으면 약 20TB가 필요합니다.

샘플러가 해당 위치에서 가장 높은 확률을 부여한 $k$개 토큰의 **상위 집합** $H$만 기록합니다. 여기서는 $k = 128$입니다. 나머지 **꼬리**는 학습자 분포를 사용하되 빠진 샘플러 확률 질량에 맞춰 조정합니다.

$$
\hat{q}_v =
\begin{cases}
q_v & v \in H \\
\rho \, p_v & v \notin H
\end{cases}
\qquad
\rho = \frac{1 - \sum_{v \in H} q_v}{1 - \sum_{v \in H} p_v}
$$

---


<!-- after: references -->
## 꼬리 항이 소거되는 이유

<!-- cite-right: marek2026score -->

추정 분포 $\hat{q}$를 점수의 기댓값에 대입하고 합을 상위 집합과 꼬리 집합으로 나눕니다.

$$\bar{\boldsymbol{\xi}} \approx \sum_{v} \hat{q}_v \, \boldsymbol{\xi}_v = \sum_{v \in H} q_v \, \boldsymbol{\xi}_v + \rho \sum_{v \notin H} p_v \, \boldsymbol{\xi}_v$$

평균이 0이라는 항등식에도 같은 분할을 적용하면 꼬리 항을 상위 집합으로 표현할 수 있습니다.

$$\mathbf{0} = \sum_{v} p_v \, \boldsymbol{\xi}_v = \sum_{v \in H} p_v \, \boldsymbol{\xi}_v + \sum_{v \notin H} p_v \, \boldsymbol{\xi}_v \quad \Rightarrow \quad \sum_{v \notin H} p_v \, \boldsymbol{\xi}_v = -\sum_{v \in H} p_v \, \boldsymbol{\xi}_v$$

대입한 뒤 항을 정리하면 상위 $k$개 토큰만 남습니다.

$$\bar{\boldsymbol{\xi}} \approx \sum_{v \in H} q_v \, \boldsymbol{\xi}_v - \rho \sum_{v \in H} p_v \, \boldsymbol{\xi}_v = \sum_{v \in H} (q_v - \rho \, p_v) \, \boldsymbol{\xi}_v$$

논문에서는 $k = 128$과 $k = 32$ 모두 어휘 전체를 사용할 때와 성능이 비슷했습니다. $k = 128$에서 실제 실행 시간 증가는 1% 미만이었습니다.

---


<!-- after: references -->
## 코드로 보는 상위 k개 토큰 점수 센터링

<!-- cite-right: marek2026score -->

```python
# Logged during generation: sampler_topk_logprobs, sampler_topk_ids (B*G, L, k)
learner_logprobs = learner_vocab_logprobs.gather(-1, tokens[..., None])[..., 0]
head_logprobs = learner_vocab_logprobs.gather(-1, sampler_topk_ids)  # (B*G, L, k)
learner_head_probs = head_logprobs.exp()
sampler_head_probs = sampler_topk_logprobs.exp()

# rho: the ratio of the sampler's tail mass to the learner's tail mass
sampler_tail = (1 - sampler_head_probs.sum(-1)).clamp_min(1e-6)
learner_tail = (1 - learner_head_probs.sum(-1)).clamp_min(1e-6)
rho = sampler_tail / learner_tail                                    # (B*G, L)

# detach() is required: coef contains the learner's own probabilities
coef = (sampler_head_probs - rho[..., None] * learner_head_probs).detach()
centering = (coef * head_logprobs).sum(-1)                           # (B*G, L)

per_token_loss = -advantages * (learner_logprobs - centering)
```
