---
lang: ko
title: "강의 5. 추론 모델의 부상"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com"
  center: "강의 5"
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

# 강의 5. 추론 모델의 부상

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(7장)</p>

---

<!-- rows: 50/50 -->
## 강의 5: 추론 모델의 부상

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
  6. 강화학습
  7. **추론**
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
tone: muted
compact: true
content: |
  A. 핵심 정의
  B. 문체 벤치마크
  C. 참고문헌
```

|||

```box
title: "강의"
tone: surface
compact: true
content: |
  1. 개요 (1~3장)
  2. IFT, RM, RS (4,5,9장)
  3. 강화학습 이론 (6장 1부)
  4. 강화학습 실천 (6장 2부)
  5. **추론 (7장)**
```

---

## 강화학습에서 추론으로의 전환

강의 3~4에서는 PPO, GRPO, 손실 집계, 비동기 학습 등 언어 모델의 정책 그래디언트 기반 강화학습을 구현하는 핵심 방법을 다뤘습니다.

이 강의에서는 추론 모델의 부상, 추론에 특화된 초기 기법, 2025년 핵심 모델의 요약 등을 다룹니다.

---

<!-- columns: 38/62 -->
## 얀 르쿤의 케이크 비유

<!-- cite-right: synced2019cake -->

2016년 NeurIPS에서 앙 르쿤은 케이크 비유를 제안했습니다. 예측/비지도 학습이 케이크, 지도 학습이 케이크 위의 아이싱, 강화학습이 채를 비유했습니다.

현대 언어 모델에서는 이 비유가 완전히 적용됩니다:

- **자기지도 학습**을 인터넷 데이터에서 수행 = 전체의 대부분
- **지도 미세조정**을 지시에 맞추어 수행 = 꽃이 되기 위한 장식
- **강화학습**(RLHF 이후 RLVR) = 최고의 장식

|||

![](assets/lecun-cake-analogy.png)

<!-- step -->

--> 에이전트와 함께 하면 강화학습은 단순히 계산량의 꽃을 넘어서는 것이지만, 학습 루프의 형태는 여전히 그대로!

---

<!-- rows: 60/40 -->
## RLHF vs RLVR: 보상이 모든 것을 바꾼다

<!-- row-columns: 50/50 -->

**RLHF** -- 주관적 점수 부여:

> *경제학에서 기회비용을 설명하라.*
>
> 점수 부여는 명확함, 정확함, 완전함을 판단해야 하며, 이는 정의되지 않은 선호도를 학습하는 과정이다.

|||

**RLVR** -- 사후 점수화:

> *20보다 작은 모든 소수의 합은?*
>
> `extracted_answer == 77` → 보상 = 1
>
> *`fib(n)` → n번째 피보나치 수를 반환한다.*
>
> `assert fib(10) == 55` → 모든 테스트가 통과 → 보상 = 1

===

사후 학습 방법은 동일하다 (즉, 동일한 알고리즘), 그러나 모델 구축을 위한 새로운 통찰이 도입된다.

<!-- step -->

**RLVR는 추론 모델의 문을 열었다.** 이제 RL 학습은 다양한 보상, 평가 기준표 및 도구들을 사용하여 유용한 모델을 학습한다. 여기서는 교육적 차이가 명확하지만 실제로는 드물다.

---

## RLVR 피드백 루프

<!-- cite-right: lambert2024t -->
<!-- img-align: center -->

![RL 피드백 루프 형태의 RLVR. 보상 모델 대신 검증 함수가 응답들을 점수화함.](assets/rlvr-system.png)

---

<!-- columns: 50/50 -->
## 복습: 강화학습 규모와 추론 시 연산량 늘리기

<!-- cite-right: openai2024o1 -->

![학습 시 컴퓨팅 스케일링: 더 많은 RL 학습이 정책을 개선함.](assets/o1-train-time.png)

|||

![테스트 시 컴퓨팅 스케일링: 더 많은 추론 컴퓨팅이 성능을 향상시킴.](assets/o1-test-time.png)


---

## 복습: 사고 토큰의 예

<!-- cite-right: guo2025deepseek -->

**표준 모델**은 직접 응답함:

> *20보다 작은 모든 소수의 합은 무엇인가요?*
>
> 20보다 작은 소수는 2, 3, 5, 7, 11, 13,  17, 19입니다. 그들의 합은 **77**입니다.

**추론 모델**은 답변 전에 `<think>` 토큰을 생성함:

> `<think>` 20보다 작은 소수를 모두 찾는다. 2부터 시작해보자: 2는 소수다. 3도 소수다. 4 = 2×2이므로 소수가 아니다. 5는 소수다... 합을 계산해보자: 2+3=5, 5+5=10, 10+7=17, 17+11=28, 28+13=41, 41+17=58, 58+19=77. `</think>`
>
> 정답은 $\boxed{77}$이다.
>
> **검증**: `extracted_answer == 77` → 보상 = 1

더 어려운 문제에서는 사고가 **천 수의 토큰** 수준으로 될 수 있다.

---

## 이 강의의 핵심 용어

<!-- columns: 50/50 -->

**평가 지표**:

- **pass@1**: 각 문제당 하나의 샘플에 대한 정확도
- **pass@K**: $K$ 개의 응답을 생성하고, 그 중 하나라도 올바른지 여부를 보고 — 커버리지 측정을 위한 지표

$n$의 시도에 포함된 정답이 $c$과 일치할 경우:

$$
\widehat{\mathrm{pass@}k}=1-\frac{\binom{n-c}{k}}{\binom{n}{k}}
$$

|||

**알고리즘/아키텍처 용어**:

- **DAPO**: 동적 이점 정책 최적화 -- GRPO [@yu2025dapo]의 완화된 클리핑 변형. 초기 RLVR 논문
- **CISPO**: 클립된 중요도 샘플링 정책 최적화 -- 토큰별 비율보다는 중요도 샘플링(IS) 가중치를 클립함. MiniMax-M1에서 도입 [@minimax2025minimax_m1]

---


<!-- layout: section-break -->

## 추론 모델의 폭발적인 증가

---

## 추론 모델의 폭발적인 증가

<!-- img-align: center -->

![](assets/reasoning-model-wall.png)

---

## 이전 연구들

RLVR의 핵심 아이디어는 새롭지 않다. o1/R1이 이를 주류 및 효과적으로 만든 전에 이미 탐구되었다.

<!-- animate: bullets -->

- **STaR** [@zelikman2022star] (및 **Quiet-STaR** [@Zelikman2024QuietSTaRLM]): 지식 기반 보상으로 자가 학습된 추론 (2022-2024). 다양한 추론 이유를 가진 샘플 CoT 생성, 올바른 답 유지, 학습 수행.
- **TRICE** [@hoffman2023training]: 추론 추적에 대한 MCMC 기반 최적화 (더 복잡한 알고리즘).
- **VinePPO** [@VinePPO]: GSM8K/MATH에서 이진 수학 보상 기반으로 PPO를 적용한 방식으로, 많은 롤아웃 및 몬테카를로 추정을 통한 학습.
- **Tülu 3** [@lambert2024t]: 수학 정확도를 보장하면서도 광범위한 기능을 유지하는 PPO.

<!-- step -->

이후 모델들은 이러한 방법들을 더 간단한 접근 방식으로 확장하고, 사후 학습에 초점을 맞추었다.

---

## 왜 강화학습이 지금 작동하는가?

<!-- animate: bullets -->

- **안정성은 훨씬 실현 가능하다**: 여전히 최우선 연구 문제(엔트로피 붕괴, 장기 크레딧)이지만, 도구와 기술은 확산에 적합한 수준에 도달했다.
- **기본 모델은 충분히 우수하다**: 여러 출처에 따르면, RL 추론 학습은 약 2024년 이후의 모델들에 의한 가능성이 가능해졌으며, 그때까지는 기술적 기반(능력 하한)이 필요했다.
- **검증 가능한 분야는 신호가 명확합니다.** 수학과 코드는 보상의 모호함을 줄여 RLHF의 보상 해킹 문제를 완화합니다.

---

## 이 강의

1. 기본적인 모델들
2. 지금까지 배운 점
3. 최근의 역사가 우리에게 알려준 점

---

<!-- rows: 39/61 -->
## DeepSeek R1(2025년 1월 20일): 변화를 촉발한 모델

<!-- cite-right: guo2025deepseek -->

예상치 못한 빠른 o1 복제

**R1-Zero**: 기본 모델에 대한 순수한 강화학습. SFT를 위한 전처리 없음. 대규모 강화학습이 단순히 사고의 연쇄를 유도함을 보여줌

**R1 전체 학습 과정**: 콜드 스타트 SFT → 대규모 강화학습 → 더 작은 모델로 증류

===

![DeepSeek R1-Zero의 사후 학습 보상 곡선이 추론 행동의 등장성을 보여줌](assets/deepseek-r1-zero-figure1-training.png)

---

<!-- columns: 45/55 -->
## Kimi 1.5(2025년 1월 20일): 학습 과정의 규모 확장

<!-- cite-right: team2025kimi -->

Kimi 1.5는 R1과 함께 1월 파동에 도달하며 **강화학습 스케일과 커리큘럼**을 강조

- 중국어 및 영어 추론 데이터에 대한 PPO/GRPO 스타일 강화학습
- 난이도 스케줄링과 온라인 필터링을 통해 그래디언트의 유용성을 유지
- 단계적 길이 확장으로 과도한 사고를 줄이면서도 장기적인 CoT를 가능하게
- 세부 기술 보고서 제공, 그러나 **오픈 웨이트 k1.5 릴리스 없음**

|||

![키미 1.5 강화학습 동역학: 다양한 벤치마크에서 정확도와 응답 길이가 함께 증가한다.](assets/kimi-15-training-dynamics.png)

---

<!-- rows: 43/57 -->
## Open-Reasoner-Zero(2025년 2월 18일): 최소한의 구성으로 재현하기

<!-- cite-right: hu2025openreasonerzero -->

첫 번째 공개 데이터셋과 코드: r1 스타일의 기초 모델 강화학습 실행을 위한 자료.

- 전체적으로 개방: **학습 코드, 정제된 강화학습 데이터, 모델 가중치**
- 기본 PPO와 GAE($\lambda=1, \gamma=1$) 및 간단한 규칙 기반 보상 사용
- KL 페널티 없음
- 3월 31일 확장: 더 쉬운 스크립트와 129,000개의 정제된 문제 추가

===

![오픈리너저 제로 학습 시간 확장 곡선: 논문에서 제공된 내용.](assets/open-reasoner-zero-train-scale.png)

---

<!-- columns: 45/55 -->
## Qwen 3(2025년 4월 29일): 하이브리드 추론 모델

<!-- cite-right: yang2025qwen3 -->

새로운 오픈 웨이트 표준 (RIP Llama 4)

- 토글 가능한 사고 모드: `/think` 및 `/no_think` 모드 (대부분의 실험실에서 이 기능이 학습 과정에 큰 어려움을 초래함)
- 사고 예산 길이를 통제함
- 대규모 모델 레시피는 R1 스타일의 다단계 파이프라인을 반영함
- 경량 모델은 더 강한 모델에서 지식을 증류합니다. 먼저 오프-정책 출력을 학습한 뒤 온-정책으로 교사 모델의 로짓에 맞춥니다.

Llama-Nemotron [@bercovich2025llamanemotron]은 또 다른 토글 가능한 오픈 웨이트 사고 모델로, 사후 학습 데이터와 학습 코드베이스를 공개했으나 다른 레시피를 사용함

|||

![다른 사고 예산에 따른 Qwen 3의 성능 곡선(논문 기반)](assets/qwen3-thinking-budget.png)

---

<!-- columns: 45/55 -->
## MiMo(2025년 4월 30일): 추론 모델의 전체 학습 과정

<!-- cite-right: xia2025mimo -->

샤오미는 사전 학습부터 사후 학습까지의 **전체 파이프라인**을 공개합니다.

추론을 위한 학습 레시피에 대한 조정
- 사전 학습 중 25T 토큰 단계별 데이터 혼합
- 사전 학습 중 다중 토큰 예측(MTP)
- 다중 도메인 강화학습(RL)을 통한 단일 작업 유형에 대한 과최적화 방지

사후 학습 중 명확한 중간 체크포인트를 공개한 유일한 오픈웨이트 추론 모델 중 하나!

|||

![MiMo-7B-RL는 코드(LiveCodeBench)와 수학(AIME) 분야에서 o1-mini 및 더 큰 RL 기준 모델을 초월하며, 추론 중심 사전 학습이 강화학습의 상한을 설정함.](assets/mimo-rl-curves.png)

---

<!-- columns: 40/60 -->
## OpenThoughts 3(2025년 6월 5일): 여전히 중요한 SFT 데이터 구성

<!-- cite-right: guha2025openthoughts -->

기초적인, 개방형 추론 데이터(아직도 매우 강력함)!

- 수학, 코드, 과학 분야를 포함한 12만 개의 공개 예제
- QwQ-32B 트레이스, 1,000개 이상의 제어된 데이터 파이프라인 실험
- OpenThinker3-7B는 SFT만으로 강력한 추론 성능을 달성함

커뮤니티는 강력하고 개방된 추론 트레이스(또는 좋은 교사가 무엇인지 이해하는 데)에 더 많은 투자를 필요로 함.

|||

![OpenThoughts3의 AIME 2025, LiveCodeBench, 그리고 GPQA Diamond에서의 스케일링 곡선](assets/openthoughts3-scaling.png)

---

<!-- columns: 40/60 -->
## MiniMax-M1(2025년 6월 16일): 흥미로운 강화학습 연구

<!-- cite-right: minimax2025minimax_m1 -->

MiniMax M1의 논문은 시간을 지나도 그 신뢰성을 유지했다. 매우 인기 있는 모델들과 함께

1. CISPO는 고상태 업데이트 토큰을 버리는 대신 중요도 샘플링 가중치를 사용한다. 이러한 알고리즘은 장기적으로 지속되고 있다.
2. 지금까지 유명한 FP32 LM 헤드 추론-학습 불일치 플롯을 도입했다.

|||

![학습 엔진과 추론 엔진에서 토큰당 확률 값의 비교, 수정 전 후. LM 헤드를 낮은 정밀도로 실행하면 두 값이 분리되며, 이는 학습/추론 사이의 숨은 불일치를 초래하여 강화학습을 불안정하게 만든다. LM 헤드만을 FP32로 상향 변환함으로써 두 엔진 간의 일치를 복구할 수 있다.](assets/minimax-m1-logprob-mismatch.png)

---

<!-- columns: 40/60 -->
## GLM-4.5(2025년 7월 28일): 에이전트 작업으로 확장된 추론

<!-- cite-right: zeng2025glm45 -->

글루미-4.5 보고서는 초기에 에이전트 행동에 집중한 사례 중 하나였다. 그 외에는 여름 파동을 통해 매우 강력한, 개방형 중국 모델 중 하나로 간주된다.

- 전체 파라미터 수 355B, 활성 파라미터 수 32B
- 추론과 직접 응답 모드
- 전문 모델 반복과 에이전트, 추론, 일반 채팅 기술을 위한 RL 결합

|||

![GLM-4.5는 에이전트 기반, 추론, 코딩 벤치마크에서 평균 성능을 보임](assets/glm45-arc-benchmarks.png)

---

<!-- columns: 40/60 -->
## Olmo 3 Think(2025년 11월 20일): 완전히 공개된 추론 모델

<!-- cite-right: teamolmo2025olmo3 -->

추론 모델 개발의 전 과정을 가장 포괄적으로 공개한 자료

릴리스: 단계, 체크포인트, 데이터, 인프라, 하이퍼파라미터

흥미로운 DPO 결과와 더 재미있는 내용. 더 자세한 내용은 [이 발표](https://www.youtube.com/watch?v=uaZ3yRdYg8A) 참조


|||

![Olmo 3.1 Think 확장된 RL 학습 생애주기를 모델 보고서에서 확인함](assets/olmo31-extended-rl.jpeg)

---

<!-- columns: 45/55 -->
## DeepSeek V3.2(2025년 12월 1일): 에이전트가 수행하는 추론

<!-- cite-right: deepseekai2025v32 -->

DeepSeek V3.2은 **도구 사용 및 에이전트 환경**에 R1 레시피를 확장한다.

- 오픈웨이트 MoE 후계 모델로 V3.2-Exp를 확장한다.
- V3.2는 도구 사용 과정에 추론을 직접 통합하여 더 이상 별도의 추론 모델이 필요하지 않다.
- 특별한 변형은 최대 추론 성능을 목표로 한다.

|||

![DeepSeek V3.2 벤치마크 차트는 추론 및 에이전트 기능을 비교한다.](assets/deepseek-v32-benchmark.png)

---

<!-- rows: 43/57 -->
## Nemotron 3 Nano(2025년 12월 15일): 효율적인 에이전트 추론

<!-- cite-right: nvidia2025nemotron3nano -->

또 다른 매우 오픈(및 미국계) 모델로, 2026년에 더 강력한 미국 오픈웨이트 모델들의 발전을 이끌었다.

- 전체 파라미터 수 31.6B, 평균 3.2B가 각 전진 통과 시 활성화된다.
- 하이브리드 Mamba-Transformer MoE 아키텍처
- 사후 학습을 SFT, 다환경 RLVR, RLHF를 통해 수행

===

![네모트론 3 나노의 정확도와 통과율 비교는 기술 보고서에서 제공됨](assets/nemotron-3-nano-comparison.png)

---

<!-- columns: 45/55 -->
## MiMo-V2-Flash(2025년 12월 16일): 여러 교사 모델을 하나로 증류하기

<!-- cite-right: mimo2025flash -->

사후 학습에서 특히 주목할 점은 **다중 교사 온-정책 증류**(MOPD)입니다.

- 수학, 코드, 검색, 추론 분야별로 교사 모델을 하나씩 학습한 뒤 학생 모델 하나로 증류합니다.
- 학생은 **밀집형, 토큰 수준의 보상**을 통해 학습하며, 단순히 시퀀스 수준의 결과 보상만을 받는 것이 아니라, 각 도메인에서 최고의 교사와 동일한 수준의 효율성을 달성한다
- 기반 모델은 309B/15B MoE로, 빠른 롤아웃을 위해 설계되었지만, 핵심은 그 레시피에 있다

|||

![MOPD 사후 학습: 도메인 교사로부터 제공되는 밀집 토큰 수준 보상이 학생 모델을 교사 수준의 정확도로 끌어올리며, 시퀀스 수준의 ORM은 그 과정에서 멈춘다](assets/mimo-v2-flash-mopd.png)

---

<!-- columns: 50/50 -->
## 최근 미국의 공개 모델들

[**NVIDIA Nemotron 3 Super**](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super/) (2026년 3월 10일)

- 120B/12B MoE; LatentMoE, MTP, 원시 NVFP4 사전 학습
- 체크포인트와 학습 데이터, 학습 방법을 모두 공개

|||

[**아르시 트리니티-대형-생각**](https://www.arcee.ai/blog/trinity-large-thinking) (2026년 4월 1일)

- 장기적, 다차원 툴 사용을 위한 추론 모델, 다차원 턴 기반 툴 사용에 최적화
- 아파치 2.0 가중치; SFT + RL 파이프라인


---

## 최근 중국의 공개 모델들

- [**Kimi K2.5**](https://www.kimi.com/blog/kimi-k2-5) (2026년 1월 27일) → [**K2.6**](https://www.kimi.com/blog/kimi-k2-6) (2026년 4월 20일): 원시 다모달성과 에이전트 스워드, 이후 장기 코드 생성 능력 향상
- [**GLM-5**](https://z.ai/blog/glm-5) (2026년 2월 12일) → [**GLM-5.1**](https://docs.z.ai/guides/llm/glm-5.1) (2026년 4월 7일): 에이전트 기반 엔지니어링, 더 긴 기간과 더 안정적인 자율 실행
- [**DeepSeek V4 Preview**](https://api-docs.deepseek.com/news/news260424)(2026년 4월 24일): Pro와 Flash 공개, 두 가지 추론 모드, 효율적인 아키텍처, 100만 토큰의 문맥 길이

전선이 빠르게 이동했다 — "추론 모델"에서 **장기 흐름, 도구 사용형 에이전트 기반**으로

---

## 이 흐름은 무엇을 보여 줄까?

<!-- animate: bullets -->

1. RL 기본 개념은 오픈소스 코드베이스와 데이터셋에서 빠르게 재현됨
2. 수학/코드 추론 작업에 대한 전환은 매우 빠르게 이루어졌으며, 제가 개발한 Olmo 3(조금 지연된 모델임을 알고 있음) 같은 모델들이 특히 눈에 띈다
3. 장기 컨텍스트 추론을 더 효율적으로 수행하기 위한 모델 레이어에서의 중요한 혁신이 특히 중국 연구소에서 나타났다
4. 많은 지속적인 기초 기술(FP32 LM 헤드, CISPO 스타일 손실 등)이 빠르게 등장했지만, 실질적인 조정과 실험을 통해 수렴하기까지는 시간이 필요했다

---

<!-- layout: section-break -->

## 공통적인 구현 패턴

---

## 학습 방법을 정할 때 고려할 사항(1/4)

<!-- animate: bullets -->

1. **사후 학습 어려움 필터링** -- 사전 $N$ 개의 응답 생성 후, ~20~80% 통과율을 유지하는 프롬프트만 유지 (그래디언트가 존재하는 영역). *Seed-Thinking 1.5 [@seed2025seed], Open-Reasoner-Zero [@hu2025openreasonerzero], Phi-4 Reasoning [@abdin2025phi4], INTELLECT-2 [@primeintellectteam2025intellect2reasoningmodeltrained], MiMo [@xia2025mimo], Skywork OR-1 [@he2025skyworkor1], Olmo 3 [@teamolmo2025olmo3]*
2. **온라인 필터링 및 커리큘럼** -- 현재 너무 쉬운/어려운 프롬프트는 건너뛰고, 더 어려운 문제는 나중에 처리. *Kimi 1.5 [@team2025kimi], Magistral [@mistral2025magistral], Llama-Nemotron [@bercovich2025llamanemotron], INTELLECT-2 [@primeintellectteam2025intellect2reasoningmodeltrained], MiMo [@xia2025mimo]*
3. **Zero-gradient filtering + active sampling** -- $G$ 완성 모두 통과 또는 실패한 그룹은 제거하고 배치를 재충전합니다. (이점 0) *Olmo 3 [@teamolmo2025olmo3]*. 손실이 매우 안정적입니다!
4. **KL 페널티: 제거되었으나 다시 나타나고 있음** -- 단일 턴 수학 강화학습에서 $\beta=0$ (검증 가능한 보상이 과최적화를 방지)를 설정합니다. *Magistral [@mistral2025magistral], Open-Reasoner-Zero [@hu2025openreasonerzero], Skywork OR-1 [@he2025skyworkor1]* 그러나 장기 흐름, 오프-정책 에이전트 학습에서는 안정성을 위해 KL/참조 항을 다시 도입하고 있습니다. 예: Cursor [Composer 2](https://cursor.com/blog/composer-2-technical-report)
5. **위축/비대칭 클리핑** -- 상한 값을 넓혀 탐색적 업데이트를 유지 (DAPO [@yu2025dapo]). *Magistral [@mistral2025magistral], INTELLECT-2 [@primeintellectteam2025intellect2reasoningmodeltrained]*

---

## 학습 방법을 정할 때 고려할 사항(2/4)

<!-- animate: bullets -->

6. **CISPO** -- 고도 업데이트 토큰의 마스킹보다는 중요도 샘플링 가중치를 클리핑 (MiniMax-M1 [@minimax2025minimax_m1]); ScaleRL [@khatri2025art]은 스케일링 연구에서 이 손실을 최고 손실로 선정. [강의 3](https://www.youtube.com/watch?v=K_Sj_-1BUMM)에서 중요도 샘플링 및 클리핑을 참고.
7. **정규화 방식**: 이점과 손실의 평균을 내는 방식에 따라 목적 함수가 달라집니다. 일부 쉬운 문제나 어려운 문제가 결과를 좌우하지 않도록 이점은 **배치 전체**에서 정규화합니다(Magistral [@mistral2025magistral], MiMo [@xia2025mimo]). 길이 편향을 줄이려면 손실은 **전체 토큰**에서 평균을 냅니다(Dr. GRPO [@liu2025understanding]). 토큰별 집계와 시퀀스별 집계의 차이는 [강의 4](https://www.youtube.com/watch?v=i-AIMpZHgeg)에서 다룹니다.
8. **형식 보상**: `<think>` 블록의 형식이 올바르고 답을 추출할 수 있으면 보상을 줍니다. 정답 여부와 별개로 사용 편의성을 평가합니다. *DeepSeek R1 [@guo2025deepseek], Open-Reasoner-Zero [@hu2025openreasonerzero], Magistral [@mistral2025magistral], Skywork OR-1 [@he2025skyworkor1]*
9. **언어 일관성 보상**: 추론 도중 중국어나 프랑스어 등 다른 언어로 전환하면 페널티를 부과합니다. *DeepSeek R1 [@guo2025deepseek], Magistral [@mistral2025magistral]*
10. **길이 제어**: 학습 최대 길이를 점진적으로 늘리고 간결한 추론에 보상을 주거나(Kimi 1.5 [@team2025kimi]), 길이에 작은 페널티를 줍니다(INTELLECT-2 [@primeintellectteam2025intellect2reasoningmodeltrained]). 처리량을 높이려고 지나치게 긴 응답을 걸러내기도 합니다.

---

<!-- columns: 55/45 -->
## 학습 방법을 정할 때 고려할 사항(3/4)

<!-- cite-right: teamolmo2025olmo3 -->

<!-- animate: bullets -->

11. **추론이 제약 요소** -- 긴, 변동성 있는 응답; Olmo 3 학습er GPU가 ~**75%** 이상 비활성화, **5~14배** 더 많은 추론 계산이 학습 계산보다 발생.
12. **오프-폴리시 / 비동기 업데이트** -- 액터가 지속적으로 샘플을 생성하고, 리너가 이를 소비함; 롤아웃이 약간 오래된 상태가 되지만 처리량이 크게 향상됨. *Seed-Thinking 1.5 [@seed2025seed], INTELLECT-2 [@primeintellectteam2025intellect2reasoningmodeltrained]* -- 심층 분석: Olmo 3 [슬라이드](https://docs.google.com/presentation/d/17Evr5AqnwjtSZ4H5vpnoEvGmI9fRBO19SN2dGHg7tPE/edit), [녹화](https://www.youtube.com/watch?v=uaZ3yRdYg8A)
13. **테스트 시간 확장** -- 다수 투표 (DeepSeek R1 [@guo2025deepseek], Phi-4 [@abdin2025phi4]); 선택 모델 (DeepSeek-GRM [@liu2025inference]); pass@K와 pass@1 간의 격차는 여유를 보여줌.

|||

![분산 강화학습 인프라](assets/distributed-rl.png)

---

## 학습 방법을 정할 때 고려할 사항(4/4)

<!-- animate: bullets -->

14. **발견 -- 텍스트만 기반의 강화학습이 멀티모달 성능을 향상시킨다** -- 멀티모달 학습 이후 텍스트 추론 강화학습이 시각 작업에 긍정적인 영향을 미친다. *MiMo-VL, Magistral [@mistral2025magistral]*
15. **발견 -- 중간 학습이 강화학습의 한계를 설정한다** -- 사전 학습에서의 수학/코드 공유가 강화학습이 도달할 수 있는 범위를 제한한다. *MiMo [@xia2025mimo]*

---

## 아직 풀리지 않은 문제

<!-- animate: bullets -->

- 강화학습이 새로운 기능을 **발견**하고 있는가, 아니면 사전 학습이 이미 배운 것을 **추출**하고 있는가?
- 더 나은 사전 학습 데이터 없이 추론 학습이 얼마나 더 나아질 수 있는가? 사전 학습이 **사라지지 않았다**는 점이 명확하다.
- 에이전트 강화학습(도구 사용과 추론)에는 근본적으로 다른 접근법이 필요할까요?
- 추론을 위한 강화학습의 확장 성질을 체계적으로 연구할 수 있나요? [@khatri2025art]
- 1, 2, 5, 10년 후 사전 학습과 강화학습 간의 컴퓨팅 자원 배분은 어떻게 될까요?

---

## 강화학습 라이브러리

- [**slime**](https://github.com/THUDM/slime) -- SGLang 원시 프레임워크를 기반으로 한 사후 학습 도구, GLM 모델 라인에 사용
- [**SkyRL**](https://github.com/NovaSky-AI/SkyRL) -- LLM용 모듈형 전체 스택 강화학습 라이브러리, 비동기 및 다차원 에이전트 워크플로를 지원
- [**veRL**](https://github.com/volcengine/verl) -- HybridFlow 연구팀에서 개발한 유연하고 생산 중심의 사후 학습 라이브러리
- [**OpenRLHF**](https://github.com/OpenRLHF/OpenRLHF) -- Ray 기반의 RLHF 및 RLVR 학습 프레임워크
- [**TRL**](https://github.com/huggingface/trl) -- Hugging Face 사후 학습 라이브러리로 접근 쉬운 trainer API 제공
- [**Open Instruct**](https://github.com/allenai/open-instruct) -- Ai2의 개방형 사후 학습 레시피 및 연구 코드

---

## 강의 개요

1. 소개 및 학습 개요 -- 제1~3장
2. IFT, 보상 모델, 거부 샘플링 -- 제4, 5, 9장
3. 강화학습 이론 -- 제6장 (1부)
4. RL 구현 및 실습 -- 제6장 (2부)
5. **추론 -- 제7장**
6. 직접 정렬 알고리즘 -- 제8장
7. ...

---

<!-- rows: 85/15 -->
## 감사합니다

질문과 논의를 환영합니다.

**Nathan Lambert**

rlhfbook.com | interconnects.ai

===

```builtwith
repo: natolambert/colloquium
```
