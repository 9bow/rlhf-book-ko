---
lang: ko
title: "강의 10. 강화학습의 정규화와 일반화, SFT의 망각"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 10"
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
  /* Per-line math reveals: left-align display math and tighten spacing so
     stacked single-line equations read as one aligned derivation. */
  .slide.math-steps .katex-display { text-align: left; margin: 0.35em 0; }
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 10. 강화학습의 정규화와 일반화, SFT의 망각

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(15장)</p>

---

<!-- layout: section-break -->
<!-- align: center -->

## 이 최적화 기법들이 모델의 분포에 어떤 영향을 미치는가? 이를 어떻게 제어하는가?

---

<!-- columns: 45/55 -->
## 복습: RLHF의 절차

강화학습 단계에서는 보상 모델의 점수에서 **참조 모델과의 차이에 따른 페널티를 뺀 값**을 최대화합니다.

이번 강의에서는 이 페널티의 역할과 페널티를 적용할 때와 생략할 때의 차이를 살펴봅니다.

|||

![RLHF 학습 과정. 강화학습 단계에서는 보상 모델의 점수를 높이도록 정책을 최적화하고, KL 페널티로 정책이 참조 모델에서 크게 벗어나지 않게 합니다.](assets/rlhf-overview.png)

---

<!-- columns: 50/50 -->
## RLVR에도 정규화를 쓰지만 최적화 방식은 다르다

강화학습 루프는 같지만 보상 모델 대신 검증 함수로 보상을 계산합니다.

도구 사용이 보편화되기 전에는 추론 모델의 학습 효과를 높이려고 KL 페널티를 빼는 경우가 많았습니다.

도구 사용이 늘면서 정규화가 다시 주목받고 있습니다. 이제 관심사는 참조 모델에 대한 KL 페널티보다 *샘플링 분포*에서 얼마나 벗어나는가입니다. 강의 마지막에 더 자세히 다룹니다.

|||

![RLVR은 보상 모델 대신 검증 함수를 쓰지만 강화학습 루프와 정규화 문제는 같습니다.](assets/rlvr-system.png)

---

<!-- columns: 40/60 -->
## 이 강의

모델에 가하는 최적화 압력을 명시적으로 조절하는 방법

최적화 알고리즘의 수학적 특성이 모델 분포에 미치는 영향

|||

```box
title: "강의 순서"
tone: accent
content: |
  1. **KL 페널티**가 강화학습을 제어함
  2. **KL 발산의 두 방향**
  3. **강화학습이 SFT보다 일반화에 유리한 이유**
  4. **다른 관련 연구**
```

---

<!-- columns: 50/50 -->

## 참고: 강의 9를 먼저 보세요

```iframe
src: https://9bow.github.io/rlhf-book-ko/teach/course/lec9-chap14-appb-overoptimization/
title: "9강 슬라이드"
height: 300
style: "border:none;display:block;width:100%;aspect-ratio:16/9;height:auto"
```

