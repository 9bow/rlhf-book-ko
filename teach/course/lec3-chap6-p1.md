---
lang: ko
title: "강의 3. 강화학습의 동기와 수학"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 3"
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

# 강의 3. 강화학습의 동기와 수학

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(6장 1부)</p>

---

<!-- rows: 50/50 -->
## 강의 3: 강화학습 (주로 수학)

<!-- row-columns: 32/36/32 -->

```box
title: "요약"
tone: muted
compact: true
content: |
  1. 서론
  2. 관련 연구 개요
  3. 학습 개요
```

|||

```box
title: "핵심 학습 파이프라인"
tone: accent
compact: true
content: |
  4. 지시 미세조정
  5. 보상 모델
  6. **강화학습**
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

<!-- row-columns: 32/36/32 -->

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
  - [rlhfbook.com](https://rlhfbook.com)
  - [GitHub 저장소](https://github.com/natolambert/rlhf-book)
```

---

<!-- rows: 30/70 -->
## 파이프라인에서 현재 위치

지시 미세조정 및 보상 모델을 학습한 후, 강화학습 단계에서는 학습된 보상 신호에 대해 정책을 업데이트합니다.

시스템 다이어그램 관점에서 살펴봅니다.

===

![RLHF 학습 파이프라인 — RL 단계는 보상 모델 신호를 사용하여 정책을 최적화한다.](assets/rlhf-basic.png)

---

<!-- columns: 50/50 -->
## 파이프라인에서 현재 위치

지시 미세조정 및 보상 모델을 학습한 후, 강화학습 단계에서는 학습된 보상 신호에 대해 정책을 업데이트합니다.

RLHF 최적화 관점.

|||

![RLHF 학습 파이프라인 — RL 단계는 보상 모델 신호를 사용하여 정책을 최적화한다.](assets/rlhf-overview.png)

---

## 이 강의가 다루는 내용

이 강의는 언어 모델에 대한 **RL의 수학과 이론**을 다룬다. 다음 강의에서는 구현에 대해 다룬다.

```box
title: "강의 3 개요"
tone: accent
content: |
  1. **동기** — 왜 RL 학습이 중요한가
  2. **RL 기초 복기** — MDP, 리턴, 가치 함수, 정책 그래디언트 목적
  3. **정책 그래디언트 도출** — 로그 도함수 기법, 단계별로 설명
  4. **REINFORCE & RLOO** — 사후 학습과 롤아웃 기반의 가장 간단한 정책 그래디언트 알고리즘
  5. **PPO** — 신뢰 영역, 클리핑, GAE, 가치 함수
  6. **GRPO & 현대 변형** — GSPO, CISPO, 그리고 간단함의 추세
  7. **비교** — 장점, 단점, 질문
```

---

## RL의 덜 알려진 장점

강의 2에서 거부 샘플링을 다루고, 이후에는 직접 정렬 알고리즘(예: DPO)을 다루게 됩니다. 더 간단하지만 강화학습의 이점은 쉽게 측정하기 어려우므로 합니다.

RL 구현은 훨씬 복잡한 인프라를 요구하지만, 제공하는 그래디언트 업데이트는 "모델에 큰 도움을 준다"고 볼 수 있다. 이는 정량화하기 어렵지만,
- RL은 모델의 둔한 부분을 "수정"하여 출력의 탄력성과 형식화 수준을 향상시키고, vLLM과 같은 서빙 프레임워크와의 호환성을 높인다.
- RL은 좁은 프롬프트 분포에 기반하여 작동하며 일반적인 기능을 "압축"하지 않고, 특정 행동을 개선하기 위해 정밀하게 적용할 수 있다.

전반적으로 언어 모델에 대한 강화학습(RL) 손실은 견고하고 확장 가능하며, 효과적이고 유연하여 새로운 실험 분야를 열어냈다. 이 길을 걷게 된 초기 방법은 RLHF 작업이었다.


---

<!-- layout: section-break -->

## RL이 왜 중요한가

---

<!-- columns: 50/50 -->
## 스케일링된 RL 시대

<!-- cite-right: openai2024o1 -->

현재 강화학습은 가장 능력 있는 모델을 학습하는 데 **주요 역할을 수행**한다.

추론 모델(o1, DeepSeek R1 등)은 검증 가능한 보상에 기반해 정확한 알고리즘으로 학습된다.

- 학습 시간에 따른 컴퓨팅 스케일링을 강화학습을 통해 달성한다.
- 테스트 시간에 따른 컴퓨팅 스케일링은 확장된 추론을 통해 달성한다.
- RL은 "추가적인 장식"에서 핵심 기능 제공자로 전환됨

|||

![OpenAI o1: RL 학습의 계산 자원 확대는 추론 성능 향상에 기여](assets/o1-train-time.png)

---

<!-- columns: 50/50 -->
## RLVR: 동일한 알고리즘, 검증 가능한 보상

<!-- cite-right: lambert2024t -->

이 강의에서 다루는 RL 방법들은 **RLHF와 RLVR** 둘 다를 구동함

- **RLHF**: 보상 모델이 주관적 품질을 평가
- **RLVR**: 검증 함수가 정확성(수학, 코드)을 확인

같은 정책 그래디언트 알고리즘, 다른 보상 원천. 추론 학습 기술과 흥미로운 모델들은 이후 강의에서 깊이 다루게 됨

|||

![RLVR는 보상 모델 대신 검증 함수를 사용하지만, 강화학습 알고리즘은 동일함.](assets/rlvr-system.png)

---

<!-- layout: section-break -->

## 정책 그래디언트: 핵심 통찰

---

<!-- columns: 50/50 -->
## 복습: 전통적인 강화학습과 RLHF 비교

<!-- cite-right: christiano2017, ouyang2022training -->

<div class="text-sm">

**전통적 강화학습**: MDP에서 에이전트 $(\mathcal{S}, \mathcal{A}, P, r, \gamma)$
- 보상은 각 단계마다 환경에서 알려진 함수
- 누적 보상을 최적화: $J(\pi) = \mathbb{E}_{\tau \sim p_\pi}\!\left[\sum_{t} \gamma^t r(s_t, a_t)\right]$

**RLHF**: 데이터셋에서 프롬프트, 환경 없음
- 보상은 **학습**된 인간 선호도에서 유래
- **응답 수준** 보상, KL 제약으로 정규화
- $J(\pi) = \mathbb{E}\left[ r_\theta(x, y) \right] - \beta \, D_{\text{KL}}\!\left(\pi \| \pi_{\text{ref}}\right)$

</div>


|||

![](assets/rlhf.png)


---

<!-- columns: 50/50 -->
## 이 강의에서 사용하는 표기법

<div class="text-sm">

이 강의는 강화학습 문헌에서 사용하는 $(s, a)$ 표기법을 사용하며, $s$은 상태를, $a$은 행동을 나타낸다. 언어 모델 맥락에서는 보통 $(x, y)$을 사용하며, $x$은 프롬프트, $y$은 응답을 의미한다.

$(s, a)$ 기반 접근법은 더 일반적이다 — 이러한 알고리즘은 시간 단계마다 행동을 취하는 순차적 결정 문제를 위해 설계되었다. 그러나 많은 RLHF 구현에서는 전체 응답을 하나의 행동으로 간주하기 때문에 $(x, y)$ 표기법도 적절하다.

**표기법**: 단계별 보상은 $r_t$, 궤적의 리턴은 $R(\tau)$, 중요도 샘플링 비율은 $\rho_t$로 씁니다. 보상과 혼동하지 않도록 $\rho$은 비율에만 씁니다.

</div>


|||

![](assets/rlhf.png)


---

## 언어 모델을 에피소드형 MDP로 표현하기

| MDP 개념 | 언어 모델 |
|-------------|---------------|
| 상태 $s_t$ | 프롬프트 + 지금까지 생성된 토큰: $(x, y_{<t})$ |
| 행동 $a_t$ | 다음 토큰 $y_t$ |
| 전이 | 결정론적: 토큰을 시퀀스에 추가 |
| 정책 $\pi_\theta(a_t \mid s_t)$ | LM 다음 토큰 분포 |
| 에피소드 | 프롬프트 하나로 응답 하나 생성 |
| 종료 보상 | RM 스코어 또는 검증기 출력 |
| $\gamma$ | 보통 1.0 (할인 없음) |

