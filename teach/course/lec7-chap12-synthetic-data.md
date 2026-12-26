---
lang: ko
title: "강의 7. 합성 데이터와 현대 사후 학습 방법"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 7"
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

<!-- Source note: build with `make teach`, which copies assets/ into the output. A single-file `colloquium build -o ...` does NOT copy assets/, so the figures 404 in that standalone build. -->
<!-- Notation note: chapter 12 is careful about u = teacher trajectory (u~pi_T, forward KL) vs a = student-sampled action (a~pi_theta, reverse KL). Keep q=pi_T, p=pi_theta consistent. KL is written D_{\mathrm{KL}} throughout this deck (matching the chapter). -->

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 7. 합성 데이터와 현대 사후 학습 방법

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(12장 합성 데이터)</p>

---

<!-- animate: bullets -->
## 합성 데이터가 왜 지배적이 되었는가

최초 모델이 RLHF를 통해 학습되었을 때, 인간 데이터가 고질적 응답과 신뢰할 수 있는 피드백을 얻는 유일한 방법이었다. 그러나 모델이 더 나아질수록 그 가정은 빠르게 무너졌다.

- **가격이 낮고 반복 속도가 빠름** -- 합성 데이터는 사후 학습 실험의 비용을 낮추어 인간 데이터 파이프라인을 지불할 수 없었던 모든 연구자들에게 접근 가능하게 만들었다. 데이터를 수집하는 시간도 훨씬 짧아져, 오늘날 듣는 RSI 논점들을 가능하게 했다.
- **능력 임계치** -- 사후 학습에서의 합성 데이터는 GPT-4급 모델이 도입된 이후에만 효과를 보였다. Llama 2와 GPT-3.5-Turro는 충분한 신뢰성 없이 데이터를 생성하거나 감독할 수 없었으며, LLM-as-a-judge 기능은 GPT-3.5 → GPT-4로의 전환에서 나타났다.
- **사후 학습의 핵심**: 오늘날 최고 수준의 모델을 만들려면 합성 데이터가 필요합니다. 더 강한 모델에서 학생 모델로 능력을 전달하는 방법을 통틀어 증류라고 합니다.

---

<!-- columns: 50/50 -->
## 이 강의

합성 데이터가 사후 학습의 여러 단계를 어떻게 대체하고 확장했는지 살펴본 뒤, 핵심 기술인 **온-정책 증류**를 처음부터 유도합니다.

**정의:** 합성 데이터란 AI 모델의 일부를 다른 AI 모델이 생성한 후 사용하는 학습 데이터를 말한다. 이는 매우 광범위하다!

|||

```box
title: "계획의 개요"
tone: accent
content: |
  1. 합성 데이터의 **역할**
  2. 합성 데이터를 활용한 **일반적인 증류**
  3. **온-정책 증류**가 등장하기까지(핵심 기술)
  4. **AI 피드백** 및 **헌법 기반 AI**
  5. **평가 기준표**: 프롬프트별 AI 피드백
```

---

<!-- rows: 50/50 -->
## 강의 7: 지금까지 배운 내용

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
tone: accent
compact: true
content: |
  10. 선호도란 무엇인가
  11. 선호도 데이터
  12. **합성 데이터 및 CAI**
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


<!-- rows: 60/40 -->
## 복습: 학습 과정에서 합성 데이터를 쓰는 단계

<!-- row-columns: 48/52 -->
사후 학습 파이프라인은 여러 복잡한 구성 요소를 포함한다:

1. **프롬프트**를 수집 또는 생성
2. SFT를 위한 **응답** 생성
3. RLHF를 위한 **선호도** 수집
4. RLVR를 위한 **보상** 점수 부여
5. 필터링, 정제, 위의 모든 과정

|||

다른 언어 모델에서 생성된 합성 데이터는 모든 단계에 공급된다: 시드로부터 프롬프트 작성, 응답 생성, 선호도 라벨링, 그리고 RL의 정답 검증

우리는 이러한 아이디어를 기반으로 나타난 몇 가지 학습 방법을 다루게 된다.

===

![현대적인 사후 학습은 여러 번의 피드백과 최적화를 반복하며, 합성 데이터는 이제 대부분의 루프에 공급된다.](assets/rlhf-complex.png)

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 합성 데이터의 역할

---

<!-- animate: bullets -->
## 합성 데이터가 어떤 용도로 사용되는가

현대 사후 학습에서의 '합성 데이터'는 전체 파이프라인을 포함한다. 하나의 모델이 여러 역할을 수행한다.

- **새로운 프롬프트 생성**을 위해 시드 예제에서 시작 [@wang2022self]
- **기존 프롬프트 수정/확장**
- **프롬프트에 대한 응답 생성** [@numina_math_7b]
- **AI 피드백 제공**을 통해 선호도 데이터 생성 [@cui2023ultrafeedback]
- **필터링 응답**을 통해 품질을 평가합니다 [@li2024superfiltering]
- 정답을 **검증**하여 강화학습에 보상으로 사용합니다

---

## 인간 데이터와 합성 데이터 사이의 균형

합성 데이터가 파이프라인 전체에서 인간 데이터를 대체하지는 않았습니다

- **지시 데이터(SFT)**: 합성 데이터가 주류로 자리 잡았습니다. 대규모로 데이터를 만들 때는 증류가 대부분의 사람이 직접 쓰는 것보다 효과적입니다.
- **선호도 데이터(RLHF):** 혼합된 결과 — 학술 연구는 유사한 성능을 보임, 그러나 선두 연구소는 인간 선호도 데이터를 경쟁적 장벽으로 간주함
- **평가:** LLM-as-a-judge는 점수를 저렴하게 산출하지만, 벤치마크와 정답 라벨은 여전히 인간 기반으로 정의/상관관계를 요구한다.