[슬라이드](https://9bow.github.io/rlhf-book-ko/teach/course/lec9-chap14-appb-overoptimization/) 열기. 이 화면 안에서도 강의 9 슬라이드를 넘겨 볼 수 있습니다.

|||

```iframe
src: https://www.youtube.com/embed/y04JhXpiI4s?list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y
title: "강의 9 영상"
height: 300
style: "border:none;display:block;width:100%;aspect-ratio:16/9;height:auto"
```

[유튜브에서 강의 9 보기](https://www.youtube.com/watch?v=y04JhXpiI4s&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y)

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 명시적 KL 페널티

---

<!-- animate: bullets -->
## 참조 모델과의 KL 발산에 페널티를 부과해 보상 조절하기

표준 LLM 보상 함수:

$$ r = r_\theta - \lambda_{\text{KL}} \, D_{\mathrm{KL}}\!\left( \pi_{\text{RL}}(y \mid x) \,\|\, \pi_{\text{ref}}(y \mid x) \right) $$

- RL에서 KL 제어는 LLM 전기보다 더 일찍 도입됨: 대화 에이전트 [@jaques2017sequence], 이후 사전 학습 모델의 미세조정 [@jaques2020human].
- 이 제약은 **역방향 KL** 이다 -- 정책에서 샘플링하여 참조와 비교해 추정되며, 정책이 참조가 없는 영역에 확률을 배치할 경우 벌어짐
- "KL 거리"는 최적화 과정에서 소비된 거리(비공식적 표현이며, KL은 진짜 메트릭이 아님)
- 실제 적용에서 위 $\lambda$은 종종 $\beta$로 표현됨

---

<!-- columns: 45/55 -->
## 실제 학습에서 KL 발산 측정하기

$P$에서 샘플링하면 정의는 기댓값으로 변함:

$$ D_{\mathrm{KL}}(P \,\|\, Q) = \mathbb{E}_{x \sim P}\left[ \log P(x) - \log Q(x) \right] $$

- 실무 전문가들은 학습 중 KL 곡선을 관찰합니다 -- 큰 KL 값은 버그나 고장난 모델을 의미합니다.
- 낮은 분산 추정기($k_1, k_2, k_3$)는 [Q&A 2](https://www.youtube.com/watch?v=gB-bYUECpzE&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=11)에서 제안됨 [@schulman2020klapprox].

|||

```python
# 정책에서 샘플링
tokens = model.generate(inputs)

# 두 모델에서 샘플링된 토큰의 점수 계산
logprobs     = log_softmax(model.forward(tokens).logits)
ref_logprobs = log_softmax(ref_model.forward(tokens).logits)

# 실제로 생성된 토큰의 로그 확률
token_lp     = gather(logprobs, tokens)
ref_token_lp = gather(ref_logprobs, tokens)

# 시퀀스 수준의 차이를 통해 KL을 근사함
kl_approx = token_lp.sum(-1) - ref_token_lp.sum(-1)
```

---

## 실제 학습에서 나타나는 곡선

![](assets/olmo2-grpo-zero-reward-kl.png)

Open Instruct([공개 W&B 로그 기록](https://wandb.ai/ai2-llm/open_instruct_public/reports/OLMo-2-7B-GRPO-Fast-Zero--VmlldzoxMjA0MjU4MQ))에서 OLMo-2-7B *기본 모델*에 SFT 없이 바로 GRPO를 적용한 실험입니다(R1-Zero 방식). 약 100만 에피소드 동안 검증 가능한 보상은 계속 상승했고, 참조 모델과의 KL 발산은 상승한 뒤 등락을 반복했습니다. 이 실험에서는 **β = 0**입니다.
이 형태는 건강하다.

---

<!-- cite-right: ziegler2019fine -->
<!-- animate: bullets -->

## KL 페널티를 고정할까, 조절할까? 피드백 제어에 쓰인 β

첫 번째 RLHF-기반 LLM 논문은 β를 고정하지 않았다. 특정 **목표 KL** 값을 설정하고 제어기의 타겟을 그에 따라 추격하게 했다.

$$ e_t = \operatorname{clip}\!\left( \frac{\mathrm{KL}(\pi_t, \pi_{\text{ref}}) - \mathrm{KL}_{\text{target}}}{\mathrm{KL}_{\text{target}}},\, -0.2,\, 0.2 \right), \qquad \beta_{t+1} = \beta_t \left(1 + K_\beta\, e_t\right) $$

- 논문에서는 $K_\beta = 0.1$을 이용한 "로그 공간의 비례 제어기"라고 부릅니다. KL이 너무 크면 β가 커져 정책 변화를 억제하고, 너무 작으면 β가 작아져 제약이 풀립니다. 난수 시드가 달라도 *같은* KL 예산에 도달하므로 실험을 비교할 수 있습니다.
- 이 아이디어는 RLHF보다 더 오래전에 존재: PPO의 원래 **자기 조정 KL 페널티** 변형은 타겟 [@schulman2017proximal] 근처에서 β를 두 배 또는 반으로 조절했고, 제약된 RL은 제어 프레임워크를 명확히 하며 제재 계수에 대한 완전한 **PID 제어기**를 도입했다. [@stooke2020responsive].
- 최근에는 작은 **고정값**을 β로 쓰는 방식으로 돌아왔습니다. RLVR로 추론 모델을 학습할 때는 KL 항을 아예 빼기도 합니다.

---

<!-- cite-right: ziegler2019fine -->

## KL 페널티를 고정할까, 조절할까? 피드백 제어에 쓰인 β

첫 번째 RLHF-기반 LLM 논문은 β를 고정하지 않았다. 특정 **목표 KL** 값을 설정하고 제어기의 타겟을 그에 따라 추격하게 했다.

$$ e_t = \operatorname{clip}\!\left( \frac{\mathrm{KL}(\pi_t, \pi_{\text{ref}}) - \mathrm{KL}_{\text{target}}}{\mathrm{KL}_{\text{target}}},\, -0.2,\, 0.2 \right), \qquad \beta_{t+1} = \beta_t \left(1 + K_\beta\, e_t\right) $$

코드를 읽어보세요: [기존 제어기](https://github.com/openai/lm-human-preferences/blob/cbfd210bb8b08f6bc5c26878c10984b90f516c66/lm_human_preferences/train_policy.py#L115-L124) (lm-human-preferences, 2019) · [TRL의 `AdaptiveKLController`](https://github.com/huggingface/trl/blob/v0.11.4/trl/trainer/utils.py#L54-L69) (v0.11.4 -- 현대적 리라이트에서 삭제됨) · [현재의 Open Instruct](https://github.com/allenai/open-instruct/blob/5b2ebfa12381925bb431845d588dbc9ebead20a7/open_instruct/grpo_utils.py#L104-L105): 정적 `beta = 0.05`, [손실에 직접 적용](https://github.com/allenai/open-instruct/blob/5b2ebfa12381925bb431845d588dbc9ebead20a7/open_instruct/grpo_fast.py#L718).

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 강화학습 최적화와 역방향 KL 최소화

---

## 보상에 부과하는 페널티와 최적화 방식의 차이

강화학습의 보상에 **페널티** 항을 더하고 그 계수를 직접 설정하거나 자동으로 조절하는 방법부터 살펴봤습니다.

이 다음 부분은 **RL 최적화의 형태**와 그가 KL과의 관계에 대해 설명한다.
핵심은 "KL의 방향" — 샘플이 어디에서 온지에 따라 결정된다:

<!-- step -->

- **SFT**는 데이터나 별도의 교사 모델에서 표본을 뽑습니다. SFT 손실을 최소화하는 것은 **순방향 KL**을 최소화하는 것과 같습니다.
- **RL**은 자신에서 샘플을 추출하여, 벌리에 대한 벌리가 포함된 경우 최적화는 보상이 기울어진 참고점에 대한 **역KL 최소화**로 정확히 정의된다. 이는 최적화 과정에 KL 제약이 포함되어야만 성립하며(모든 RLVR 결과에 적용되지 않음)… 그러나 온-정책 샘플링은 **RL**이 KL 최소해를 향해 편향을 줄 수 있다. 이후 더 자세히 설명한다.

---

<!-- valign: top -->
<!-- title: center -->
<!-- cite-right: chen2025retainingdoingroleonpolicy -->
## 역방향 KL을 최소화하는 강화학습

강화학습에서 최적화하는 KL 정규화 목적 함수부터 살펴봅니다.

$$
\max_\pi\; \mathcal{J}_{\text{RL}}(\theta) = \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi(\cdot \mid x)}\left[ r(x, y) \right] - \beta\, D_{\mathrm{KL}}\!\left(\pi(\cdot \mid x) \,\|\, \pi_{\text{ref}}(\cdot \mid x)\right)
$$

<!-- step -->

$-\beta$로 나누고 정규화함으로써 목적 함수는 단일 KL 발산으로 변하며, 이는 $\pi$이 최적 정책 $\pi_\star$와 일치할 때 정확히 최소화됨. 강의 6은 동일한 경로를 따라갔다( DPO의 시작점).

$$ \pi_\star(y \mid x) = \frac{1}{Z(x)}\, \pi_{\text{ref}}(y \mid x)\, \exp\!\left(\tfrac{1}{\beta}\, r(x,y)\right) $$

<!-- step -->

$\pi_\star$를 **보상-기울린 참조**로 간주한다 (AI가 제안한 이름, 더 나은 이름을 생각하지 못함): $\pi_{\text{ref}}$을 취하고 각 응답의 확률을 $\exp(r/\beta)$로 곱한 후, 다시 정규화한다 (그것이 $Z(x)$의 전부다). "그래디언트"는 고보상 응답들에 확률 질량을 이동시키면서 참조의 지원 범위 내에서만 이동한다 — 큰 $\beta$는 거의 아무 변화도 없고, 작은 $\beta$는 가장 고보상 응답들에 집중한다.

---

<!-- valign: top -->
<!-- title: center -->
<!-- class: math-steps -->
<!-- cite-right: chen2025retainingdoingroleonpolicy -->
## 역방향 KL을 최소화하는 강화학습

이제 역방향 KL을 $\pi_\star$으로 확장하여 $\log \pi_\star = \log \pi_{\text{ref}} - \log Z(x) + \tfrac{1}{\beta} r(x,y)$을 대입한다:

$$ D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_\star) = \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi_\theta}\left[ \log \pi_\theta(y \mid x) - \log \pi_\star(y \mid x) \right] \qquad \text{정의에 따른 표본 분포: } \pi_\theta $$

<!-- step -->

$$ \phantom{D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_\star)} = \mathbb{E}_{x \sim \mathcal{D},\, y \sim \pi_\theta}\left[ \log \pi_\theta - \log \pi_{\text{ref}} + \log Z(x) - \tfrac{1}{\beta}\, r(x,y) \right] \qquad \text{대입: } \log \pi_\star $$

<!-- step -->

$$ \phantom{D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_\star)} = -\tfrac{1}{\beta}\,\mathbb{E}\left[r(x,y)\right] + D_{\mathrm{KL}}\!\left(\pi_\theta \,\|\, \pi_{\text{ref}}\right) + \underbrace{\log Z(x)}_{\text{상수}} \qquad \text{항 다시 묶기} $$

<!-- step -->

$$ \phantom{D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_\star)} \propto -\tfrac{1}{\beta}\, \mathcal{J}_{\text{RL}}(\theta) \qquad \text{상수항 생략} $$