이 MDP에 대한 두 가지 관점: **토큰 수준**(각 토큰이 별도의 행동으로 간주, PPO와 GAE에서 사용) vs. **서열 수준**(전체 응답이 하나의 행동으로 간주, REINFORCE/GRPO에서 사용)

---

## 무엇을 최적화하고 있는가?

현재 정책 하에서 보상의 평균을 최대화하는 정책 파라미터 $\theta$를 선택합니다.

$p_\theta(\tau)$는 현재 정책에 의해 유도되는 궤적 분포입니다.

$$J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)]$$

실제 적용에서는 이 기댓값을 샘플링된 롤아웃을 통해 추정합니다:

$$J(\theta) \approx \frac{1}{N}\sum_{i=1}^{N} R(\tau_i), \qquad \tau_i \sim p_\theta$$

이를 최적화하는 데 필요한 미분값, 즉 그래디언트를 구합니다.

---


## 정책 그래디언트의 작동 원리

더 나은 결과를 가져오는 행동은 더 높은 확률로 선택되도록 한다.

$$\Delta \theta \propto \Psi_t \, \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

<div class="text-sm">

이를 두 가지 질문을 동시에 해결하는 것으로 해석한다.

- $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ — **어떤 행동?**
- $\Psi_t$ — **어떻게 좋았는가?** 결과를 평가하는 스칼라 점수.

</div>

---

## 정책 그래디언트의 작동 원리

더 나은 결과를 가져오는 행동은 더 높은 확률로 선택되도록 한다.

$$\Delta \theta \propto \Psi_t \, \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

<div class="text-sm">

이를 두 가지 질문을 동시에 해결하는 것으로 해석한다.

- $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$ — **어떤 행동?** 상태 $s_t$에서 행동 $a_t$을 선택할 확률에 각 파라미터가 미치는 영향. 이는 결과를 원인 파라미터로 연결한다.
- $\Psi_t$ — **어떻게 좋았는가?** 결과를 평가하는 스칼라 점수. 양수는 좋음을, 음수는 나쁨을 나타내며, 크기의 크기는 정도를 말한다.

> 간단한 오해(예: 배치 크기 1인 경우의 직관): 그래디언트는 매 파라미터에 대해 하나의 항을 가진 벡터이다. 양수 항은 "이 파라미터를 증가시켰을 때 행동이 더 가능해졌다는 의미"이고, 음수 항은 그 반대다. 실제로는 많은 이러한 벡터를 평균화하여, 배치 내에서의 총 투표 결과가 남는다.

$\Psi_t > 0$는 $a_t$이 더 가능하도록 파라미터를 업데이트하고, $\Psi_t < 0$는 그 반대 방향으로 업데이트합니다.

이 장의 나머지는 지능적인 $\Psi_t$ 선택에 관한 것입니다. 다양한 선택지(전체 보상, 이점, TD 잔차)는 분산과 편향 사이의 균형을 조절하지만, 모두 동일한 업데이트에 통합됩니다.

</div>

---

## 정책 그래디언트 방정식

결과에 대한 미리보기입니다:

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

핵심 아이디어는 환경 내의 시도들을 샘플링하고 **그래디언트를 추정**하는 것입니다.

$\Psi_t$는 최적화 기저가 행동의 질을 알려주는 **학습 신호**입니다. $\Psi_t$의 선택은 알고리즘의 분산, 편향, 그리고 계산 비용을 결정합니다.


---

## 강화학습의 주요 변수

이 강의에서 나타나는 세 가지 양이 있습니다:

**가치 함수** $V(s)$: 상태 $s$에서의 예상 미래 보상

$$V(s) = \mathbb{E}\big[G_t \mid S_t = s\big] \quad \text{단, } G_t = \sum_{k=0}^{\infty} \gamma^k r_{t+k}$$

**행동-가치** $Q(s, a)$: 상태 $s$에서 행동 $a$을 취했을 때의 예상 보상

$$Q(s, a) = \mathbb{E}[G_t \mid S_t = s, A_t = a]$$

**이점** $A(s, a) = Q(s, a) - V(s)$: 행동 $a$이 평균보다 얼마나 더 좋은가? 양수 → 강화, 음수 → 억제, 0 → 업데이트 없음.

RLHF에서: 보통 $\gamma = 1$ (할인 없음)으로 선택함(최적화 단위는 전체 응답임)

---

## $\Psi_t$에 쓸 수 있는 값

<!-- cite-right: schulman2015high -->

$\Psi_t$에 대한 일반적인 선택지 (보상도 $\gamma$로 할인 가능)

| | $\Psi_t$ | 설명 | 분산 | 편향 |
|:-:|-----------|-------------|:--------:|:----:|
| 1. | $R(\tau) = \sum_{t=0}^{T} r_t$ | 전체 궤적 보상 | 가장 높음 | 없음 |
| 2. | $\sum_{t'=t}^{T} r_{t'}$ | $t$부터의 미래 누적 보상(리턴 $G_t$) | 높음 | 없음 |
| 3. | $G_t - b(s_t)$ | 기준선을 뺀 리턴 | 낮음 | 없음 |
| 4. | $Q^{\pi}(s_t, a_t)$ | 상태-행동 가치 함수 | 중간 | 조건에 따라 다름 |
| 5. | $A^{\pi}(s_t, a_t) = Q - V$ | 이점 함수 | $V$이 정확하면 낮음 | 없음 |
| 6. | $r_t + \gamma V(s_{t+1}) - V(s_t)$ | TD 잔차 | 낮음 | 일부 |

*기준선* $b(s_t)$은 분산을 줄이기 위해 보상 신호에서 빼는 값입니다. 그래디언트의 기댓값은 그대로라는 점을 아래에서 보이겠습니다.

---


<!-- layout: section-break -->

## 정책 그래디언트 유도

---

## 설정: 기댓값의 미분

이상적으로는 $\nabla_\theta J(\theta)$을 원하지만, 이를 수행할 수 없다(상태 샘플링 분포 자체는 $\theta$에 의존한다).

적분 형태로 표현하면, 목적 함수는:

$$J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)] = \int_\tau p_\theta(\tau) R(\tau) \, d\tau$$

---

## 설정: 기댓값의 미분

이상적으로는 $\nabla_\theta J(\theta)$을 원하지만, 이를 수행할 수 없다(상태 샘플링 분포 자체는 $\theta$에 의존한다).

적분 형태로 표현하면, 목적 함수는:

$$J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)] = \int_\tau p_\theta(\tau) R(\tau) \, d\tau$$

그래디언트를 직접 계산하는 방법:

$$\nabla_\theta J(\theta) = \int_\tau \nabla_\theta p_\theta(\tau) R(\tau) \, d\tau$$

$p_\theta(\tau)$에서는 궤적을 샘플링할 수 있지만 $\nabla_\theta p_\theta(\tau)$은 확률 분포가 아니므로 샘플링할 수 없습니다.

이 도출은 몇 가지 핵심 기법을 통해 이를 근사하거나 계산할 수 있게 한다.

---

## 궤적에서 그래디언트 계산하기

로그 도함수 식(이 부분에 대해 곧 더 자세히 설명)을 그래디언트에 대입하면:

$$
\begin{aligned}
\nabla_\theta J(\theta)
&= \int_\tau \nabla_\theta p_\theta(\tau) R(\tau) \, d\tau
&& \text{목적 함수 미분} \\
&= \int_\tau p_\theta(\tau) R(\tau) \nabla_\theta \log p_\theta(\tau) \, d\tau
&& \text{로그 미분 항등식(연쇄 법칙)} \\
&= \mathbb{E}_{\tau \sim p_\theta}\!\left[R(\tau) \nabla_\theta \log p_\theta(\tau)\right]
&& \text{기댓값 형태}
\end{aligned}
$$

이제 몰리카 셈플링을 통해 이를 추정할 수 있음!

---

## 궤적에서 그래디언트 계산하기

가장 눈에 띄는 단계는 중간 줄:

$$
\begin{aligned}
\nabla_\theta \log p_\theta(\tau)
&= \frac{\nabla_\theta p_\theta(\tau)}{p_\theta(\tau)} \\
\Rightarrow \quad
\nabla_\theta p_\theta(\tau)
&= p_\theta(\tau) \nabla_\theta \log p_\theta(\tau)
\end{aligned}
$$

이것이 **로그 도함수 식**이며, $\log$의 연쇄 법칙에서 도출됨.

확률의 그래디언트를 로그 확률에 대한 것으로 표현함으로써 더 쉽게 다룰 수 있음.

---

## 궤적에서 그래디언트 계산하기

$p_\theta(\tau)$ 항은 어디로 갔나?

기대식 내부에 **샘플링 분포**가 됨:

$$\int p_\theta(\tau) f(\tau)\, d\tau = \mathbb{E}_{\tau \sim p_\theta}[f(\tau)]$$

그리고 몬테카를로는 정책에서 궤적을 샘플하여 그 기대식을 추정함:

$$\mathbb{E}_{\tau \sim p_\theta}[f(\tau)] \approx \frac{1}{N}\sum_{i=1}^{N} f(\tau_i), \qquad \tau_i \sim p_\theta$$

코드에서 명시적인 $p_\theta(\tau_i)$ 항은 없음: **더 가능성이 높은 궤적은 이미 샘플된 배치에서 더 자주 나타남**.

요약하면, 롤아웃 생성이 샘플링을 담당하고, 손실 코드가 $R(\tau_i)\,\nabla_\theta \log p_\theta(\tau_i)$을 처리함.

---

## 궤적의 로그 확률을 전개해 $\nabla_\theta$ 계산하기

궤적 확률은 인과적으로 분해된다:

$$p_\theta(\tau) = d_0(s_0) \prod_{t=0}^{T} \pi_\theta(a_t \mid s_t) \, p(s_{t+1} \mid s_t, a_t)$$

로그를 취한다:

$$\log p_\theta(\tau) = \log d_0(s_0) + \sum_{t=0}^{T} \log \pi_\theta(a_t \mid s_t) + \sum_{t=0}^{T} \log p(s_{t+1} \mid s_t, a_t)$$

언어 모델에서는 이 것이 자주 나타나는 자기회귀 패턴이다: 시퀀스 로그 확률은 토큰 로그 확률의 합으로 표현된다.

---

## 궤적의 로그 확률을 전개해 $\nabla_\theta$ 계산하기

<div class="text-sm">

$$\log p_\theta(\tau) = \log d_0(s_0) + \sum_{t=0}^{T} \log \pi_\theta(a_t \mid s_t) + \sum_{t=0}^{T} \log p(s_{t+1} \mid s_t, a_t)$$

이제 $\theta$에 대한 그래디언트를 취한다:

- $\nabla_\theta \log d_0(s_0) = 0$ — 초기 상태 분포는 $\theta$에 의존하지 않는다
- $\nabla_\theta \log p(s_{t+1} \mid s_t, a_t) = 0$ — 환경 동역학은 $\theta$에 의존하지 않는다
- 결국 $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$만이 살아남는다!

$$\nabla_\theta \log p_\theta(\tau) = \sum_{t=0}^{T} \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

</div>
---

## 궤적의 로그 확률을 전개해 $\nabla_\theta$ 계산하기

<div class="text-sm">

$$\log p_\theta(\tau) = \log d_0(s_0) + \sum_{t=0}^{T} \log \pi_\theta(a_t \mid s_t) + \sum_{t=0}^{T} \log p(s_{t+1} \mid s_t, a_t)$$

이제 $\theta$에 대한 그래디언트를 취한다:

- $\nabla_\theta \log d_0(s_0) = 0$ — 초기 상태 분포는 $\theta$에 의존하지 않는다
- $\nabla_\theta \log p(s_{t+1} \mid s_t, a_t) = 0$ — 환경 동역학은 $\theta$에 의존하지 않는다
- 결국 $\nabla_\theta \log \pi_\theta(a_t \mid s_t)$만이 살아남는다!

$$\nabla_\theta \log p_\theta(\tau) = \sum_{t=0}^{T} \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

언어 모델 코드에서 이는 왜 반복적으로 나타나는가?

```python
seq_log_probs = (token_log_probs * completion_mask).sum(dim=-1)
loss = -(seq_log_probs * advantages).mean()
loss.backward()
```

오토디프는 합산된 로그 확률을 각 토큰별 그래디언트의 합으로 변환합니다!
</div>
---

## 전체 리턴 대신 미래 보상만 사용하기

시간 $t$에서의 행동은 과거 보상을 영향을 주지 못합니다. 따라서 전체 궤적 보상을 $R(\tau)$으로 가중하는 대신에:

$$\nabla_\theta J = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} R(\tau) \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

$R(\tau)$을 **리턴투고**(return-to-go) $G_t = \sum_{t'=t}^{T} r_{t'}$로 대체할 수 있습니다 — $t$ 이후의 미래 보상들만:

$$\nabla_\theta J = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} G_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

이것은 기대 그래디언트를 변경하지만, 현재 행동이 영향을 미친 적이 없던 과거 보상을 노이즈에서 제거한다. 이는 우리 범주에서 $\Psi_t$ 옵션 1 → 옵션 2의 단계이다.

---

## 기준선을 빼도 추정량에 편향이 생기지 않는 이유

원시 리턴은 노이즈를 가진다. 같은 행동이 다른 궤적에서 매우 다른 총 보상을 가질 수 있으며, 이는 이후 샘플링된 행동과, 전통적인 강화학습에서 환경의 무작위성 때문이다.

기준선의 역할은 그 노이즈를 포함한 신호를 **중앙화**하는 것이다: "리턴이 높았는가?"라는 질문을 "이 상태에서 기대되는 값보다 높았는가, 낮았는가?"로 바꾸는 것이다.


---

## 기준선을 빼도 추정량에 편향이 생기지 않는 이유

원시 리턴은 노이즈를 가진다. 같은 행동이 다른 궤적에서 매우 다른 총 보상을 가질 수 있으며, 이는 이후 샘플링된 행동과, 전통적인 강화학습에서 환경의 무작위성 때문이다.

기준선의 역할은 그 노이즈를 포함한 신호를 **중앙화**하는 것이다: "리턴이 높았는가?"라는 질문을 "이 상태에서 기대되는 값보다 높았는가, 낮았는가?"로 바꾸는 것이다.

평균을 뺀 리턴 사용

$$\Psi_t = G_t - b(s_t)$$

기준선 $b(s_t)$은 선택된 행동에 따라 변하지 않고 상태에만 의존한다.

이 기준선을 빼는 것은 기대 그래디언트를 변경하지 않는다:

---

## 기준선을 빼도 추정량에 편향이 생기지 않는 이유

<div class="text-sm">

원시 리턴은 노이즈를 가진다. 같은 행동이 다른 궤적에서 매우 다른 총 보상을 가질 수 있으며, 이는 이후 샘플링된 행동과, 전통적인 강화학습에서 환경의 무작위성 때문이다.

중앙화된 리턴 $\Psi_t = G_t - b(s_t)$을 사용한다.

이 기준선을 빼는 것은 기대 그래디언트를 변경하지 않는다:

$$
\mathbb{E}[(G_t - b(s)) \nabla_\theta \log \pi_\theta(a \mid s)]
= \mathbb{E}[G_t \nabla_\theta \log \pi_\theta(a \mid s)]
- \mathbb{E}[b(s) \nabla_\theta \log \pi_\theta(a \mid s)]
$$

첫 번째 항은 원래 추정기이며, 두 번째 항은 사라진다:

$$
\begin{aligned}
\mathbb{E}[b(s) \nabla_\theta \log \pi_\theta(a \mid s)]
&= b(s) \cdot \sum_a \nabla_\theta \pi_\theta(a \mid s) \\
&= b(s) \cdot \nabla_\theta \underbrace{\sum_a \pi_\theta(a \mid s)}_{= 1} \\
&= 0
\end{aligned}
$$

정규화된 확률 분포의 그래디언트를 모두 더하면 0이므로 **어떤 상태 함수든** 기준선으로 뺄 수 있습니다. 따라서 $\Psi_t$의 3~5번 선택지는 편향을 만들지 않고 분산을 줄입니다.

</div>

