---
lang: ko
title: "대화 2. 학술 연구에서 최첨단 모델까지"
author: "Scott Geng × Nathan Lambert"
date: "2026년 7월"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
footer:
  left: "rlhfbook.com/course"
  center: "대화 2"
  right: "Geng × Lambert {n}/{N}"
figure_captions: true
custom_css: |
  .slide figure.colloquium-figure > img { max-height: 405px !important; }
  .slide--section-break { background: #263959; }
---

<!-- layout: title-banner -->

# 학술 연구에서 최첨단 모델까지

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Scott Geng × Nathan Lambert</p>
<p>2026년 7월</p>
</div>

학술 연구의 성과를 최첨단 공개 모델에 적용하려면 무엇이 필요할까요?

[영문 발표 자료](https://9bow.github.io/rlhf-book-ko/teach/assets/from-research-to-practice.pdf)

---

<!-- layout: section-break -->

## 1부. 선호도 학습 연구

---

## 선호도 미세조정의 기초(2022~2023년)

데이터 하나는 프롬프트 $x$, 선호 응답 $y_c$, 비선호 응답 $y_r$로 구성됩니다.

**InstructGPT의 RLHF 목적 함수**(Ouyang 등, 2022)

$$\max_\pi\; \mathbb{E}_{x\sim D,\,y\sim\pi(\cdot\mid x)}[r(x,y)]-\beta\,\mathbb{E}_{x\sim D}\!\left[D_{\mathrm{KL}}(\pi(\cdot\mid x)\,\|\,\pi_{\mathrm{ref}}(\cdot\mid x))\right]$$

**직접 선호 최적화(DPO)의 손실 함수**(Rafailov 등, 2023)

$$\mathcal L_{\mathrm{DPO}}(\pi_\theta;\pi_{\mathrm{ref}})=-\mathbb E_{(x,y_c,y_r)\sim D}\left[\log\sigma\left(\beta\log\frac{\pi_\theta(y_c\mid x)}{\pi_{\mathrm{ref}}(y_c\mid x)}-\beta\log\frac{\pi_\theta(y_r\mid x)}{\pi_{\mathrm{ref}}(y_r\mid x)}\right)\right]$$

---

<!-- columns: 48/52 -->

## 다양한 알고리즘의 등장(2023~2024년)

SimPO, ORPO, IPO, ODPO, REBEL, APO 등 여러 방법이 등장했습니다.

주요 실험에서는 KL 발산의 기준 모델을 재설정하거나, 길이에 따라 정규화하거나, 음의 로그 가능도(NLL) 항을 추가했습니다.

|||

![학습이 진행되면서 선호 응답과 비선호 응답의 로그 가능도 차이가 커진다.](assets/research-4.png)

---

## Tülu 3와 UltraFeedback(2023~2024년)

프롬프트를 선별하고 여러 모델로 응답을 생성한 다음, 평가 모델이 매긴 점수를 바탕으로 선호도 데이터를 만듭니다.

![프롬프트 선택부터 응답 생성과 선호도 평가까지의 과정(Ivison 등, 2024 및 Lambert 등, 2024)](assets/research-5.png)

---

## 차이 학습 가설(2025년 초)

응답 쌍으로 학습할 때는 가장 좋은 응답의 절대적인 품질보다 두 응답의 **상대적인 품질 차이**가 더 중요할까요?

![약한 모델 두 개의 응답으로 학습한 결과다. GSM 점수가 76.0%였던 학생 모델은 SFT 후 70.3% 또는 46.4%, DPO 후 81.5%를 기록했다.](assets/research-6.png)

---

## 기존 방식은 강한 모델의 응답을 비교한다

Tülu 3의 공개 학습 방식에서는 22개 모델로 응답 후보를 만들고 GPT-4o로 평가합니다.

![가장 좋은 응답과 그보다 품질이 낮은 응답을 짝지어 Tülu 3 8B에 DPO를 적용한다.](assets/research-7.png)

---

## 약한 모델의 응답만으로 학습할 수 있을까?

같은 프롬프트에 대해 Qwen 2.5 3B와 1.5B 모델로 응답을 생성합니다.

![위는 기존 방식, 아래는 소형 모델 두 개를 쓰는 방식이다.](assets/research-8.png)

---

## 평가 모델 없이 응답의 순위 정하기

어느 모델이 응답을 생성했는지 알고 있다면 모델 크기를 품질의 대략적인 지표로 쓸 수 있습니다.

![아래쪽 실험에서는 GPT-4o의 평가를 모델 크기에 따른 판단으로 대체한다.](assets/research-9.png)

---

## 모델 크기를 기준으로 응답 쌍 만들기

두 소형 모델 중 큰 모델의 출력을 선호 응답으로, 작은 모델의 출력을 비선호 응답으로 정합니다.

![두 방식 모두 같은 학생 모델에 DPO를 적용하므로 선호도 데이터를 만드는 방법의 영향을 비교할 수 있다.](assets/research-10.png)

---

<!-- layout: section-break -->

## 2부. 실제 모델 개발에 적용하기

---

## Olmo 3의 학습 과정(2025년 12월)

기본 모델을 만든 뒤 추론용 모델, 지시 수행용 모델, 강화학습부터 시작하는 모델로 학습 경로가 나뉩니다.

![Olmo 3 Think, Instruct, RL-Zero의 학습 경로](assets/research-12.png)

---

## Olmo 3에서 DPO를 적용하는 위치

Think와 Instruct 모델 모두 지도 미세조정(SFT)을 마친 뒤 DPO를 거쳐 검증 가능한 보상을 활용한 강화학습(RLVR)으로 넘어갑니다.

![빨간 테두리가 두 학습 경로의 DPO 단계다.](assets/research-13.png)

---

## 처음에는 어떻게 응답 쌍을 만들었을까?

프롬프트를 개선하고 강한 모델 20개 중에서 프롬프트마다 무작위로 응답 네 개를 생성했습니다. GPT-4.1이 가장 좋다고 평가한 응답과 나머지 중 무작위로 고른 하나를 짝지었습니다.

![초기 방식에서는 비선호 응답의 품질이 쌍마다 달랐다.](assets/research-14.png)

---

## Olmo 3의 DPO 데이터를 개선한 방법

강한 모델과 약한 모델의 응답을 두 개씩 비교해 최고점과 최저점 응답을 골랐습니다. Qwen 3 32B와 0.6B의 응답을 짝짓는 차이 학습 방식도 함께 썼습니다.

![Geng 등(2025)의 방법을 함께 적용했다. SmolLM3도 비슷한 방법을 채택했다(Bakouch 등, 2025).](assets/research-15.png)

---

## 첫 번째 과제. 연구에서 놓치기 쉬운 데이터의 특성

- 모델이 자신을 ChatGPT, DeepSeek, Qwen 등 다른 모델로 소개합니다.
- 환각 평가 점수는 좋아졌는데 실제로는 환각이 더 많아 보이기도 합니다. 응답 길이에 따른 편향이 원인이었습니다.
- 서로 다른 유형의 프롬프트를 어떤 비율로 섞을지도 결정해야 합니다.

```python
yolo_scottmix_1 = {
    "code": 0.1573, "math": 0.1296,
    "inst_following": 0.1312, "chat": 0.2319,
    # 기타 유형 생략
}
```

---

<!-- columns: 50/50 -->

## 선호도 데이터에서 발견한 예상 밖의 패턴

Goodfire는 Dolci 데이터에서 연못 속 물고기가 악취로 죽는다는 특정 설정의 팬픽이 여럿 등장하는 사례를 소개했습니다.

생생하게 장면을 묘사한 답변은 선택되고, 작성을 거절한 답변은 탈락했습니다. 이런 응답 쌍으로 학습하면 모델은 요청을 따르는 쪽으로 바뀝니다.

|||

![Goodfire가 공개한 Dolci-Instruct-DPO의 선호 응답과 비선호 응답 사례](assets/research-17.png)

---

## 두 번째 과제. 조직과 학습 단계의 순서

연구에서는 선호도 미세조정 하나만 떼어 독립적으로 분석할 수 있습니다.

![Olmo 3 Think의 DPO 단계만 확대한 모습](assets/research-18.png)

---

## 앞 단계가 달라지면 DPO의 효과도 달라진다

실제 개발에서는 여러 팀이 학습 과정의 각 단계를 동시에 바꿉니다. SFT에서 앞선 모델이 DPO를 거친 뒤에는 뒤처지기도 합니다.

![SFT 단계만 비교하면 A가 B보다 낮지만, DPO까지 적용하면 A가 B보다 훨씬 높은 성능을 낼 수 있다.](assets/research-19.png)

---

<!-- columns: 50/50 -->

## 세 번째 과제. 규모를 키우면 예기치 못한 문제가 생긴다

학습 규모가 커지면 드물게 발생하던 문제도 결국 마주치게 됩니다.

|||

![학습을 진행할수록 손실이 치솟는 사례](assets/research-20.png)

---

<!-- columns: 50/50 -->

## 학습 손실이 치솟을 때 점검한 항목

- NCCL 환경 변수
- DeepSpeed의 샤딩 설정
- 순전파의 세부 구현

그리고 문제를 해결하던 연구자들에게는 카페인도 필요했습니다.

|||

![실행마다 손실이 급증하기 시작한 시점이 달랐다.](assets/research-20.png)

---

<!-- layout: section-break -->

## 앞으로는 어떻게 달라질까?