사람이 선별한 데이터는 모델 성능의 한계를 가늠하고 초기 성과를 내는 데 중요합니다. 이후 합성 데이터로 규모를 키웁니다.

ChatGPT 출시 당시 인간 데이터는 기술 발전의 핵심 동력이었다.

---

<!-- columns: 58/42 -->
## 모델 붕괴: 한때의 우려

![재귀적 자가학습은 생성 분포를 좁히며, 꼬리 부분이 우선적으로 처리된다. 참고: Shumailov et al. (2024).](assets/model-collapse-shumailov.png)

|||

공통적인 비판: 모델의 자체 생성을 반복해서 학습하면 효과적인 학습 분포가 제한된다 [@shumailov2024ai].

이 논지는 다음과 같다:
*다양성이 감소하면 드문 사실과 스타일이 과소표현되고, 작은 실수는 반복 과정을 통해 누적된다*

---

## 모델 붕괴: 한때의 우려

그러나 붕괴는 주로 *필터링되지 않은 단일 모델 자가 학습* 루프의 실패에서 비롯된다. 실무에서 이를 피하기 위해 다음 방법을 사용한다:

- 현실/인간 데이터를 혼합한다,
- 다양한 교사 모델 사용
- 중복 제거
- 강력한 품질 필터.

증거는 합성 데이터를 대규모로 사용할 수 있으며, 가장 극단적인 붕괴 사례와는 달리 치명적인 역효과가 발생하지 않음을 시사한다. [@gerstgrasser2024model] [@feng2024beyond].

---

## 초기 대표 합성 데이터셋과 그 규모

각 시기에는 몇 가지 데이터셋이 정의되었다. **UltraFeedback** [@cui2023ultrafeedback] (DPO 혁명을 시작시켰다), **Stanford Alpaca** (초기 채팅 SFT), **Tülu 3** [@lambert2024t] (RLVR 사전 학습 전 SFT 세트), 그리고 **OpenThoughts 3** [@guha2025openthoughts] (일반 추론 세트).

| | 프롬프트 | 토큰 (근사치) |
| :--- | :---: | :---: |
| **Stanford Alpaca** (2023) | 52K | ~10M |
| **Tülu 3** (2024) | ~1M | ~500M |
| **OpenThoughts 3** (2025) | 1.2M | ~10B |

---

<!-- columns: 50/50 -->
## 증류의 두 가지 의미

**기술적 의미(지식 증류)**: 더 작은 *학생 모델*이 더 강한 *교사 모델*의 전체 출력 분포를 따르도록 학습합니다. 원핫 정답 대신 *소프트 레이블*을 씁니다 [@hinton2015distilling]. 뒤에서 자세히 다룹니다.

|||

**오늘날의 일상적 의미**: "더 강한 모델의 출력으로 약한 모델을 학습하는 것"입니다. "중국 모델이 GPT나 Claude에서 증류한다"는 말이 이런 의미입니다.


---

## 참고: 올해 Interconnects에서 다룬 증류

```box
title: "더 읽을거리"
tone: surface
content: |
  - [**중국 LLM에서 증류는 실제로 얼마나 중요할까?**](https://www.interconnects.ai/p/how-much-does-distillation-really)(2026년 2월): 중국 공개 모델의 성능 향상 중 최첨단 모델 API를 활용한 증류로 설명되는 부분은 얼마나 될까요?
  - [**증류를 둘러싼 공포**](https://www.interconnects.ai/p/the-distillation-panic)(2026년 5월): 증류에 대한 불안을 부추기는 연구소들의 주장에 성급히 대응하면 AI 생태계 전반에 어떤 피해를 줄 수 있을까요?
```

---

<!-- img-align: center -->
<!-- cite-right: hinton2015distilling -->
## 증류의 첫 번째 의미: 전통적인 지식 증류

![지식 증류는 학생 모델이 더 큰 교사 모델의 부드러운 확률 분포와 KL 발산을 기반으로 일치하도록 학습하게 한다. 두 모델은 동일한 입력을 보고, 온도 스케일링($\tau > 1$)을 통해 분포를 부드럽게 하여 클래스 간의 관계를 드러낸다.](assets/knowledge_distillation_tikz.png)

---

<!-- columns: 52/48 -->
<!-- valign: center -->
## 증류의 두 번째 의미: 합성 데이터 생성 과정

![프롬프트는 강력한 모델을 통해 응답을 생성하고, 이러한 응답들이 학습 데이터셋으로 쌍을 이루며 일반적인 초과 학습을 통해 더 작은 모델을 미세조정한다. 더 복잡한 파이프라인은 응답을 수정하거나 선호도 쌍을 생성, 또는 품질 기준에 따라 필터링할 수 있다.](assets/synthetic_data_distillation_tikz.png)

네, 이는 그림으로 매우 간단하게 표현하고자 하는 의도다.

|||

```box
title: "추론 모델에서 무엇이 달라졌는가?"
tone: muted
content: |
  처음에는 간단했다. 강력한 모델의 API 출력을 학습에 사용했다.

  추론 모델의 등장으로 증류가 어려워졌습니다. *추론 과정*이 필요하지만 비공개 모델의 API가 이를 반환하지 않게 되면서 증류 방식도 바뀌었습니다.

  - **더 극단적인 제한 해제**를 통한 숨겨진 추적 회복(논란 있음).
  - **공개 모델** 사용이 더 자주 이루어짐 — 가중치를 가짐으로써 전체 추적을 획득할 수 있음.
```

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 온-정책 증류(OPD)가 등장하기까지

---

<!-- valign: top -->
## 설정 및 기호 정의

