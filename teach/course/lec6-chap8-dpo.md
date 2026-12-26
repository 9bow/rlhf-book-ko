---
lang: ko
title: "강의 6. 직접 선호 최적화"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 6"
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
---

<!-- Source note: build with `make teach`, which copies assets/ into the output. A single-file `colloquium build -o ...` does NOT copy assets/, so the meme + displacement images 404 in that standalone build. -->
<!-- Reveal convention: each derivation step is a run of duplicate slides with identical title; one aligned line (with its reason) is appended per slide so equations build up in place and the layout never recenters. Every equation from chapter 8 is shown. -->

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 6. 직접 선호 최적화

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(8장 직접 정렬 알고리즘)</p>

---

<!-- animate: bullets -->
## DPO가 여전히 중요한 이유

직접 선호 최적화 논문 [@rafailov2024direct]은 RLHF 및 사후 학습 연구의 접근성 확대를 이끌었다.
다음은 맥락입니다:
- 2023년 5월 DPO 논문이 발표되었을 때, 많은 그룹들이 RLHF 파이프라인의 오픈소스 재현을 성공적으로 수행하기 어려웠습니다. 대부분의 "정렬된" 모델은 단순히 SFT에 불과했습니다.
- DPO가 작동할 수 있는 적절한 데이터와 설정을 찾기까지는 2023년 말까지 걸렸습니다.
- Zephyr-Beta, Tülu 2 및 기타 모델들이 개방되어, 사후 학습 연구의 문이 열렸습니다. 2024년 DPO 방법을 반복하는 것은 2025년 강화학습 방법이나 2026년 도구 사용 방법과 비슷한 흥미를 제공했습니다.
- **용어 참고:** 정적 선호 데이터에서 DPO처럼 작동하는 알고리즘들을 **직접 정렬 알고리즘**(DAAs)이라고 부릅니다. 이름이 잘 붙지 않았지만, 다양한 변형이 존재한다는 점을 알 수 있습니다!

---

<!-- img-align: center -->
## DPO 논쟁 (DPO vs 강화학습)

![DPO가 발표된 후 RLHF와 선호도 학습에 있어 최적의 방법에 대한 치열한 논쟁이 일어났습니다. 메모 캐리트: 톰 골드스타인.](assets/dpo_meme.jpeg)

---

<!-- columns: 50/50 -->
## 이 강의

우리는 **직접 선호 최적화**(DPO)를 처음부터 도출해 보고, 실제 적용 방법을 살펴보겠습니다.

DPO의 약속:

- 분리된 보상 모델 없음
- 강화학습 루프 없음
- 선호도 쌍에 대한 단일, 직접 미분 가능한 손실만

|||

계획은 네 단계로:

1. RLHF 목표를 위한 **최적 정책**을 해결
2. 그것을 역으로 정책에 대한 **보상 함수**로 표현
3. 그것을 **브래들-테리** 선호 모델에 삽입
4. **DPO 손실**과 **그래디언트** 유도

*라파이로프 등, 2023 — "당신의 언어 모델은 비밀리에 보상 모델이다"* [@rafailov2024direct].

---

<!-- rows: 60/40 -->
## 복습: 학습 과정에서 DPO를 적용하는 시점

<!-- row-columns: 48/52 -->
전통적인 RLHF는 세 가지 구성 요소를 포함한다:

1. 인간의 선호도 쌍을 수집한다
2. 보상 모델 $r_\phi(x,y)$을 학습한다
3. RL(예: PPO)을 통해 정책을 $r_\phi$에 대해 최적화하며 KL 제약을 부여한다

|||

DPO는 단계 2와 3을 **하나의 초과 학습 스타일 손실**로 통합한다.

우리가 증명할 핵심 인식은:

> 최적의 강화학습(RLHF) 정책과 보상 모델은 동일한 객체의 두 가지 관점이다. 만약 하나를 알고 있다면, 다른 하나는 닫힌 형태로 알 수 있다.

따라서 선호도에 직접 정책을 학습할 수 있다.

===

![현대 사후 학습은 여러 번의 피드백과 최적화를 반복한다. DPO는 그 과정에서 교체 가능하게 사용되는 최적화 방법 중 하나이다.](assets/rlhf-complex.png)

---

<!-- columns: 55/45 -->
## 한눈에 보는 DPO 유도 과정

전체 도출은 두 개의 객체에 집중된다.

**최적 정책** — RLHF 해답의 닫힌 형태:

$$ \pi^{*}(y\mid x) = \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\exp\!\big(\tfrac{1}{\beta} r(x,y)\big) $$

**DPO 손실** — 실제로 학습하는 것:

$$ \mathcal{L}_{\text{DPO}} = -\mathbb{E}\Big[\log\sigma\big(\beta\log\tfrac{\pi_{\theta}(y_c\mid x)}{\pi_{\text{ref}}(y_c\mid x)} - \beta\log\tfrac{\pi_{\theta}(y_r\mid x)}{\pi_{\text{ref}}(y_r\mid x)}\big)\Big] $$

|||

실제로는 그 손실은 몇 줄에 불과하다.

```python
pi_logratios  = policy_chosen_logps  - policy_rejected_logps
ref_logratios = reference_chosen_logps - reference_rejected_logps
logits = pi_logratios - ref_logratios
losses = -F.logsigmoid(beta * logits)
```

여기부터 이전까지의 모든 내용은 이 손실이 적절한 이유를 설명한다.

---

<!-- layout: section-break -->
<!-- align: center -->

## DPO 유도(1/4): 최적 정책 구하기

---

<!-- valign: top -->
<!-- align: center -->
## RLHF 최적화 문제에서 시작