---

## 복습: $\Psi_t$의 의미

<!-- cite-right: schulman2015high -->

$\Psi_t$에 대한 일반적인 선택지 (보상도 $\gamma$로 할인 가능)

| | $\Psi_t$ | 설명 | 분산 | 편향 |
|:-:|-----------|-------------|:--------:|:----:|
| 1. | $R(\tau) = \sum_{t=0}^{T} r_t$ | 전체 궤적 보상 | 가장 높음 | 없음 |
| 2. | $\sum_{t'=t}^{T} r_{t'}$ | $t$부터의 미래 누적 보상(리턴 $G_t$) | 높음 | 없음 |
| 3. | $\sum_{t'=t}^{T} r_{t'} - b(s_t)$ | 기준선을 뺀 리턴 | 낮음 | 없음 |
| 4. | $Q^{\pi}(s_t, a_t)$ | 상태-행동 가치 함수 | 중간 | 조건에 따라 다름 |
| 5. | $A^{\pi}(s_t, a_t) = Q - V$ | 이점 함수 | **가장 낮음** | 없음 |
| 6. | $r_t + \gamma V(s_{t+1}) - V(s_t)$ | TD 잔차 | 낮음 | 일부 |

*기준선* $b(s_t)$은 분산을 줄이기 위해 보상 신호에서 빼는 값입니다. 편향이 생기지 않는 이유를 곧 살펴봅니다.

---


## 정책 그래디언트 추정기

로그 미분 기법, 현재 시점부터의 리턴, 기준선 빼기를 결합하면 다음과 같습니다.

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

이것은 **정책 그래디언트 정리**입니다. 본 강의에서 제시하는 모든 알고리즘은 $\Psi_t$과 정규화에 대한 구체적인 선택을 통해 구현됩니다.

언어 모델에선 이 합은 응답의 생성된 토큰에 대해 진행되며, $\Psi_t$은 각 토큰의 가중치를 결정합니다.

---

## 정책 그래디언트 도출 요약

$$
\begin{aligned}
J(\theta)
&= \mathbb{E}_{\tau \sim p_\theta}[R(\tau)]
&& \text{objective} \\
&= \int_\tau p_\theta(\tau) R(\tau)\, d\tau
&& \text{적분 형태} \\
\nabla_\theta J(\theta)
&= \int_\tau \nabla_\theta p_\theta(\tau) R(\tau)\, d\tau
&& \text{미분} \\
&= \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]
&& \text{최종 추정량}
\end{aligned}
$$

- 로그 도함수 기법은 $\nabla p_\theta(\tau)$을 샘플 가능 예상값으로 변환합니다.
- $\log p_\theta(\tau)$을 전개하면 정책 로그 확률 항들의 합으로 표현됩니다.
- $\Psi_t$은 학습 신호로서 리턴, 이점, 또는 TD형 추정값을 의미합니다.
- 코드에서: 롤아웃 샘플링, 토큰 로그 확률 합산, $\Psi_t$에 의해 가중, 평균 계산

---

<!-- layout: section-break -->

## 언어 모델용 강화학습을 위한 RLHF 구조 설계

---

<!-- columns: 40/60 -->
## RLHF 학습 루프

구체적인 알고리즘에 들어가기 전에, 그들이 사용하는 전체 RLHF 설정을 다시 살펴보자.

|||

![RLHF 학습 파이프라인 — RL 단계는 보상 모델 신호를 사용하여 정책을 최적화한다.](assets/rlhf-overview.png)

---

<!-- columns: 50/50 -->
## 참조 모델

**참조 모델** $\pi_\text{ref}$은 RL 학습 시작 시점의 정책의 고정된 복사본이다(보통 SFT 체크포인트).

이것은 하나의 목적을 수행한다: **정책을 최적화 중에 너무 많이 이동하지 않도록 고정**한다.

정규화가 없으면 정책이 보상 모델의 허점을 이용해 단순하거나 반복적인 출력으로 높은 점수를 받을 수 있습니다(보상 해킹).

|||

![](assets/rlhf-overview.png)

---

<!-- columns: 50/50 -->
## KL 발산을 통한 정규화

KL 페널티는 각 토큰마다 현재 정책이 참조 정책에서 얼마나 벗어났는지를 측정합니다:

$$\text{KL}_t = \log \pi_\theta(a_t \mid s_t) - \log \pi_\text{ref}(a_t \mid s_t)$$

실제 적용에서:
1. **생성** $\pi_\theta$에 기반한 응답을 생성합니다
2. 같은 토큰의 로그 확률을 $\pi_\theta$과 $\pi_\text{ref}$에서 각각 계산합니다
3. 두 값을 **차감**하여 각 토큰당 KL 값을 얻습니다

형상된 보상은 중간 토큰에 대해 $\tilde{r}_t = -\beta \, \text{KL}_t$, 최종 토큰에 대해 $\tilde{r}_T = R(\tau) - \beta \, \text{KL}_T$입니다.

|||

![](assets/rlhf-overview.png)

---

<!-- columns: 50/50 -->
## RLHF에서의 KL 발산 vs. RLVR에서의 KL 발산

**RLHF**(보상 모델의 신호): KL 페널티가 중요합니다. 보상 모델은 학습된 대리 지표여서 정규화가 없으면 정책이 그 허점을 이용하게 됩니다.

**RLVR** (사용 가능한 보상, 예: 수학 정확성): KL은 일반적으로 감소되거나 완전히 제거된다. 보상은 정확한 지식이므로 공격할 만한 부분이 적다. 일부 RLVR 설정(예: DeepSeek R1)은 참조 모델을 전면 제거하여 메모리 사용을 줄인다.

트렌드: 보상 신호가 더 신뢰 가능해질수록 KL 정규화의 필요성이 줄어든다.

|||

![](assets/rlhf-overview.png)

---

## 혼동하기 쉬운 두 가지 '이전' 정책

| | $\pi_{\theta_\text{old}}$ | $\pi_\text{ref}$ |
|---|---|---|
| **무엇** | 최종 롤아웃 시점의 정책 | RL 학습 시작 시점(예: SFT 체크포인트)의 정책 |
| **업데이트** | 각 배치(또는 각 $K$ 단계)마다 | 업데이트하지 않음(고정) |
| **사용 목적** | 중요도 샘플링 비율 $\rho_t$ | KL 페널티 |
| **삭제 시** | 배치당 1개의 그래디언트 스텝을 반드시 사용 (온-정책) | 보상 해킹 위험 |

일부 구현에서 "old logprobs"는 생성 시점의 로그 확률을 의미하며, 모델이 그 로그 확률을 계산한 이후 갱신된 것이지 별도의 모델 복사가 아니다.

---

<!-- layout: section-break -->

## REINFORCE

---

## REINFORCE

<!-- cite-right: williams1992simple -->

REINFORCE는 정책 그래디언트의 가장 간단한 구현이다.

정책 그래디언트를 **몬테카를로 방식**으로 구합니다. 궤적을 샘플링해 리턴을 계산하고 이 값으로 로그 확률의 그래디언트에 가중치를 부여합니다.



---

## REINFORCE

<!-- cite-right: williams1992simple -->

REINFORCE는 정책 그래디언트의 가장 간단한 구현이다.

정책 그래디언트를 **몬테카를로 방식**으로 구합니다. 궤적을 샘플링해 리턴을 계산하고 이 값으로 로그 확률의 그래디언트에 가중치를 부여합니다.

> 이 이름은 "REward Increment = Nonnegative Factor X Offset Reinforcement X Characteristic Eligibility"의 애크로니미이다.

세 가지 구성 요소:

1. **비음수 요소** ($\alpha$): 학습률
2. **오프셋 강화** ($G_t - b(s_t)$): 안정성을 위해 중심화된 리턴
3. **특성 타당성** ($\nabla \log \pi$): 각 토큰에 대한 학습 할당 방식



---

## REINFORCE

<!-- cite-right: williams1992simple -->

REINFORCE는 정책 그래디언트의 가장 간단한 구현이다.

정책 그래디언트를 **몬테카를로 방식**으로 구합니다. 궤적을 샘플링해 리턴을 계산하고 이 값으로 로그 확률의 그래디언트에 가중치를 부여합니다.

