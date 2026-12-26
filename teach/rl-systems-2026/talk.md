---
lang: ko
title: "고전 강화학습에서 최첨단 LLM까지"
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
  right: "Lambert {n}/{N}"
custom_css: talk.css
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 고전 강화학습에서 최첨단 LLM까지

<div class="colloquium-title-eyebrow">2026년 12월</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
<p>Trillium Labs 대표</p>
<p>온라인 강의</p>
</div>

---

<!-- columns: 50/50 -->
<!-- valign: center -->

## 강의 전후에 보면 좋은 영상

**강의 전에 익혀 둘 강화학습 기초**

```iframe
src: https://www.youtube.com/embed/i-AIMpZHgeg?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y
title: "4강. 강화학습 구현과 실습"
height: 300
style: "border:none;display:block;width:100%;aspect-ratio:16/9;height:auto"
```

[**4강. 강화학습 구현과 실습**](https://www.youtube.com/watch?v=i-AIMpZHgeg&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=5) ([슬라이드](https://9bow.github.io/rlhf-book-ko/teach/course/lec4-chap6-p2/))에서 PyTorch로 정책 그래디언트를 구현하고 손실을 집계하는 방법과 비동기 학습의 기초를 다룹니다.

|||

**강의 전후에 살펴볼 사후 학습의 흐름**

```iframe
src: https://www.youtube.com/embed/Ud4sQz-5TOk
title: "최근 사후 학습의 주요 연구 방향"
height: 300
style: "border:none;display:block;width:100%;aspect-ratio:16/9;height:auto"
```

[**최근 사후 학습의 주요 연구 방향**](https://www.youtube.com/watch?v=Ud4sQz-5TOk) ([슬라이드](https://natolambert.com/slides/2026/cornell-post-training/talk.html))에서 사후 학습의 전반적인 흐름과 앞으로 풀어야 할 문제를 소개합니다.

---

<!-- class: fig-below -->

## 사후 학습이란?

사후 학습은 다음 토큰을 예측하도록 학습한 기본 모델이 실제 과제를 더 잘 수행하게 만드는 기법과 실무 노하우를 아우릅니다.

대표적인 방법은 **지도 미세조정(SFT)**, **선호도 미세조정과 인간 피드백 기반 강화학습(RLHF)**, **검증 가능한 보상을 활용한 강화학습**(RLVR)입니다.

<div class="fig">
<img src="assets/post-training-rounds.png" alt="현대 사후 학습에서는 기본 모델로 합성 응답을 여러 차례 생성한다. 보상 모델이나 LLM 평가자가 응답을 채점하고, DPO, PPO, 거부 샘플링으로 모델을 최적화한다.">
<p class="fig-caption">여러 차례 반복하는 사후 학습 과정(<a href="https://9bow.github.io/rlhf-book-ko/c/03-training-overview.html#표준적인-학습-레시피">RLHF Book 3장</a>)</p>
</div>

---

## 사후 학습이란?

사후 학습은 다음 토큰을 예측하도록 학습한 기본 모델이 실제 과제를 더 잘 수행하게 만드는 기법과 실무 노하우를 아우릅니다.

대표적인 방법은 **지도 미세조정(SFT)**, **선호도 미세조정과 인간 피드백 기반 강화학습(RLHF)**, **검증 가능한 보상을 활용한 강화학습**(RLVR)입니다.


OpenAI에서 처음 쓴 이 용어는 2023년 GPT-4가 공개되면서 널리 알려졌습니다.

> "GPT-4는 문서의 다음 토큰을 예측하도록 사전 학습한 트랜스포머 기반 모델입니다. 사후 학습에서 정렬 과정을 거치면 사실에 맞게 답하고 의도한 대로 행동하는지를 측정하는 지표가 개선됩니다."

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
<li>대량의 웹 텍스트로 학습한다.</li>
<li>지식의 토대가 되는 <strong>기본 모델</strong>을 만든다.</li>
</ul>
</div>
<div class="train-note train-note--mid">
<ul>
<li>고품질 웹 문서와 추론 과정을 담은 예시로 단계별 사고(CoT)를 가르친다. 이후 강화학습 규모를 키우는 데 중요한 단계다.</li>
<li>사후 학습의 첫 단계인 <strong>지도 미세조정(SFT)</strong>과 겹치는 부분이 많다. 강화학습에 앞서 전체 추론 궤적을 학습한다.</li>
<li>단계별 추론 능력이 거의 없는 ‘순수한 기본 모델’이 공개 모델이나 연구소 내부에 여전히 있는지는 불분명하다.</li>
</ul>
</div>
<div class="train-note train-note--rl">
<ul>
<li>약 100만 개 환경에서 에이전트를 학습한다. 대규모 실험에는 GPU 1만 개 이상을 몇 주씩 쓴다.</li>
<li>이제 강화학습이 사전 학습보다 더 많은 연산을 쓰며, 상당량은 롤아웃 생성에 든다. <a href="https://reflection.ai/blog/introducing-beam">Beam</a>은 GB300 6,144개로 4주가 채 안 되는 기간에 사전 학습을 마치고, GB300 약 10,500개로 4주 동안 강화학습을 하며 롤아웃 1억 개 이상을 생성했다.</li>
</ul>
</div>
</div>

---

<!-- columns: 40/60 -->
<!-- class: fig-right -->

## InstructGPT의 표준 3단계 학습법(2022년 3월)

- 사람이 작성한 시범 응답으로 **SFT** 수행
- 사람이 비교한 결과로 **보상 모델** 학습
- 보상 모델의 점수로 **PPO** 수행

|||

<div class="fig">
<img src="assets/instructgpt-recipe.png" alt="InstructGPT의 세 단계. 시범 응답으로 지도 미세조정하고, 비교 데이터로 보상 모델을 학습한 뒤 PPO를 실행한다.">
</div>

---

<!-- columns: 46/54 -->
<!-- valign: center -->
<!-- class: fig-right -->

## DeepSeek R1(2025년 1월)과 강화학습의 부상

**두 모델의 학습 과정**

- **R1-Zero**는 지도 미세조정 없이 기본 모델에 GRPO를 적용했습니다. 이때 나타난 추론 방식을 R1 학습의 출발점으로 삼았습니다.
- **R1**은 추론 SFT 또는 중간 학습 → 추론 강화학습 → 거부 샘플링 SFT → 최종 강화학습 순으로 진행합니다.

|||

<div class="fig">
<img src="assets/deepseek-r1-recipe.png" alt="DeepSeek-R1의 다단계 과정. R1-Zero에 이어 콜드 스타트 SFT, 추론 강화학습, 거부 샘플링 SFT, 최종 강화학습을 수행한다.">
</div>

---

<!-- class: fig-below -->

## 분야별 교사의 지식을 한 모델로 모으는 MOPD(2026년)

먼저 SFT로 추론의 기초를 다집니다. 이어 기존 사후 학습 방법으로 분야별 교사 모델을 훈련합니다. 마지막으로 다중 교사 온-정책 증류(MOPD)를 통해 여러 교사의 지식을 하나의 학생 모델에 전달합니다.

MiMo-V2-Flash가 MOPD를 도입했습니다. 이후 DeepSeek V4, Nemotron 3 Ultra, 최신 GPT 모델 등에서도 활용합니다.

<div class="fig">
<img src="assets/mopd-recipe.png" alt="분야별 사후 학습과 MOPD. 공통 SFT 모델에서 여러 분야의 SFT 교사를 만들고, 각각 강화학습으로 학습한 뒤 다중 교사 온-정책 증류로 최종 모델을 만든다.">
<p class="fig-caption">분야별 사후 학습과 MOPD(<a href="https://9bow.github.io/rlhf-book-ko/c/03-training-overview.html#표준적인-학습-레시피">RLHF Book 3장</a>) [@mimo2025flash]</p>
</div>

---

<!-- class: project-timeline -->

## 사후 학습 연구 3년, RLHF 재현에서 추론의 기초까지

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
<li class="below" style="--x: 39.07%; --lift: 40px"><span class="tl-date">2024년 11월</span> <strong>Tülu 3</strong> <span class="tl-cite">[@lambert2024t]</span></li>
<li style="--x: 39.07%; --lift: 40px"><span class="tl-date">2024년 11월</span> <strong>OLMo 2</strong> <span class="tl-cite">[@olmo20242]</span></li>
<li style="--x: 55.32%; --lift: 40px"><span class="tl-date">2025년 6월</span> <strong>RewardBench 2</strong> <span class="tl-cite">[@malik2025rewardbench]</span></li>
<li class="below" style="--x: 70.1%; --lift: 40px"><span class="tl-date">2025년 11월</span> <strong>Olmo 3</strong> <span class="tl-cite">[@teamolmo2025olmo3]</span></li>
<li style="--x: 79.17%; --lift: 40px"><span class="tl-date">2026년 3월</span> <strong>Olmo Hybrid</strong> <span class="tl-cite">[@merrill2026olmohybrid]</span></li>
<li class="below left" style="--x: 92.05%; --lift: 128px"><span class="tl-date">2026년 6~9월</span> <span class="htl-row"><strong>TMax</strong> <span class="tl-cite">[@ivison2026tmax]</span></span> <span class="htl-row"><strong>Never Give Up</strong> <span class="tl-cite">[@noukhovitch2026ngu]</span></span> <span class="htl-row"><strong>Context LMs</strong> <span class="tl-cite">[@shao2026clm]</span></span></li>
</ul>
</div>

---

## 최첨단 모델을 개발하는 연구소는 사후 학습에 가장 많은 연산을 쓴다

<!-- footnote-right: [OfficeChai가 인용한 SemiAnalysis 자료](https://officechai.com/ai/while-share-of-inference-has-held-steady-over-the-last-2-years-pre-training-compute-has-moved-to-post-training-semi-analysis/) -->

<!-- img-align: center -->

![Anthropic과 OpenAI의 합산 연산량에서 사전 학습 비중은 67%에서 7%로, 사후 학습과 강화학습 비중은 5%에서 55%로 바뀌었다. 2024년 1분기부터 2026년 4분기까지의 자료로, 후반부는 추정치다.](assets/semianalysis-compute-share.png)

---

## 사전 학습과 강화학습의 GPU 사용량 비교

모델별로 GPU 수와 사용 시간을 곱해 두 학습 단계의 연산 자원 사용량을 비교합니다.

<div class="compute-table">

| 모델 | 사전 학습 | RL | RL / 사전 학습 |
|---|---|---|---|
| **DeepSeek R1** <small>2025년 1월<br>총 671B, 활성 37B</small> | **2.66M** <small>H800 GPU 시간 [@deepseekai2025deepseekv3technicalreport]</small> | **0.14M** <small>H800 GPU 시간 [@guo2025deepseeknature]</small> | **~5%** |
| [**Beam**](https://reflection.ai/blog/introducing-beam) <small>2026년 10월<br>총 501B, 활성 23B</small> | **< 4.1M** <small>GB300 6,144개, 4주 미만</small> | **~7.1M** <small>GB300 10,500개, 4주</small> | **> 1.7×** |
| [**Inkling 2 Small**](https://thinkingmachines.ai/news/inkling-2-small) <small>2026년 11월<br>총 594B, 활성 17B</small> | **~0.11M**<sup>*</sup> <small>GPU 약 1,500개, 3일 미만</small> | **~0.44M** <small>GPU 2,048개, 9일</small> | **~4×**<sup>*</sup> |

</div>

<div class="compute-note">*추정치. Thinking Machines는 사전 학습 기간만 공개해 GPU 수는 추정했다. GPU 시간은 실제 가동률을 반영하지 않는다. 강화학습은 샘플링에 많은 시간을 쓰므로 연산 횟수(FLOP) 기준 비중이 GPU 시간 기준 비중보다 작다.</div>

---

<!-- valign: center -->
## 이 강의에서 다룰 내용

LLM에 강화학습을 적용할 때 어떤 어려움이 생길까요?

최첨단 모델을 학습할 때는 시스템 안정성과 처리량을 확보하는 일이 특히 어렵습니다. 학습 신호를 만드는 데이터 처리 과정도 중요하지만, 여기서는 시스템 구현에 집중합니다.

<!-- step -->

**주요 주제**

1. **PyTorch 정책 그래디언트(4강 복습)**. LLM의 로그 확률과 대리 손실로 REINFORCE를 구현합니다.
2. **비동기 강화학습 시스템**. GPU의 동기 및 비동기 실행, 긴 롤아웃, 생성 중 가중치 갱신, 추론 결과 전달을 살펴봅니다.
3. **학습과 추론의 불일치(TIM)**. 엔진마다 결과가 다른 이유, 긴 응답에서 중요도 샘플링의 한계, 절단 중요도 샘플링(TIS)과 라우팅 재현을 다룹니다.
4. **점수 센터링과 최신 오프-정책 강화학습**. 점수 센터링을 유도하고 상위 $k$개 토큰과 무작위 표본을 이용한 근사법, Sampler Replay, Tinker의 StableReinforce와 Ripple-65B 사례를 살펴봅니다.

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
| $A$ | 응답 전체의 이점(advantage). 예를 들어 $r - b(x)$ | $A$ |

</div>

$p_v$와 $q_v$는 프롬프트 $x$와 접두 문맥 $a_{<t}$가 주어졌을 때 해당 위치에서 토큰 $v$가 나올 확률을 줄여 쓴 것입니다.

---

<!-- layout: section-break -->

## LLM에서 강화학습 기초 구현하기
## 자세한 내용은 [4강](https://www.youtube.com/watch?v=i-AIMpZHgeg&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=5)을 참고하세요

---


<!-- columns: 50/50 -->
<!-- valign: center -->
## 강화학습 복습. 에이전트와 환경의 상호작용

**고전 강화학습**은 마르코프 결정 과정(MDP) $(\mathcal{S}, \mathcal{A}, P, r, \gamma)$에서 행동하는 에이전트를 다룹니다.

- 각 스텝에서 환경은 정해진 보상 함수에 따라 보상을 줍니다.
- 최대화할 값은 할인 누적 보상의 기댓값 $J(\pi) = \mathbb{E}_{\tau \sim p_\pi}\!\left[\sum_{t} \gamma^t r(s_t, a_t)\right]$입니다.

|||

![에이전트가 행동을 하고 환경이 상태와 보상을 반환하는 강화학습 루프.](assets/rl.png)

---

## 강화학습 환경으로 보는 언어 모델

| MDP 개념 | 언어 모델 |
|-------------|---------------|
| 상태 $s_t$ | 프롬프트와 지금까지 생성한 토큰 $(x, a_{<t})$ |
| 행동 $a_t$ | 다음 토큰 $a_t$ |
| 전이 | 토큰은 확률적으로 뽑지만, 토큰이 정해지면 시퀀스 끝에 붙여 다음 상태를 결정한다. |
| 정책 $\pi_\theta(a_t \mid s_t)$ | 언어 모델의 다음 토큰 분포 |
| 에피소드 | 프롬프트 하나에 대한 응답 하나 |
| 종료 보상 | 보상 모델, 검증기, 평가 모델이 매긴 점수 |
| $\gamma$ | 보통 1.0. 보상을 할인하지 않는다. |

**토큰 단위**로 보면 각 토큰이 하나의 행동입니다. GAE를 사용하는 PPO가 이 관점을 따릅니다. REINFORCE나 GRPO에서는 **시퀀스 단위**로 응답 전체를 하나의 행동으로 볼 수 있습니다.

---

<!-- class: diagram-md -->
## LLM의 강화학습 환경(1). 검증 가능한 보상(RLVR)

<!-- img-align: center -->

![생성한 응답을 채점해 검증 가능한 보상으로 정책을 업데이트하는 강화학습 시스템.](assets/rlvr-system.png)

---

<!-- class: diagram-md -->
## LLM의 강화학습 환경(2). 도구를 사용하는 에이전트

<!-- img-align: center -->

![도구를 호출하고 환경의 응답을 관찰하며 정책을 학습하는 에이전트 강화학습 루프.](assets/tool_use_rl_loop.png)

---

## 복습. 정책 그래디언트

기대 보상을 최대화하는 매개변수를 찾습니다.

$$J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)], \qquad \theta^* = \arg\max_\theta J(\theta)$$

이 목적 함수의 그래디언트는 다음과 같습니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

샘플링한 토큰마다 그 토큰이 나올 확률을 높이는 방향($\nabla \log \pi$)을 구합니다. 여기에 행동의 결과가 기대보다 얼마나 좋았는지를 나타내는 $\Psi_t$를 곱합니다.

---

## 복습. 손실을 계산할 때 로그 확률을 더하는 이유

언어 모델은 토큰을 하나씩 생성하므로 궤적 확률은 다음 토큰 확률의 곱입니다. 다음 상태에는 새 토큰을 이어 붙일 뿐이므로, 환경 전이에서 $\theta$에 의존하는 항은 추가되지 않습니다.

$$p_\theta(\tau) = \prod_{t=0}^{T} \pi_\theta(a_t \mid s_t)$$

<!-- step -->

로그를 취하면 곱이 합이 됩니다. 따라서 그래디언트도 토큰별 항의 합입니다.

$$\nabla_\theta \log p_\theta(\tau) = \nabla_\theta \sum_{t=0}^{T} \log \pi_\theta(a_t \mid s_t) = \sum_{t=0}^{T} \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

---

## 복습. 정책 그래디언트를 얻는 손실 함수

각 궤적에서 이점 $A_i$를 상수로 두고, 그래디언트에 음수를 곱하면 정책 그래디언트가 되는 손실 함수를 정의합니다.

$$
\begin{aligned}
L(\theta) &= -\frac{1}{N} \sum_{i=1}^{N} A_i \sum_{t} \log \pi_\theta(a_{i,t} \mid s_{i,t}) \\
-\nabla_\theta L(\theta) &= \frac{1}{N} \sum_{i=1}^{N} A_i \sum_{t} \nabla_\theta \log \pi_\theta(a_{i,t} \mid s_{i,t})
\end{aligned}
$$

$L$에 대한 그래디언트 하강은 $J$에 대한 그래디언트 상승에 해당합니다.

**구현 요령**. 손실 함수만 코드로 작성하면 자동 미분으로 그래디언트를 구할 수 있습니다.

---

## 손실에서 그래디언트 구하기

코드에서는 **로그 확률**을 계산하고 자동 미분으로 그래디언트를 구합니다.

```python
seq_log_probs = (token_log_probs * completion_mask).sum(dim=-1)
loss = -(seq_log_probs * advantages.detach()).mean()
loss.backward()  # 각 매개변수의 .grad에 손실의 그래디언트를 저장
optimizer.step()  # θ ← θ - η ∇L
```

두 번째 줄에서 정의한 손실을 미분하면 부호를 제외하고 다음 정책 그래디언트를 얻습니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} A \, \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

`loss.backward()`는 역전파로 모든 매개변수에 대해 $\partial L / \partial \theta$를 계산합니다.
`optimizer.step()`은 매개변수를 업데이트합니다.
강화학습에서는 손실이 0을 중심으로 오르내리기도 합니다. 사전 학습에서처럼 손실이 꾸준히 줄어들기를 기대하기 어렵습니다.
오늘날 사용하는 강화학습 알고리즘 대부분은 이 계산을 변형한 것입니다.

---

<!-- layout: section-break -->

## 분산 강화학습의 과제

---

## 분산 강화학습 시스템의 구조

<!-- columns: 50/50 -->

강화학습은 생성과 업데이트라는 두 작업을 수행합니다. 이를 두 GPU 그룹에 나눠 맡깁니다.

- 추론 GPU의 **액터**는 vLLM 같은 엔진으로 응답을 생성합니다.
- 학습 GPU의 **학습자**는 정책 그래디언트 업데이트를 계산합니다.

Ray 같은 프로세스 관리 라이브러리가 두 그룹의 데이터 흐름을 조율합니다. 일정한 간격으로 학습자의 모델 가중치를 액터에게 보냅니다.

|||

![프롬프트와 결과를 담은 큐로 학습자 GPU와 액터 GPU를 연결한 분산 강화학습 시스템.](assets/distributed-rl.png)

---

## 동기 학습에서 생성과 학습에 같은 GPU 쓰기

<!-- cite-right: noukhovitch2024asynchronous -->

정책 그래디언트 알고리즘은 보통 **온-정책** 방식으로 실행합니다. 모든 GPU가 응답을 생성하고, 그 응답으로 학습한 뒤 다시 생성에 들어갑니다.

<div class="rl-svg-wrap">
<svg viewBox="0 0 1120 330" width="100%" class="rl-svg" role="img" aria-label="GPU 두 대가 동시에 생성, 전환, 학습을 반복한다.">
<defs>
<pattern id="s24-sw" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#fef3c7"/>
<rect width="5" height="10" fill="#fde68a"/>
</pattern>
<pattern id="s24-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s24-arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
</marker>
<marker id="s24-arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#3b73b9"/>
</marker>
<marker id="s24-arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
</marker>
<marker id="s24-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
</marker>
</defs>
<!-- Legend -->
<g font-size="14" fill="#6b7280">
<rect x="780" y="7" width="15" height="15" rx="4" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.8"/>
<text x="802" y="19">생성</text>
<rect x="892" y="7" width="15" height="15" rx="4" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="914" y="19">학습</text>
<rect x="974" y="7" width="15" height="15" rx="4" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="996" y="19">전환</text>
</g>
<!-- Outer board -->
<rect x="10" y="34" width="1100" height="252" rx="16" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<line x1="126" y1="54" x2="126" y2="266" stroke="#e5e7eb" stroke-width="1.6"/>
<!-- Lane labels -->
<g text-anchor="end">
<text x="112" y="110" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">GPU 1</text>
<text x="112" y="131" font-size="12.5" fill="#6b7280">공유</text>
<text x="112" y="192" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">GPU 2</text>
<text x="112" y="213" font-size="12.5" fill="#6b7280">공유</text>
</g>
<!-- Step 0: Gen 0 + Switch -->
<g>
<text x="264" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="144" y="82" width="240" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="264" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="144" y="164" width="240" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="264" y="204" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="392" y="82" width="54" height="68" rx="9" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="419" y="121" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">전환</text>
<rect x="392" y="164" width="54" height="68" rx="9" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="419" y="203" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">전환</text>
</g>
<!-- Step 1: Train 0 + Switch -->
<g class="fragment rl-svg-frag" data-colloquium-fragment="1">
<rect x="454" y="82" width="130" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="519" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#8f1d2c">학습</text>
<rect x="454" y="164" width="130" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="519" y="204" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#8f1d2c">학습</text>
<text x="519" y="261" text-anchor="middle" font-size="15.5" font-weight="600" fill="#b42336">∇<tspan dy="3.5" font-size="72%">θ<tspan dy="2" font-size="80%">0</tspan></tspan><tspan dy="-5.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="592" y="82" width="54" height="68" rx="9" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="619" y="121" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">전환</text>
<rect x="592" y="164" width="54" height="68" rx="9" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="619" y="203" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">전환</text>
</g>
<!-- Step 2: Gen 1 + Switch + Train 1 -->
<g class="fragment rl-svg-frag" data-colloquium-fragment="1">
<text x="774" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="654" y="82" width="240" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="774" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="654" y="164" width="240" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="774" y="204" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="902" y="82" width="54" height="68" rx="9" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="929" y="121" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">전환</text>
<rect x="902" y="164" width="54" height="68" rx="9" fill="url(#s24-sw)" stroke="#d97706" stroke-width="1.6"/>
<text x="929" y="203" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">전환</text>
<rect x="964" y="82" width="126" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="1027" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#8f1d2c">학습</text>
<rect x="964" y="164" width="126" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="1027" y="204" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#8f1d2c">학습</text>
<text x="1027" y="261" text-anchor="middle" font-size="15.5" font-weight="600" fill="#b42336">∇<tspan dy="3.5" font-size="72%">θ<tspan dy="2" font-size="80%">1</tspan></tspan><tspan dy="-5.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</g>
<!-- Time axis -->
<line x1="144" y1="308" x2="1052" y2="308" stroke="#94a3b8" stroke-width="2" marker-end="url(#s24-arr-gray)"/>
<text x="1064" y="313" font-size="13.5" fill="#6b7280">시간</text>
</svg>
</div>

---

## GPU를 분리하고 온-정책 학습 유지하기

<!-- cite-right: noukhovitch2024asynchronous -->

GPU가 학습과 추론 사이를 오갈 때마다 전환 비용이 듭니다. 온-정책 방식을 유지하면서 GPU의 역할을 고정하면 어떨까요? **여전히 GPU가 쉬는 시간이 많습니다.**

<div class="rl-svg-wrap">
<svg viewBox="0 0 1120 330" width="100%" class="rl-svg" role="img" aria-label="추론과 학습 전용 GPU가 번갈아 일하고 대기한다.">
<defs>
<pattern id="s25-sw" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#fef3c7"/>
<rect width="5" height="10" fill="#fde68a"/>
</pattern>
<pattern id="s25-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s25-arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
</marker>
<marker id="s25-arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#3b73b9"/>
</marker>
<marker id="s25-arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
</marker>
<marker id="s25-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
</marker>
</defs>
<!-- Legend -->
<g font-size="14" fill="#6b7280">
<rect x="798" y="7" width="15" height="15" rx="4" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.8"/>
<text x="820" y="19">생성</text>
<rect x="910" y="7" width="15" height="15" rx="4" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="932" y="19">학습</text>
<rect x="992" y="7" width="15" height="15" rx="4" fill="url(#s25-idle)" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3,2"/>
<text x="1014" y="19">대기</text>
</g>
<!-- Outer board -->
<rect x="10" y="34" width="1100" height="252" rx="16" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<line x1="126" y1="54" x2="126" y2="266" stroke="#e5e7eb" stroke-width="1.6"/>
<!-- Lane labels -->
<g text-anchor="end">
<text x="112" y="110" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">GPU 1</text>
<text x="112" y="131" font-size="12.5" fill="#6b7280">추론</text>
<text x="112" y="192" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">GPU 2</text>
<text x="112" y="213" font-size="12.5" fill="#6b7280">학습</text>
</g>
<!-- Step 0: Slot 1 (Gen 0 / Idle) -->
<g>
<text x="244" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="144" y="82" width="200" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="244" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="144" y="164" width="200" height="68" rx="10" fill="url(#s25-idle)" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6,4"/>
<text x="244" y="203" text-anchor="middle" font-size="14.5" font-style="italic" fill="#64748b">대기</text>
</g>
<!-- Step 1: y0 handoff + Slot 2 (Idle / Train on y0) -->
<g class="fragment rl-svg-frag" data-colloquium-fragment="1">
<line x1="367" y1="86" x2="367" y2="226" stroke="#3b73b9" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#s25-arr-blue)"/>
<rect x="347" y="143" width="40" height="24" rx="12" fill="#eff6ff" stroke="#3b73b9" stroke-width="1.5"/>
<text x="367" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#1e4b85">y<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="390" y="82" width="200" height="68" rx="10" fill="url(#s25-idle)" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6,4"/>
<text x="490" y="121" text-anchor="middle" font-size="14.5" font-style="italic" fill="#64748b">대기</text>
<rect x="390" y="164" width="200" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="490" y="195" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#8f1d2c">학습</text>
<text x="490" y="215" text-anchor="middle" font-size="13" fill="#8f1d2c">대상 y<tspan dy="3.5" font-size="72%">0</tspan></text>
<text x="490" y="261" text-anchor="middle" font-size="15.5" font-weight="600" fill="#b42336">∇<tspan dy="3.5" font-size="72%">θ<tspan dy="2" font-size="80%">0</tspan></tspan><tspan dy="-5.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">1</tspan></text>
</g>
<!-- Step 2: θ1 sync + Slot 3 + y1 handoff + Slot 4 -->
<g class="fragment rl-svg-frag" data-colloquium-fragment="1">
<line x1="613" y1="228" x2="613" y2="88" stroke="#d97706" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#s25-arr-amber)"/>
<rect x="593" y="143" width="40" height="24" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="613" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<text x="736" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="636" y="82" width="200" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="736" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="636" y="164" width="200" height="68" rx="10" fill="url(#s25-idle)" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6,4"/>
<text x="736" y="203" text-anchor="middle" font-size="14.5" font-style="italic" fill="#64748b">대기</text>
<line x1="859" y1="86" x2="859" y2="226" stroke="#3b73b9" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#s25-arr-blue)"/>
<rect x="839" y="143" width="40" height="24" rx="12" fill="#eff6ff" stroke="#3b73b9" stroke-width="1.5"/>
<text x="859" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#1e4b85">y<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="882" y="82" width="200" height="68" rx="10" fill="url(#s25-idle)" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6,4"/>
<text x="982" y="121" text-anchor="middle" font-size="14.5" font-style="italic" fill="#64748b">대기</text>
<rect x="882" y="164" width="200" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="982" y="195" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#8f1d2c">학습</text>
<text x="982" y="215" text-anchor="middle" font-size="13" fill="#8f1d2c">대상 y<tspan dy="3.5" font-size="72%">1</tspan></text>
<text x="982" y="261" text-anchor="middle" font-size="15.5" font-weight="600" fill="#b42336">∇<tspan dy="3.5" font-size="72%">θ<tspan dy="2" font-size="80%">1</tspan></tspan><tspan dy="-5.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</g>
<!-- Time axis -->
<line x1="144" y1="308" x2="1052" y2="308" stroke="#94a3b8" stroke-width="2" marker-end="url(#s25-arr-gray)"/>
<text x="1064" y="313" font-size="13.5" fill="#6b7280">시간</text>
</svg>
</div>

---

## 비동기 방식으로 오프-정책 학습하기

<!-- cite-right: noukhovitch2024asynchronous -->

흔히 GPU를 두 그룹으로 나눠 추론과 학습을 **동시에** 진행합니다. 이때 **생성 모델은 학습자보다 1~N스텝 뒤처집니다.**

<div class="rl-svg-wrap">
<svg viewBox="0 0 1120 340" width="100%" class="rl-svg" role="img" aria-label="액터와 학습자가 병렬로 실행되며 배치가 한 스텝 뒤처진다.">
<defs>
<pattern id="s26-sw" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#fef3c7"/>
<rect width="5" height="10" fill="#fde68a"/>
</pattern>
<pattern id="s26-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s26-arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
</marker>
<marker id="s26-arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#3b73b9"/>
</marker>
<marker id="s26-arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
</marker>
<marker id="s26-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
</marker>
</defs>
<!-- Legend -->
<g font-size="14" fill="#6b7280">
<rect x="706" y="7" width="15" height="15" rx="4" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.8"/>
<text x="728" y="19">생성</text>
<rect x="818" y="7" width="15" height="15" rx="4" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="840" y="19">학습</text>
<line x1="904" y1="22" x2="904" y2="8" stroke="#d97706" stroke-width="2" stroke-dasharray="3,2" marker-end="url(#s26-arr-amber)"/>
<text x="916" y="19">동기화 / 지연</text>
</g>
<!-- Outer board -->
<rect x="10" y="34" width="1100" height="262" rx="16" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<line x1="126" y1="54" x2="126" y2="276" stroke="#e5e7eb" stroke-width="1.6"/>
<!-- Lane labels -->
<g text-anchor="end">
<text x="112" y="110" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">GPU 1</text>
<text x="112" y="131" font-size="12.5" fill="#6b7280">액터</text>
<text x="112" y="192" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">GPU 2</text>
<text x="112" y="213" font-size="12.5" fill="#6b7280">학습자</text>
</g>
<!-- Step 0: Warmup -->
<g>
<text x="244" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="144" y="82" width="200" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="244" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="144" y="164" width="200" height="68" rx="10" fill="url(#s26-idle)" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="6,4"/>
<text x="244" y="203" text-anchor="middle" font-size="14.5" font-style="italic" fill="#64748b">대기</text>
</g>
<!-- Step 1: First overlap (on-policy) -->
<g class="fragment rl-svg-frag" data-colloquium-fragment="1">
<line x1="367" y1="86" x2="367" y2="226" stroke="#3b73b9" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#s26-arr-blue)"/>
<rect x="347" y="143" width="40" height="24" rx="12" fill="#eff6ff" stroke="#3b73b9" stroke-width="1.5"/>
<text x="367" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#1e4b85">y<tspan dy="3.5" font-size="72%">0</tspan></text>
<text x="490" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="390" y="82" width="200" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="490" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="390" y="164" width="200" height="68" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="2"/>
<text x="490" y="194" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="15.5" font-weight="600" fill="#8f1d2c">학습 y<tspan dy="3.5" font-size="72%">0</tspan></text>
<text x="490" y="215" text-anchor="middle" font-size="13" fill="#8f1d2c">θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="444" y="250" width="92" height="26" rx="13" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.3"/>
<text x="490" y="267" text-anchor="middle" font-size="12.5" font-weight="600" fill="#075985">온-정책</text>
</g>
<!-- Step 2: Steady state (1스텝 지연) -->
<g class="fragment rl-svg-frag" data-colloquium-fragment="1">
<line x1="613" y1="228" x2="613" y2="88" stroke="#d97706" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#s26-arr-amber)"/>
<rect x="593" y="143" width="40" height="24" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="613" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<text x="736" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="636" y="82" width="200" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="736" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="636" y="164" width="200" height="68" rx="10" fill="#fde8e8" stroke="#d97706" stroke-width="2"/>
<text x="736" y="194" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="15.5" font-weight="600" fill="#8f1d2c">학습 y<tspan dy="3.5" font-size="72%">1</tspan></text>
<text x="736" y="215" text-anchor="middle" font-size="13" fill="#8f1d2c">θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="650" y="250" width="172" height="26" rx="13" fill="#fef3c7" stroke="#d97706" stroke-width="1.3"/>
<text x="736" y="267" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">1스텝 지연 (y<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5"> ~ </tspan>θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5">)</tspan></text>
<line x1="859" y1="228" x2="859" y2="88" stroke="#d97706" stroke-width="2" stroke-dasharray="5,4" marker-end="url(#s26-arr-amber)"/>
<rect x="839" y="143" width="40" height="24" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="859" y="159" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<text x="982" y="68" text-anchor="middle" font-size="15.5" font-weight="600" fill="#1e4b85">θ<tspan dy="3.5" font-size="72%">2</tspan><tspan dy="-3.5">(x) → </tspan>y<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="882" y="82" width="200" height="68" rx="10" fill="#dbeafe" stroke="#3b73b9" stroke-width="2"/>
<text x="982" y="122" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="16" font-weight="600" fill="#153a6b">생성</text>
<rect x="882" y="164" width="200" height="68" rx="10" fill="#fde8e8" stroke="#d97706" stroke-width="2"/>
<text x="982" y="194" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="15.5" font-weight="600" fill="#8f1d2c">학습 y<tspan dy="3.5" font-size="72%">2</tspan></text>
<text x="982" y="215" text-anchor="middle" font-size="13" fill="#8f1d2c">θ<tspan dy="3.5" font-size="72%">2</tspan><tspan dy="-3.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="896" y="250" width="172" height="26" rx="13" fill="#fef3c7" stroke="#d97706" stroke-width="1.3"/>
<text x="982" y="267" text-anchor="middle" font-size="12.5" font-weight="600" fill="#92400e">1스텝 지연 (y<tspan dy="3.5" font-size="72%">2</tspan><tspan dy="-3.5"> ~ </tspan>θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5">)</tspan></text>
</g>
<!-- Time axis -->
<line x1="144" y1="318" x2="1052" y2="318" stroke="#94a3b8" stroke-width="2" marker-end="url(#s26-arr-gray)"/>
<text x="1064" y="323" font-size="13.5" fill="#6b7280">시간</text>
</svg>
</div>

---

<!-- columns: 42/58 -->
<!-- valign: center -->
## 동기 학습과 비동기 학습

<!-- cite-right: noukhovitch2024asynchronous -->

<div class="col-text-sm">

**이론적인 온-정책 방식**에서는 생성과 업데이트를 번갈아 합니다.

배치에 담긴 응답을 채점하고, 그 배치로 한 번 또는 몇 번만 학습한 뒤 버립니다.

**비동기 학습**에서는 GPU를 두 그룹으로 나눠 생성과 학습을 동시에 진행합니다. 처리량은 늘지만 생성 모델이 학습 모델보다 1~N스텝 뒤처질 수 있습니다.

온-정책을 엄격히 지키면 한쪽 GPU 그룹이 다른 쪽을 기다려야 합니다. 대개는 조금 전 모델이 생성한 데이터로 학습해도 큰 문제가 없습니다.

</div>

|||

<div class="rl-svg-wrap">
<svg viewBox="0 0 680 468" width="100%" class="rl-svg" role="img" aria-label="같은 시간 동안 GPU 공유 동기 방식, 분리 동기 방식, 비동기 오프-정책 방식의 처리량 비교">
<defs>
<pattern id="s27-sw" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#fef3c7"/>
<rect width="5" height="10" fill="#fde68a"/>
</pattern>
<pattern id="s27-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s27-arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
</marker>
<marker id="s27-arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#3b73b9"/>
</marker>
<marker id="s27-arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
</marker>
<marker id="s27-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
</marker>
</defs>
<!-- Card 1: Colocated sync (y=4..148) -->
<rect x="4" y="4" width="672" height="142" rx="14" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<text x="20" y="32" font-family="Noto Sans KR,sans-serif" font-size="16.5" font-weight="700" fill="#16213e">1. GPU 공유 동기 학습</text>
<rect x="470" y="14" width="82" height="24" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>
<text x="511" y="30" text-anchor="middle" font-size="11.5" font-weight="600" fill="#075985">온-정책</text>
<rect x="560" y="14" width="100" height="24" rx="12" fill="#fee2e2" stroke="#e8676a" stroke-width="1.2"/>
<text x="610" y="30" text-anchor="middle" font-size="11.5" font-weight="600" fill="#991b1b">전환 비용</text>
<text x="78" y="75" text-anchor="end" font-size="13" font-weight="600" fill="#6b7280">GPU 1</text>
<text x="78" y="117" text-anchor="end" font-size="13" font-weight="600" fill="#6b7280">GPU 2</text>
<!-- Colocated bars: gen 142, sw 28, tr 82, sw 28, gen 142, sw 28, tr 82 (gaps=6 -> total 568 inside 90..658) -->
<g font-size="12.5" font-weight="600" text-anchor="middle">
<!-- GPU 1 -->
<rect x="90" y="53" width="142" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="161" y="73" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="238" y="53" width="28" height="32" rx="6" fill="url(#s27-sw)" stroke="#d97706" stroke-width="1.2"/>
<rect x="272" y="53" width="82" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="313" y="73" fill="#8f1d2c">학습</text>
<rect x="360" y="53" width="28" height="32" rx="6" fill="url(#s27-sw)" stroke="#d97706" stroke-width="1.2"/>
<rect x="394" y="53" width="142" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="465" y="73" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="542" y="53" width="28" height="32" rx="6" fill="url(#s27-sw)" stroke="#d97706" stroke-width="1.2"/>
<rect x="576" y="53" width="82" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="617" y="73" fill="#8f1d2c">학습</text>
<!-- GPU 2 -->
<rect x="90" y="95" width="142" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="161" y="115" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="238" y="95" width="28" height="32" rx="6" fill="url(#s27-sw)" stroke="#d97706" stroke-width="1.2"/>
<rect x="272" y="95" width="82" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="313" y="115" fill="#8f1d2c">학습</text>
<rect x="360" y="95" width="28" height="32" rx="6" fill="url(#s27-sw)" stroke="#d97706" stroke-width="1.2"/>
<rect x="394" y="95" width="142" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="465" y="115" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="542" y="95" width="28" height="32" rx="6" fill="url(#s27-sw)" stroke="#d97706" stroke-width="1.2"/>
<rect x="576" y="95" width="82" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="617" y="115" fill="#8f1d2c">학습</text>
</g>
<!-- Card 2: Split sync (y=162..304) -->
<rect x="4" y="162" width="672" height="142" rx="14" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<text x="20" y="190" font-family="Noto Sans KR,sans-serif" font-size="16.5" font-weight="700" fill="#16213e">2. GPU 분리 동기 학습</text>
<rect x="470" y="172" width="82" height="24" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>
<text x="511" y="188" text-anchor="middle" font-size="11.5" font-weight="600" fill="#075985">온-정책</text>
<rect x="560" y="172" width="100" height="24" rx="12" fill="#fee2e2" stroke="#e8676a" stroke-width="1.2"/>
<text x="610" y="188" text-anchor="middle" font-size="11.5" font-weight="600" fill="#991b1b">약 50% 대기</text>
<text x="78" y="233" text-anchor="end" font-size="13" font-weight="600" fill="#6b7280">액터</text>
<text x="78" y="275" text-anchor="end" font-size="13" font-weight="600" fill="#6b7280">학습자</text>
<!-- 4 slots of w=136, gap=8 -> 568 inside 90..658 -->
<g font-size="12.5" font-weight="600" text-anchor="middle">
<rect x="90" y="211" width="136" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="158" y="231" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="234" y="211" width="136" height="32" rx="7" fill="url(#s27-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5,3"/>
<text x="302" y="231" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="378" y="211" width="136" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="446" y="231" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="522" y="211" width="136" height="32" rx="7" fill="url(#s27-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5,3"/>
<text x="590" y="231" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="90" y="253" width="136" height="32" rx="7" fill="url(#s27-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5,3"/>
<text x="158" y="273" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="234" y="253" width="136" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="302" y="273" fill="#8f1d2c">학습 (y<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5">)</tspan></text>
<rect x="378" y="253" width="136" height="32" rx="7" fill="url(#s27-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5,3"/>
<text x="446" y="273" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="522" y="253" width="136" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="590" y="273" fill="#8f1d2c">학습 (y<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5">)</tspan></text>
</g>
<!-- Card 3: Async off-policy (y=320..462) -->
<rect x="4" y="320" width="672" height="142" rx="14" fill="#fffafb" stroke="#e8676a" stroke-width="1.8"/>
<text x="20" y="348" font-family="Noto Sans KR,sans-serif" font-size="16.5" font-weight="700" fill="#16213e">3. 비동기 오프-정책</text>
<rect x="470" y="330" width="82" height="24" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="1.2"/>
<text x="511" y="346" text-anchor="middle" font-size="11.5" font-weight="600" fill="#92400e">1~N스텝 지연</text>
<rect x="560" y="330" width="100" height="24" rx="12" fill="#dcfce7" stroke="#16a34a" stroke-width="1.2"/>
<text x="610" y="346" text-anchor="middle" font-size="11.5" font-weight="600" fill="#166534">높은 가동률</text>
<text x="78" y="391" text-anchor="end" font-size="13" font-weight="600" fill="#6b7280">액터</text>
<text x="78" y="433" text-anchor="end" font-size="13" font-weight="600" fill="#6b7280">학습자</text>
<!-- 5 slots of w=106, gap=10 -> 570 inside 90..660; amber sync lines centered in gaps 317, 433, 549 -->
<g font-size="12.5" font-weight="600" text-anchor="middle">
<!-- Actors -->
<rect x="90" y="369" width="106" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="143" y="389" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="206" y="369" width="106" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="259" y="389" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="322" y="369" width="106" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="375" y="389" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="438" y="369" width="106" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="491" y="389" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="554" y="369" width="106" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="607" y="389" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<!-- Learners -->
<rect x="90" y="411" width="106" height="32" rx="7" fill="url(#s27-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5,3"/>
<text x="143" y="431" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="206" y="411" width="106" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="259" y="431" fill="#8f1d2c">→ θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="322" y="411" width="106" height="32" rx="7" fill="#fde8e8" stroke="#d97706" stroke-width="1.6"/>
<text x="375" y="431" fill="#8f1d2c">→ θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="438" y="411" width="106" height="32" rx="7" fill="#fde8e8" stroke="#d97706" stroke-width="1.6"/>
<text x="491" y="431" fill="#8f1d2c">→ θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="554" y="411" width="106" height="32" rx="7" fill="#fde8e8" stroke="#d97706" stroke-width="1.6"/>
<text x="607" y="431" fill="#8f1d2c">→ θ<tspan dy="3.5" font-size="72%">4</tspan></text>
<!-- Centered amber sync ticks in gaps -->
<line x1="317" y1="369" x2="317" y2="443" stroke="#d97706" stroke-width="2" stroke-dasharray="4,3"/>
<line x1="433" y1="369" x2="433" y2="443" stroke="#d97706" stroke-width="2" stroke-dasharray="4,3"/>
<line x1="549" y1="369" x2="549" y2="443" stroke="#d97706" stroke-width="2" stroke-dasharray="4,3"/>
</g>
</svg>
</div>

---

## 일부 긴 응답이 전체 생성 시간과 GPU 대기 시간을 늘린다

<!-- cite-right: teamolmo2025olmo3 -->

<div class="rl-svg-wrap">
<svg viewBox="0 0 1120 480" class="rl-svg" style="max-height:435px;width:auto;margin:0 auto;" role="img" aria-label="고정 배치에서 긴 응답 하나를 기다리며 다른 슬롯이 대기한다.">
<defs>
<pattern id="s28-sw" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#fef3c7"/>
<rect width="5" height="10" fill="#fde68a"/>
</pattern>
<pattern id="s28-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s28-arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
</marker>
<marker id="s28-arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#3b73b9"/>
</marker>
<marker id="s28-arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
</marker>
<marker id="s28-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
</marker>
</defs>
<!-- Zoom cone connecting Gen θ1 (506..692, y=369) to top card (16..1104, y=292) -->
<polygon points="16,292 1104,292 692,366 506,366" fill="rgba(59, 115, 185, 0.08)"/>
<line x1="16" y1="292" x2="506" y2="354" stroke="#3b73b9" stroke-width="2" stroke-dasharray="6,4"/>
<line x1="1104" y1="292" x2="692" y2="354" stroke="#3b73b9" stroke-width="2" stroke-dasharray="6,4"/>
<!-- Top zoomed-in card -->
<rect x="10" y="6" width="1100" height="286" rx="16" fill="#ffffff" stroke="#3b73b9" stroke-width="2.2"/>
<text x="32" y="37" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#153a6b">생성 단계 θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5"> — 시퀀스 5개의 고정 배치</tspan></text>
<!-- Card legend -->
<g font-size="13" fill="#6b7280">
<rect x="758" y="23" width="14" height="14" rx="3.5" fill="#fbcfe8" stroke="#db2777" stroke-width="1.4"/>
<text x="778" y="35">프리필</text>
<rect x="832" y="23" width="14" height="14" rx="3.5" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.5"/>
<text x="852" y="35">디코딩</text>
<rect x="932" y="23" width="14" height="14" rx="3.5" fill="url(#s28-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="3,2"/>
<text x="952" y="35">슬롯 대기</text>
</g>
<!-- 5 sequence rows -->
<text x="62" y="80" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14.5" font-weight="700" fill="#6b7280">S1</text>
<path d="M 79 58 H 104 V 92 H 79 Q 74 92 74 87 V 63 Q 74 58 79 58 Z" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>
<rect x="104" y="58" width="210" height="34" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.5"/>
<path d="M 314 58 H 351 Q 356 58 356 63 V 87 Q 356 92 351 92 H 314 Z" fill="#1e4b85"/>
<text x="335" y="79" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">EOS</text>
<rect x="362" y="58" width="722" height="34" rx="6" fill="url(#s28-idle)" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5,3"/>
<text x="723.0" y="79" text-anchor="middle" font-size="12.5" font-style="italic" fill="#64748b">S4 대기 중</text>
<text x="62" y="124" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14.5" font-weight="700" fill="#6b7280">S2</text>
<path d="M 79 102 H 104 V 136 H 79 Q 74 136 74 131 V 107 Q 74 102 79 102 Z" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>
<rect x="104" y="102" width="365" height="34" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.5"/>
<path d="M 469 102 H 506 Q 511 102 511 107 V 131 Q 511 136 506 136 H 469 Z" fill="#1e4b85"/>
<text x="490" y="123" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">EOS</text>
<rect x="517" y="102" width="567" height="34" rx="6" fill="url(#s28-idle)" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5,3"/>
<text x="800.5" y="123" text-anchor="middle" font-size="12.5" font-style="italic" fill="#64748b">S4 대기 중</text>
<text x="62" y="168" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14.5" font-weight="700" fill="#6b7280">S3</text>
<path d="M 79 146 H 104 V 180 H 79 Q 74 180 74 175 V 151 Q 74 146 79 146 Z" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>
<rect x="104" y="146" width="155" height="34" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.5"/>
<path d="M 259 146 H 296 Q 301 146 301 151 V 175 Q 301 180 296 180 H 259 Z" fill="#1e4b85"/>
<text x="280" y="167" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">EOS</text>
<rect x="307" y="146" width="777" height="34" rx="6" fill="url(#s28-idle)" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5,3"/>
<text x="695.5" y="167" text-anchor="middle" font-size="12.5" font-style="italic" fill="#64748b">S4 대기 중</text>
<text x="62" y="212" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14.5" font-weight="700" fill="#b42336">S4</text>
<path d="M 79 190 H 104 V 224 H 79 Q 74 224 74 219 V 195 Q 74 190 79 190 Z" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>
<rect x="104" y="190" width="938" height="34" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="1.5"/>
<text x="116" y="212" font-size="13.5" font-weight="600" fill="#1e3a8a">긴 응답(32K 토큰 또는 도구 호출 200회 등)</text>
<path d="M 1042 190 H 1079 Q 1084 190 1084 195 V 219 Q 1084 224 1079 224 H 1042 Z" fill="#b42336"/>
<text x="1063" y="211" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">EOS</text>
<text x="62" y="256" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14.5" font-weight="700" fill="#6b7280">S5</text>
<path d="M 79 234 H 104 V 268 H 79 Q 74 268 74 263 V 239 Q 74 234 79 234 Z" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5"/>
<rect x="104" y="234" width="445" height="34" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.5"/>
<path d="M 549 234 H 586 Q 591 234 591 239 V 263 Q 591 268 586 268 H 549 Z" fill="#1e4b85"/>
<text x="570" y="255" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">EOS</text>
<rect x="597" y="234" width="487" height="34" rx="6" fill="url(#s28-idle)" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5,3"/>
<text x="840.5" y="255" text-anchor="middle" font-size="12.5" font-style="italic" fill="#64748b">S4 대기 중</text>
<!-- Batch barrier -->
<line x1="1086" y1="54" x2="1086" y2="272" stroke="#e8676a" stroke-width="2.2" stroke-dasharray="5,4"/>
<!-- Bottom async strip -->
<rect x="10" y="350" width="1100" height="124" rx="14" fill="#fffafb" stroke="#e8676a" stroke-width="1.8"/>
<text x="100" y="391" text-anchor="end" font-size="13.5" font-weight="600" fill="#6b7280">액터</text>
<text x="100" y="431" text-anchor="end" font-size="13.5" font-weight="600" fill="#6b7280">학습자</text>
<text x="28" y="462" font-family="Noto Sans KR,sans-serif" font-size="13.5" font-weight="700" fill="#16213e">비동기 오프-정책 학습(앞 슬라이드)</text>
<!-- Crisp blue bracket sitting right above Gen θ1 (506..692) -->
<path d="M 506 367 V 357 H 692 V 367" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<!-- 5 bars: w=186, gap=10 -> x=114, 310, 506, 702, 898 -->
<g font-size="13" font-weight="600" text-anchor="middle">
<!-- Actors -->
<rect x="114" y="369" width="186" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="207" y="390" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="310" y="369" width="186" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="403" y="390" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="506" y="369" width="186" height="32" rx="7" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2.4"/>
<text x="599" y="390" fill="#1e3a8a">생성 θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="702" y="369" width="186" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="795" y="390" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="898" y="369" width="186" height="32" rx="7" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.6"/>
<text x="991" y="390" fill="#153a6b">생성 θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<!-- Learners -->
<rect x="114" y="409" width="186" height="32" rx="7" fill="url(#s28-idle)" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5,3"/>
<text x="207" y="430" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="310" y="409" width="186" height="32" rx="7" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="403" y="430" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="506" y="409" width="186" height="32" rx="7" fill="#fde8e8" stroke="#d97706" stroke-width="1.6"/>
<text x="599" y="430" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="702" y="409" width="186" height="32" rx="7" fill="#fde8e8" stroke="#d97706" stroke-width="1.6"/>
<text x="795" y="430" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="898" y="409" width="186" height="32" rx="7" fill="#fde8e8" stroke="#d97706" stroke-width="1.6"/>
<text x="991" y="430" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">4</tspan></text>
<!-- Sync ticks cleanly centered in gaps (501, 697, 893) -->
<line x1="501" y1="369" x2="501" y2="441" stroke="#d97706" stroke-width="2" stroke-dasharray="4,3"/>
<line x1="697" y1="369" x2="697" y2="441" stroke="#d97706" stroke-width="2" stroke-dasharray="4,3"/>
<line x1="893" y1="369" x2="893" y2="441" stroke="#d97706" stroke-width="2" stroke-dasharray="4,3"/>
</g>
</svg>
</div>

---


<!-- columns: 45/55 -->
<!-- valign: center -->
## 긴 응답을 기다리는 동안 GPU가 쉬는 이유

<!-- cite-right: teamolmo2025olmo3 -->

**정적 배치 처리**에서는 액터가 전체 배치를 생성하고, 가장 긴 시퀀스까지 끝나야 결과를 반환합니다.

- 낭비되는 연산 비율은 (최대 길이 − 평균 길이) / 최대 길이입니다.
- Olmo 3는 최대 길이 32K에서 평균 14,628토큰을 생성했습니다. 연산 자원의 최대 54%가 낭비될 수 있습니다.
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
| Olmo 2 기준선 | 881 |
| 연속 배치 처리 추가 | 975 |
| 스레드 처리 개선 | 1,358 |
| 생성 중 가중치 업데이트 추가 | **2,949** |

**연속 배치 처리**는 시퀀스 하나가 끝나자마자 빈 자리에 새 프롬프트를 넣습니다.

**생성 중 가중치 갱신**은 응답을 계속 생성하면서 KV 캐시를 유지한 채 새 가중치를 불러옵니다. 처리량이 가장 크게 늘지만 한 응답 안에서도 토큰마다 사용한 가중치가 다를 수 있습니다.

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

## 생성 도중 가중치를 갱신하면 액터와 학습자의 시점이 달라진다

<!-- cite-right: piche2025pipelinerl -->

액터가 응답을 생성하는 대로 보통 토큰 단위로 묶어 배치를 채웁니다. 배치가 차면 학습자가 한 스텝을 수행하고 가중치를 동기화합니다. 이렇게 생성과 학습이 각자의 속도로 진행되므로 비동기 강화학습이라고 부릅니다.

<div class="rl-svg-wrap">
<svg viewBox="0 0 1120 358" width="100%" class="rl-svg" role="img" aria-label="액터는 연속 배칭으로 롤아웃을 채우고 학습자는 생성 도중 새 가중치를 전송한다.">
<defs>
<pattern id="s32-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s32-arr-gray" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#64748b"/>
</marker>
<marker id="s32-arr-amber" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#d97706"/>
</marker>
<clipPath id="s32-b0"><rect x="124" y="72" width="404" height="30" rx="6"/></clipPath>
<clipPath id="s32-b1"><rect x="536" y="72" width="294" height="30" rx="6"/></clipPath>
<clipPath id="s32-b2"><rect x="838" y="72" width="252" height="30" rx="6"/></clipPath>
<clipPath id="s32-b3"><rect x="124" y="110" width="184" height="30" rx="6"/></clipPath>
<clipPath id="s32-b4"><rect x="316" y="110" width="706" height="30" rx="6"/></clipPath>
<clipPath id="s32-b5"><rect x="1030" y="110" width="60" height="30" rx="6"/></clipPath>
<clipPath id="s32-b6"><rect x="124" y="148" width="330" height="30" rx="6"/></clipPath>
<clipPath id="s32-b7"><rect x="462" y="148" width="298" height="30" rx="6"/></clipPath>
<clipPath id="s32-b8"><rect x="768" y="148" width="322" height="30" rx="6"/></clipPath>
<clipPath id="s32-b9"><rect x="124" y="186" width="134" height="30" rx="6"/></clipPath>
<clipPath id="s32-b10"><rect x="266" y="186" width="336" height="30" rx="6"/></clipPath>
<clipPath id="s32-b11"><rect x="610" y="186" width="358" height="30" rx="6"/></clipPath>
<clipPath id="s32-b12"><rect x="976" y="186" width="114" height="30" rx="6"/></clipPath>
</defs>
<!-- Legend (with proper dashed-arrow swatch for Inflight sync!) -->
<g font-size="13.5" fill="#6b7280">
<rect x="614" y="7" width="15" height="15" rx="4" fill="#dbeafe" stroke="#3b73b9" stroke-width="1.5"/>
<text x="635" y="19">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="668" y="7" width="15" height="15" rx="4" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>
<text x="689" y="19">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="722" y="7" width="15" height="15" rx="4" fill="#c7d2fe" stroke="#4f46e5" stroke-width="1.5"/>
<text x="743" y="19">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="776" y="7" width="15" height="15" rx="4" fill="#ddd6fe" stroke="#7c3aed" stroke-width="1.5"/>
<text x="797" y="19">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="836" y="7" width="15" height="15" rx="4" fill="#fde8e8" stroke="#e8676a" stroke-width="1.6"/>
<text x="857" y="19">학습</text>
<line x1="922" y1="22" x2="922" y2="8" stroke="#d97706" stroke-width="2" stroke-dasharray="3,2" marker-end="url(#s32-arr-amber)"/>
<text x="933" y="19">생성 중 가중치 동기화</text>
</g>
<!-- Outer board -->
<rect x="10" y="34" width="1100" height="284" rx="16" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<line x1="110" y1="50" x2="110" y2="304" stroke="#e5e7eb" stroke-width="1.6"/>
<!-- Left labels -->
<g text-anchor="end">
<text x="98" y="61" font-family="Noto Sans KR,sans-serif" font-size="14.5" font-weight="700" fill="#16213e">액터</text>
<text x="98" y="92" font-size="13" fill="#6b7280">슬롯 1</text>
<text x="98" y="130" font-size="13" fill="#6b7280">슬롯 2</text>
<text x="98" y="168" font-size="13" fill="#6b7280">슬롯 3</text>
<text x="98" y="206" font-size="13" fill="#6b7280">슬롯 4</text>
<text x="98" y="276" font-family="Noto Sans KR,sans-serif" font-size="15.5" font-weight="700" fill="#16213e">학습자</text>
<text x="98" y="293" font-size="12" fill="#6b7280">비동기</text>
</g>
<!-- Callout pill for Slot 2 multi-weight rollout -->
<rect x="316" y="43" width="384" height="22" rx="11" fill="#fff1f2" stroke="#e8676a" stroke-width="1.2"/>
<text x="508" y="58" text-anchor="middle" font-size="12" font-weight="600" fill="#991b1b">슬롯 2 롤아웃의 가중치 변화 θ<tspan dy="3.5" font-size="72%">0</tspan><tspan dy="-3.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">1</tspan><tspan dy="-3.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">2</tspan><tspan dy="-3.5"> → </tspan>θ<tspan dy="3.5" font-size="72%">3</tspan><tspan dy="-3.5"> (KV 캐시 공유)</tspan></text>
<!-- Actor bricks -->
<g clip-path="url(#s32-b0)">
<rect x="124.0" y="72" width="272.0" height="30" fill="#dbeafe"/>
<text x="260.0" y="91.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="396.0" y="72" width="132.0" height="30" fill="#bae6fd"/>
<text x="462.0" y="91.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
</g>
<rect x="124" y="72" width="404" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b1)">
<rect x="536.0" y="72" width="126.0" height="30" fill="#bae6fd"/>
<text x="599.0" y="91.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="662.0" y="72" width="168.0" height="30" fill="#c7d2fe"/>
<text x="746.0" y="91.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</g>
<rect x="536" y="72" width="294" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b2)">
<rect x="838.0" y="72" width="72.0" height="30" fill="#c7d2fe"/>
<text x="874.0" y="91.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="910.0" y="72" width="180.0" height="30" fill="#ddd6fe"/>
<text x="1000.0" y="91.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="838" y="72" width="252" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b3)">
<rect x="124.0" y="110" width="184.0" height="30" fill="#dbeafe"/>
<text x="216.0" y="129.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
</g>
<rect x="124" y="110" width="184" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b4)">
<rect x="316.0" y="110" width="80.0" height="30" fill="#dbeafe"/>
<text x="356.0" y="129.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="396.0" y="110" width="266.0" height="30" fill="#bae6fd"/>
<text x="529.0" y="129.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="662.0" y="110" width="248.0" height="30" fill="#c7d2fe"/>
<text x="786.0" y="129.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="910.0" y="110" width="112.0" height="30" fill="#ddd6fe"/>
<text x="966.0" y="129.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="316" y="110" width="706" height="30" rx="6" fill="none" stroke="#b42336" stroke-width="2.2"/>
<g clip-path="url(#s32-b5)">
<rect x="1030.0" y="110" width="60.0" height="30" fill="#ddd6fe"/>
<text x="1060.0" y="129.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="1030" y="110" width="60" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b6)">
<rect x="124.0" y="148" width="272.0" height="30" fill="#dbeafe"/>
<text x="260.0" y="167.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="396.0" y="148" width="58.0" height="30" fill="#bae6fd"/>
<text x="425.0" y="167.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
</g>
<rect x="124" y="148" width="330" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b7)">
<rect x="462.0" y="148" width="200.0" height="30" fill="#bae6fd"/>
<text x="562.0" y="167.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="662.0" y="148" width="98.0" height="30" fill="#c7d2fe"/>
<text x="711.0" y="167.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</g>
<rect x="462" y="148" width="298" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b8)">
<rect x="768.0" y="148" width="142.0" height="30" fill="#c7d2fe"/>
<text x="839.0" y="167.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="910.0" y="148" width="180.0" height="30" fill="#ddd6fe"/>
<text x="1000.0" y="167.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="768" y="148" width="322" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b9)">
<rect x="124.0" y="186" width="134.0" height="30" fill="#dbeafe"/>
<text x="191.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
</g>
<rect x="124" y="186" width="134" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b10)">
<rect x="266.0" y="186" width="130.0" height="30" fill="#dbeafe"/>
<text x="331.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="396.0" y="186" width="206.0" height="30" fill="#bae6fd"/>
<text x="499.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
</g>
<rect x="266" y="186" width="336" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b11)">
<rect x="610.0" y="186" width="52.0" height="30" fill="#bae6fd"/>
<text x="636.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="662.0" y="186" width="248.0" height="30" fill="#c7d2fe"/>
<text x="786.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="910.0" y="186" width="58.0" height="30" fill="#ddd6fe"/>
<text x="939.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="610" y="186" width="358" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s32-b12)">
<rect x="976.0" y="186" width="114.0" height="30" fill="#ddd6fe"/>
<text x="1033.0" y="205.8" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="976" y="186" width="114" height="30" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<!-- Learners row (y=258..302) -->
<g font-size="13.5" font-weight="600" text-anchor="middle">
<rect x="124" y="258" width="92" height="44" rx="8" fill="url(#s32-idle)" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="5,3"/>
<text x="170" y="285" fill="#64748b" font-weight="500" font-style="italic">대기</text>
<rect x="224" y="258" width="166" height="44" rx="8" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="307" y="285" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="402" y="258" width="254" height="44" rx="8" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="529" y="285" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="668" y="258" width="236" height="44" rx="8" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="786" y="285" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="916" y="258" width="174" height="44" rx="8" fill="#fde8e8" stroke="#e8676a" stroke-width="1.8"/>
<text x="1003" y="285" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">4</tspan></text>
</g>
<!-- Vertical inflight sync arrows cleanly centered in gaps (396, 662, 910) -->
<g>
<line x1="396" y1="302" x2="396" y2="70" stroke="#d97706" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#s32-arr-amber)"/>
<rect x="374" y="226" width="44" height="24" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="396" y="242" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<line x1="662" y1="302" x2="662" y2="70" stroke="#d97706" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#s32-arr-amber)"/>
<rect x="640" y="226" width="44" height="24" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="662" y="242" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<line x1="910" y1="302" x2="910" y2="70" stroke="#d97706" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#s32-arr-amber)"/>
<rect x="888" y="226" width="44" height="24" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
<text x="910" y="242" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<!-- Time axis -->
<line x1="124" y1="338" x2="1052" y2="338" stroke="#94a3b8" stroke-width="2" marker-end="url(#s32-arr-gray)"/>
<text x="1064" y="343" font-size="13.5" fill="#6b7280">시간</text>
</svg>
</div>