<!-- step -->

$$ \boxed{\ \max_\theta\, \mathcal{J}_{\text{RL}}(\theta) \iff \min_\theta\, D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_\star)\ } $$

페널티를 포함하면 강화학습의 **목적 함수 전체**가 보상에 따라 조정한 참조 정책과의 역방향 KL 발산이 됩니다.

---

<!-- valign: top -->
<!-- title: center -->
## 순방향 KL을 최소화하는 SFT

이제 비교 기준이다. SFT는 고정 데이터셋에 학습되며, 샘플들은 *데이터 분포*에서 나온다. 이를 $\pi_{\mathcal{D}}$이라고 하며, 이는 다른 KL 방향을 정의한다.

$$
\begin{aligned}
D_{\mathrm{KL}}(\pi_{\mathcal{D}} \,\|\, \pi_\theta) &= \mathbb{E}_{(x,y) \sim \mathcal{D}} \left[ \log \pi_{\mathcal{D}}(y \mid x) - \log \pi_\theta(y \mid x) \right] && \text{정의에 따라 데이터에서 표본 추출}
\end{aligned}
$$

<!-- step -->

$$
\begin{aligned}
&= \underbrace{\mathbb{E}_{(x,y) \sim \mathcal{D}}\left[ \log \pi_{\mathcal{D}}(y \mid x) \right]}_{-H(\pi_{\mathcal{D}}),\ \text{다음 변수에 대한 상수: } \theta} \; - \; \mathbb{E}_{(x,y) \sim \mathcal{D}}\left[ \log \pi_\theta(y \mid x) \right] && \text{기댓값 분리}
\end{aligned}
$$