> 이 이름은 "REward Increment = Nonnegative Factor X Offset Reinforcement X Characteristic Eligibility"의 애크로니미이다.

세 가지 구성 요소:

1. **비음수 요소** ($\alpha$): 학습률
2. **오프셋 강화** ($G_t - b(s_t)$): 안정성을 위해 중심화된 리턴
3. **특성 타당성** ($\nabla \log \pi$): 각 토큰에 대한 학습 할당 방식

업데이트 규칙:

$$\Delta\theta = \alpha \, (G_t - b(s_t)) \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$


---

## 기준선이 없을 때의 문제

기준선이 없으면 행동별 그래디언트에 리턴 $G_t$을 그대로 곱합니다. 전체 결과가 얼마나 좋았는지는 알 수 있지만 그 행동이 **기대보다 좋았는지 나빴는지**는 알기 어렵습니다.

그래디언트는 원시 보상이 행동의 품질과 상태의 품질을 혼합하기 때문에 고분산입니다. 나쁜 상태에서 좋은 행동과 좋은 상태에서 나쁜 행동은 유사한 보상을 생성할 수 있습니다.

---

## 기준선으로 분산 줄이기

기준선 $b(s)$을 빼면 그래디언트의 가중치가 $(G_t - b)$이 됩니다. 이 값은 "현재 상태에서 이 행동이 기대보다 나았는가?"에 답해 줍니다.

$$\mathbb{E}_{a \sim \pi(\cdot \mid s)}[b(s) \nabla_\theta \log \pi_\theta(a \mid s)] = b(s) \cdot \mathbb{E}_{a \sim \pi(\cdot \mid s)}[\nabla_\theta \log \pi_\theta(a \mid s)] = 0$$

$b(s)$는 샘플링된 행동에 따라 달라지지 않기 때문에 인과적으로 분리되어 제거된다. 기대 정책 그래디언트는 변하지 않지만 분산은 극도로 줄어든다.

---

## 기준선을 적용한 REINFORCE

전체 REINFORCE 정책 그래디언트:

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} (G_t - b(s_t)) \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

여기서 $G_t - b(s_t)$은 이미 이점 추정치다: 실제로 얻은 리턴이 상태 $s_t$에서 기대된 것보다 얼마나 더 좋은지를 나타낸다.

일반적인 기준선 예:
- 배치당 평균 보상 (가장 간단한 방법)
- 최근 보상의 이동 평균
- 학습된 가치 함수 $V_\phi(s)$ (선택 사항 — 액터-크리틱 방법으로의 연결)

기본 REINFORCE에는 크리틱 없이 몬테카를로 리턴과 간단한 기준선만 있으면 됩니다. $V_\phi$을 학습하면 분산을 더 줄일 수 있지만 두 번째 모델을 학습하는 부담이 생깁니다.

---

## REINFORCE 아키텍처

![언어 모델의 기본 REINFORCE 구조. 보상 모델의 점수에 참조 모델과의 KL 페널티를 반영해 보상을 조정합니다.](assets/reinforce_tikz.png)

---

<!-- layout: section-break -->

## 응답 하나를 제외하고 기준선을 계산하는 REINFORCE(RLOO)

---

## RLOO: 나머지 응답으로 계산한 기준선

<!-- cite-right: ahmadian2024back -->

**핵심 아이디어**: 프롬프트마다 응답 $K$개를 생성합니다. 각 응답을 평가할 때는 나머지 $K-1$개의 보상을 기준으로 삼습니다.

$$b(s, a_k) = \frac{1}{K-1}\sum_{i=1,\, i \neq k}^{K} R(s, a_i)$$

응답 $k$의 이점

$$\hat{A}(s, a_k) = R(s, a_k) - b(s, a_k)$$

**프롬프트별** 기준선은 난이도를 자연스럽게 반영합니다. 어려운 프롬프트는 모든 응답의 보상이 낮아서 기준선도 낮습니다.

*상세: 크리틱 없이 REINFORCE와 유사하게, 이 같은 시퀀스 수준의 이점은 응답의 각 토큰에 브로드캐스트된다.*

---

## RLOO 계산 예시

$K = 4$ 토큰 수준의 응답들, 보상 $[0.8, 0.3, 0.6, 0.5]$에 따라:

| 응답 | 보상 | 기준선 (다른 것들의 평균) | 이점 |
|:----------:|:------:|:------------------------:|:---------:|
| 1 | 0.8 | $(0.3 + 0.6 + 0.5)/3 = 0.467$ | $+0.333$ |
| 2 | 0.3 | $(0.8 + 0.6 + 0.5)/3 = 0.633$ | $-0.333$ |
| 3 | 0.6 | $(0.8 + 0.3 + 0.5)/3 = 0.533$ | $+0.067$ |
| 4 | 0.5 | $(0.8 + 0.3 + 0.6)/3 = 0.567$ | $-0.067$ |

응답 1(가장 우수)이 강화되고, 응답 2(가장 나쁨)가 억제된다. 응답 3과 4는 약간의 업데이트를 받는다.

---

## REINFORCE / RLOO 요약

**REINFORCE**: 가장 간단한 정책 그래디언트. 방향성 감소를 위해 기준선 필요. 가치 함수는 필요 없다.

**RLOO**: REINFORCE + 지능적인, 프롬프트당 하나씩 제외한 기준선. 각 프롬프트당 여러 개의 응답이 기준선을 제공한다.

둘은 이후 모든 기법의 기반을 제공한다.

- GRPO 및 기타 그룹 응답 알고리즘과 직관적으로 연결된다.
- 가치 함수가 필요하지 않다 (기억과 계산을 절약한다).
- 구현과 디버깅이 간단하다.
- 실제 적용에서 강력한 기준선이 된다. [@ahmadian2024back; @wang2024helpsteer2p]

---

## RLOO 아키텍처

![언어 모델용 RLOO 아키텍처. REINFORCE와 동일한 구조이지만, 각 프롬프트당 여러 응답이 하나를 제외한 기준선을 제공한다.](assets/rloo_tikz.png)

---

<!-- layout: section-break -->

## 근접 정책 최적화 (PPO)

---

## REINFORCE가 그렇게 간단하다면 왜 PPO인가?

이 강의에서 다루는 모든 알고리즘은 **온-정책**이다: 각 배치마다 현재 정책에서 새로운 롤아웃을 생성한 후 그 롤아웃을 기반으로 업데이트한다.
이것은 예를 들어 DQN과 같은 오프-정책 강화학습 방법과 대비된다. 오프-정책 방법은 과거 경험을 저장하고 재플레이한다.


---

## REINFORCE가 그렇게 간단하다면 왜 PPO인가?

이 강의에서 다루는 모든 알고리즘은 **온-정책**이다: 각 배치마다 현재 정책에서 새로운 롤아웃을 생성한 후 그 롤아웃을 기반으로 업데이트한다.
이것은 예를 들어 DQN과 같은 오프-정책 강화학습 방법과 대비된다. 오프-정책 방법은 과거 경험을 저장하고 재플레이한다.

문제: 원시 정책 그래디언트는 스텝 크기에 민감하다. 업데이트가 너무 크면 정책이 붕괴되고, 너무 작으면 학습이 극도로 느려진다. TRPO [@schulman2015trust]은 이 문제를 하드 트러스트 영역 제약을 도입하여 해결했지만, 비용이 높은 2차 최적화를 요구했다.


---

## REINFORCE가 그렇게 간단하다면 왜 PPO인가?

이 강의에서 다루는 모든 알고리즘은 **온-정책**이다: 각 배치마다 현재 정책에서 새로운 롤아웃을 생성한 후 그 롤아웃을 기반으로 업데이트한다.
이것은 예를 들어 DQN과 같은 오프-정책 강화학습 방법과 대비된다. 오프-정책 방법은 과거 경험을 저장하고 재플레이한다.

문제: 원시 정책 그래디언트는 스텝 크기에 민감하다. 업데이트가 너무 크면 정책이 붕괴되고, 너무 작으면 학습이 극도로 느려진다. TRPO [@schulman2015trust]은 이 문제를 하드 트러스트 영역 제약을 도입하여 해결했지만, 비용이 높은 2차 최적화를 요구했다.