---

## 코드로 보는 강화학습 한 스텝

```python
# 1. 추론 엔진에서 응답을 샘플링합니다(의사 코드).
#    필요하면 샘플러의 토큰별 로그 확률을 그래디언트 없이 저장합니다.
input_ids, completion_mask, sampler_logprobs = sampler.generate(prompts, n=G)

# 2. 응답을 채점하고 그룹별 평균을 뺍니다.
rewards = verifier(prompts, input_ids)                  # (B*G,)
advantages = group_center(rewards, G)                   # (B*G,)

# 3. 학습자에서 그래디언트를 추적하며 로그 확률을 다시 계산합니다.
logits = model(input_ids).logits[:, :-1, :]
token_logprobs = logits.log_softmax(-1).gather(
    -1, input_ids[:, 1:].unsqueeze(-1)).squeeze(-1)
seq_logprobs = (token_logprobs * completion_mask[:, 1:]).sum(-1)

# 4. 가중치를 업데이트하고 샘플러에 동기화합니다.
(-(advantages * seq_logprobs).mean()).backward()
optimizer.step()
sampler.load_weights(model)
```

---

## 추론에서 학습으로 전달하는 데이터

<div class="rl-svg-wrap rl-svg-wrap--anchor">
<svg viewBox="0 0 1120 132" width="100%" class="rl-svg" role="img" aria-label="액터가 롤아웃을 전달하면 학습자가 한 스텝을 수행한 뒤 가중치를 동기화한다.">
<defs>
<pattern id="s34-idle" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
<rect width="10" height="10" fill="#f8fafc"/>
<rect width="5" height="10" fill="#e5e7eb"/>
</pattern>
<marker id="s34-arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#1d4ed8"/>
</marker>
<marker id="s34-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
<path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
</marker>
<clipPath id="s34-a0"><rect x="104" y="16" width="334" height="22" rx="6"/></clipPath>
<clipPath id="s34-a1"><rect x="446" y="16" width="424" height="22" rx="6"/></clipPath>
<clipPath id="s34-a2"><rect x="878" y="16" width="218" height="22" rx="6"/></clipPath>
<clipPath id="s34-a3"><rect x="104" y="42" width="152" height="22" rx="6"/></clipPath>
<clipPath id="s34-a4"><rect x="264" y="42" width="710" height="22" rx="6"/></clipPath>
<clipPath id="s34-a5"><rect x="982" y="42" width="114" height="22" rx="6"/></clipPath>
</defs>
<rect x="4" y="4" width="1112" height="124" rx="14" fill="#f8fafc" stroke="#e5e7eb" stroke-width="1.6"/>
<line x1="92" y1="16" x2="92" y2="116" stroke="#e5e7eb" stroke-width="1.5"/>
<text x="80" y="44" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14" font-weight="700" fill="#16213e">액터</text>
<text x="80" y="109" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="14" font-weight="700" fill="#16213e">학습자</text>
<!-- Actor bricks -->
<g clip-path="url(#s34-a0)">
<rect x="104.0" y="16" width="258.0" height="22" fill="#dbeafe"/>
<text x="233.0" y="30.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="362.0" y="16" width="76.0" height="22" fill="#bae6fd"/>
<text x="400.0" y="30.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
</g>
<rect x="104" y="16" width="334" height="22" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s34-a1)">
<rect x="446.0" y="16" width="288.0" height="22" fill="#bae6fd"/>
<text x="590.0" y="30.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="734.0" y="16" width="136.0" height="22" fill="#c7d2fe"/>
<text x="802.0" y="30.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</g>
<rect x="446" y="16" width="424" height="22" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s34-a2)">
<rect x="878.0" y="16" width="138.0" height="22" fill="#c7d2fe"/>
<text x="947.0" y="30.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="1016.0" y="16" width="80.0" height="22" fill="#ddd6fe"/>
<text x="1056.0" y="30.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="878" y="16" width="218" height="22" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s34-a3)">
<rect x="104.0" y="42" width="152.0" height="22" fill="#dbeafe"/>
<text x="180.0" y="56.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
</g>
<rect x="104" y="42" width="152" height="22" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s34-a4)">
<rect x="264.0" y="42" width="98.0" height="22" fill="#dbeafe"/>
<text x="313.0" y="56.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e3a8a">θ<tspan dy="3.5" font-size="72%">0</tspan></text>
<rect x="362.0" y="42" width="372.0" height="22" fill="#bae6fd"/>
<text x="548.0" y="56.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#0c4a6e">θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="734.0" y="42" width="240.0" height="22" fill="#c7d2fe"/>
<text x="854.0" y="56.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#312e81">θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</g>
<rect x="264" y="42" width="710" height="22" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<g clip-path="url(#s34-a5)">
<rect x="982.0" y="42" width="34.0" height="22" fill="#c7d2fe"/>
<rect x="1016.0" y="42" width="80.0" height="22" fill="#ddd6fe"/>
<text x="1056.0" y="56.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="#4c1d95">θ<tspan dy="3.5" font-size="72%">3</tspan></text>
</g>
<rect x="982" y="42" width="114" height="22" rx="6" fill="none" stroke="#335c91" stroke-width="1.4"/>
<!-- Subtle sync lines at θ1 (362) and θ3 (1016) -->
<line x1="362" y1="118" x2="362" y2="16" stroke="#d97706" stroke-width="1.5" stroke-dasharray="4,3" opacity="0.55"/>
<line x1="1016" y1="118" x2="1016" y2="16" stroke="#d97706" stroke-width="1.5" stroke-dasharray="4,3" opacity="0.55"/>
<!-- Learners row (y=90..118) -->
<g font-size="13" font-weight="600" text-anchor="middle">
<rect x="104" y="90" width="60" height="28" rx="6" fill="url(#s34-idle)" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4,3"/>
<rect x="172" y="90" width="184" height="28" rx="6" fill="#fde8e8" stroke="#e8676a" stroke-width="1.5"/>
<text x="264" y="109" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">1</tspan></text>
<rect x="448" y="90" width="280" height="28" rx="6" fill="#fde8e8" stroke="#e8676a" stroke-width="2.2"/>
<text x="588" y="109" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">새 학습 → θ<tspan dy="3.5" font-size="72%">2</tspan></text>
<rect x="742" y="90" width="268" height="28" rx="6" fill="#fde8e8" stroke="#e8676a" stroke-width="1.5"/>
<text x="876" y="109" font-family="Noto Sans KR,sans-serif" fill="#8f1d2c">학습 → θ<tspan dy="3.5" font-size="72%">3</tspan></text>
<rect x="1024" y="90" width="72" height="28" rx="6" fill="#fde8e8" stroke="#e8676a" stroke-width="1.5"/>
</g>
<!-- Pin 1: Rollouts enter New step (x=442, arrow down) -->
<line x1="442" y1="16" x2="442" y2="85" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#s34-arr-blue)"/>
<rect x="401" y="67" width="82" height="20" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>
<circle cx="412" cy="77" r="7.5" fill="#1d4ed8"/>
<text x="412" y="81" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">1</text>
<text x="424" y="81" font-size="11.5" font-weight="700" fill="#1e3a8a">롤아웃</text>
<!-- Pin 2: Weight sync θ2 up to Actors (x=734, arrow up) -->
<line x1="734" y1="118" x2="734" y2="21" stroke="#e8676a" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#s34-arr-coral)"/>
<rect x="692" y="67" width="84" height="20" rx="10" fill="#fff1f2" stroke="#e8676a" stroke-width="1.4"/>
<circle cx="703" cy="77" r="7.5" fill="#e8676a"/>
<text x="703" y="81" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">2</text>
<text x="715" y="81" font-size="11.5" font-weight="700" fill="#991b1b">동기화 θ<tspan dy="3.5" font-size="72%">2</tspan></text>
</svg>
</div>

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
<div class="arrow-glyph"><span class="handoff-badge handoff-badge--1">1</span> ⟶</div>
<strong>토큰과 보상</strong><br>
+ 선택 항목 <span class="math inline">\log q</span><br>
<small>(활성값은 보내지 않음)</small>
</div>
<div class="handoff-arrow handoff-arrow--back">
<div class="arrow-glyph"><span class="handoff-badge handoff-badge--2">2</span> ⟵</div>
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