$$
\begin{aligned}
 & \max_{\pi}\ \mathbb{E}_{x\sim\mathcal{D},\,y\sim\pi}\big[\,r(x,y)\,\big] - \beta\,\mathcal{D}_{\text{KL}}\big(\pi \,\|\, \pi_{\text{ref}}\big) && \text{RLHF 목적 함수}
\end{aligned}
$$

이 방정식을 만족하는 $\pi$을 찾고자 한다! 그러나 강화학습 없이.

---

<!-- valign: top -->
<!-- title: center -->
## KL 항을 기댓값 안으로 옮기기

$$
\begin{aligned}
 & \max_{\pi}\ \mathbb{E}_{x\sim\mathcal{D},\,y\sim\pi}\big[\,r(x,y)\,\big] - \beta\,\mathcal{D}_{\text{KL}}\big(\pi \,\|\, \pi_{\text{ref}}\big) && \text{RLHF 목적 함수}\\[6pt]
={}& \max_{\pi}\ \mathbb{E}\Big[\, r(x,y) - \beta\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} \,\Big] && \text{KL 전개}=\mathbb{E}_{x\sim\mathcal{D},y\sim\pi}\big[\log\tfrac{\pi}{\pi_{\text{ref}}}\big]
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## KL 항을 기댓값 안으로 옮기기

$$
\begin{aligned}
 & \max_{\pi}\ \mathbb{E}_{x\sim\mathcal{D},\,y\sim\pi}\big[\,r(x,y)\,\big] - \beta\,\mathcal{D}_{\text{KL}}\big(\pi \,\|\, \pi_{\text{ref}}\big) && \text{RLHF 목적 함수}\\[6pt]
={}& \max_{\pi}\ \mathbb{E}\Big[\, r(x,y) - \beta\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} \,\Big] && \text{KL 전개}=\mathbb{E}_{x\sim\mathcal{D},y\sim\pi}\big[\log\tfrac{\pi}{\pi_{\text{ref}}}\big]\\[6pt]
={}& \max_{\pi}\Big( \mathbb{E}[r(x,y)] - \beta\,\mathbb{E}\big[\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)}\big] \Big) && \text{두 항으로 분리}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 최소화로 전환 및 정리

$$
\begin{aligned}
 & \max_{\pi}\Big( \mathbb{E}[r(x,y)] - \beta\,\mathbb{E}\big[\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)}\big] \Big) && \text{앞에서 구한 식}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 최소화로 전환 및 정리

$$
\begin{aligned}
 & \max_{\pi}\Big( \mathbb{E}[r(x,y)] - \beta\,\mathbb{E}\big[\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)}\big] \Big) && \text{앞에서 구한 식}\\[6pt]
={}& \min_{\pi}\Big( -\mathbb{E}[r(x,y)] + \beta\,\mathbb{E}\big[\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)}\big] \Big) && \text{곱할 값: } -1:\ \max\to\min
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 최소화로 전환 및 정리

$$
\begin{aligned}
 & \max_{\pi}\Big( \mathbb{E}[r(x,y)] - \beta\,\mathbb{E}\big[\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)}\big] \Big) && \text{앞에서 구한 식}\\[6pt]
={}& \min_{\pi}\Big( -\mathbb{E}[r(x,y)] + \beta\,\mathbb{E}\big[\log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)}\big] \Big) && \text{곱할 값: } -1:\ \max\to\min\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\Big[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) \,\Big] && \text{양변을 }\beta\text{로 나눈 후 정리}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- align: center -->
<!-- animate: bullets -->
## 최적화할 항을 하나의 로그 비율로 묶기

이전에서 끝난 지점에서부터 시작하고, $\tfrac{1}{\beta} r = \log e^{\,r/\beta}$을 사용하여 괄호를 하나의 로그 비율로 정리한다.

$$
\begin{aligned}
 & \min_{\pi}\ \mathbb{E}\Big[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) \,\Big] && \text{앞에서 구한 식}\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\Big[\, \log\frac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)\,e^{\,r(x,y)/\beta}} \,\Big]
\end{aligned}
$$

- 이제 $\pi$을 **보상에 따라 가중치를 조정한 참조 분포** $\pi_{\text{ref}}\,e^{r/\beta}$과 비교합니다. 각 응답 확률에 보상이 높을수록 커지는 $e^{r/\beta}$를 곱합니다. 조정 강도는 $\beta$으로 정합니다.
- 목표가 확률 분포 $q$이라면 $\min_{\pi}$은 **KL 발산** $\mathbb{E}_{y\sim\pi}\!\big[\log\tfrac{\pi}{q}\big] = \mathcal{D}_{\text{KL}}(\pi\,\|\,q)$가 됩니다. 그러면 최솟값을 주는 해를 *정확한* 닫힌 형태([기브스 부등식](https://en.wikipedia.org/wiki/Gibbs%27_inequality))로 구할 수 있습니다.

---

<!-- valign: top -->
<!-- align: center -->
## 분배 함수 $Z(x)$ 도입

우리는 $\min_{\pi}\ \mathbb{E}_{y\sim\pi}\Big[\, \log\frac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)\,e^{\,r(x,y)/\beta}} \,\Big]$을 최소화한다.

왜 $\pi$이 그 분자와 일치해야 하는가?

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$ 도입

우리는 $\min_{\pi}\ \mathbb{E}_{y\sim\pi}\Big[\, \log\frac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)\,e^{\,r(x,y)/\beta}} \,\Big]$을 최소화한다.

왜 $\pi$이 그 분자와 일치해야 하는가? $\mathbb{E}_{y\sim\pi}\big[\log\tfrac{\pi}{q}\big]$이 **KL 발산**이기 때문이다 $\mathcal{D}_{\text{KL}}(\pi\,\|\,q)$ — 즉 $\ge 0$이며, $0$에만 해당된다. 따라서 최소화되는 것은 분자에 있는 $\pi = q$에 해당하는 분포 $q$이다.

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$ 도입