**PPO** [@schulman2017proximal]는 간단한 클리핑 목적 함수를 통해 TRPO와 유사한 안정성을 제공하며, 클리핑이 업데이트를 보수적이기 때문에 한 배치의 롤아웃에 대해 여러 개의 그래디언트 스텝을 안전하게 취할 수 있어 샘플 효율성을 향상시킨다.

---

## 더 보수적인 그래디언트를 사용하면 무엇을 할 수 있나?

배치에서 더 많은 신호를 추출하라!
이것은 새로운 문제들을 제기한다:

- 여러 그래디언트 업데이트를 통한 업데이트를 제한하는 방법은 무엇인가?
- 데이터가 오프-정책으로 벗어났을 때 정책 그래디언트를 어떻게 계산할 것인가?

---

## PPO 핵심 아이디어 1: 제한된 업데이트

<!-- cite-right: schulman2017proximal -->

큰 그래디언트 스텝은 정책을 파괴할 수 있다 (불안정성, 과최적화 등)

해결책: **신뢰 영역** — 정책이 한 번 업데이트에서 이동할 수 있는 범위를 제한한다.

---

## PPO 핵심 아이디어 2: 중요도 샘플링

배치에 대한 여러 그래디언트 스텝을 취하고자 하지만, 데이터는 이전 정책에서 나왔다 $\pi_{\theta_\text{old}}$.

**중요도 샘플링 비율**을 정의한다:

$$\rho_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_\text{old}}(a_t \mid s_t)}$$

- $\rho_t = 1$ 경우: 현재 정책과 이전 정책이 이 행동에 대해 동의
- $\rho_t > 1$ 경우: 현재 정책이 이전 정책보다 더 높은 확률을 부여
- $\rho_t < 1$ 경우: 현재 정책이 이전 정책보다 더 낮은 확률을 부여

이 비율은 이전 정책 샘플을 재가중하여 새 정책 그래디언트를 추정한다.
이 비율을 이전 정책 그래디언트 형태에 대입하면, 이전 정책 데이터에서 최적화할 수 있는 서브젝트 목적 함수를 얻는다.

---

## 대체 목적 함수

중요도 샘플링을 사용하면 정책 그래디언트는 다음과 같다:

$$J(\theta) = \mathbb{E}_t\!\left[\rho_t(\theta) \hat{A}_t\right]$$

**중간 문제**: 제약 없이 이 값을 극대화하면 임의로 큰 단계를 취할 수 있다 — 비율 $\rho_t$은 1에서 멀리 벗어나며, 추정치의 신뢰성에 문제를 일으킨다.

---

## PPO의 클리핑 목적 함수 종합

PPO는 비율을 클리핑하여 큰 업데이트를 방지한다 — 신뢰 영역의 아이디어를 기반으로 한 실용적인 대체 함수이다. 원래 논문 [@schulman2017proximal]은 이를 $L^{CLIP}$이라고 부르지만, 이는 최대화하는 목적 함수이므로 $J$을 사용한다:

$$J(\theta) = \mathbb{E}_t\!\left[\min\!\left(\rho_t(\theta) \hat{A}_t,\; \text{clip}(\rho_t(\theta),\, 1-\varepsilon,\, 1+\varepsilon)\, \hat{A}_t\right)\right]$$

여기서 $\rho_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_\text{old}}(a_t \mid s_t)}$은 중요도 샘플링 비율이다.

여기서 $\varepsilon$은 일반적으로 0.1–0.2 범위이다. $\min$은 더 보수적인 추정치를 선택한다.

---

## 양의 이점 ($\hat{A}_t > 0$)

<!-- footnote-right: $\rho_t(\theta) = \pi_\theta / \pi_{\theta_\text{old}}$ (정책 비율) -->

$$J(\theta) = \mathbb{E}_t\!\left[\min\!\left(\rho_t(\theta) \hat{A}_t,\; \text{clip}(\rho_t(\theta),\, 1-\varepsilon,\, 1+\varepsilon)\, \hat{A}_t\right)\right]$$

이 상태에서 평균보다 좋은 행동이므로 가능도를 **높이려 합니다**. 세 경우로 나뉩니다.

1. $\rho_t < 1 - \varepsilon$: 새 정책 하에서 해당 행동이 **덜 가능**하다.
  목표: $\rho_t \hat{A}_t$ — **정상 그래디언트**, 확률을 높임

2. $1 - \varepsilon \leq \rho_t \leq 1 + \varepsilon$: 행동은 **대체로 균등하게 발생**함
  목표: $\rho_t \hat{A}_t$ — **정상 그래디언트**, 확률을 높임

3. $\rho_t > 1 + \varepsilon$: 새로운 정책 하에서 행동은 이미 **더 높은 확률**을 가짐
  목표: $(1+\varepsilon)\hat{A}_t$ — 그래디언트는 **0**, 업데이트 필요 없음 (**클립**)

참고: 첫 번째 그래디언트 단계에서 $\rho_t = 1$ (정책이 아직 변경되지 않음), 따라서 비율은 1 근처에서 시작되고, 1/3 경우는 이후 단계에서만 발생함

---

## 음의 이점 ($\hat{A}_t < 0$)

<!-- footnote-right: $\rho_t(\theta) = \pi_\theta / \pi_{\theta_\text{old}}$ (정책 비율) -->

$$J(\theta) = \mathbb{E}_t\!\left[\min\!\left(\rho_t(\theta) \hat{A}_t,\; \text{clip}(\rho_t(\theta),\, 1-\varepsilon,\, 1+\varepsilon)\, \hat{A}_t\right)\right]$$

이 상태에서 평균보다 나쁜 행동이므로 가능도를 **낮추려 합니다**. 세 경우로 나뉩니다.

1. $\rho_t < 1 - \varepsilon$: 새 정책 하에서 행동이 **이미 더 적은 확률**을 가짐.
  목표: $(1-\varepsilon)\hat{A}_t$ — 그래디언트는 **0**, 업데이트 필요 없음 (**클립**)

2. $1 - \varepsilon \leq \rho_t \leq 1 + \varepsilon$: 행동은 **대체로 균등하게 발생**함
  목표: $\rho_t \hat{A}_t$ — **정상적인 그래디언트**, 확률을 낮추기

3. $\rho_t > 1 + \varepsilon$: 새 정책 하에서 행동이 **더 높은 확률**을 가짐.
  목표: $\rho_t \hat{A}_t$ — **정상적인 그래디언트**, 확률을 낮추기

참고: 첫 번째 그래디언트 단계에서 $\rho_t = 1$ (정책이 아직 변경되지 않음), 따라서 비율은 1 근처에서 시작되고, 1/3 경우는 이후 단계에서만 발생함

---

## 이점이 0일 때 ($\hat{A}_t = 0$)

행동은 기대했던 것과 정확히 같았고, 손실은 0 — **업데이트 없음**.

---

## 클리핑 요약

모든 경우에서 클리핑은 정책이 **이미 충분히 긍정적인 방향으로 이동했을 때** 그래디언트를 막음:

| 이점 | 신뢰 영역 내 | 신뢰 영역 외 |
|-----------|-------------------|---------------------|
| $\hat{A}_t > 0$ | 정상 그래디언트 (강화) | $\rho_t > 1+\varepsilon$일 경우 그래디언트 0 |
| $\hat{A}_t < 0$ | 정상 그래디언트 (억제) | $\rho_t < 1-\varepsilon$일 경우 그래디언트 0 |
| $\hat{A}_t = 0$ | 업데이트 없음 | 업데이트 없음 |

이점의 부호에 따라 **한쪽 방향에만** 클리핑을 적용합니다. 정책이 유리한 방향으로 충분히 움직였을 때 더 나아가지 못하게 하고, 불리한 변화를 바로잡는 업데이트는 허용합니다.

---

## PPO 클리핑 시각화

![이점이 양수일 때와 음수일 때의 PPO 목적 함수. 비율이 $1 \pm \varepsilon$ 안에 있으면 신뢰 영역에 해당합니다.](assets/ppo-viz-4x.png)

---

## 가치 함수(크리틱)

PPO는 정책과 함께 **가치 함수** $V_\phi(s)$를 학습 — 상태 $s_t$에서 기대되는 미래 리턴:

$$V_\phi(s_t) = \mathbb{E}\left[\sum_{k=0}^{T-t} \gamma^k r_{t+k} \;\middle|\; s_t\right]$$

- $\phi$를 분리하여 파라미터를 초기화 (보상 모델 또는 SFT 모델에서 초기화)
- 각 토큰 위치에서 후-KL 형태의 미래 리턴을 예측
- 후-KL 리턴에 대해 MSE로 학습: $\mathcal{L}_V = \frac{1}{2}(V_\phi(s_t) - G_t)^2$

가치 함수는 이점을 추정할 때 쓰는 학습된 기준선입니다.

---

## PPO-RLHF는 토큰별 기여도를 어떻게 계산할까?

PPO 스타일의 RLHF는 일반적으로 전체 응답에 대한 단일 스케일 보상을 시작한다. 이는 토큰별 학습 신호로 어떻게 변환되나?

1. **KL 페널티는 중간 토큰에 형태를 줌**: 각 토큰 $t$에서 보상을 $\beta \cdot \text{KL}_t$에서 빼서 토큰별 보상 신호 생성
2. **최종 토큰에 RM 점수 부여**: $r_T = R(\tau) - \beta \, \text{KL}_T$, 나머지 토큰은 $r_t = -\beta \, \text{KL}_t$
3. **GAE는 역방향으로 크레딧을 전달**: 가치 함수와 TD 잔차는 이러한 형태의 보상을 기반으로 각 토큰에 대한 이점(이점)을 부여

이것이 PPO-RLHF가 시퀀스 수준 보상을 토큰 수준 학습으로 전환하는 방식이다.

---

## 이점 추정

가장 간단한 이점: $\hat{A}_t = G_t - V_\phi(s_t)$

**이점이 왜 도움이 되는가**:
- **중앙화**는 분산을 줄인다 — 우리는 "이 행동이 평균보다 얼마나 더 좋은가?"를 묻는 것이 아니라 "전체 보상이 얼마나 좋은가?"를 묻는 것에서 벗어난다.
- **신용 할당** — 토큰당 값을 가지면 각 토큰은 자체 이점 신호를 받음

몬테카를로 추정량은 간단하고 편향이 없지만 분산이 클 수 있습니다. 시간차(TD) 방법과 일반화 이점 추정(GAE)은 약간의 편향을 허용해 분산을 줄입니다.

---

## TD 잔차

<!-- cite-right: schulman2015high -->

타임 더플(TD) 잔차는 실제 보상이 가치 예측을 초과하는 정도를 나타냄:

$$\delta_t^V = r_t + \gamma V_\phi(s_{t+1}) - V_\phi(s_t)$$

이것은 **1단계 이점 추정치**: 낮은 분산(학습된 $V_\phi$을 사용)이지만 편향이 높을 수 있음(만약 $V_\phi$이 정확하지 않으면)

---

## GAE: $K$-단계 이점

$K$단계까지 확장할 수 있습니다:

$$\begin{aligned}
\hat{A}_t^{(1)} &= \delta_t^V && \text{(1단계: 작은 분산, 큰 편향)} \\[4pt]
\hat{A}_t^{(2)} &= \delta_t^V + \gamma \delta_{t+1}^V && \text{(2단계)} \\[4pt]
\hat{A}_t^{(k)} &= \sum_{l=0}^{k-1} \gamma^l \delta_{t+l}^V && \text{(k단계: 더 큰 분산, 더 작은 편향)}
\end{aligned}$$

$k \to \infty$에서 우리는 전체 몰테 카로의 이점 $G_t - V_\phi(s_t)$을 회복합니다 (편향이 없으며, 최대 분산을 가집니다).

---

## GAE: 지수 가중치

GAE는 모든 $K$단계 추정치에 대한 지수 가중 평균을 사용합니다:

$$\hat{A}_t^{\text{GAE}} = \sum_{l=0}^{\infty} (\gamma\lambda)^l \delta_{t+l}^V$$

여기서 $\lambda \in [0, 1]$은 편향-분산 트레이드오프를 제어합니다.

---

## GAE: 편향-분산 트레이드오프

$$\hat{A}_t^{\text{GAE}} = \sum_{l=0}^{\infty} (\gamma\lambda)^l \delta_{t+l}^V$$

| $\lambda$ | 행동 | 분산 | 편향 |
|:---------:|----------|:--------:|:----:|
| $0$ | 순수 TD (1단계) | 가장 낮음 | 가장 높음 |
| $0.95$ | LLM에서 흔히 쓰는 기본값 | 균형 잡힌 | 균형 잡힌 |
| $1$ | 몬테카를로 이점 | 가장 높음 | 없음 |

여기서 $\gamma$는 일반적으로 언어 모델에 대해 $1.0$이다(할인 없음). 이러한 순위는 정확한 $V_\phi$를 가정한다 — 실제로는 약하게 학습된 크리틱이 낮은 $\lambda$ 예측을 신뢰할 수 없게 만든다.

---

## PPO-RLHF의 전체 정책 목적 함수

PPO-RLHF의 고수준 개요는 클립된 PPO 목적함수와 KL 정규화를 결합한다:

$$J(\theta) \approx L^{CLIP}(\theta) - \beta \, D_{\text{KL}}\!\left[\pi_\theta \| \pi_{\text{ref}}\right]$$

**두 계층의 정규화**
1. **클립** — 배치당 정책이 얼마나 이동하는지를 제한한다(신뢰 영역)
2. **KL 페널티** — 학습 과정에서 참 정책으로부터의 전체 이동을 제한한다

이들은 서로 다른 목적을 가지고 있으며 중복되지 않는다.

---

## PPO 학습 루프 개요

**PPO 학습 루프**:

1. **생성**: 프롬프트를 샘플링하고 현재 정책으로 응답 생성 $\pi_\theta$
2. **평가**: 보상 모델을 사용하여 보상을 계산하고 $\pi_\text{ref}$에서 KL 벌을 추가
3. **이점 추정**: 학습된 가치 함수를 사용하여 GAE를 계산 $V_\phi$
4. **업데이트** (K 에포크): 동일한 배치에 대해 클리핑된 정책 그래디언트 및 가치 함수 손실
5. **반복**: 새로운 배치, $\pi_{\theta_\text{old}} \leftarrow \pi_\theta$ 동기화

일반적으로 배치마다 그래디언트 업데이트를 K = 2~4회 한 뒤 새 응답을 생성합니다.

---

## PPO 학습에 필요한 모델 네 개

PPO는 **네** 개의 모델을 요구한다.

| 모델 | 목적 | 업데이트? |
|-------|---------|:--------:|
| 정책 $\pi_\theta$ | 응답 생성 | 예 |
| 가치 함수 $V_\phi$ | 각 토큰당 기대 수익을 추정 | 예 |
| 참조 정책 $\pi_\text{ref}$ | KL 페널티의 기준 | 고정 |
| 보상 모델 $r_\psi$ | 응답에 점수 부여 | 고정 |

이것은 메모리 집약적이다 — 단순한 대안들인 GRPO와 같은 것들의 핵심 동기이다.

---

## PPO 아키텍처

![언어 모델용 PPO 아키텍처. 학습된 가치 모델과 GAE를 추가하여 토큰 단위의 이점 추정을 수행한다.](assets/ppo_tikz.png)

---

<!-- layout: section-break -->

## GRPO와 최근의 변형 알고리즘

---

## GRPO: 추론 시대를 위한 PPO

<!-- cite-right: shao2024deepseekmath -->

그룹 상대 정책 최적화(GRPO)는 DeepSeekMath [@shao2024deepseekmath]에서 수학 추론을 위해 도입되었으며, 이후 언어 모델에 대한 강화학습(RL)에서 가장 일반적으로 사용되는 알고리즘으로 자리 잡았다. PPO의 클리핑된 목적 함수를 유지하면서 가치 함수를 완전히 제거한다.

**핵심 아이디어**: 프롬프트별로 응답 $G$개를 생성하고 그룹의 보상 통계를 기준선으로 사용합니다. 별도의 크리틱을 학습할 필요가 없습니다.