<!-- step -->

$$
\begin{aligned}
&= -H(\pi_{\mathcal{D}}) + \mathcal{L}_{\text{SFT}}(\theta) \;\propto\; \boxed{\ \mathcal{L}_{\text{SFT}}(\theta)\ } && \text{NLL 항이 SFT 손실}
\end{aligned}
$$

같은 그래디언트, 같은 최솟값: SFT 손실을 최소화하는 것은 데이터 분포로 향하는 순방향 KL을 최소화하는 것과 같다.

---

<!-- rows: 18/82 -->
## KL 발산의 두 방향으로 보는 SFT와 강화학습

이것은 강의 7(온-정책 증류)과 매우 유사하며, 양 방향의 KL이 모두 작용합니다. 사후 학습 수식은 다시 반복됩니다:

===

<!-- row-columns: 50/50 -->
**순방향 KL** -- 초상 학습(즉, 표준 KL):

$$ D_{\mathrm{KL}}(\pi_{\mathcal{D}} \,\|\, \pi_\theta) = \mathbb{E}_{y \sim \pi_{\mathcal{D}}}\!\left[\log \tfrac{\pi_{\mathcal{D}}(y)}{\pi_\theta(y)}\right] $$

샘플은 **타겟** (고정된 데이터셋)에서 나옵니다.