우리는 $\min_{\pi}\ \mathbb{E}_{y\sim\pi}\Big[\, \log\frac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)\,e^{\,r(x,y)/\beta}} \,\Big]$을 최소화한다.

왜 $\pi$이 그 분자와 일치해야 하는가? $\mathbb{E}_{y\sim\pi}\big[\log\tfrac{\pi}{q}\big]$이 **KL 발산**이기 때문이다 $\mathcal{D}_{\text{KL}}(\pi\,\|\,q)$ — 즉 $\ge 0$이며, $0$에만 해당된다. 따라서 최소화되는 것은 분자에 있는 $\pi = q$에 해당하는 분포 $q$이다.

문제는, 우리의 분자 $\pi_{\text{ref}}\,e^{r/\beta}$이 **확률 분포가 아니다**는 점이다 — $y$에 대해 합하면 $1$가 되지 않는다.

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$ 도입

우리는 $\min_{\pi}\ \mathbb{E}_{y\sim\pi}\Big[\, \log\frac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)\,e^{\,r(x,y)/\beta}} \,\Big]$을 최소화한다.

왜 $\pi$이 그 분자와 일치해야 하는가? $\mathbb{E}_{y\sim\pi}\big[\log\tfrac{\pi}{q}\big]$이 **KL 발산**이기 때문이다 $\mathcal{D}_{\text{KL}}(\pi\,\|\,q)$ — 즉 $\ge 0$이며, $0$에만 해당된다. 따라서 최소화되는 것은 분자에 있는 $\pi = q$에 해당하는 분포 $q$이다.

문제는, 우리의 분자 $\pi_{\text{ref}}\,e^{r/\beta}$이 **확률 분포가 아니다**는 점이다 — $y$에 대해 합하면 $1$가 되지 않는다.
분배 함수를 이용해 정규화합니다.

$$
Z(x) = \sum_{y} \pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r(x,y)\big)
\qquad (x, r\text{에 의존하며 }\pi\text{와 무관})
$$

<!-- animate: bullets -->
- 이제 $q(y\mid x) = \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,e^{\,r/\beta}$ 은 유효한 분포이다.
- 목표 함수는 진정한 $\mathcal{D}_{\text{KL}}(\pi\,\|\,q)$ 이 된다 — 정확히 $\pi = q$ 에서 최소화된다 (잠간 [기브스 부등식](https://en.wikipedia.org/wiki/Gibbs%27_inequality) 로 엄밀히 증명된다).
- 다음으로, 목적 함수 내부를 조정하여 $Z(x)$ 이 나타나도록 한다.

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$를 이용해 목적 함수 다시 쓰기

$$
\begin{aligned}
 & \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) \,\right] && \text{앞에서 구한 식}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$를 이용해 목적 함수 다시 쓰기

$$
\begin{aligned}
 & \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) \,\right] && \text{앞에서 구한 식}\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) + \log Z(x) - \log Z(x) \,\right] && \text{더할 항: } 0 = \log Z - \log Z
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$를 이용해 목적 함수 다시 쓰기

$$
\begin{aligned}
 & \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) \,\right] && \text{앞에서 구한 식}\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) + \log Z(x) - \log Z(x) \,\right] && \text{더할 항: } 0 = \log Z - \log Z\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\left[\, \big( \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} + \log Z(x) \big) - \log Z(x) - \tfrac{1}{\beta} r(x,y) \,\right] && \text{항 묶기}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 분배 함수 $Z(x)$를 이용해 목적 함수 다시 쓰기

$$
\begin{aligned}
 & \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) \,\right] && \text{앞에서 구한 식}\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\left[\, \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} - \tfrac{1}{\beta} r(x,y) + \log Z(x) - \log Z(x) \,\right] && \text{더할 항: } 0 = \log Z - \log Z\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\left[\, \big( \log\tfrac{\pi(y\mid x)}{\pi_{\text{ref}}(y\mid x)} + \log Z(x) \big) - \log Z(x) - \tfrac{1}{\beta} r(x,y) \,\right] && \text{항 묶기}\\[6pt]
={}& \min_{\pi}\ \mathbb{E}\left[\, \log\frac{\pi(y\mid x)}{\tfrac{1}{Z(x)}\pi_{\text{ref}}(y\mid x)} - \log Z(x) - \tfrac{1}{\beta} r(x,y) \,\right] && \log a + \log b = \log ab
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## 목적 함수를 KL 발산으로 변환

목적 함수의 첫 번째 항의 분모에 $\tfrac{1}{\beta} r = \log e^{\,r/\beta}$ 을 포함시킨다 (다시, 로그 법칙), 이를 $q(y\mid x) = \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,e^{\,r(x,y)/\beta}$ 이라 하고 — $y$ 위의 유효한 분포이다. 목적 함수는:

$$
\min_{\pi}\ \mathbb{E}_{x\sim\mathcal{D}}\,\mathbb{E}_{y\sim\pi}\Big[\, \log\tfrac{\pi(y\mid x)}{q(y\mid x)} - \log Z(x) \,\Big]
$$

<!-- step -->

$\log Z(x)$ 은 $y$ 에 의존하지 않으므로, 내부 기댓값에서 빼낼 수 있다:

$$
\min_{\pi}\ \mathbb{E}_{x\sim\mathcal{D}}\Big[\, \mathbb{E}_{y\sim\pi}\big[\log\tfrac{\pi(y\mid x)}{q(y\mid x)}\big] - \log Z(x) \,\Big]
$$

<!-- step -->

내부 기대치는 정확히 **KL 발산**이다, $\mathbb{E}_{y\sim\pi}\big[\log\tfrac{\pi}{q}\big] = \mathcal{D}_{\text{KL}}(\pi\,\|\,q)$:

$$
\min_{\pi}\ \mathbb{E}_{x\sim\mathcal{D}}\big[\, \mathcal{D}_{\text{KL}}\big(\pi(y\mid x)\,\|\,q(y\mid x)\big) - \log Z(x) \,\big]
$$

---

<!-- valign: top -->
<!-- title: center -->
## 깁스 부등식으로 $\pi^{*}$ 구하기

지나간 위치 — 이제 목적 함수는 KL과 $\pi$-독립적인 상수의 합이다:

$$
\min_{\pi}\ \mathbb{E}_{x\sim\mathcal{D}}\big[\, \mathcal{D}_{\text{KL}}\big(\pi(y\mid x)\,\|\,q(y\mid x)\big) - \log Z(x) \,\big]
$$

- $\log Z(x)$는 $\pi$에 의존하지 않는다 — 단지 KL 항만 최적화할 수 있다.
- KL은 $\ge 0$이고 $0$에 해당하는 경우에만 $\pi = q$([기브스 부등식](https://en.wikipedia.org/wiki/Gibbs%27_inequality))이므로 최소화 값은 $\pi^{*} = q$이다:

$$
\boxed{\ \ \pi^{*}(y\mid x) = q(y\mid x) = \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r(x,y)\big)\ \ }
$$

---

<!-- layout: section-break -->
<!-- align: center -->

## DPO 유도(2/4): 정책에서 구현에 필요한 보상 구하기

---

<!-- valign: top -->
<!-- title: center -->
## $\pi^{*}$을 역으로 풀어 암묵적 보상 구하기

$$
\begin{aligned}
 & \pi^{*}(y\mid x) = \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r^{*}(x,y)\big)  &&
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## $\pi^{*}$을 역으로 풀어 암묵적 보상 구하기

$$
\begin{aligned}
 & \log \pi^{*}(y\mid x) = \log\!\Big( \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r^{*}(x,y)\big) \Big) && \text{양변에 로그 적용}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## $\pi^{*}$을 역으로 풀어 암묵적 보상 구하기

$$
\begin{aligned}
 & \log \pi^{*}(y\mid x) = \log\!\Big( \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r^{*}(x,y)\big) \Big) && \text{양변에 로그 적용}\\[6pt]
 & \log \pi^{*}(y\mid x) = -\log Z(x) + \log \pi_{\text{ref}}(y\mid x) + \tfrac{1}{\beta} r^{*}(x,y) && \log abc = \log a+\log b+\log c
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## $\pi^{*}$을 역으로 풀어 암묵적 보상 구하기

$$
\begin{aligned}
 & \log \pi^{*}(y\mid x) = \log\!\Big( \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r^{*}(x,y)\big) \Big) && \text{양변에 로그 적용}\\[6pt]
 & \log \pi^{*}(y\mid x) = -\log Z(x) + \log \pi_{\text{ref}}(y\mid x) + \tfrac{1}{\beta} r^{*}(x,y) && \log abc = \log a+\log b+\log c\\[6pt]
 & \tfrac{1}{\beta} r^{*}(x,y) = \log \pi^{*}(y\mid x) - \log \pi_{\text{ref}}(y\mid x) + \log Z(x) && \text{정리할 변수: } r^{*}
\end{aligned}
$$

---

<!-- valign: top -->
<!-- title: center -->
## $\pi^{*}$을 역으로 풀어 암묵적 보상 구하기

$$
\begin{aligned}
 & \log \pi^{*}(y\mid x) = \log\!\Big( \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\,\exp\!\big(\tfrac{1}{\beta} r^{*}(x,y)\big) \Big) && \text{양변에 로그 적용}\\[6pt]
 & \log \pi^{*}(y\mid x) = -\log Z(x) + \log \pi_{\text{ref}}(y\mid x) + \tfrac{1}{\beta} r^{*}(x,y) && \log abc = \log a+\log b+\log c\\[6pt]
 & \tfrac{1}{\beta} r^{*}(x,y) = \log \pi^{*}(y\mid x) - \log \pi_{\text{ref}}(y\mid x) + \log Z(x) && \text{정리할 변수: } r^{*}\\[6pt]
 & r^{*}(x,y) = \beta \log \tfrac{\pi^{*}(y\mid x)}{\pi_{\text{ref}}(y\mid x)} + \beta \log Z(x) && \text{곱할 값: }\beta
\end{aligned}
$$

$$
\boxed{\ \ r^{*}(x,y) = \beta \log \tfrac{\pi^{*}(y\mid x)}{\pi_{\text{ref}}(y\mid x)} + \beta \log Z(x)\ \ }\qquad\text{\small 언어 모델은 그 자체로 보상 모델이다}
$$

---

<!-- layout: section-break -->
<!-- align: center -->

## DPO 유도(3/4): 정렬 데이터에 쓰인 브래들리-테리 선호도 모델과 연결하기

---

<!-- valign: top -->
<!-- title: center -->
## 브래들리-테리 모델을 다시 확인

두 응답 중 어느 쪽을 선호할 확률은 두 보상에 소프트맥스를 적용해 구합니다.

$$
p^{*}(y_1 \succ y_2 \mid x) = \frac{\exp\!\big(r^{*}(x,y_1)\big)}{\exp\!\big(r^{*}(x,y_1)\big) + \exp\!\big(r^{*}(x,y_2)\big)}
$$

이제 암시적 보상 $r^{*}(x,y) = \beta \log \tfrac{\pi^{*}(y\mid x)}{\pi_{\text{ref}}(y\mid x)} + \beta \log Z(x)$을 대입한다.