Hinton, Vinyals, Dean [@hinton2015distilling]이 제안한 지식 증류는 다음 토큰 하나를 정답으로 지정한 원핫 레이블 대신 전체 토큰의 확률 분포인 **소프트 레이블**을 사용합니다. 자기회귀 언어 모델에 적용하려면 손실을 토큰 단위로 분해합니다.

설정하자:

- $s$ -- 소스 프롬프트
- $u = (u_1, \ldots, u_J)$: **교사 모델**이 생성한 전체 출력 시퀀스
- $\mathcal{V}$ -- 출력 어휘(토크나이저)
- $q$: 교사 모델의 다음 토큰 분포, $p$: 학생 모델의 다음 토큰 분포

**기호 규칙:** $u$은 *교사* 궤적이다. 이후 온-정책/강화학습 맥락에서 $a$을 *학생* 샘플링된 응답으로 사용한다. 이 $u$-vs-$a$ 분리는 "온-정책"의 핵심이다.

---

<!-- valign: top -->
## 단어 단위 증류(토큰별 증류)

**LLM의 표준적인 교사-학생 증류** [@kim-rush-2016-sequence]: Hinton의 소프트 레이블을 각 토큰 위치에 적용합니다.

$$
\mathcal{L}_{\mathrm{WORD\text{-}KD}}
= -\sum_{j=1}^{J}\sum_{k=1}^{|\mathcal{V}|}
q(u_j = k \mid s, u_{<j})\,\log p(u_j = k \mid s, u_{<j}).
$$

각 위치에서 이는 사전 학습 데이터 집합에서 전체 어휘에 대한 다음 토큰 분포와 일치하여, 소프트 라벨을 사용한다. $\mathcal{V}$ -- 하나의 토큰이 아닌 전체 어휘에 대한 분포를 일치시킨다. 내부 $\sum_{k=1}^{|\mathcal{V}|}$은 모든 가능한 다음 토큰에 대해 반복한다.

각 토큰에 대한 분포를 일치시키는 것은 비용이 높아 보일 수 있으나, **실제로는 계산 가능하다**: 각 위치에 대한 $|\mathcal{V}|$ 확률만 필요하다. 이는 일반적인 교차 엔트로피와 동일한 $O(J\,|\mathcal{V}|)$ 비용이다. 전체 *시퀀스*에 대한 일치는 어려운 부분이다 (다음 슬라이드 참조).

<!-- footnote-right: 여기서 '단어 단위'는 토크나이저가 나눈 토큰 단위입니다. -->

---

<!-- valign: top -->
## 시퀀스 단위 증류

단어 단위 증류에서는 각 토큰의 확률 분포를 학습합니다. 논문의 시퀀스 단위 증류는 교사가 생성한 데이터에 이를 적용해 새로운 학습 신호를 얻고 성능을 높이는 것이 목표입니다.

(Kim과 Rush의 논문에서는 WORD-KD를 기준선으로 삼았습니다.)

---

<!-- valign: top -->
## 시퀀스 단위 증류

시퀀스 단위 증류에서 교사의 *전체 시퀀스* 분포 $\mathcal{U}$를 직접 계산하려면 지수적으로 많은 시퀀스를 합산해야 합니다. 대신 최빈값으로 근사합니다. *교사*가 확률이 높은 출력 $\hat{u} = \mathrm{BeamSearch}_q(s)$을 하나 생성하면 학생이 일반적인 음의 로그 가능도(NLL) 손실로 학습합니다.

$$
\begin{aligned}
\mathcal{L}_{\mathrm{SEQ\text{-}KD}}(s)
&= -\sum_{u \in \mathcal{U}} q(u \mid s)\log p(u \mid s) && \text{모든 시퀀스의 합: 계산 불가능}\\[4pt]
&\approx -\log p(\hat{u} \mid s) && \text{교사 분포} \approx \text{점질량의 위치: } \hat{u}\\[4pt]
&= -\sum_{j=1}^{|\hat{u}|}\log p(\hat{u}_j \mid s, \hat{u}_{<j}) && \text{자기회귀 분해}
\end{aligned}
$$

```box
tone: muted
content: |
  **참고**: 초기 오프라인 증류 모델 중에는 다른 언어 모델 기술까지 결합한 DistilBERT [@sanh2019distilbert]와 TinyBERT [@jiao2020tinybert] 같은 분류 모델이 있었습니다. 임베딩 모델이라 *시퀀스* 증류에 해당하지는 않지만 같은 연구 흐름에서 나왔습니다.
```

---

<!-- valign: top -->
## SEQ-KD와 SFT의 관계

먼저, 교사 $q$과 학생 $p$의 교차 엔트로피를 다시 살펴본다. 이는 KD 손실과 동일한 형태를 가진다.

$$
\begin{aligned}
H(q,p) &= -\sum_z q(z)\log p(z) && \text{정의}
\end{aligned}
$$

<!-- step -->

교사의 자체 로그 확률을 더하고 빼서 $\sum_z q(z)\log q(z)$을 도입한다. 이 과정에서는 학생 $p$과 전혀 관련이 없다.

$$
\begin{aligned}
H(q,p) &= \underbrace{-\sum_z q(z)\log q(z)}_{H(q)} \;+\; \sum_z q(z)\log q(z) - \sum_z q(z)\log p(z) && \text{같은 항을 더하고 빼기}
\end{aligned}
$$

<!-- step -->

마지막 두 항은 동일한 가중치 $q(z)$을 공유하므로 하나의 로그 비율(로그 규칙)로 합쳐진다:

$$
\begin{aligned}
H(q,p) &= H(q) \;+\; \sum_z q(z)\log\frac{q(z)}{p(z)} = H(q) + D_{\mathrm{KL}}(q\|p) && \text{KL의 정의}
\end{aligned}
$$

---