*분포 전체를 포괄하는 성질*: 목표 분포가 확률을 부여한 곳에서 $\pi_\theta \to 0$이면 손실이 발산하므로 모델은 그 모든 경우에 확률을 부여해야 합니다.

|||

<!-- step -->

**역방향 KL** -- 강화학습:

$$ D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_\star) = \mathbb{E}_{y \sim \pi_\theta}\!\left[\log \tfrac{\pi_\theta(y)}{\pi_\star(y)}\right] $$

샘플은 **정책 자체**에서 나옵니다.

*최빈값을 찾는 성질*: 모델이 확률을 부여한 곳에만 페널티가 적용되므로 보상이 높은 최빈값에 집중합니다.

---

<!-- rows: 18/82 -->
## 강의 7 복습: 지식 증류에서도 쓰이는 KL의 두 방향

강의 7의 증류 수식에서 목표 분포 자리에 교사 모델 $\pi_T$을 넣었습니다. 학생 모델에서 응답을 샘플링하므로 KL 발산의 **왼쪽**에 $\pi_\theta$이 옵니다.

===

<!-- row-columns: 50/50 -->
**오프라인 지식 증류와 SFT**(순방향 KL): *교사 모델*의 분포 $z \sim \pi_T$에 대해 기댓값을 계산합니다(**오프-정책**: 고정된 교사 데이터셋 사용).

$$ D_{\mathrm{KL}}(\pi_T \,\|\, \pi_\theta) = \mathbb{E}_{z \sim \pi_T}\!\left[\log\frac{\pi_T(z)}{\pi_\theta(z)}\right] $$

*분포 전체를 포괄하는 성질*: **교사 모델**의 확률로 가중합니다. 교사가 확률을 부여한 곳에서 $\pi_\theta \to 0$이면 로그 비율이 발산하므로 학생은 교사가 생성할 수 있는 모든 응답을 포괄해야 합니다.

|||

<!-- step -->

**온-정책 증류**(역방향 KL): *학생 모델*의 분포 $z \sim \pi_\theta$에 대해 기댓값을 계산합니다(**온-정책**: 학습 중인 모델에서 표본 추출).

$$ D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_T) = \mathbb{E}_{z \sim \pi_\theta}\!\left[\log\frac{\pi_\theta(z)}{\pi_T(z)}\right] $$

*최빈값을 찾는 성질*: **학생 모델**의 확률로 가중합니다. 학생이 교사가 선호하지 않는 응답에 확률을 부여할 때만 페널티를 받으므로 교사 분포의 최빈값에 집중합니다. 강의 7에서 미뤄 둔 *역방향 KL의 장점*을 여기서 살펴봅니다.

---

<!-- layout: section-break -->
<!-- align: center -->

## 3부: 강화학습이 일반화에 더 유리한 이유

---

<!-- cite-right: chu2025sft -->
## "SFT를 통해 기억하고, RL을 통해 일반화한다"

제어된 연구: 하나의 작업에 사후 학습을 수행하고, 규칙 이동(즉, 문제에 작은 수정을 가해 이상 분포를 테스트) 하여 평가한다. [@chu2025sft].

- **일반 포인트**: $+,-,\times,\div$과 네 장의 카드를 결합해 24를 만들기; 얼굴 카드 규칙 이동을 테스트(학습: J/Q/K = 10; 평가: 11/12/13).
- **V-IRL**: 시각 탐색; 절대 방향(북/동)에서 상대 방향(왼쪽/오른쪽)으로의 이동을 테스트한다.