- PPO보다 구현과 디버깅이 더 간단하다.
- 메모리 사용을 줄인다(하나의 모델 복사가 적다).
- RLVR에 적합한 접근 방식으로, 명확한 검증 신호와 더 높은 분산을 가진 보상(예: 정확성에 대한 0 또는 1)이 제공됨
- DeepSeek R1과 그 이후의 모든 모델들에 의해 확산됨

---

## GRPO 이점

$G$ 개의 응답 그룹에 대한 보상 $R_1, \ldots, R_G$에 대해:

$$\hat{A}_i = \frac{R_i - \text{mean}(R_1, \ldots, R_G)}{\text{std}(R_1, \ldots, R_G)}$$

Z-스코어 정규화: 평균 이상 응답에는 양의 이점, 평균 미만에는 음의 이점

응답 $i$의 각 토큰은 **같은** 이점을 얻으며(시퀀스 수준, 토큰 수준이 아님)

---

## GRPO 목적 함수

클립된 비율(예: PPO 방식) + 그룹 정규화된 이점 + KL 제약이 손실에 직접 포함됨

$$J(\theta) = \frac{1}{G}\sum_{i=1}^{G}\frac{1}{|a_i|}\sum_{t=1}^{|a_i|}\!\left(\min\!\left(\rho_{i,t} \hat{A}_i,\, \text{clip}(\rho_{i,t}, 1-\varepsilon, 1+\varepsilon) \hat{A}_i\right) - \beta \, D_{\text{KL}, i,t}\right)$$

$$\hat{A}_i = \frac{R_i - \text{mean}(R_1, \ldots, R_G)}{\text{std}(R_1, \ldots, R_G)}$$

클리핑이 토큰당 적용될 경우 $\rho_{i,t} = \frac{\pi_\theta(a_{i,t} \mid s_t)}{\pi_{\theta_\text{old}}(a_{i,t} \mid s_t)}$이지만, $\hat{A}_i$은 응답 토큰 전체에 걸쳐 공유됨 (시퀀스 수준 이점, 토큰당 비율)


---

## GRPO vs PPO

| | **PPO** | **GRPO** |
|---|---------|----------|
| **가치 함수** | 학습된 $V_\phi$ | 없음 |
| **이점** | GAE를 통한 토큰당 | 시퀀스 수준, 그룹 z-스코어 |
| **KL 페널티** | 보상에서 (이점 계산 전) | 손실에 (기본값, 선택 가능) |
| **메모리에 올리는 모델 수** | 4 (정책, 가치, 참조, RM) | 3 (정책, 참조, RM) 또는 2에서 KL 제외 |
| **복잡성** | 더 높음 | 낮음 |
| **인기 있는 이유는** | 일반적인 RLHF | 추론 / RLVR (DeepSeek R1) |

GRPO는 PPO에서 가치 함수를 제외하고 통계 기준선을 사용한 버전이다.

---

## RLOO vs GRPO

둘 다 프롬프트마다 여러 응답을 씁니다. 핵심 차이는 GRPO가 PPO 방식의 클리핑을 적용한다는 점입니다.

| | **RLOO** | **GRPO** |
|---|---------|----------|
| **기준선** | 하나를 제외한 평균 | 그룹 평균(제곱근 변환) |
| **업데이트 스타일** | REINFORCE(클리핑 없음) | PPO 스타일 클립된 비율 |
| **KL 페널티** | 옵션 (보상에서) | 손실에 (기본값, 선택 가능) |
| **이점** | $R_k - \frac{1}{K-1}\sum_{j \neq k} R_j$ | $\frac{R_i - \text{mean}}{\text{std}}$ |

같은 원리 (동료들과 비교), 다른 메커니즘. 표준화 없이 GRPO 스타일의 이점 추정값은 스케일링 상수를 제외하면 RLOO와 동일해진다.

---

## GSPO: 시퀀스 수준 비율

<!-- cite-right: zheng2025gspo -->

**문제**: 장기적인 시퀀스에서 각 토큰의 중요도 비율을 집계할 때 수치적으로 불안정하다. 한 토큰의 큰 비율이 업데이트를 지배할 수 있다.

**GSPO**는 기하 평균을 사용하여 — 하나의 응답당 길이 정규화된 중요도 가중치를 제공한다.

$$\rho_i(\theta) = \exp\!\left(\frac{1}{|a_i|}\sum_{t=1}^{|a_i|} \log \frac{\pi_\theta(a_{i,t} \mid s)}{\pi_{\theta_\text{old}}(a_{i,t} \mid s)}\right)$$

기하 평균은 임의의 시퀀스 길이에 대해 합리적인 수치 범위를 유지하며, 유사한 그래디언트 신호와 더 나은 수치적 특성을 제공한다. 전체 목적 함수는 시퀀스 수준의 비율을 기반으로 GRPO와 유사하지만, 더 정교하게 조정된다.

$$J_{\text{GSPO}}(\theta) = \frac{1}{G} \sum_{i=1}^G \min\!\left( \rho_i(\theta) \hat{A}_i,\, \text{clip}(\rho_i(\theta), 1-\varepsilon, 1+\varepsilon) \hat{A}_i \right)$$

클리핑 범위 $\varepsilon$은 토큰 단위 평균 기준으로 작동하여 다양한 응답 길이 간의 비교 가능성을 보장한다.

---

## CISPO: 중요도 샘플링 비율 클리핑

<!-- cite-right: minimax2025minimaxm1scalingtesttimecompute -->

CISPO는 **중요도 가중치 자체**를 클리핑하며, 스톱 그래디언트를 사용한다.

$$J_{\text{CISPO}}(\theta) = \sum_{i,t} \text{sg}\!\left(\hat{\rho}_{i,t}\right) A_{i,t} \log \pi_\theta(a_{i,t} \mid s_t)$$

$$\hat{\rho}_{i,t} = \text{clip}\!\left(\frac{\pi_\theta(a_{i,t} \mid s_t)}{\pi_{\theta_\text{old}}(a_{i,t} \mid s_t)},\; 1-\varepsilon^{-},\; 1+\varepsilon^{+}\right)$$

**PPO와의 주요 차이점**: 각 토큰은 여전히 그래디언트 신호를 받는다 — 단지 가중치가 그 신호를 얼마나 강화할지 제한한다. 비대칭 제한($\varepsilon^{+} > \varepsilon^{-}$)은 보상 증가를 위한 더 적극적인 업데이트를 가능하게 하며 탐색을 유도한다.

---

## GRPO 아키텍처

![언어 모델용 GRPO 구조. 프롬프트마다 여러 응답을 생성해 그룹 안에서 이점을 정규화하므로 가치 모델이 필요 없습니다.](assets/grpo_tikz.png)

---

<!-- layout: section-break -->

## 결론

---

## 강의 요약

**대부분의 RLHF 실험에서는 데이터와 보상 신호의 품질이 성능을 좌우합니다. 알고리즘 선택은 주로 안정성, 효율, 구현 부담에 영향을 줍니다.** 모든 방법이 최적화하는 정책 그래디언트 목적 함수는 **같습니다**.

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_t \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

방법별 차이점

1. **$\Psi_t$이란 무엇인가**: 총 보상, 이점, 그룹 정규화된 이점
2. **업데이트 범위**: 클리핑 없음 (REINFORCE), 목적함수 클리핑 (PPO/GRPO), 가중치 클리핑 (CISPO)
3. **메모리와 컴퓨팅 요구량**: 2~4개 모델, 가치 함수 학습 여부

---

## RL 가이드북

모든 핵심 RL 손실 함수에 대한 한 페이지 참고 자료는 다음과 같습니다:

**[rlhfbook.com/rl-cheatsheet](https://rlhfbook.com/rl-cheatsheet)**

---

## 다음 강의: RL 구현

4강에서는 이러한 알고리즘을 실제 코드로 구현합니다:

- **핵심 손실 구현**: 언어 모델과 함께 RL 알고리즘을 설정하는 방법
- **손실 집계**: 시퀀스당 vs 토큰당 정규화 및 그 중요성
- **인프라 구성**: 저장할 값(로그 확률, 가치 추정값, 참조 모델의 로그 확률)과 저장하지 않았을 때 생기는 문제
- **보완적 균형**: 학습 모니터링, 보상 해킹 탐지, 일반적인 실패 사례 해결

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