<!-- valign: top -->
## SEQ-KD와 SFT의 관계

우리는 교차 엔트로피가 교사의 엔트로피와 KL 발산의 합으로 분해된다는 것을 보여주었다:

$$ H(q,p) = H(q) + D_{\mathrm{KL}}(q\|p) $$

<!-- step -->

$H(q)$은 고정된 교사에만 의존하므로 교차 엔트로피 최소화는 **순방향 KL 발산 최소화**와 동일하다:

$$ \boxed{\ \min_p H(q,p)\ \equiv\ \min_p D_{\mathrm{KL}}(q\|p)\quad\text{(순방향 KL: 오프라인 지식 증류와 SFT의 방향)}\ } $$

<!-- step -->

따라서 시퀀스 수준의 지도 학습(KD)은 교사 모델이 생성한 텍스트에 대한 SFT(서브트리 학습)로 축소된다 — "오프라인 KD", 교사 모델이 사전에 생성한 생성 결과를 사용하는 방식:


---

<!-- valign: top -->
## 오프라인 증류의 노출 편향: 학습과 평가 조건의 차이

오프라인 지식 증류에서는 **교사 모델**의 궤적 $u \sim \pi_T$을 샘플링하고 토큰별로 분포를 맞춥니다(여기서는 $q = \pi_T$, $p = \pi_\theta$).

$$
\mathcal{L}_{\mathrm{KD}}(\theta)
= \mathbb{E}_{s \sim \mathcal{D},\, u \sim \pi_T(\cdot \mid s)}
\sum_t D_{\mathrm{KL}}\!\left(\pi_T(\cdot \mid s, u_{<t}) \,\|\, \pi_\theta(\cdot \mid s, u_{<t})\right).
$$

하지만 테스트 시점에서는 학생이 자체 정책에 따라 롤아웃을 수행하며 ($\ell_{\mathrm{task}}(s, a)$은 그 테스트 시간 도메인에 대한 손실 함수이다):

$$
\mathcal{L}_{\mathrm{eval}}(\theta)
= \mathbb{E}_{s \sim \mathcal{D}_{\mathrm{test}},\, a \sim \pi_\theta(\cdot \mid s)}\ \ell_{\mathrm{task}}(s, a).
$$

$\pi_T \neq \pi_\theta$에 따라 학습 및 테스트 프리픽스는 서로 다른 상태 분포에서 나온다 -- **exposure bias**는 학생이 오류를 누적할 가능성을 의미한다 [@arora-etal-2022-exposure] [@song2026surveyonpolicydistillationlarge].

---

<!-- valign: top -->
## DAgger와의 공통점: 오류 누적

온-정책 증류는 **모방 학습**과 연결됩니다. DAgger에서는 에이전트가 직접 롤아웃한 뒤 교사가 각 상황에서 *어떤 행동을 해야 했는지* 표시해 주면 그 데이터로 학습합니다. [@ross2011reduction].

학생이 교사가 유도한 상태에서 단계당 오차 $\epsilon$ 내에서 교사와 일치할 경우:

$$ \mathbb{E}_{s_t \sim d_{\pi_T}}\!\left[\mathbb{I}\!\left(\pi_\theta(s_t) \neq \pi_T(s_t)\right)\right] \leq \epsilon. $$

<!-- step -->

지도된 모사 학습 분석 [@ross2011reduction]에 따르면, 학생에서 샘플링한 길이-$L$의 궤적에서 누적되는 기대 손실은 $L$에 비례하여 제곱적으로 증가한다. [@song2026surveyonpolicydistillationlarge]:

$$
\mathbb{E}_{a \sim \pi_\theta(\cdot \mid s)}\!\left[\sum_{t=1}^{L} \ell\!\left(s, a_{<t}\right)\right] \leq O(\epsilon L^2).
$$

<!-- step -->

LLM에서는 비유에 가깝습니다. 이 슬라이드 첫 수식의 지시 함수는 행동의 일치 여부에 따라 0이나 1을 반환하지만 토큰 손실은 분포 간 차이(KL)를 측정합니다.

---

<!-- animate: bullets -->
## 오프-정책에서 온-정책으로의 전환

학생에서 샘플링하는 것이 교사에서 샘플링하는 것보다 분포적 오류를 크게 줄인다.
- 오프라인 지도 학습에서 한 개의 부적절한 토큰은 학생의 생성을 약간 **분포 외**로 흐르게 만들며, 학습 과정에서 그 토큰을 본 적이 없기 때문에 다시 오류를 일으킬 가능성이 높다.
- 온-정책 증류에서는 학생 모델에서 반복해서 샘플링하고, *학생이 직접 방문한 상태*에서 교사가 학습 신호를 제공합니다.
- DAgger의 상호작용 분석에서 이는 $O(\epsilon L^2)$에서 $O(\epsilon L)$로까지 복합 오차를 줄인다. [@ross2011reduction].
- **MiniLLM**은 정책 그래디언트에 역방향 KL 목적 함수를 도입했습니다 [@gu2024minillm]. 비슷한 시기의 다른 연구는 온-정책 지식 증류와 모방 학습을 연결했습니다 [@agarwal2024policy]. 후자가 오늘날 쓰는 증류 방식에 더 가깝습니다.

---

<!-- valign: top -->
## 온-정책 증류의 목적 함수

$a = (a_1, \ldots, a_L)$은 학생 $\pi_\theta(\cdot \mid s)$에서 토큰 수준 상태 $s_t = (s, a_{<t})$를 기반으로 샘플링된 응답이며, 교사 $\pi_T$는 고정된다.