*새로운 분야인가요? Bradley-Terry 모델에 대한 [강의 2](https://9bow.github.io/rlhf-book-ko/teach/course/lec2-chap4-5-9/)과 [제5장: 보상 모델링](https://rlhfbook.com/c/05-reward-models.html)을 참고하세요.*

---

<!-- valign: top -->
<!-- align: center -->
## 보상식을 대입한 뒤 $Z(x)$ 소거하기

$$
p^{*}(y_1 \succ y_2 \mid x) = \frac{\exp\!\big(\beta \log \tfrac{\pi^{*}(y_1\mid x)}{\pi_{\text{ref}}(y_1\mid x)} + \beta \log Z(x)\big)}{\exp\!\big(\beta \log \tfrac{\pi^{*}(y_1\mid x)}{\pi_{\text{ref}}(y_1\mid x)} + \beta \log Z(x)\big) + \exp\!\big(\beta \log \tfrac{\pi^{*}(y_2\mid x)}{\pi_{\text{ref}}(y_2\mid x)} + \beta \log Z(x)\big)}
$$

- 각 항은 동일한 계수 $\exp(\beta \log Z(x)) = Z(x)^{\beta}$을 가진다.

<!-- step -->

$$
p^{*}(y_1 \succ y_2 \mid x) = \frac{\exp\!\big(\beta \log \tfrac{\pi^{*}(y_1\mid x)}{\pi_{\text{ref}}(y_1\mid x)}\big)}{\exp\!\big(\beta \log \tfrac{\pi^{*}(y_1\mid x)}{\pi_{\text{ref}}(y_1\mid x)}\big) + \exp\!\big(\beta \log \tfrac{\pi^{*}(y_2\mid x)}{\pi_{\text{ref}}(y_2\mid x)}\big)}
$$

- $e^{a+b}=e^a e^b$을 분해하고 공통된 $Z(x)^{\beta}$을 약화하여 — **불가해하는 항이 사라졌다**.

---

<!-- valign: top -->
<!-- title: center -->
## 분자와 분모를 나눠 시그모이드 형태로 정리하기

$\Delta_i = \beta \log \tfrac{\pi^{*}(y_i\mid x)}{\pi_{\text{ref}}(y_i\mid x)}$을 작성하면, 약화된 형태는 $p^{*} = \dfrac{e^{\Delta_1}}{e^{\Delta_1} + e^{\Delta_2}}$이다. 분자와 분모에 $e^{-\Delta_1}$를 곱한다:

$$
p^{*}(y_1 \succ y_2 \mid x) = \frac{e^{\Delta_1}\,e^{-\Delta_1}}{e^{\Delta_1}\,e^{-\Delta_1} + e^{\Delta_2}\,e^{-\Delta_1}} = \frac{1}{1 + e^{\,\Delta_2 - \Delta_1}}
$$

- 분자에는 $1$이 된다; 분모에는 **차이** $\Delta_2 - \Delta_1$의 지수 형태가 있다.

<!-- step -->

$\sigma(z) = \tfrac{1}{1+e^{-z}}$을 사용하면 이는 시그모이드($\Delta_i = \beta \log \tfrac{\pi^{*}(y_i\mid x)}{\pi_{\text{ref}}(y_i\mid x)}$) 형태이다:

$$
\boxed{\ \ p^{*}(y_1 \succ y_2 \mid x) = \sigma\!\Big(\beta \log \tfrac{\pi^{*}(y_1\mid x)}{\pi_{\text{ref}}(y_1\mid x)} - \beta \log \tfrac{\pi^{*}(y_2\mid x)}{\pi_{\text{ref}}(y_2\mid x)}\Big)\ \ }
$$

- 두 로그비율의 차이의 시그모이드 — 브래들-테리 모델, 정책을 보상 모델로 대체함.

---

<!-- layout: section-break -->
<!-- align: center -->

## DPO 유도(4/4): 손실 함수와 그래디언트

---

<!-- valign: top -->
<!-- title: center -->
## DPO 손실

관측된 선호도($y_c \succ y_r$)의 음의 로그 가능도를 최소화합니다. 즉, 관측된 선호가 나타날 확률을 높입니다.

$$
\mathcal{L}_{\text{DPO}}(\pi_{\theta};\pi_{\text{ref}}) = -\,\mathbb{E}_{(x,y_c,y_r)\sim\mathcal{D}}\big[ \log p(y_c \succ y_r \mid x) \big]
$$

<!-- step -->

$p$의 시그모이드 형태를 대입, 학습 가능한 정책 $\pi_{\theta}$을 암시적 보상으로 사용.

$$
\mathcal{L}_{\text{DPO}} = -\,\mathbb{E}_{(x,y_c,y_r)\sim\mathcal{D}}\Big[ \log \sigma\big(\beta \log \tfrac{\pi_{\theta}(y_c\mid x)}{\pi_{\text{ref}}(y_c\mid x)} - \beta \log \tfrac{\pi_{\theta}(y_r\mid x)}{\pi_{\text{ref}}(y_r\mid x)}\big) \Big]
$$

이것은 직접 미분 가능 — **보상 모델 없이, 샘플링 없이, 강화학습 루프 없음.**

---

<!-- valign: top -->
<!-- title: center -->
## DPO 그래디언트

이전 손실 함수의 그래디언트를 먼저 구함.

$$
\nabla_{\theta}\mathcal{L}_{\text{DPO}} = -\,\nabla_{\theta}\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \log \sigma\big(\beta \log \tfrac{\pi_{\theta}(y_c\mid x)}{\pi_{\text{ref}}(y_c\mid x)} - \beta \log \tfrac{\pi_{\theta}(y_r\mid x)}{\pi_{\text{ref}}(y_r\mid x)}\big) \Big]
$$

$u = \big(\beta \log \tfrac{\pi_{\theta}(y_c\mid x)}{\pi_{\text{ref}}(y_c\mid x)} - \beta \log \tfrac{\pi_{\theta}(y_r\mid x)}{\pi_{\text{ref}}(y_r\mid x)}\big)$ — $\sigma$ 내부의 항.