V-IRL에서 분포 외 정확도는 강화학습을 거치면 **80.8%에서 91.8%로 상승**합니다. SFT를 거치면 **80.8%에서 1.3%로 하락**해 기본 모델이 갖고 있던 공간 추론 능력을 잃습니다.

강화학습 기반 사후 학습은 온-정책 구조만으로도 *암묵적* 정규화를 제공한다. SFT는 더 취약하다.

논문: [arxiv.org/abs/2501.17161](https://arxiv.org/abs/2501.17161)

---

## 어느 방향으로 학습해야 덜 잊을까?

단순하게 생각하면 순방향 KL은 *분포 전체를 포괄*하므로 SFT가 모든 최빈값을 보존하고, 강화학습은 최빈값 하나에 집중해 나머지는 잊어야 합니다.

이 직관은 맞는가?

---

<!-- img-fill -->
<!-- cite-right: chen2025retainingdoingroleonpolicy -->
## 어느 방향으로 학습해야 덜 잊을까?

이 직관은 단일 모드 정책을 가정하고 있다 -- LLM은 다모드다. 논문: [arxiv.org/abs/2510.18874](https://arxiv.org/abs/2510.18874)

![](assets/retaining_by_doing_mode_intuition.png)

---

<!-- rows: 50/50 -->
<!-- cite-right: shenfeld2026rls -->
## 같은 성능에서 KL 발산이 더 작은 강화학습

> *새로운 작업에 대한 많은 고보상 솔루션 중, 온-정책 방법(예: 강화학습)은 KL 발산에서 원래 정책에 가까운 솔루션을 더 선호한다.*

- 망각 정도는 KL 발산의 변화와 밀접하게 연결됩니다. **새 과제의 데이터**로 $\text{망각} \approx f\!\left(\mathbb{E}_{x \sim \tau}\!\left[D_{\mathrm{KL}}\!\left(\pi_0 \,\|\, \pi\right)\right]\right)$과 $R^2 = 0.96$을 측정하면 적은 비용으로 망각을 예측할 수 있습니다.
- 요소별 제거 실험 결과, **온-정책 데이터만으로 차이가 모두 설명됐습니다**. 음의 그래디언트는 뚜렷한 영향을 주지 않았습니다. 논문: [arxiv.org/abs/2509.04259](https://arxiv.org/abs/2509.04259)

===

![새 과제를 해결하는 정책 중 강화학습은 기본 모델과의 KL 발산이 가장 작은 정책으로 수렴합니다. 새 과제의 성능이 같을 때 기존 과제의 성능을 더 잘 유지합니다. Shenfeld 등(2026, CC-BY)](assets/rl_razor_motivation.png)

---

<!-- layout: section-break -->
<!-- align: center -->

## 4부: 최적화를 제어하는 다른 방법

---

<!-- animate: bullets -->
## 실제로 사용되는 다른 정규화 기법

이들은 대부분 구조적 요소에 해당한다: 한 설정에서 안정성을 위해 추가되었고, 다음 모델 생성 과정에서 간단히 제거되었다.

- **사전 학습 다음 토큰 예측 그래디언트** (InstructGPT): 목적에 $\gamma\, \mathbb{E}_{x \sim \mathcal{D}_{\text{pretrain}}}\left[\log \pi_{\text{RL}}(x)\right]$을 추가하여 "공개 NLP 데이터셋에서의 성능 하락을 해결"한다. [@ouyang2022training].
- **DPO에 NLL 추가**: $\mathcal{L}_{\text{DPO+NLL}} = \mathcal{L}_{\text{DPO}} + \alpha\, \mathcal{L}_{\text{NLL}}$을 쓰면 선호 응답의 상대적 우위뿐 아니라 절대적인 가능도도 높게 유지할 수 있습니다. [@pang2024iterative].
- **마진 손실** (Llama 2 보상 모델): $-\log \sigma\!\left(r_{\theta}(y_c) - r_{\theta}(y_r) - m(y_c, y_r)\right)$에서 마진 $m$은 애너터의 평가 차이에서 유래하며, 강의 8에서 언급된 리커트 척도에서 유래한다. [@touvron2023llama].



---

<!-- animate: bullets -->
## 2026년: 신뢰 영역과 KL 제약의 변화

도구를 사용하면서 정규화의 역할이 달라지고 있습니다. 에이전트 학습에서는 참조 모델과의 KL 발산에 부과하던 페널티가 사라지는 추세입니다.

- GLM-5는 "강화학습으로 성능을 더 빠르게 높이기 위해" 이 항을 없앴습니다 [@glm5team2026glm5]. Kimi도 K2부터 K3까지 KL 페널티와 참조 정책을 모두 쓰지 않습니다. [@moonshot2026kimik3].
- 우리의 TMax 종단 에이전트 레시피에서는 이 균형을 평가했다. 작은 KL 값은 붕괴의 심각성을 줄였으나 보상은 감소했기 때문에 최종 레시피는 $\beta = 0$ [@ivison2026tmax].
- TMax 논문에 따르면 20턴 이상 이어지는 궤적, 비동기 및 부분 롤아웃, 학습과 추론 엔진의 차이 때문에 초기 모델보다 *샘플러*와의 차이가 더 큰 문제가 됩니다. 어시스턴트 응답이 5회 미만일 때는 불안정성이 없었고 10회를 넘자 커졌습니다 [@ivison2026tmax].

---

<!-- rows: 22/78 -->
<!-- cite-right: qi2026dppo -->
## 샘플링 분포 위의 신뢰 영역

**DPPO** (Divergence Proximal Policy Optimization)는 롤아웃과 학습 정책 간의 *직접 추정*된 발산(이진 전체 변이)을 사용하여 토큰을 마스킹하고, PPO의 토큰별 비율 클립 대신 한다. [@qi2026dppo].

===

<!-- row-columns: 55/45 -->
토큰별 비율은 그 발산의 노이즈를 가진 하나의 샘플 추정치이다. GLM의 IcePop [@glm5team2026glm5]과 Kimi의 로그 비율 구간 [@moonshot2026kimik3]은 동일한 작업을 수행: 그래디언트 마스킹, 클립 없음.

오늘날 정규화의 눈은 여기에 있다 — KL 제약보다는 알고리즘 기반 업데이트.

|||

![DPPO 논문에서의 동기: 같은 롤아웃 토큰에 대해, 각 토큰 확률 비율(왼쪽)은 낮은 확률에서는 폭발하지만, 직접 추정한 TV 발산(오른쪽)은 안정됨. Qi et al., 2026.](assets/dppo-ratio-vs-tv.png)

---

## 요약

- KL 제약은 명시적인 제어임: **역방향 KL** 은 정책의 자체 샘플을 기반으로 추정됨.
- KL 정규화된 강화학습 목적함수는 역방향 KL 최소화를 의미하며, 보상 그래디언트 조정된 참조 정책 방향으로 모드를 탐색함. 반면 SFT는 데이터 방향으로 질량을 포괄하는 방향임.
- 패널티 없이도 온-정책 강화학습은 암묵적으로 정규화된다 -- SFT는 기억하며, RL은 일반화한다.

검증 가능한 보상은 보상 모델보다 훨씬 과최적화를 피하기 쉽다! 따라서 정규화 방식이 변화하고 KL 패널티는 더 작은 역할을 한다.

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

|||

7. 합성 데이터와 현대 사후 학습 방법 *(12장)*
8. 선호도와 선호도 데이터 *(10~11장)*
9. 과최적화와 RLHF의 좋지 않은 평판 *(14장, 부록 B)*
10. **정규화** *(15장, 이번 강의)*
11. **평가** *(16장, 다음 강의 예정)*
12. **도구 사용 기초** *(13장, 잠정)*

---

<!-- rows: 85/15 -->
## 감사합니다

질문과 토론을 환영합니다!

강좌를 구독하거나 주변에 공유해 주시면 더 많은 분에게 알리는 데 큰 도움이 됩니다.

연락처: nathan@natolambert.com

뉴스레터: [interconnects.ai](https://www.interconnects.ai/)

**rlhfbook.com**

===

```builtwith
repo: natolambert/colloquium
```