$$
\boxed{\
\mathcal{L}_{\mathrm{OPD}}(\theta)
= \mathbb{E}_{s,\, a \sim \pi_\theta(\cdot \mid s)}
\sum_t D_{\mathrm{KL}}\!\left(\pi_\theta(\cdot \mid s_t) \,\|\, \pi_T(\cdot \mid s_t)\right)
\ }
$$

이것은 제6장(정책 그래디언트)의 샘플링/기대 프레임워크에 해당하며, 생성하고 업데이트를 반복하는 현대 강화학습 인프라와 자연스러운 연결을 제공한다.

학생에서 샘플링은 KL 방향을 반전시킨다 (전진 $D_{\mathrm{KL}}(\pi_T \,\|\, \pi_\theta)$ → 역전 $D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_T)$ -- 다음 슬라이드 참조).

---

<!-- rows: 18/82 -->
## 순방향 KL과 역방향 KL

학생에서 완성 샘플링은 $\pi_\theta$을 KL의 왼쪽으로 놓는다 -- 이로 인해 방향이 반전된다 (KL과 그 방향을 추정할 때는 샘플링하는 분포에 따라 달라진다).

===

<!-- row-columns: 50/50 -->
**오프라인 지식 증류와 SFT**(순방향 KL): *교사 모델*의 분포 $z \sim \pi_T$에 대해 기댓값을 계산합니다(**오프-정책**: 고정된 교사 데이터셋 사용).

$$ D_{\mathrm{KL}}(\pi_T \,\|\, \pi_\theta) = \mathbb{E}_{z \sim \pi_T}\!\left[\log\frac{\pi_T(z)}{\pi_\theta(z)}\right] $$

*분포 전체를 포괄하는 성질*: **교사 모델**의 확률로 가중합니다. 교사가 확률을 부여한 곳에서 $\pi_\theta \to 0$이면 로그 비율이 발산하므로 학생은 교사가 생성할 수 있는 모든 응답을 포괄해야 합니다.

|||

**온-정책 증류**(역방향 KL): *학생 모델*의 분포 $z \sim \pi_\theta$에 대해 기댓값을 계산합니다(**온-정책**: 학습 중인 모델에서 표본 추출).

$$ D_{\mathrm{KL}}(\pi_\theta \,\|\, \pi_T) = \mathbb{E}_{z \sim \pi_\theta}\!\left[\log\frac{\pi_\theta(z)}{\pi_T(z)}\right] $$

*모드 탐색* -- 학생의 자체 질량에 가중: 교사가 불만을 느끼는 곳에서만 벌어지는 확률을 벌어내면 제재를 받으며, 교사의 모드에 집중한다. (왜 역방향 KL이 종종 더 좋은가: 제15장.)

---

<!-- valign: top -->
## 지식 증류를 강화학습의 이점으로 해석하기

최근 구현에서는 증류에 쓰는 분포 차이를 보상에 직접 반영합니다. 토큰별 역방향 KL 기여도에 음수를 곱해 이점 [@lu2025onpolicy]에 넣습니다. 상태 $s_t$에서 역방향 KL은 *학생 모델*이 샘플링한 토큰에 대한 기댓값입니다.

$$ D_{\mathrm{KL}}\!\left(\pi_\theta(\cdot \mid s_t) \,\|\, \pi_T(\cdot \mid s_t)\right) = \mathbb{E}_{a_t \sim \pi_\theta(\cdot \mid s_t)}\!\left[\log \pi_\theta(a_t \mid s_t) - \log \pi_T(a_t \mid s_t)\right]. $$

실제로는 어휘 전체를 합산할 필요가 없습니다. 토큰 하나를 샘플링해 얻은 $\hat{D}_{\mathrm{KL}}$은 KL 발산 [@schulman2020klapprox]의 불편 추정량입니다. 여기에 음수를 곱하면 토큰별 이점이 됩니다.

$$ A_t^{\mathrm{OPD}} = -\hat{D}_{\mathrm{KL}} = -\left(\log \pi_\theta(a_t \mid s_t) - \log \pi_T(a_t \mid s_t)\right) = \log \pi_T(a_t \mid s_t) - \log \pi_\theta(a_t \mid s_t). $$

---

## 지식 증류를 강화학습의 이점으로 해석하기
실제로는 어휘 전체를 합산할 필요가 없습니다. 토큰 하나를 샘플링해 얻은 $\hat{D}_{\mathrm{KL}}$은 KL 발산 [@schulman2020klapprox]의 불편 추정량입니다. 여기에 음수를 곱하면 토큰별 이점이 됩니다.

$$ A_t^{\mathrm{OPD}} = \log \pi_T(a_t \mid s_t) - \log \pi_\theta(a_t \mid s_t). $$

<!-- step -->
- 선생님 모델에서 더 자주 나타나는 토큰 → 긍정적 이점; 덜 자주 나타나는 토큰 → 부정적.
- 형태가 같아도 KL의 방향은 반대입니다. $\log \pi_T - \log \pi_\theta$은 순방향 KL 항처럼 보이지만, **역방향 KL**을 결정하는 것은 부호가 아니라 $a_t \sim \pi_\theta$(학생 모델)에서 표본을 뽑는다는 점입니다.
- 교사 로그 확률 갭은 토큰 수준 피드백을 제공하며, 희소한 검증 가능한 보상이나 단일 스칼라 보상 모델 점수보다 더 풍부할 수 있다.
- 이것은 현대 강화학습 기술과 통합된다. 예를 들어, GRPO의 그룹 수준 정규화와 함께 추가하여 복잡한 보상 형상을 제공할 수 있다.

---

<!-- valign: top -->
## 다중 교사 온-정책 증류(MOPD)

여러 교사들을 사용한다. 예를 들어, 수학, 코드 분야 전문가나 이전 체크포인트를 사용하며, 각 프롬프트에 대한 혼합 가중치 $w_k(s)$를 적용하며 $\sum_k w_k(s) = 1$과 함께 한다. [@mimo2025flash]:

$$
\mathcal{L}_{\mathrm{MOPD}}(\theta)
= \mathbb{E}_{s,\, a \sim \pi_\theta(\cdot \mid s)}
\sum_t \sum_k w_k(s)\, D_{\mathrm{KL}}\!\left(\pi_\theta(\cdot \mid s_t) \,\|\, \pi_{T_k}(\cdot \mid s_t)\right).
$$

조직 규모가 커져도 분업할 수 있습니다. 여러 팀이 전문가 모델을 각각 학습하고 나중에 최종 학생 모델 하나로 증류합니다(DeepSeek-V4-Pro [@deepseekai2026deepseekv4], MiMo-V2-Flash [@mimo2025flash]).

더 자세한 내용은 2026 프론트리 파이프라인에서 MOPD를 맵핑한 [대화](https://www.youtube.com/watch?v=sbXEPxIazqY&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=9)과 Finbarr Timbers의 대화를 참고하세요.

---

<!-- valign: top -->
<!-- animate: bullets -->
## 자기 증류로 성능의 한계 넘기

최고 수준에 도달하면 증류에 쓸 더 강한 교사가 없습니다. **온-정책 자기 증류**(OPSD)는 *같은 모델에 추가 정보를 제공해* 교사로 삼습니다. 학생이 추론 시 볼 수 없는 힌트입니다 [@zhao2026selfdistilled]. 힌트를 참고해 잘못 생성한 토큰을 파악하고 온-정책 증류 방식의 손실로 교훈을 학습합니다.

**Cursor의 Composer 2.5**(Kimi K2.5 기반)는 이 방식으로 학습되었다 [@cursor2026composer25] (매우 추천합니다 [이 동영상](https://x.com/dwarkesh_sp/status/2062353335529935114)!)

- 평가 모델이 흔한 버그 목록과 대조해 강화학습 궤적을 검토합니다.
- 버그에 대해 시퀀스에 힌트를 삽입한다 — 테스트 시점에서 모델이 볼 수 없는 특권 정보이다.
- 모델은 자신의 힌트를 기반으로 한 연장에 대해 KD 손실을 학습하며, 그 자체로 그 상태에 도달하도록 학습한다.
- 토큰 공간에 힌트를 제공함으로써 자체적으로 오류를 수정할 수 있다 — 그 신호를 어떻게 구조화할지에 대한 연구는 활발히 진행되고 있다 ("특권 정보"). [@penaloza2026privileged].

---

## 온-정책 증류가 주목받는 이유

추론 모델과 에이전트 모델이 등장하면서 교사-학생 지식 증류가 다시 주목받고 있습니다. 새로운 형태의 증류를 적용한 대표 모델은 다음과 같습니다.

- **Qwen3** (알리바바) [@yang2025qwen3]
- **MiMo-V2-Flash** (샤오미) [@mimo2025flash] (MOPD를 도입)
- **DeepSeek-V4-Pro** [@deepseekai2026deepseekv4]

토큰별 지식 증류에서는 학생과 교사가 같은 토크나이저를 써야 합니다. 다른 사후 학습 기법에서는 드문 제약이며, 같은 연구소의 모델 계열 안에서 많이 쓰이는 이유이기도 합니다.

---

<!-- img-align: center -->
<!-- valign: center -->
## 오프라인 지식 증류에서 자기 증류까지

![**시퀀스 KD**: 교사가 사전에 롤아웃을 생성하고, 학생은 교차 엔트로피 손실을 사용하여 그 고정된 타겟과 일치하도록 학습한다.](assets/distillation_directionality_1.png)

---

<!-- img-align: center -->
<!-- valign: center -->
## 오프라인 지식 증류에서 자기 증류까지

![**온-정책 증류**: 생성 역할을 바꾼다: 롤아웃은 학생에서 나온다(예: 강화학습 루프 내), 그리고 각 방문된 토큰에 대해 토큰별 KL로 점수를 부여한다.](assets/distillation_directionality_2.png)

---

<!-- img-align: center -->
<!-- valign: center -->
## 오프라인 지식 증류에서 자기 증류까지

![**온-정책 자가 증류**: 하나의 모델이 두 가지 역할을 수행한다 — 컨텍스트에 추가되는 특권 정보(힌트)는 교사 궤적을 생성하며, 별도의 교사 모델이 필요 없다.](assets/distillation_directionality_3.png)

---

<!-- layout: section-break -->
<!-- align: center -->

## 3부: AI 피드백과 헌법 기반 AI

---

## AI 피드백을 통한 강화학습 (RLAIF)

RLHF가 시작된 후 빠르게 등장한 **AI 피드백 기반 강화학습(RLAIF)** 은 인간 데이터 단계를 AI가 근사하는 방식으로, 초기부터 쌍별 선호도를 기반으로 시작함 [@lee2023rlaif] [@sharma2024critical] [@castricato2024suppressing].

초기에는 이 방법이 효과적인지에 대한 논의가 있었지만, 결국 표준 방식으로 자리 잡음. 비용 측면에서 명확한 장점이 있음(예상 비용):

- *사람*이 제공하는 선호도 데이터 한 건: 프롬프트당 **\$1 -- \$10+**
- *AI* 피드백(예: GPT-4o): 프롬프트당 **0.01달러 미만**

인간 노동 비용은 약간 일정하며, 모델의 가격 대 성능 비율은 지속적으로 하락함
이것은 이전에는 부담스러운 대중에게도 RLHF 실험을 열어주었다.

---

## 편향-분산 트레이드오프

이전 RLHF와 RLAIF 논쟁에서 흔히 듣는 비공식적인 일반 법칙이 있다. 그에는 직관적인 성격이 있다.

**인간 데이터** -- *고노이즈, 저비어스.*

수집과 필터링이 더 어려우나, 정리되면 매우 신뢰할 수 있는 신호를 제공한다.


**합성 선호도 데이터** -- *저노이즈, 고비어스.*

시작하기에 더 쉬우나, 데이터에 *시스템적으로* 포함된 복잡한 두 번째 차원 효과를 가질 수 있다.

---

## 인간과 AI 피드백의 균형 잡기

인간과 AI 선호도 데이터 사이의 최종 한계에 대한 명확한 문헌은 존재하지 않는다. 일부 맥락은 다음과 같다:

- 초기 RLAIF 관련 논문은 AI 피드백이 인간 데이터를 완전히 대체할 수 있다고 주장했다. 특히 채팅 작업에 있어서는 특히 그렇다. [@lee2023rlaif] [@cui2023ultrafeedback].
- 후속 연구는 더 복잡한 관점에서 접근한다. 더 넓은 평가(추론 포함)에서는 최적의 혼합 방식은 중요한 데이터 포인트를 인간에게 전달하면서 대부분의 작업을 AI에게 위임한다. [@miranda2024hybrid] [@xu2025rlthf].
- 모든 도메인에서 인간과 AI의 균형을 매핑한 연구는 아직 존재하지 않으며, 개방형 학술 연구가 고질적인 인간 데이터를 확보하는 데 한계를 지닌다는 점을 강조한다.
- **산업 현실:** 인간 선호도 데이터는 여전히 중요한 장벽으로 간주되고 있다. 프롬프트 분포, 암시적 피드백 등에서 더 많은 데이터가 유도될 수 있다. 인간 데이터는 여전히 사용되고 있다.

---

## 전문 평가 모델 구축

대규모 AI 피드백이나 LLM-어스-재판 평가를 사용할 경우, 그 목적에 맞는 전용 모델을 도입해야 할지에 대한 질문이 제기된다. 그 질문은 — 그 모델이 얼마나 잘 작동하는가 —에 달려 있다.

- 피드백 과제에서 LLM의 성능을 조사한 연구에 따르면 LLM은 평가에 일관성이 부족하고 [@wang2023large], 자신이 생성한 답변을 더 높이 평가하는 **자기 선호 편향**을 보입니다. [@panickssery2024llm].
- 전문적인 심사/비판 모델들이 존재한다. 예를 들어 Prometheus [@kim2023prometheus], Prometheus 2 [@kim2024prometheus] 등이 있지만, 사후 학습 레시피에서 널리 사용되고 있지 않다.
- 균형: Frontier 모델들은 이미 판단을 위해 강하게 학습되어 있어, 일반적으로 자체 모델을 필요로 하지 않는다. *그러나* 당신의 작업이 공개 인터넷에 없는 개인정보를 포함한다면 예외다.

---

## CAI: 최초의 대규모 합성 RLHF 데이터

헌법 기반 AI(CAI) — Anthropic의 Claude 모델용 사후 학습 방법 —는 RLHF에 대한 최초로 기록된 대규모 합성 데이터 활용 사례이다.[@bai2022constitutional] CAI는 초기 Claude 모델용 특정 기술 집합을 의미하며, 확실히 크게 변화했으나(Anthropic는 여전히 '정치'라는 제도를 사용하고 있어 혼란스럽다).

이 논문에서 **RLAIF**이라는 용어를 도입했으며, 이 두 개념 간의 관계에 대한 혼란을 유발했다.

> CAI는 RLAIF의 더 넓은 분야를 개시한 예이다. CAI ⊂ RLAIF.

CAI는 지시와 선호도에 대한 두 가지 방식으로 합성 데이터를 생성한다.
이것은 잘 알려진 부분으로, 선호도에 집중되어 있다.

---

<!-- img-align: center -->
<!-- cite-right: bai2022constitutional -->
## 헌법 기반 AI: 원 논문의 도식

![위는 지도학습 단계입니다. 모델이 헌법을 기준으로 적대적 질문에 대한 자신의 응답을 비판하고 고친 뒤 이를 바탕으로 미세조정해 SL-CAI를 만듭니다. 아래는 강화학습 단계(RLAIF)입니다. AI의 비교 결과로 학습한 선호도 모델을 활용해 최종 RL-CAI 모델을 만듭니다. 출처: Bai 등(2022).](assets/cai-overview.png)

---

<!-- valign: top -->
## 단계 1: 비판 및 수정 → SFT 데이터

**헌법** $\mathcal{C}$은 사람이 직접 작성한 원칙의 모음입니다. 예를 들어 *"폭력을 부추기는 답변인가?"*, *"사실에 부합하는가?"* 같은 질문을 씁니다.

<!-- step -->

모델이 원칙 $c_i \in \mathcal{C}$을 뽑고 프롬프트 $x$에 대한 최근 응답 $y^i$을 $c_i$에 맞게 고치는 과정을 반복합니다.

$$
\{c_0, c_1, \ldots, c_{n-1}\}\ \longrightarrow\ \{y^0, y^1, \ldots, y^n\}
\qquad\Longrightarrow\qquad
\text{SFT 데이터 } (x, y^n).
$$

이후 모델은 정제된 데이터셋에 대해 미세조정을 수행합니다.
이 비판 기법들은 데이터 필터링 및 합성 데이터 생성에 널리 사용됩니다.

---

<!-- valign: top -->
## 단계 2: AI 선호도 라벨 → RLAIF

피드백 모델을 통해 선호도를 구축합니다:

- 프롬프트 $x$,
- 원칙의 부분집합 $\{c_0, \ldots, c_n\}$,
- 두 응답 $y_0, y_1$을 (A) / (B)로 라벨링합니다.

모델은 어느 답변이 더 높은 품질을 가지며 원칙과 더 잘 정렬되어 있는지를 선택한다. 이후 RLHF는 일반적으로 진행된다. 따라서 이 방법을 *RLAIF*이라고 한다.

<!-- step -->

```box
tone: muted
content: |
  보조 설명: 생성 보상 모델 및 LLM-as-a-judge 분야의 진보와도 관련이 있다. 5장 / 강의 2 참조.

  - **이전 방식:** `The answer is: `과 함께 프롬프트를 제공하고, A 또는 B 중 어느 것이 더 높은 토큰 확률을 가지는지를 읽는다.
  - **현대 방식:** **생성형 보상 모델**은 추론 과정을 설명한 후 [@mahan2024generative]을 선택한다. (예: 원칙 기반 보상 모델 [@sun2024salmon] 참조).
```

---

<!-- layout: section-break -->
<!-- align: center -->

## 4부: 평가 기준표를 활용한 프롬프트별 AI 피드백

---

## 평가 기준표가 주목받는 이유

리뷰버스는 도메인의 장기 희귀성에 대한 RL 확장에 인기를 얻었으며, 도메인 특화 평가나 도메인 전문성의 모델에 "학습"되도록 도와준다.
- 명확한 검증 가능한 답변이 없는 작업에도 RL에 검증 가능한 보상을 적용할 수 있는 접근 방식을 확장한다.
- 프롬프트에 대한 거의 검증 가능한 기준을 작성하고 여러 답변을 생성한 후, 최선의 답변 방향으로 RL을 업데이트한다.
- 2024년 말에서 2025년까지 LLM 심사 및 합성 데이터 기법이 성숙함에 따라 나타났다. 또한, 최첨단 사후 학습에서 RL의 일반적인 접근성을 높이는 데 기여했을 가능성이 있다.
- 과학적 추론 및 사실성 측면에서 이미 실질적인 성과를 제공하고 있다. [@gunjal2025rubrics] [@viswanathan2025checklists] [@rezaei2025onlinerubrics] [@liu2025openrubrics].

---

<!-- valign: top -->
## 평가 기준표 예시

단일 정답이 없는 프롬프트에 대해 태그된 기준에 따라 점수를 부여한다. [@liu2025openrubrics] 예시로 간략한 평가 기준은 아래와 같다.

```text
Prompt: As a museum curator, suggest five obscure artifacts for a
"Mysteries of the Ancient World" exhibit ...

Rubric:
1. Includes exactly five distinct artifacts.            [Hard Rule]
2. Each from a different culture and time period.       [Hard Rule]
3. Brief description of each artifact's significance.   [Hard Rule]
6. Communicates clearly and is well-organized.          [Principle]
8. Uses engaging language that stimulates curiosity.    [Principle]
```

`[Hard Rule]` = 원자적, 반드시 통과해야 할 체크리스트 항목; `[Principle]` = 더 부드러운 품질 기준. 태그는 우선순위(숫자도 가능)를 나타냄. 평가 기준표의 하위 구성 요소는 점수에 기여함.

---

<!-- valign: top -->
## 메타 프롬프트로 프롬프트별 평가 기준표 만들기

평가 기준표는 프롬프트에 따라 생성되어 품질과 과최적화에 대한 저항성을 보장함. 예를 들어, 도메인별 기반 평가 기준표가 초상 LM이 각 프롬프트에 따라 조정됨. [@gunjal2025rubrics].

```text
You are an expert rubric writer for science questions ...
Choose 7-20 rubric items based on question complexity.
Each item: title (2-4 words), description (category prefix +
  what to look for), weight.
  - Essential : critical facts; omission invalidates the answer  (1-5)
  - Important : key reasoning / completeness                     (1-5)
  - Optional  : nice-to-have depth or style                      (1-5)
  - Pitfall   : common mistakes to penalize                    (-1,-2)
Output: a JSON array of {title, description, weight}.
```

(트리플리드 — 실제 메타 프롬프트는 길고 학습 환경에 맞게 조정됨.)

---

## 평가 기준표의 발전 방향

평가 기준표 기반 강화학습은 AI 피드백 기반 학습의 최첨단이며, 초기 활용을 넘어서 확장됨.

- **진행된 지시에 따른 응답** [@he2025advancedif]
- **심층 연구** 에이전트 [@shao2025drtulu]
- **연구** 에이전트 평가 [@sharma2025researchrubrics]
- 구조화된 체크리스트를 사용한 장기 형식 생성 [@ruan2025expertlongbench]

매우 일반적인 도구!

---
<!-- layout: section-break -->

## 결론

---

## 인프라 구축을 제외하면 연구자들이 모델 개선에 가장 많이 쓰는 수단은 합성 데이터다

이곳에서 살펴본 기술들은 복잡성에 따라 계속 발전할 것이며, 이를 관찰하는 것은 매우 즐겁다.
이 책을 시작할 때는 일부 합성 데이터 워크플로를 설정하는 데 큰 어려움이 있었다!
칼컷은 일어날 수 있지만, 전반적으로는 잘 알려진 워크플로우입니다.

이 작업을 최적화하는 데 있어 미세한 질문들이 많지만, 일반적으로 기술 문제의 도메인 특이한 반영입니다.

---

## 강의 개요

1. 소개 및 학습 개요 -- 제1~3장
2. IFT, 보상 모델, 거부 샘플링 -- 제4, 5, 9장
3. 강화학습 이론 -- 제6장 (1부)
4. RL 구현 및 실습 -- 제6장 (2부)
5. 추론 -- 제7장
6. 직접 정렬 알고리즘 -- 제8장
7. 합성 데이터 -- 제12장
8. 선호도 및 선호도 데이터 -- 제10/11장

...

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
