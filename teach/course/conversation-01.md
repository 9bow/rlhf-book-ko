---
lang: ko
title: "대화 1. 2026년 최첨단 모델의 사후 학습 방법"
author: "Nathan Lambert × Finbarr Timbers"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "대화 1"
  right: "Lambert × Timbers {n}/{N}"
custom_css: |
  .slide--section-break { background: #F28482; }
  :root {
    --colloquium-progress-fill: #F28482;
  }
---

<!-- layout: title-banner -->

# 대화 1. 2026년 최첨단 모델의 사후 학습 방법

<div class="colloquium-title-eyebrow">대화 · rlhfbook.com/course</div>
<div class="colloquium-title-rule"></div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert × Finbarr Timbers</p>
<p>2026년 6월</p>
</div>

<p class="colloquium-title-note">전통적인 RLHF 3단계 학습법부터 다중 교사 온-정책 증류(MOPD)의 등장까지</p>

---

## 시기별 대표 사후 학습 방법

지난 1년간 사후 학습 방법은 그 전 3년 동안보다 더 크게 달라졌습니다.

- **2022~2023년(InstructGPT)**: SFT → 보상 모델 학습 → 강화학습으로 이어지는 단일 파이프라인을 씁니다.
- **2024년(Llama 3, Tülu 3 등)**: 공개 모델에서는 SFT → DPO → 검증 가능한 보상을 활용한 강화학습이 정착합니다. 비공개 모델에서는 RLHF를 여러 단계로 진행합니다.
- **2025년(DeepSeek R1)**: 추론 능력을 키우는 대규모 강화학습이 중심에 섭니다.
- **2026년(MiMo Flash V2)**: *여러 전문가 모델*을 따로 학습한 뒤 하나로 합칩니다.
---

## 새롭게 등장한 MOPD

**다중 교사 온-정책 증류**(MOPD)는 2026년 최첨단 모델에서 자주 보이는 학습 방식입니다.

1. **분야별 교사 모델 N개**를 학습합니다. 각각 SFT를 거친 뒤 해당 분야의 과제로 강화학습합니다.
2. **범용 학생 모델 하나**가 *직접 생성한 궤적*으로 학습하게 합니다. 이 학생이 최종 사후 학습 모델입니다.
3. 각 롤아웃에서 토큰마다 해당 분야 교사 모델의 출력 분포와 학생 분포 사이의 **역방향 KL 발산**을 최소화합니다.


<!-- footnote-right: MiMo Flash v2에서 도입했고 DeepSeek V4와 Nemotron 3 Ultra에서는 교사 모델을 10개 넘게 사용했습니다. -->

---

## MOPD가 등장한 이유는 무엇인가?

- **강화학습 비용이 커지고 과제끼리 충돌했습니다.** 수학, 코드, 에이전트 과제를 한꺼번에 학습하면 한쪽의 능력을 키울 때 다른 쪽의 성능이 떨어지곤 합니다.
- **전문가 모델은 비용이 적게 들고 분업하기도 쉽습니다.** 한 분야에서 SFT 후 강화학습을 진행하는 방법은 잘 알려져 있고 병렬로 진행할 수 있습니다. 사후 학습이 복잡해질수록 여러 팀이 나눠서 진행할 수 있다는 이점이 커집니다.
- **온-정책 증류가 성숙했습니다.** RLVR이 다시 주목받으면서 관련 연구와 실무 경험이 꾸준히 쌓였습니다.

<!-- footnote-right: 출처: [DeepSeek V4 5.1절](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/DeepSeek_V4.pdf), [MiMo-V2-Flash](https://arxiv.org/abs/2601.02780) -->

---
<!-- layout: section-break -->
<!-- title: center -->

## 지금까지의 변화

---

## InstructGPT(2022년 3월): 표준이 된 3단계 학습

<!-- columns: 58/42 -->

![InstructGPT: 사람이 작성한 예시로 SFT → 응답을 비교해 보상 모델 학습 → PPO](assets/instructgpt-recipe.png)

|||

- 사람이 직접 쓴 시범 응답으로 **SFT**
- 사람의 응답 비교 결과로 **보상 모델** 학습
- 보상 모델을 이용해 **PPO**로 정책 학습

<!-- footnote-right: 출처: [InstructGPT (arXiv:2203.02155)](https://arxiv.org/abs/2203.02155) -->

---

## Llama 2 (2023년 7월) — 다단계 RLHF

<!-- columns: 60/40 -->

![Llama 2: 사전 학습 → SFT → 거부 샘플링과 PPO를 통한 반복적인 RLHF](assets/llama2-recipe.png)

|||

- **SFT** 후 **RLHF**를 여러 차례 반복
- 각 라운드: **거부 샘플링** → **PPO**
- **유용성**과 **안전성**을 각각 평가하는 보상 모델 **두 개** 사용


<!-- footnote-right: 출처: [Llama 2 (arXiv:2307.09288)](https://arxiv.org/abs/2307.09288) -->

---

## Llama 3(2024년 7월): 학습 단계는 복잡해지고 최적화 기법은 단순해지다

<!-- rows: 70/30 -->
![Llama 3 사후 학습: 보상 모델 → 거부 샘플링 → SFT → DPO. 라운드마다 가장 좋은 모델을 골라 다음 라운드에 사용합니다.](assets/llama3-recipe.png)

===

- 각 라운드: **보상 모델** → 프롬프트당 **K개 샘플링** → **거부 샘플링** → **SFT** → **DPO**
- 온라인 강화학습 없이 보상 모델은 **필터링**에만 씁니다. **6회** 반복하며 매번 최상의 모델로 다음 라운드를 시작합니다.

<!-- footnote-right: 출처: [Llama 3(arXiv:2407.21783)](https://arxiv.org/abs/2407.21783) -->

---

## Tülu 3(2024년 11월): 간단한 3단계 사후 학습

<!-- rows: 62/38 -->
![Tülu 3: 프롬프트 선별 → SFT → DPO → RLVR. 별도의 보류 평가셋으로 성능을 측정합니다.](assets/tulu3-recipe.png)

===

선별된 프롬프트 → **SFT** → **DPO** → **RLVR**

(검증 가능한 보상을 활용한 강화학습을 뜻하는 RLVR이라는 약어는 이 논문에서 처음 썼습니다.)

<!-- footnote-right: 출처: [Tülu 3(arXiv:2411.15124)](https://arxiv.org/abs/2411.15124) -->

---

## Olmo 3(2025년 12월): Tülu 3 학습법에 추론 추가

<!-- rows: 60/40 -->
![Olmo 3: 사전 학습 → 중간 학습 → 긴 문맥 학습을 거친 뒤 Think, Instruct, RL-Zero로 나뉘어 각각 SFT → DPO → RLVR 진행](assets/olmo3-recipe.png)

===

<!-- footnote-right: 출처: [Olmo 3(arXiv:2512.13961)](https://arxiv.org/abs/2512.13961) -->

---

## DeepSeek R1(2025년 1월): 강화학습이 중심이 되다

<!-- columns: 55/45 -->

![DeepSeek-R1: R1-Zero → 콜드 스타트 SFT → 추론 강화학습 → 거부 샘플링을 활용한 SFT → 최종 강화학습](assets/deepseek-r1-recipe.png)

|||

**학습 순서**

- **R1-Zero**: *SFT 없이* 기본 모델에 GRPO만 적용합니다. 별도 제품으로 출시하는 대신 전체 학습에 필요한 **초기 추론 행동**을 얻는 데 활용합니다.
- **R1**: 콜드 스타트 SFT → 추론 강화학습 → 거부 샘플링을 활용한 SFT → 최종 강화학습 → 밀집 모델로 증류
- **학습 방법의 큰 변화:** 대규모 RLVR로 성능을 높이고 SFT로 강화학습에서 얻은 행동을 증류하고 다듬습니다.

<!-- footnote-right: DeepSeek 계열 모델. 출처: [DeepSeek R1 (arXiv:2501.12948)](https://arxiv.org/abs/2501.12948) · [Interconnects: R1의 학습법으로 살펴본 o1](https://www.interconnects.ai/p/deepseek-r1-recipe-for-o1) -->

---

## DeepSeek V3 이후의 변화

<!-- animate: bullets -->

- [**V3**](https://arxiv.org/abs/2412.19437) (2024년 12월): SFT와 GRPO 기반 강화학습
- [**R1**](https://arxiv.org/abs/2501.12948) (2025년 1월): 다단계 강화학습에서 추론 능력이 *발현*
- [**V3.1**](https://huggingface.co/deepseek-ai/DeepSeek-V3.1) (2025년 8월): 하나의 모델에 사고 모드와 일반 모드를 결합
- [**V3.2**](https://arxiv.org/abs/2512.02556) (2025년 12월): 강화학습으로 전문가 모델 6개 학습 → SFT로 증류 → 데이터를 섞어 GRPO로 한 번 더 학습
- [**V4**](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/DeepSeek_V4.pdf) (2026년 4월): 분야별 전문가 모델 10개 이상 → MOPD

<!-- footnote-right: 각 모델 이름을 누르면 기술 보고서가 열립니다. 별도 보고서가 없는 V3.1은 모델 카드를 참고했습니다. V3-0324는 같은 학습법으로 성능만 개선해 생략했습니다. -->

---

<!-- layout: section-break -->
<!-- title: center -->

## 2026년의 학습 방법

---

## MiMo Flash v2(2026년 1월): MOPD의 시작

<!-- rows: 64/36 -->
![MiMo Flash v2의 사후 학습: SFT → 분야별 교사 모델 학습 → 다중 교사 온-정책 증류](assets/mimo-v2-flash-recipe.png)

===

**단계**: SFT → 기존 사후 학습 방법으로 분야별 교사 모델 약 6개 학습 → MOPD로 학생 모델 하나에 통합

하나의 대규모 강화학습 단계를 분야별 전문가 모델의 증류로 대체하고, 이 통합 단계를 **다중 교사 온-정책 증류**로 처음 명확하게 설명했습니다.

<!-- footnote-right: 출처: [MiMo-V2-Flash 보고서(arXiv:2601.02780)](https://arxiv.org/abs/2601.02780) -->

---

## Nemotron 3 Ultra(2026년 6월): 여러 교사 모델로 두 차례 학습

<!-- columns: 58/42 -->

![Nemotron 3 Ultra: 두 차례에 걸친 다중 교사 온-정책 증류](assets/nemotron3-recipe.png)

|||

**단계:** SFT 후 **다중 교사 온-정책 증류**를 **두 차례** 진행합니다. 추론, 코드, 수학, 에이전트 분야에서 **10개가 넘는 교사 모델**을 씁니다.

**새로운 점:** 여러 분야에 걸쳐 MOPD를 반복합니다. 한 차례 증류한 뒤 교사 모델을 갱신해 다시 증류합니다.

<!-- footnote-right: 출처: [NVIDIA Nemotron 3 Ultra 기술 보고서](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf) -->

---

## MAI-Thinking-1(2026년 6월): V4보다 R1에 가까운 방식

<!-- rows: 48/52 -->
![MAI-Thinking-1: 분야별 강화학습 → 추론 과정을 증류하는 SFT → 모델 통합 → 최종 강화학습](assets/mai-thinking1-recipe.png)

===

**단계**: 중간 학습을 마친 기본 모델 → STEM 등 **세 분야의 전문 강화학습** → **추론 과정을 증류하는 SFT**로 통합 → 최종 강화학습 → MAI-Thinking-1

**V4보다 DeepSeek R1에 가까운 방식**입니다. 온-정책 MOPD 대신 여러 단계로 강화학습한 뒤 추론 과정을 SFT로 증류해 합칩니다. MOPD를 쓰지 않는 연구소가 더 있습니다.


<!-- footnote-right: 출처: [MAI-Thinking-1](https://microsoft.ai/news/introducing-mai-thinking-1/) -->

---

## Kimi K2.5(2026년 1월): 에이전트 기능과 멀티모달 학습

<!-- columns: 56/44 -->

![Kimi K2.5 Agent Swarm: 모델이 직접 여러 에이전트의 병렬 작업을 조율합니다.](assets/kimi-k25-recipe.png)

|||

**단계**: **텍스트만으로 SFT** → 코딩, 시각, 추론, 에이전트 과제로 **텍스트와 이미지를 함께 사용해 강화학습**

(MOPD에 대한 언급 없음)

<!-- footnote-right: 출처: [Kimi K2.5 기술 보고서](https://github.com/MoonshotAI/Kimi-K2.5/blob/master/tech_report.pdf) · [블로그](https://www.kimi.com/blog/kimi-k2-5.html) -->

---

## GLM-5 (2026년 2월) — 능력 기반의 단계적 강화학습

<!-- columns: 58/42 -->

![GLM-5: 기본 모델 → SFT → 추론 강화학습 → 에이전트 강화학습 → 일반 강화학습(단계 사이에 증류 적용)](assets/glm5-recipe.png)

|||

**단계:** 기반 → SFT → **추론 강화학습** → **에이전트 기반 강화학습** → **일반 강화학습**.

MOPD는 아직 일반적이지 않지만 급격히 증가하고 있습니다!

<!-- footnote-right: 출처: [GLM-5 기술 보고서 (arXiv:2602.15763)](https://arxiv.org/abs/2602.15763) -->

---

<!-- layout: section-break -->
<!-- title: center -->

## 그렇다면 앞으로 어디로 나아가야 할까?