<!-- columns: 46/54 -->
<!-- valign: center -->
## 가중치가 같아도 수치 계산 결과는 다르다

<!-- footnote-right: [He, Thinking Machines](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) · [Wang](https://yichuan-w.github.io/asset/talks/rl-reinforce-to-score-centering.html#11) -->

강화학습에는 **두 엔진**이 쓰입니다. 학습자(TorchTitan, Megatron, FSDP)는 $\log p$를 다시 계산하고 샘플러(vLLM, SGLang)는 $\log q$를 전달합니다.

- **가중치와 토큰이 모두 같아도** $\log p$와 $\log q$가 다를 수 있습니다.
- **작은 오차가 중요한 이유**. 정책 그래디언트에 쓰이는 확률비 $p/q = \exp(\log p - \log q)$는 로그 확률 차이를 지수적으로 증폭합니다. 차이가 $0.1$이면 $p/q$가 $\sim 10\%$만큼 달라집니다. PPO 클리핑 폭($\pm 0.2$)의 절반입니다. MoE에서는 작은 로짓 차이로도 선택되는 전문가가 바뀝니다.

|||

**같은 가중치에서 확률이 달라지는 이유**

<div class="mismatch-stack">
<div class="mismatch-card">
<div class="mismatch-card-head"><span class="mismatch-num">3</span><strong>서로 다른 엔진</strong></div>
<p>학습자와 샘플러는 병렬 처리 방식, 정밀도, 페이지 단위 KV 캐시 구현이 다릅니다.</p>
</div>
<div class="mismatch-card">
<div class="mismatch-card-head"><span class="mismatch-num">2</span><strong>배치에 따라 달라지는 커널</strong></div>
<p>GPU 커널은 디코딩 배치와 학습용으로 묶은 배치의 형태에 따라 합산 순서를 정합니다.</p>
</div>
<div class="mismatch-card">
<div class="mismatch-card-head"><span class="mismatch-num">1</span><strong>결합법칙이 성립하지 않는 부동소수점 덧셈</strong></div>
<p>BF16과 FP16에서는 덧셈 순서가 결과에 영향을 줍니다. <code>(a + b) + c ≠ a + (b + c)</code></p>
</div>
<div class="mismatch-note">아래에서 위로 읽으세요. 각 단계의 차이가 다음 단계에 영향을 줍니다.</div>
</div>

---

## 학습과 추론의 불일치 정의

프롬프트 $x$와 접두 문맥 $a_{<t}$가 주어진 한 위치에서, 각 시스템은 다음 토큰 분포를 정의합니다.

$$
\begin{aligned}
p_v &= \pi_{\theta}^{\text{train}}(v \mid x, a_{<t}) && \text{학습자(현재 가중치, 학습 엔진)} \\
q_v &= \pi_{\tilde{\theta}}^{\text{infer}}(v \mid x, a_{<t}) && \text{샘플러(마지막으로 동기화한 가중치, 추론 엔진)}
\end{aligned}
$$

**학습과 추론의 불일치**(TIM)는 $q \neq p$일 때 생깁니다. 원인은 크게 두 가지입니다.

- **가중치 지연**. 마지막 동기화 이후 학습자의 가중치가 바뀌므로 $\tilde{\theta} \neq \theta$입니다.
- **수치 계산 차이**. 커널, 정밀도, 병렬 처리 방식이 다르면 계산 결과가 달라집니다. KV 캐시를 양자화해 접두 문맥의 키와 값을 더 적은 비트로 저장할 때도 차이가 생깁니다. 이 경우 $\tilde{\theta} = \theta$여도 $\pi^{\text{infer}} \neq \pi^{\text{train}}$입니다. [Yao 등](https://fengyao.notion.site/off-policy-rl)과 [@marek2026score]를 참고하세요.


---

## 학습과 추론이 어긋나면 학습이 붕괴할 수 있다

<!-- cite-right: marek2026score -->

<!-- img-align: center -->

![Qwen3-30B-A3B-Base를 수학 문제로 강화학습한 결과다. 오른쪽으로 갈수록 샘플러를 더 낮은 정밀도로 양자화했다. W/A는 가중치와 활성값, KV는 KV 캐시다. FP8 샘플러에서는 기본 정책 그래디언트(PG)가 안정적이다. KV 캐시를 FP4로 바꾸면 PG 학습이 200스텝 안에 붕괴한다. INT8 가중치와 INT4 KV 캐시에서는 점수 센터링(SC)이 정확도 30%, TIS가 12%, 나머지 방법은 5% 미만이다.](assets/score-centering-30b-quantization.png)

---

## MiniMax-M1의 학습 확률과 추론 확률 비교

<!-- cite-right: minimax2025minimax_m1 -->

<!-- img-align: center -->

![MiniMax-M1에서 같은 토큰에 부여한 학습 확률과 추론 확률을 보정 전후로 비교했다. 보정한 뒤에는 더 가까워졌지만 차이가 남아 있다.](assets/minimax-m1-logprob-mismatch.png)

---

## LM 헤드에 FP32 적용하기

<!-- cite-right: minimax2025minimax_m1 -->

<div style="display:flex;justify-content:center;align-items:center;margin-top:0.2em;">
<svg viewBox="0 0 1000 500" width="100%" style="max-width:980px;height:auto;font-family:Noto Sans KR,sans-serif;" role="img" aria-label="MiniMax-M1에서 선형 출력층의 정밀도를 BF16에서 FP32로 높인 구조">
  <defs>
    <marker id="mm-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
    </marker>
    <marker id="mm-arr-coral" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#e8676a"/>
    </marker>
  </defs>

  <!-- Outer model container (Raschka style) -->
  <rect x="108" y="36" width="352" height="410" rx="26" fill="#eef0f4" stroke="#1e293b" stroke-width="2"/>
  <text x="284" y="22" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="17" font-weight="700" fill="#16213e">MiniMax-M1 (456B 중 45.9B 활성)</text>

  <!-- Top output arrow -->
  <line x1="284" y1="56" x2="284" y2="34" stroke="#1e293b" stroke-width="2" marker-end="url(#mm-arr)"/>

  <!-- LM Head (MODIFIED) -->
  <rect x="164" y="56" width="240" height="40" rx="10" fill="#fde8e8" stroke="#e8676a" stroke-width="3"/>
  <text x="284" y="81" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="15" font-weight="700" fill="#8f1d2c">선형 출력층(LM 헤드)</text>

  <!-- Arrow 최종 RMSNorm -> LM head -->
  <line x1="284" y1="116" x2="284" y2="101" stroke="#1e293b" stroke-width="2" marker-end="url(#mm-arr)"/>

  <!-- 최종 RMSNorm -->
  <rect x="196" y="116" width="176" height="30" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="284" y="136" text-anchor="middle" font-size="13" font-weight="500" fill="#1e293b">최종 RMSNorm</text>

  <!-- 80x Transformer Block (Raschka coral/rose block) -->
  <rect x="148" y="162" width="272" height="220" rx="20" fill="#f7d9dc" stroke="#1e293b" stroke-width="1.8"/>
  <text x="96" y="274" text-anchor="end" font-family="Noto Sans KR,sans-serif" font-size="20" font-weight="700" fill="#d64550">80 ×</text>
  <text x="96" y="293" text-anchor="end" font-size="11" fill="#6b7280">7:1 혼합</text>

  <!-- Arrow block top -> 최종 RMSNorm -->
  <line x1="284" y1="182" x2="284" y2="151" stroke="#1e293b" stroke-width="2" marker-end="url(#mm-arr)"/>

  <!-- Upper Residual (+) -->
  <circle cx="284" cy="184" r="10" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="284" y="189" text-anchor="middle" font-size="15" font-weight="700" fill="#1e293b">+</text>

  <!-- MoE block -->
  <line x1="284" y1="210" x2="284" y2="198" stroke="#1e293b" stroke-width="1.8" marker-end="url(#mm-arr)"/>
  <rect x="188" y="210" width="192" height="30" rx="8" fill="#e2e8f0" stroke="#1e293b" stroke-width="1.6"/>
  <text x="284" y="230" text-anchor="middle" font-size="12.5" font-weight="600" fill="#1e293b">MoE (전문가 32개 중 상위 2개)</text>

  <!-- RMSNorm 2 -->
  <line x1="284" y1="254" x2="284" y2="244" stroke="#1e293b" stroke-width="1.8" marker-end="url(#mm-arr)"/>
  <rect x="214" y="254" width="140" height="24" rx="7" fill="#ffffff" stroke="#1e293b" stroke-width="1.5"/>
  <text x="284" y="270" text-anchor="middle" font-size="11.5" fill="#1e293b">RMSNorm 2</text>

  <!-- Upper skip connection -->
  <path d="M 284 287 L 398 287 L 398 184 L 298 184" fill="none" stroke="#1e293b" stroke-width="1.6" marker-end="url(#mm-arr)"/>

  <!-- Lower Residual (+) -->
  <line x1="284" y1="289" x2="284" y2="282" stroke="#1e293b" stroke-width="1.8"/>
  <circle cx="284" cy="293" r="10" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="284" y="298" text-anchor="middle" font-size="15" font-weight="700" fill="#1e293b">+</text>

  <!-- Attention block -->
  <line x1="284" y1="315" x2="284" y2="307" stroke="#1e293b" stroke-width="1.8" marker-end="url(#mm-arr)"/>
  <rect x="176" y="315" width="216" height="28" rx="8" fill="#475569" stroke="#1e293b" stroke-width="1.6"/>
  <text x="284" y="333" text-anchor="middle" font-size="12" font-weight="600" fill="#ffffff">Lightning / Softmax Attention</text>

  <!-- RMSNorm 1 -->
  <line x1="284" y1="354" x2="284" y2="347" stroke="#1e293b" stroke-width="1.8" marker-end="url(#mm-arr)"/>
  <rect x="214" y="354" width="140" height="20" rx="6" fill="#ffffff" stroke="#1e293b" stroke-width="1.5"/>
  <text x="284" y="368" text-anchor="middle" font-size="11" fill="#1e293b">RMSNorm 1</text>

  <!-- Lower skip connection -->
  <path d="M 284 389 L 398 389 L 398 293 L 298 293" fill="none" stroke="#1e293b" stroke-width="1.6" marker-end="url(#mm-arr)"/>

  <!-- Token embedding -->
  <line x1="284" y1="396" x2="284" y2="378" stroke="#1e293b" stroke-width="2" marker-end="url(#mm-arr)"/>
  <rect x="184" y="396" width="200" height="32" rx="8" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
  <text x="284" y="417" text-anchor="middle" font-size="13" font-weight="500" fill="#1e293b">토큰 임베딩층</text>

  <!-- Input tokens -->
  <line x1="284" y1="464" x2="284" y2="433" stroke="#1e293b" stroke-width="2" marker-end="url(#mm-arr)"/>
  <rect x="214" y="464" width="140" height="28" rx="7" fill="#ffffff" stroke="#1e293b" stroke-width="1.6"/>
  <text x="284" y="482" text-anchor="middle" font-size="12.5" fill="#1e293b">토큰화한 텍스트</text>

  <!-- Pointer arrow from callout to LM head (flush at source, slight gap at target) -->
  <line x1="530" y1="76" x2="413" y2="76" stroke="#e8676a" stroke-width="3" marker-end="url(#mm-arr-coral)"/>

  <!-- Minimal callout card -->
  <rect x="530" y="36" width="430" height="186" rx="14" fill="#ffffff" stroke="#e8676a" stroke-width="2"/>
  <text x="556" y="72" font-family="Noto Sans KR,sans-serif" font-size="22" font-weight="700" fill="#8f1d2c">LM 헤드: BF16 → FP32</text>
  <text x="556" y="104" font-size="14.5" fill="#1e293b">20만 개 어휘로 투영하기 직전의</text>
  <text x="556" y="125" font-size="14.5" fill="#1e293b">활성값이 커서 엔진 간 BF16 반올림</text>
  <text x="556" y="146" font-size="14.5" fill="#1e293b">오차가 더 커졌습니다.</text>

  <!-- Compact metric pills inside card -->
  <rect x="556" y="166" width="198" height="32" rx="16" fill="#fde8e8" stroke="#e8676a" stroke-width="1.5"/>
  <text x="655" y="187" text-anchor="middle" font-family="Noto Sans KR,sans-serif" font-size="13.5" font-weight="700" fill="#8f1d2c">상관계수 0.987 → 0.997</text>

  <rect x="766" y="166" width="168" height="32" rx="16" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="850" y="187" text-anchor="middle" font-size="13" font-weight="600" fill="#334155">전체 80개 중 1개 층</text>

  <!-- Subtle note pointing to untouched backbone -->
  <line x1="530" y1="286" x2="430" y2="286" stroke="#94a3b8" stroke-width="1.8" stroke-dasharray="5,4"/>
  <text x="546" y="280" font-size="14" font-weight="600" fill="#475569">트랜스포머 80개 층은 BF16 유지</text>
  <text x="546" y="302" font-size="13" fill="#64748b">비용은 적게 들지만 작은 차이는 남습니다.</text>
</svg>
</div>

---

## 비동기 학습이 실제로 추정하는 값

목표로 하는 정책 그래디언트를 구하려면 학습자의 현재 분포에서 응답을 뽑아야 합니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim p_\theta}\left[ A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right]$$

<!-- step -->

실제로는 샘플러의 분포에서 응답을 뽑고 학습자의 매개변수에 대해 미분합니다.

$$\hat{g} = \mathbb{E}_{a \sim q}\left[ A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right]$$

$q \neq p$이면 두 값은 일반적으로 다릅니다. 토큰과 그 앞의 접두 문맥을 모두 목표 분포와 다른 분포에서 뽑기 때문입니다.

---

## 전통적인 보정 방법. 중요도 샘플링

$p$에서의 기댓값을 구하고 싶은데 $q$에서 뽑은 표본만 있다면 각 표본에 $p/q$를 곱합니다.

$$\mathbb{E}_{a \sim p}[f(a)] = \sum_a p(a)\,f(a) = \sum_a q(a)\,\frac{p(a)}{q(a)}\,f(a) = \mathbb{E}_{a \sim q}\!\left[\frac{p(a)}{q(a)}\,f(a)\right]$$

$p$가 선호하는 응답($p > q$)의 가중치는 높이고 $q$가 과도하게 뽑은 응답($p < q$)의 가중치는 낮춥니다. PPO와 GRPO의 $\pi_\theta/\pi_{\text{old}}$도 같은 원리입니다. $p > 0$인 모든 곳에서 $q > 0$이어야 합니다.

<!-- step -->

정책 그래디언트에 시퀀스 단위 확률비를 적용하면 **기댓값이** $\nabla_\theta J(\theta)$가 됩니다 [@marek2026score].

$$\begin{aligned}
\nabla_\theta J(\theta) &= \mathbb{E}_{a \sim q}\left[ w(a) \, A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right] \\
w(a) &= \frac{p_\theta(a \mid x)}{q(a \mid x)} = \prod_{t=1}^{T} \frac{p_\theta(a_t \mid x, a_{<t})}{q(a_t \mid x, a_{<t})}
\end{aligned}$$

---

## LLM에서 정확한 중요도 샘플링이 어려운 이유

기댓값이 정확해도 유한한 배치에서는 추정값이 크게 흔들릴 수 있습니다.

- **$q \neq p$이면 중요도 가중치에 분산이 생깁니다.** 평균은 $1$이지만 대부분의 가중치가 $1$보다 작고 일부는 $1$보다 훨씬 커질 수 있어 유효 배치 크기가 줄어듭니다.
- **분산은 시퀀스 길이 $T$에 따라 지수적으로 커집니다.** 토큰별 확률비 $T$개를 곱하면 토큰 하나의 불일치에서 생기는 분산 $\sigma^2$가 작아도 누적됩니다.

$$\mathbb{E}_q[w(a)^2] \approx (1 + \sigma^2)^T \qquad (\sigma^2 = 0.005 \;\Rightarrow\; T=100\colon 1.65,\;\; T=4{,}000\colon 4.6 \times 10^8)$$

$\mathbb{E}_q[\log w(a)] = -D_{\text{KL}}(q \,\|\, p) \propto -T$이므로 대부분의 응답은 $w(a) \approx 0$이 되어 학습에 거의 기여하지 못합니다. 반면 드물게 나타나는 큰 가중치가 그래디언트를 급격히 키웁니다.

---

## 실전 기법. 토큰별 절단 중요도 샘플링(TIS)

2025년에는 긴 응답에서 분산을 제한하기 위해 **토큰별 TIS**를 널리 사용했습니다 [@ionides2008truncated].

1. **시퀀스 전체의 곱을 생략합니다.** 토큰마다 확률비 $w_t$로 가중치를 조정합니다. **GSPO**처럼 $w(a)^{1/T}$을 클리핑하기도 합니다.
2. **확률비의 상한을 $C$로 둡니다.** 드문 토큰($q \ll p$)이 그래디언트를 지나치게 키우는 일을 막습니다.

$$w_t = \frac{p_\theta(a_t \mid x, a_{<t})}{q(a_t \mid x, a_{<t})}, \qquad \tilde{w}_t = \min(w_t, C)$$

<!-- step -->

**TIS만으로 해결하기 어려운 문제**

- $w(a) \to w_t$로 바꾸면 **앞서 생성한 토큰** $a_{<t}$가 $p_\theta$에서 나올 확률을 무시합니다. 결국 $q$가 선택한 추론 경로에서 $p_\theta$를 업데이트합니다.
- 클리핑에는 **분산과 편향 사이의 절충**이 따릅니다. $C$를 낮추면(예를 들어 $C = 2$) 학습이 안정되지만 $p > Cq$인 토큰의 가중치가 작아져 편향이 남습니다. 불일치가 크면 여전히 학습이 붕괴할 수 있습니다.

---

## 코드로 보는 절단 중요도 샘플링

실제 LLM 강화학습 시스템은 TIS를 정책 그래디언트 손실의 토큰별 보정 가중치로 사용합니다.

```python
# 텐서 크기 (B*G, L)
C = 2.0  # TIS 상한

logratio = learner_logprobs - sampler_logprobs
logratio = logratio.clamp(-10.0, 10.0)              # 수치 안정성 확보
tis_weight = torch.exp(logratio).clamp(max=C)        # 상한만 적용

# 토큰별 정책 그래디언트 손실에 고정된 보정 가중치 적용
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

## 아직 풀지 못한 문제

지금까지는 불일치를 줄이거나 그래디언트의 크기를 제한했습니다. 두 접근 모두 한계가 있습니다.

- **시스템 개선**(FP32 LM 헤드, 라우팅 재현, 커널 통일)은 수치 오차를 줄입니다. 비동기 실행에 따른 가중치 지연, 양자화, 엔진 간 차이는 남습니다.
- **중요도 샘플링**(TIS, MIS, GSPO)은 확률비를 자르거나 일부 생략해 분산을 억제합니다. 남은 편향 때문에 학습이 무너질 수 있습니다.

이제 비동기 환경에서 정책 그래디언트 손실 자체가 어떻게 달라지는지 살펴봅니다.

---

<!-- valign: center -->
## 이 사례를 선택한 이유
강화학습 입문 과정에서 배운 정책 그래디언트의 수학적 원리를 학습과 추론에 서로 다른 프레임워크를 쓰는 비동기 환경에 적용해 볼 수 있습니다.

---

## 복습. 토큰별 점수로 정책 그래디언트 구하기

응답마다 토큰별 점수를 더하고 이점을 곱한 뒤 기댓값을 구하면 정책 그래디언트를 얻습니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim p_\theta}\left[ A \sum_{t=1}^{T} \nabla_\theta \log p_\theta(a_t \mid x, a_{<t}) \right]$$

<!-- step -->

각 항 $\boldsymbol{\xi}_v = \nabla_\theta \log p_\theta(v \mid x, a_{<t})$를 해당 토큰의 [**점수**](https://en.wikipedia.org/wiki/Informant_function)라고 부릅니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{a \sim p_\theta}\left[ A \sum_{t=1}^{T} \boldsymbol{\xi}_{a_t} \right]$$

---

## 온-정책에서는 점수의 평균이 0이다

<!-- cite-right: williams1992simple -->

한 위치에서 학습자 분포를 따라 토큰을 뽑을 때 점수의 기댓값을 구해 봅시다.

$$\mathbb{E}_{v \sim p}[\boldsymbol{\xi}_v] = \sum_{v \in \mathcal{V}} p_v \, \nabla_\theta \log p_v$$

<div class="shorthand-note">

$p_v = p_\theta(v \mid x, a_{\lt t})$는 해당 위치에서 학습자가 토큰 $v$에 부여한 확률입니다. 간단히 쓰기 위해 $\theta$를 생략합니다. $\mathcal{V}$는 어휘 집합입니다.

</div>

<!-- step -->

로그 미분 항등식 $p_v \nabla_\theta \log p_v = \nabla_\theta p_v$를 적용합니다.

$$= \sum_{v \in \mathcal{V}} \nabla_\theta p_v$$

<!-- step -->

그래디언트를 합 밖으로 꺼냅니다. 확률의 합은 1입니다.

$$= \nabla_\theta \sum_{v \in \mathcal{V}} p_v = \nabla_\theta 1 = \mathbf{0}$$

<!-- step -->

따라서 $\mathbb{E}[b(x) \, \boldsymbol{\xi}_{a_t}] = b(x) \cdot \mathbf{0}$입니다. **점수를 계산하는 분포와 기댓값을 구하는 분포가 같으면** 보상에서 기준선을 빼도 정책 그래디언트의 기댓값은 그대로입니다.

---

## 오프-정책에서 점수의 평균이 0에서 벗어난다

이제 토큰은 $q$에서 뽑되, 점수는 여전히 $p$로 계산합니다. 샘플러 분포에서 점수의 기댓값을 정의합니다.

$$\bar{\boldsymbol{\xi}} = \mathbb{E}_{v \sim q}[\boldsymbol{\xi}_v] = \sum_{v \in \mathcal{V}} q_v \, \boldsymbol{\xi}_v$$

<div class="shorthand-note">

샘플러의 확률은 $q_v = q(v \mid x, a_{\lt t})$, 학습자의 확률은 $p_v = p_\theta(v \mid x, a_{\lt t})$로 줄여 씁니다. 점수 $\boldsymbol{\xi}_v(\theta) = \nabla_\theta \log p_v$는 항상 학습자를 통해 미분합니다.

</div>

<!-- step -->

앞서 사용한 로그 미분 항등식을 다시 적용합니다.

$$\bar{\boldsymbol{\xi}} = \sum_{v \in \mathcal{V}} q_v \, \nabla_\theta \log p_v = \sum_{v \in \mathcal{V}} \frac{q_v}{p_v} \, \nabla_\theta p_v$$

<!-- step -->

가중치가 $1$에서 $q_v / p_v$로 바뀌어 합을 $\nabla_\theta 1 = \mathbf{0}$으로 정리할 수 없습니다. $q = p$이면 점수의 기댓값은 0이지만 일반적으로는 그렇지 않습니다.

---

## 토큰 하나의 그래디언트 계산

그래디언트 추정식에서 토큰에 대한 합을 기댓값 밖으로 옮깁니다.

$$\hat{g} = \mathbb{E}_{a \sim q}\left[ \sum_{t} A \, \boldsymbol{\xi}_{a_t} \right] = \sum_{t} \mathbb{E}_{a \sim q}\left[ A \, \boldsymbol{\xi}_{a_t} \right]$$

<!-- step -->

토큰을 하나씩 생성하므로 기댓값을 두 단계로 나눠 계산할 수 있습니다. 먼저 접두 문맥을 고정한 채 남은 토큰에 대해 평균을 구한 뒤, 가능한 접두 문맥 전체에 대해 다시 평균을 구합니다.

$$\hat{g} = \sum_{t} \mathbb{E}_{a_{<t} \sim q}\Big[ \mathbb{E}_{a_{\geq t} \sim q}\big[ A \, \boldsymbol{\xi}_{a_t} \big] \Big]$$

<!-- step -->

이제 접두 문맥을 고정하고 안쪽 기댓값을 봅시다. 토큰 $a_t$와 이점 $A$는 여전히 확률 변수입니다. 다음과 같이 줄여 씁니다.

$$\mathbb{E}_q\big[A \, \boldsymbol{\xi}_{a_t}\big] = \mathbb{E}_{a_{\geq t} \sim q(\cdot \mid x, a_{<t})}\big[A \, \boldsymbol{\xi}_{a_t}\big]$$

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
\mathbb{E}_q[A \, \boldsymbol{\xi}_{a_t}] = \mathbb{E}_q[A] \, \mathbb{E}_q[\boldsymbol{\xi}_{a_t}] + \text{Cov}_q(A, \boldsymbol{\xi}_{a_t}) = \underbrace{\mathbb{E}_q[A] \, \bar{\boldsymbol{\xi}}}_{\text{드리프트}} + \underbrace{\text{Cov}_q(A, \boldsymbol{\xi}_{a_t})}_{\text{학습 신호}}
$$

<!-- step -->

공분산은 토큰 선택과 결과 사이의 관계를 나타냅니다. 드리프트는 개별 토큰의 성과와 무관하며 이점의 평균에 따라 달라집니다.

---

## 드리프트가 학습에 미치는 영향

<!-- cite-right: marek2026score -->

접두 문맥이 같으면 드리프트 $\mathbb{E}_q[A] \, \bar{\boldsymbol{\xi}}$는 어떤 토큰을 뽑든 가중치를 같은 방향으로 움직입니다.

이 항은 학습자의 가중치를 오래됐거나 양자화된 샘플러 쪽으로 끌어당길 수 있습니다. 그 영향이 누적되면 학습이 불안정해집니다.

---

## 점수 센터링. 점수에서 기준선 빼기

보상에서 기준선을 빼듯이, 점수 센터링에서는 각 토큰의 점수에서 샘플러 분포로 구한 평균 점수를 뺍니다.

$$\tilde{\boldsymbol{\xi}}_{a_t} = \boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}}$$

<div class="shorthand-note">

토큰 $v$의 점수 $\boldsymbol{\xi}_v = \nabla_\theta \log p_\theta(v \mid x, a_{\lt t})$는 학습자가 그 토큰에 부여한 로그 확률의 그래디언트입니다.

</div>

<!-- step -->

$\bar{\boldsymbol{\xi}}$는 접두 문맥을 고정한 채 어휘 전체의 점수를 샘플러의 확률로 가중 평균한 값입니다. 어떤 토큰을 뽑아도 이 값은 같습니다.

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

마지막에는 상수를 빼도 공분산이 같다는 성질 $\text{Cov}(X, Y - c) = \text{Cov}(X, Y)$를 사용합니다.

---

## 점수 센터링을 손실 함수로 표현하기

기본 정책 그래디언트는 샘플링한 토큰의 점수를 사용합니다. 점수 센터링은 위치마다 어휘 전체에서 샘플러 확률로 가중한 평균 점수를 뺍니다.

$$\hat{g}_{\text{centered}} = \mathbb{E}_{a \sim q}\left[ A \sum_{t=1}^{T} \Big( \underbrace{\boldsymbol{\xi}_{a_t}}_{\text{뽑은 토큰}} - \underbrace{\sum_{v \in \mathcal{V}} q_v \, \boldsymbol{\xi}_v}_{\bar{\boldsymbol{\xi}}\text{, 전체 어휘}} \Big) \right]$$

<div class="shorthand-note">

앞서 구한 오프-정책 그래디언트 추정값은 $\hat{g} = \mathbb{E}_{a \sim q}\big[A \sum_{t=1}^{T} \boldsymbol{\xi}_{a_t}\big]$이고, 점수는 $\boldsymbol{\xi}_v = \nabla_\theta \log p_v$입니다.

</div>

$q$를 상수로 두고 그래디언트 전파를 막으면 각 위치의 손실에 항 하나를 더해 이 그래디언트를 얻을 수 있습니다.

$$\ell_t = -A \Big( \log p_{a_t} - \sum_{v \in \mathcal{V}} q_v \log p_v \Big)$$

<div class="shorthand-note">

일반적인 토큰별 정책 그래디언트 손실은 $\ell_t^{\text{PG}} = -A \log p_{a_t}$입니다.

</div>

추가한 항은 학습자를 샘플러 $q$ 쪽으로 끌어당기던 암묵적인 교차 엔트로피 효과를 상쇄합니다.

---

<!-- class: content-tight -->
## 실전에서 점수 센터링 계산하기

어휘 15만 2천 개의 확률 $q$를 FP32로 전송하면 32K 토큰짜리 롤아웃 1,024개에 필요한 데이터는 $\approx$ 20TB입니다.

$\bar{\boldsymbol{\xi}} = \sum_{v \in \mathcal{V}} q_v \, \boldsymbol{\xi}_v$를 근사하는 방법은 두 가지입니다.

- **확률이 높은 토큰 $k$개 이용**($k = 128$, Marek과 Ryabinin). 샘플러의 상위 $k$개 토큰 집합 $H$의 ID와 확률을 기록합니다. 나머지 분포의 크기를 조정해 $H$에 반영합니다. 분산은 늘지 않고 꼬리 편향은 작습니다. 추가 비용은 $<1\%$입니다.

$$\bar{\boldsymbol{\xi}} \approx \sum_{v \in H} (q_v - \rho \, p_v) \, \boldsymbol{\xi}_v, \qquad \rho = \frac{1 - \sum_{v \in H} q_v}{1 - \sum_{v \in H} p_v}$$

- **토큰 표본을 이용한 몬테카를로 추정**($K = 8$, Tinker). $v_1, \dots, v_K \sim q$를 뽑습니다. **불편 추정량**이라 평균 드리프트가 0이고, 부동소수점 확률값 대신 토큰 ID $K$개만 보냅니다. 분산의 상대 증가율은 $+1/K$이며 $K = 8$이면 $+12.5\%$입니다.

$$\bar{\boldsymbol{\xi}} \approx \frac{1}{K} \sum_{j=1}^{K} \boldsymbol{\xi}_{v_j}$$

---

## 점수 센터링은 중요도 샘플링과 함께 쓸 수 있다

<!-- cite-right: marek2026score -->

- **점수 센터링**은 학습 신호 없이 정책을 샘플러 쪽으로 끌어당기는 드리프트를 제거합니다.
- 학습 신호는 여전히 샘플러 분포의 $\text{Cov}_q(A, \boldsymbol{\xi}_{a_t})$입니다. 따라서 오프-정책 설정 자체는 유지됩니다.
- **중요도 샘플링**(예를 들어 TIS)은 학습 신호를 학습자 쪽으로 되돌립니다. 다만 클리핑된 토큰($p > Cq$)에서 일반 정책 그래디언트의 $\bar{\boldsymbol{\xi}}$와 다른 드리프트가 생깁니다.
- 두 기법을 함께 쓸 때는 **먼저 가중치를 곱하고 나서 중심을 맞춰야** 합니다($\tilde{w}_{a_t} \boldsymbol{\xi}_{a_t} - \mathbb{E}_{v \sim q}[\tilde{w}_v \boldsymbol{\xi}_v]$). 점수 센터링(SC) 뒤에 TIS를 그대로 적용하면 드리프트가 남습니다.

---

<!-- class: diagram-xs -->
## 점수 센터링의 효과. 양자화와 가중치 지연 비교

<!-- cite-right: marek2026score -->

- **양자화**. 샘플러는 학습자와 같은 가중치를 낮은 정밀도로 사용합니다. 점수 센터링으로 그래디언트의 불일치를 보정합니다.
- **가중치 지연**. 학습자가 샘플러와 달라질 때는 점수 센터링과 중요도 샘플링을 함께 적용합니다. 한 배치에서 그래디언트 스텝을 여러 번 수행해도 같은 종류의 지연이 생깁니다.

<!-- img-align: center -->

![Countdown에서 Qwen3-0.6B를 비교했다. 왼쪽은 INT8 샘플러를, 오른쪽은 64스텝마다 갱신하는 샘플러를 사용했다.](assets/score-centering-quant-stale.png)

---


## 알고리즘마다 로그 확률비를 어떻게 제한할까?

<!-- cite-right: marek2026score -->

<!-- img-align: center -->

![중요도 샘플링 보정 비교표. 토큰 또는 시퀀스별 비율, 클리핑 범위, 범위 밖 처리, 보정하는 이점의 부호를 보여 준다.](assets/score-centering-is-methods-table.png)

---

<!-- class: content-tight -->
## 점수 센터링의 최적화 대상과 중요도 샘플링의 적용 순서

<!-- footnote-right: [Dai, STACX Lab](https://stacx-lab.github.io/blog/score-centering/) -->

접두 문맥을 고정합니다. 학습자의 로짓은 $z$, 분포는 $p = \text{softmax}(z)$이고 샘플러의 분포는 $q$입니다. $e_v$를 토큰 $v$의 **원-핫 벡터**라고 하면 로짓 공간의 점수는 $\nabla_z \log p_{a_t} = e_{a_t} - p$입니다. 평균 점수는 $\bar{\boldsymbol{\xi}}_z = \mathbb{E}_{v \sim q}[e_v - p] = q - p$이므로 이를 빼면 $p$가 완전히 상쇄됩니다.

$$(e_{a_t} - p) - (q - p) = e_{a_t} - q$$

<div class="shorthand-note">

소프트맥스 항등식 $\log p_{a_t} = z_{a_t} - \log \sum_u e^{z_u} \;\Rightarrow\; \nabla_z \log p_{a_t} = e_{a_t} - p$에서 얻은 값은 교차 엔트로피 그래디언트에 음수를 곱한 값입니다.

</div>

<div class="mdp-table">

| 방법 | 로짓 그래디언트의 기댓값 | 상수 보상($A = 1$) | 효과 |
|---|---|---|---|
| 오프-정책 PG | $\mathbb{E}_q[A\,(e_{a_t} - p)]$ | $q - p \neq 0$ | $q$ 쪽으로 이동 |
| 점수 센터링($-\bar{\boldsymbol{\xi}}$) | $\mathbb{E}_q[A\,(e_{a_t} - q)]$ | $\mathbf{0}$ | 샘플러 $q$ 기준으로 유효하나 편향 존재 |
| SC 후 IS($\times\, p/q$) | $\mathbb{E}_p[A\,(e_{a_t} - q)]$ | $p - q \neq 0$ | 반대 방향의 드리프트 발생 |
| 온-정책 목표 | $\mathbb{E}_p[A\,(e_{a_t} - p)]$ | $\mathbf{0}$ | $p$ 기준으로 유효하고 편향 없음 |

</div>

**점수 센터링만 쓰면(2행) 유효하지만 편향은 남습니다 [@dai2026score].** 4행은 편향도 없습니다. SC는 출력 로짓 그래디언트에서 분포를 $p \to q$로 바꿔 모든 층에 역전파하므로 보상이 일정하면($A = 1$) 평균 그래디언트가 $\mathbf{0}$이 됩니다. 3행처럼 SC 뒤에 IS를 적용하면 이 상쇄 효과가 사라집니다.

---

<!-- columns: 40/60 -->
<!-- class: fig-right -->

## Sampler Replay로 실제 추론에 쓰는 샘플러 학습하기

<!-- cite-right: aghajohari2026sampler -->

<div class="col-text-sm">

- **관점 전환**. 실제 서비스에서 쓰는 모델은 **샘플러** $q$입니다. 학습자 $p_\theta$를 대리 모델로 삼아 샘플러를 통해 미분합니다.
- **재현 범위 확대**. SC는 로짓을 재현해 **출력 로짓 그래디언트**만 보정합니다. **Sampler Replay**는 **모든 층의 활성값**을 재현해 샘플러의 내부 상태를 통해 미분합니다. SC와 라우팅 재현을 일반화한 만큼 비용도 큽니다.
- **활성값 신뢰도 가중(ATW)**. SC나 재현 기법과 충돌하는 TIS 대신 샘플러와 학습자의 활성값 차이가 큰 토큰의 가중치를 낮춥니다.

</div>

|||

<div class="fig">
<img src="assets/sampler-replay-fig1.png" alt="직선 통과 추정기(STE)로 샘플러의 은닉 상태와 로짓을 학습자에 재현하는 구조. Qwen3-4B의 Sokoban과 DAPO 검증 곡선에서 Sampler Replay와 ATW의 조합이 SC 단독 및 SC와 TIS의 조합보다 우수하다.">
<p class="fig-caption">Sampler Replay 구조와 양자화한 모델의 RLVR 벤치마크(<a href="https://arxiv.org/abs/2611.41862">arXiv:2611.41862</a>)</p>
</div>

---

<!-- layout: section-break -->

## 산업계의 점수 센터링 사례

---

## StableReinforce와 산업계의 점수 센터링

여러 연구소가 GRPO 대신 Tinker가 도입한 [**StableReinforce**](https://tinker-docs.thinkingmachines.ai/tinker/losses/stable-reinforce/)나 이와 비슷한 손실 함수를 사용한다고 알려져 있습니다.

<div class="tinker-layout">
<img src="assets/tinker-stablereinforce-docs.png" alt="Tinker의 StableReinforce 안내문. record_stability_info=True를 사용한 비동기 오프-정책 강화학습과 저정밀 연산에서의 안정성을 설명한다.">
<div class="tinker-tldr">
<div class="tinker-tldr-title">Tinker란?</div>
<p><strong>Thinking Machines</strong>가 제공하는 사후 학습 API입니다(<code>sample</code>, <code>forward_backward</code>, <code>optim_step</code>).</p>
<p>가중치가 공개된 모델에 <strong>LoRA</strong> 어댑터를 붙여 분산 강화학습과 지도 미세조정을 실행합니다. Python으로 학습 루프를 작성하고 <code>stable_reinforce</code> 같은 손실 함수를 고른 뒤 어댑터 가중치를 내려받을 수 있습니다.</p>
</div>
</div>

StableReinforce가 점수 센터링을 쓰는지 알아낼 수 있을까요?

---

## Tinker에서 랭크 1 LoRA로 로짓 그래디언트 구하기

- **LoRA**는 기본 가중치 행렬 $W_0$를 고정하고 작은 저랭크 행렬만 학습합니다. 업데이트한 가중치는 $W' = W_0 + B A$입니다($B \in \mathbb{R}^{d_{\text{out}} \times r}$, $A \in \mathbb{R}^{r \times d_{\text{in}}}$).
- **Tinker가 LoRA를 쓰는 이유**. 하나의 기본 모델을 공유해 여러 강화학습 작업을 동시에 실행할 수 있습니다. 한 스텝만 학습한 뒤에도 작은 어댑터 가중치를 내려받을 수 있습니다.

<!-- step -->

- **LM 헤드에 랭크 1($r = 1$) 적용하기**. 로짓은 $z = (W_0 + b\,a^\top)\,h$이고 $b \in \mathbb{R}^{|\mathcal{V}|}$이며 $a^\top h$는 스칼라입니다. 연쇄 법칙을 적용하면 다음과 같습니다.

$$\nabla_b \mathcal{L} = (a^\top h)\,\nabla_z \mathcal{L}$$

한 스텝 뒤 $b$를 내려받으면 상수 배율을 제외하고 전체 어휘에 대한 **로짓 그래디언트** 벡터를 얻습니다.

---

## 그래디언트로 손실 함수 역추적하기

<!-- footnote-right: [Marek의 분석 글](https://x.com/mrtnm/status/2114145574987702525) -->

<!-- columns: 55/45 -->

Tinker는 손실 함수와 ‘안정성 정보’의 내용을 공개하지 않습니다. 업데이트를 한 번 수행한 뒤 가중치를 내려받을 수는 있습니다.

**1단계. 원래 그래디언트 복원.** Tinker에 SGD가 없으므로 Adam에서 $\epsilon = 10{,}000$을 설정합니다. 이렇게 하면 분모에서 2차 모멘트의 영향이 작아져 가중치 변화량이 그래디언트에 거의 비례합니다.

$$\Delta w \approx -\frac{\text{lr} \cdot g}{\epsilon}$$

**2단계. 로짓 공간에서 읽기.** Qwen3.5-4B의 출력층(언임베딩 층)에 랭크 1 LoRA 어댑터를 학습합니다. $B$에 대한 그래디언트는 로짓에 대한 그래디언트의 상수배입니다.

|||

![언임베딩 행렬에 랭크 1 LoRA 어댑터를 추가하면 B의 그래디언트가 로짓 그래디언트에 비례한다. Marek의 게시글에서 발췌.](assets/marek-thread-lora.png)

---

## Tinker에서 로짓과 그래디언트 비교

<!-- footnote-right: [Marek의 분석 글](https://x.com/mrtnm/status/2114145574987702525) -->

<!-- columns: 32/68 -->

토큰 하나로 업데이트했을 때 결과는 다음과 같습니다.

- **REINFORCE**에서는 로짓 248,077개 전체의 그래디언트가 0이 아닙니다.
- **StableReinforce**에서는 로짓 8개만 움직입니다.

막대 높이는 $1/8$의 배수입니다. 세 번째 행에서 REINFORCE에 점수 센터링을 적용하면 두 번째 행의 StableReinforce와 정확히 일치합니다.

|||

![토큰 하나로 업데이트할 때 손실 함수에 따라 달라지는 로짓 그래디언트](assets/marek-thread-logit-gradients.jpeg)

---

## Tinker의 토큰 표본 기반 점수 센터링 근사(59번 슬라이드 참고)

<!-- class: content-tight -->

<!-- footnote-right: [Marek의 분석 글](https://x.com/mrtnm/status/2114145574987702525) -->

로짓 공간에서 토큰 $v$의 점수는 $\boldsymbol{\xi}_v = \nabla_z \log p_v = e_v - p$입니다.

표본 8개 $v_1, \dots, v_8 \sim q$로 $\bar{\boldsymbol{\xi}}$를 추정합니다.

$$\bar{\boldsymbol{\xi}} \approx \frac{1}{8} \sum_{i=1}^{8} \boldsymbol{\xi}_{v_i} = \frac{1}{8} \sum_{i=1}^{8} (e_{v_i} - p) = \frac{1}{8} \sum_{i=1}^{8} e_{v_i} - p$$

이를 $\boldsymbol{\xi}_{a_t}$에서 빼면 모든 성분에 들어 있던 $-p$가 상쇄됩니다.

$$\boldsymbol{\xi}_{a_t} - \bar{\boldsymbol{\xi}} \approx (e_{a_t} - p) - \left( \frac{1}{8} \sum_{i=1}^{8} e_{v_i} - p \right) = e_{a_t} - \frac{1}{8} \sum_{i=1}^{8} e_{v_i}$$

손실로 바꾸기 위해 부호를 뒤집으면 $a_t$에는 $-1$, 뽑은 표본마다 $+1/8$가 더해집니다. 그림과 같은 결과입니다.

---

## 그래디언트가 일치한다

<!-- footnote-right: [Marek의 분석 글](https://x.com/mrtnm/status/2114145574987702525) -->

Tinker에서 REINFORCE에 토큰 표본 8개로 근사한 점수 센터링을 적용했습니다. 이렇게 구현한 손실 함수와 StableReinforce의 그래디언트는 모든 층에서 수치 오차 범위 안에 일치했습니다.

<!-- img-align: center -->

![StableReinforce와 점수 센터링을 적용한 REINFORCE의 그래디언트 차이는 모든 층에서 0이다.](assets/marek-thread-gradient-match.png)

---

<!-- columns: 42/58 -->
<!-- valign: center -->
<!-- class: fig-right -->
## 최근 모델의 점수 센터링 적용 사례

<!-- footnote-right: [Ricursive Intelligence](https://www.ricursive.com/ripple) -->

Ricursive는 Olmo 3 인프라를 활용해 매개변수 650억 개의 Ripple-65B Preview를 개발하고 가중치를 공개했습니다. 사후 학습 과정에서 점수 센터링을 사용했다고 설명합니다.

> "여러 단계에 걸쳐 과제를 수행하는 고품질 합성 환경에서 절단 중요도 샘플링, 점수 센터링, 응답 길이에 비례하는 페널티를 함께 사용했습니다."

|||

![TIS와 점수 센터링으로 140만 회 롤아웃한 Ripple-65B Preview가 Terminal-Bench 2.1에서 Pass@1 80.5%를 달성했다.](assets/ripple-65b-rl-curve.png)

---

<!-- layout: section-break -->
## 마무리

---

## 핵심 정리

산업계에서 강화학습의 난점은 주로 시스템 구현에 있습니다.

언어 모델에 쓰이는 강화학습은 초기 심층 강화학습 알고리즘에서 크게 달라지지 않았습니다.

DeepSeek R1과 GRPO가 등장한 이후에도 알고리즘 자체에는 큰 변화가 없었습니다.

현업에서는 새로운 기법을 고안하기보다 연산 자원을 더 투입해 성능을 높이는 경우가 많습니다.

---

<!-- columns: 38/62 -->
<!-- valign: center -->
## 감사합니다

이 주제를 더 깊이 다루는 자료입니다.

- **슬라이드** [한국어 강의 자료](https://9bow.github.io/rlhf-book-ko/teach/rl-systems-2026/)
- **강좌.** 정규 강의 14개와 질의응답, 초청 강의가 있습니다. [RLHF Book 강좌](https://9bow.github.io/rlhf-book-ko/course.html)
- **책.** [RLHF Book 웹판](https://9bow.github.io/rlhf-book-ko/), [Manning 인쇄판](https://www.manning.com/books/reinforcement-learning-from-human-feedback)
- **뉴스레터.** [Interconnects](https://www.interconnects.ai/)

nathan@natolambert.com

|||

![RLHF Book의 사후 학습 강좌 영상 썸네일.](assets/post-training-course-thumbnails.jpeg)