<!-- step -->

내부 연산 $\tfrac{d}{dz}\log\sigma(z) = \tfrac{\sigma'(z)}{\sigma(z)}$부터 연쇄 법칙을 적용합니다.

$$
\nabla_{\theta}\mathcal{L}_{\text{DPO}} = -\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \tfrac{\sigma'(u)}{\sigma(u)}\,\nabla_{\theta} u \Big]
$$

<!-- step -->

$\sigma'(u) = \sigma(u)\big(1-\sigma(u)\big)$을 대입하고 $\sigma(u)$을 소거합니다.

$$
\nabla_{\theta}\mathcal{L}_{\text{DPO}} = -\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \tfrac{\sigma(u)\big(1-\sigma(u)\big)}{\sigma(u)}\,\nabla_{\theta} u \Big] = -\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \big(1-\sigma(u)\big)\,\nabla_{\theta} u \Big]
$$

---

<!-- valign: top -->
<!-- title: center -->
## DPO 그래디언트

$$
\nabla_{\theta}\mathcal{L}_{\text{DPO}} = -\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \big(1-\sigma(u)\big)\,\nabla_{\theta} u \Big]
$$

대칭 관계 $1-\sigma(u) = \sigma(-u)$을 이용해 인수의 부호를 바꾸면 다음과 같이 간단해집니다.

$$
\nabla_{\theta}\mathcal{L}_{\text{DPO}} = -\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \sigma(-u)\,\nabla_{\theta} u \Big]
$$

<!-- step -->

$-u = \beta\log\tfrac{\pi_{\theta}(y_r\mid x)}{\pi_{\text{ref}}(y_r\mid x)} - \beta\log\tfrac{\pi_{\theta}(y_c\mid x)}{\pi_{\text{ref}}(y_c\mid x)}$일 때 $u$을 미분합니다. $\pi_{\theta}$만 $\theta$에 의존합니다. $\pi_{\text{ref}}$는 고정되어 있어 $\log$ 항은 사라집니다.

$$
\nabla_{\theta} u = \beta\big[\nabla_{\theta}\log\pi_{\theta}(y_c\mid x) - \nabla_{\theta}\log\pi_{\theta}(y_r\mid x)\big]
$$

<!-- step -->

$\nabla_{\theta} u$을 대입하고 $\sigma(-u)$을 모두 풀어 씁니다.

$$
\nabla_{\theta}\mathcal{L}_{\text{DPO}} = -\,\beta\,\mathbb{E}_{(x,y_c,y_r)}\Big[ \sigma\big(\beta\log\tfrac{\pi_{\theta}(y_r\mid x)}{\pi_{\text{ref}}(y_r\mid x)} - \beta\log\tfrac{\pi_{\theta}(y_c\mid x)}{\pi_{\text{ref}}(y_c\mid x)}\big)\,\big[\nabla_{\theta}\log\pi_{\theta}(y_c\mid x) - \nabla_{\theta}\log\pi_{\theta}(y_r\mid x)\big] \Big]
$$

---

<!-- valign: top -->
<!-- title: center -->
<!-- animate: bullets -->
## DPO 그래디언트

$$
\begin{aligned}
\nabla_{\theta}\mathcal{L}_{\text{DPO}} &= -\,\beta\, \mathbb{E}_{(x,y_c,y_r)}\Big[\, \underbrace{w}_{\text{오차 크기}} \cdot \big( \nabla_{\theta}\log\pi_{\theta}(y_c\mid x) - \nabla_{\theta}\log\pi_{\theta}(y_r\mid x) \big)\,\Big] \\[6pt]
&\hspace{6em}\text{단,}\quad w = \sigma\big(r_\theta(x,y_r) - r_\theta(x,y_c)\big)
\end{aligned}
$$

- 모델이 *더 크게 틀릴수록* 가중치 $w \in (0,1)$이 커집니다. 비선호 응답을 선호 응답보다 높게 평가하면 손실이 커집니다.
- **괄호 안의 그래디언트 차이**는 $y_c$의 가능도를 높이고 $y_r$의 가능도를 낮춥니다.
- $\beta$로 업데이트 크기를 조절해 응답의 순위를 맞추는 것과 $\pi_{\text{ref}}$에서 크게 벗어나지 않는 것 사이의 균형을 잡습니다. RLHF 목적 함수의 KL 페널티에서 유래한 계수입니다.

---

<!-- rows: 55/45 -->
<!-- title: center -->
## DPO 유도 과정 요약

$$
\begin{aligned}
\textbf{Objective} \;&:\; \max_{\pi}\, \mathbb{E}\big[r(x,y)\big] - \beta\, \mathcal{D}_{\text{KL}}(\pi \,\|\, \pi_{\text{ref}}) \\[4pt]
\Rightarrow\ \textbf{최적 정책} \;&:\; \pi^{*}(y\mid x) = \tfrac{1}{Z(x)}\,\pi_{\text{ref}}(y\mid x)\exp\!\big(\tfrac{1}{\beta} r(x,y)\big) \\[4pt]
\Rightarrow\ \textbf{암묵적 보상} \;&:\; r^{*}(x,y) = \beta \log \tfrac{\pi^{*}(y\mid x)}{\pi_{\text{ref}}(y\mid x)} + \beta \log Z(x) \\[4pt]
\Rightarrow\ \textbf{Bradley-Terry} \;&:\; p^{*}(y_1 \succ y_2) = \sigma\!\big(r^{*}(x,y_1) - r^{*}(x,y_2)\big)\ \ (Z \text{ 소거}) \\[4pt]
\Rightarrow\ \textbf{DPO 손실} \;&:\; -\log \sigma\!\big(\beta \log \tfrac{\pi_{\theta}(y_c)}{\pi_{\text{ref}}(y_c)} - \beta \log \tfrac{\pi_{\theta}(y_r)}{\pi_{\text{ref}}(y_r)}\big)
\end{aligned}
$$

===

보상 모델은 사전에 구축할 필요가 없었습니다 — 전부 정책 내부에 숨어 있었습니다.

---

<!-- layout: section-break -->
<!-- align: center -->

## DPO의 약점, 변형 및 구현 세부사항

---

<!-- columns: 55/45 -->
## 주의할 점: 선호 응답의 확률도 낮아질 수 있다

DPO 손실은 선택된 것과 거부된 것의 로그 비율 사이의 **마진**만을 중요하게 여깁니다 — 절대값보다는 그 차이를 중요시합니다.
따라서 모델은 선택된 확률도 감소하더라도, 거부된 확률을 더 **빠르게** 낮추어 손실을 줄일 수 있습니다.

유도 과정에서 분배 함수 $Z(x)$가 이 역할을 합니다.

- 이를 **가능도 이동**(likelihood displacement)이라고 합니다 [@razin2024unintentional] [@ren2024learning]. 학습에서 다루지 않은 분포 밖의 행동으로 확률이 옮겨 갈 수 있다는 설명입니다.
- 일부 실천가들은 선택된 응답에 SFT 항을 추가하거나, Cal-DPO [@xiao2024cal]/AlphaPO와 같은 수정 기법을 사용하는 이유. [@gupta2025alphapo].


|||

![DPO에서 가능도가 이동하는 방식](assets/dpo_displacement.png)

<!-- step -->

**실제 실행 시:** [Olmo 1B DPO](https://wandb.ai/rlhf-book/core/runs/fzy8k8go) — 선택/거부 보상 마진이 넓어지지만, *선택된* 로그 확률 자체는 여전히 하락할 수 있음.


---

## 매개변수 $\beta$와 고정 KL 항

$\beta$는 KL 제약의 강도를 보상 최대화와 비교하여 설정합니다:

- **큰 $\beta$** → 정책은 $\pi_{\text{ref}}$에 가까이 유지되며 거의 움직이지 않습니다.
- **작은 $\beta$** → 정책이 벗어날 수 있으며 **과최적화**가 가능합니다.

중요하게, DPO의 최종 KL 거리는 **정적**입니다: 데이터셋과 선택한 $\beta$에 따라 도출되는 최적 해로 바로 이동합니다.
온라인 강화학습은 새로 샘플된 배치와 각 샘플당 KL 페널티에 기반하여 단계를 진행하며, 일부 강화학습은 동적으로 조정되는 KL 제어기를 포함합니다.

---

<!-- valign: top -->
## 정렬 알고리즘의 다양함: 여러 가지 접근 방식

각 변형은 손실을 조정하여 한계를 해결한다 — 보통 한 줄의 변경만으로 이루어진다. 나는 모든 변형을 직접 정렬 알고리즘(DAA)이라고 부르기 시작했다. 초기 두 가지:

<!-- step -->

- **정체성 선호 최적화(IPO)** [@azar2024general] — 브래들리-테리 모델에서 선호 확률을 부드럽게 조정하여 과적합을 억제한다.

$$ \mathcal{L}_{\text{IPO}} = \mathbb{E}_{(x,y_w,y_l)}\!\left[\left(\log\tfrac{\pi_\theta(y_w\mid x)\,\pi_{\text{ref}}(y_l\mid x)}{\pi_\theta(y_l\mid x)\,\pi_{\text{ref}}(y_w\mid x)} - \tfrac{1}{2\beta}\right)^2\right] $$

<!-- step -->

- **보수적 DPO(cDPO)** [@rafailov2024direct] (원래 DPO 논문에서 제안) — 선호 라벨이 노이즈를 포함하고(확률 $\varepsilon$로 뒤집힌다) 그에 따라 손실 타겟을 부드럽게 조정한다.

<!-- step -->

- **Offset DPO (ODPO)** [@amini2024direct] — 선택된 응답이 거부된 응답보다 마진 오프셋을 넘어야 하며, 선호도의 강도에 따라 스케일링됨.

---

<!-- valign: top -->
## 정렬 알고리즘의 다양함: 여러 가지 접근 방식

참조 모델을 완전히 제거하는 두 가지 더:

<!-- step -->

- **Odds Ratio Preference Optimization (ORPO)** [@hong2024reference] — 선택된 응답에 대한 오즈 비율 편향을 추가하여 SFT 손실에 직접 포함시킴. 오즈 비율은 $\pi_\theta$만을 사용하여 참조 모델을 제거할 수 있음.

$$ \mathcal{L}_{\text{ORPO}} = \mathcal{L}_{\text{SFT}} - \lambda\,\mathbb{E}\!\left[\log \sigma\!\left(\log \tfrac{\text{odds}_\theta(y_w\mid x)}{\text{odds}_\theta(y_l\mid x)}\right)\right], \quad \text{odds}_\theta(y) = \tfrac{\pi_\theta(y)}{1-\pi_\theta(y)} $$

<!-- step -->

- **단순 선호 최적화**(SimPO) [@meng2025simpo]: 보상을 길이로 정규화한 평균 로그 확률로 바꾸고 목표 마진 $\gamma$을 둡니다. $\tfrac{1}{|y|}$는 길이 정규화 항이고 $\gamma$은 목표 마진입니다. $\pi_{\text{ref}}$는 쓰지 않습니다.

$$ \mathcal{L}_{\text{SimPO}} = -\mathbb{E}\!\left[\log \sigma\!\left(\tfrac{\beta}{|y_w|}\log \pi_\theta(y_w\mid x) - \tfrac{\beta}{|y_l|}\log \pi_\theta(y_l\mid x) - \gamma\right)\right] $$

<!-- step -->

알고리즘의 중요성은 기반 모델과 데이터보다 훨씬 작다. 여전히 많은 논문들이 약간의 알고리즘 조정을 시도했다. 이 슬라이드에 나온 것보다 훨씬 더 많은 논문이 존재한다.

---

## 구현은 정말로 간단하다

학습 중 생성 없이, 별도의 보상 모델 없이 — 손실의 핵심은 몇 줄에 해당한다:

```python
# 정책과 고정된 참조의 로그 확률 간의 차이
pi_logratios  = policy_chosen_logps - policy_rejected_logps
ref_logratios = reference_chosen_logps - reference_rejected_logps

# 정책이 선택된 응답으로 확률 질량을 이동할 경우 양성이다
logits = pi_logratios - ref_logratios
losses = -F.logsigmoid(beta * logits)
```

**팁:** $\pi_{\text{ref}}$은 고정되어 있으므로 로그 확률을 사전 계산하고 캐싱하여 최대 메모리 사용량을 약 50% 줄일 수 있다. 참고 코드: `code/direct_alignment/`

---

<!-- animate: bullets -->
## 합성 선호도 데이터에도 적용할 수 있는 직접 정렬 알고리즘

이 알고리즘들은 피드백 데이터를 필요로 하며, 반드시 인간 피드백 데이터가 필요하지 않다 — AI 피드백도 동일하게 효과적이다

- 최근 DPO에서는 주로 성능이 높은 모델이 선호도 레이블을 붙입니다. **UltraFeedback** [@cui2023ultrafeedback]은 최초로 널리 알려진 *공개* 합성 선호도 데이터셋으로 DPO 확산에 기여했습니다. 이후 Tülu 3 [@lambert2024t], SmolLM 2 [@allal2025smollm2] 등에서 더 큰 규모로 합성 피드백을 활용했습니다.
- **온-정책 데이터** (튜닝 중인 모델의 일부 응답)는 대비 손실이 복잡한 사후 학습 절차 내에서 올바른 토큰 공간을 최적화하도록 도와줌 (이것은 Tülu 3에서 특별히 연구됨).
- **Delta Learning** [@geng2025the]: 이후 연구는 선택된 모델과 거부된 모델 사이의 *격차*가 그들이 생성한 모델보다 더 중요하다고 주장함 (예: Qwen3-32B 선택 vs Qwen3-0.6B 거부). Olmo 3에서 이를 적용함!

---

<!-- columns: 50/50 -->
## DPO와 RL: 오프라인 vs. 온라인

**DPO 및 기타 DAAs**

- 사전에 수집된 고정 데이터셋을 기반으로 학습함.
- 더 간단하고 안정적이며 데이터 조작에 빠르게 반영 가능.
- 그 데이터셋의 **범위**에 제한됨 — 약간 낮은 성능 한계가 있음.

|||

**PPO/정책 그래디언트는 온라인 학습**

- 학습 중에 새로운 응답을 생성하고 보상 모델로 점수를 부여함.
- 새로운 영역 탐색 가능 → 보통 더 높은 피크 성능 도출 [@ivison2024unpacking] [@xu2024dpo] [@tajwar2024preference].
- 더 많은 컴퓨팅 자원, 더 많은 구성 요소(기억 중 4개 모델), 더 복잡한 엔지니어링 요구

---

## 여기서 무엇을 배울 수 있을까?

많은 모델들이 DPO를 잘 사용하고 그 방법이 매우 간단하다면, 왜 이 방법이 특히 최첨단 분야에서 드물게 등장하는 것일까?

---

<!-- columns: 52/48 -->
## DPO의 오늘날 역할에 대한 가설들

- **Olmo 3** (2025년 11월) / **SmolLM 3** (2025년 7월) -- SFT 후 추론 추적 기반 DPO를 적용하여 성능을 향상시키는 간단한 파이프라인 사용
- **NVIDIA Nemotron 3** (2025년 12월) -- *혼합 선호도 최적화*: 생성 보상 모델이 점수화한 데이터에 대해 사후 학습 단계에서 DPO와 이진 분류기 최적화를 동시에 수행.
- **Liquid AI LFM2** (2025년 11월) -- 반반 오프라인 데이터에서 길이 정규화된 DPO를 적용한 후 최종 RLVR 단계 전에 처리.

|||

---

<!-- columns: 52/48 -->
## DPO의 오늘날 역할에 대한 가설들

- **Olmo 3** (2025년 11월) / **SmolLM 3** (2025년 7월) -- SFT 후 추론 추적 기반 DPO를 적용하여 성능을 향상시키는 간단한 파이프라인 사용
- **NVIDIA Nemotron 3** (2025년 12월) -- *혼합 선호도 최적화*: 생성 보상 모델이 점수화한 데이터에 대해 사후 학습 단계에서 DPO와 이진 분류기 최적화를 동시에 수행.
- **Liquid AI LFM2** (2025년 11월) -- 반반 오프라인 데이터에서 길이 정규화된 DPO를 적용한 후 최종 RLVR 단계 전에 처리.

|||

**내가 사물을 보는 방식:**

- Olmo처럼 증류를 많이 쓰는 독특한 학습 방식에도 DPO가 잘 맞습니다. 예를 들어 여러 교사 모델의 데이터로 학습해 분포가 특정 값에 더 뾰족하게 몰린 경우입니다.
- DPO는 다른 설정에서도 작용하지만, 대부분의 실험실은 더 높은 성능을 발휘할 수 있는 다른 작업에 더 많은 공학 자원을 배치하고 있다.
- TLDR: DPO는 좋은/안정적인 모델을 만드는 길이지만, 최고 모델은 아니다. 또한 DPO는 더 깨끗한 학습 방식에서는 더 나은 성능을 보이지 않을 수 있다.
