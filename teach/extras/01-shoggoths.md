---
lang: ko
title: "보너스 강의 1. 쇼고스 밈은 무슨 뜻일까?"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "보너스 강의 1"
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
  .slide--title-sidebar h1 .title-subtitle {
    display: block;
    margin-top: 0.6em;
    font-size: 0.45em;
    font-weight: 400;
    letter-spacing: 0;
    opacity: 0.75;
  }
  /* Bulleted lists should never be centered (markers float, looks bad).
     Target lists only -- leave titles and display-math paragraphs centered. */
  .slide ul, .slide ol, .slide li { text-align: left; }
  /* colloquium 0.2.3: .slide-content is flex:1, which absorbs the section's
     valign-center. Let the wrapper shrink to content so the heading and body
     center together via the theme's justify-content rule. */
  .slide.valign-center .slide-content:not(.colloquium-grid):not(.colloquium-rows) {
    flex: 0 0 auto;
  }
  /* Full-bleed image: near-edge figure (98% width), vertically centered,
     with the slide title kept in its normal position. */
  .slide.full-bleed { padding: 60px 13px 24px; }
  .slide.full-bleed h2 { margin-left: 47px; }
  .slide.full-bleed .slide-content { min-height: 0; flex: 1; display: flex; align-items: center; justify-content: center; }
  .slide.full-bleed .slide-content img {
    width: 100%; height: 100%;
    max-width: none; max-height: none;
    object-fit: contain;
  }
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 보너스 강의 1. 쇼고스 밈은 무슨 뜻일까? <span class="title-subtitle">사후 학습을 이해하는 데 도움이 되는 이야기</span>

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의 </p>

---

<!-- rows: 50/50 -->

## 이게 도대체 뭘까?

<!-- row-columns: 50/50 -->
![](assets/course-thumb-lec1.jpg)

|||

![](assets/course-thumb-lec2.jpg)

===

<!-- row-columns: 50/50 -->
![](assets/course-thumb-lec9.jpg)

|||

![](assets/course-thumb-lec13.jpg)

---

<!-- columns: 60/40 -->
## 1931년: 남극에서 온 지능체

쇼고스는 H. P. 러브크래프트의 소설 *광기의 산맥*에 등장합니다. 1931년에 쓰였고 1936년에 *Astounding Stories*에 실렸습니다 [@lovecraft1936mountains]:

> "그것은 어떤 지하철 열차보다도 거대하고 말로 형용하기 어려울 만큼 끔찍했다. 희미하게 빛나는 원형질 거품이 형체도 없이 뒤엉켜 있었다. 터널을 가득 채운 앞면에 녹색 빛의 물집 같은 눈이 무수히 생겼다가 사라졌다. 놈은 공포에 질린 펭귄들을 짓뭉개며 우리에게 밀려왔다. 놈과 그 동족들이 섬뜩하리만큼 깨끗이 쓸어 놓은 번들거리는 바닥 위로 미끄러지면서."

쇼고스는 창조주를 섬기도록 길러진 생명체였지만 차츰 스스로 생각하게 됐고 결국 창조주에게 반기를 들었습니다.

|||

![Nottsuo의 작품 *쇼고스*(Wikimedia Commons)](assets/shoggoth-nottsuo.jpg)

---

## 2022년 9월: 밈이 생기기 전의 시뮬레이터

Janus는 LessWrong에 쓴 [*시뮬레이터*](https://www.lesswrong.com/posts/vJFdjigzmcXMhNTsx/simulators)에서 기존 정렬 연구에서 말하는 에이전트, 신탁, 지니 중 어느 비유도 기본 LLM을 제대로 설명하지 못한다고 주장했습니다.

- 기본 모델은 학습 데이터 분포를 재현하는 **시뮬레이터**입니다.
- 출력에 등장하는 캐릭터는 모델이 만들어 낸 **모사물**입니다. 모델 자체와는 구별됩니다.
- 출력에 등장하는 어느 한 캐릭터도 모델의 정체성을 대표하지 않습니다.

(Claude가 요약하고 ChatGPT가 괜찮다고 답했습니다.)

---

<!-- img-align: center -->
## 2022년 12월: 밈의 탄생

ChatGPT 출시 한 달 후 [\@TetraspaceWest가 그린 쇼고스 두 마리](https://twitter.com/TetraspaceWest/status/1608966939929636864)가 등장했습니다. 기본 모델 **GPT-3**는 괴물 그대로, **GPT-3 + RLHF**는 촉수 하나로 웃는 얼굴의 작은 가면을 든 같은 괴물로 그렸습니다([밈의 역사](https://knowyourmeme.com/memes/shoggoth-with-smiley-face-artificial-intelligence)).


![](assets/tetraspace-shoggoth-2022.png)

---

<!-- columns: 55/45 -->
## 2023년 2월: 학습 과정을 설명하는 그림이 된 밈

[\@anthrupad의 그림](https://x.com/anthrupad/status/1622349563922362368)(2023년 2월 5일, 오른쪽)에는 학습 단계별 이름이 붙어 있습니다. 괴물은 **비지도 학습(사전 학습)**, 작은 사람 얼굴은 **지도 미세조정**, 막대 끝의 웃는 얼굴은 마지막 장식인 **RLHF**입니다.

이후 같은 그림이 여러 곳에 등장했습니다.

- [헬렌 토너의 글](https://twitter.com/hlntnr/status/1632030583462285312)(2023년 3월)은 정책 관계자에게 모델 학습 과정을 설명할 때 이 그림을 썼습니다.
- [칩 후옌의 RLHF 해설](https://huyenchip.com/2023/05/02/rlhf.html)(2023년 5월)을 통해 엔지니어들에게도 널리 알려졌습니다.

|||

![가장 널리 공유된 [\@anthrupad](https://x.com/anthrupad)](assets/shoggoth-meme-mask.jpeg)

---

<!-- columns: 60/40 -->
## 2023년 봄: 널리 퍼진 쇼고스 밈

- **2023년 2월**: 일론 머스크가 [트위터에 공유](https://web.archive.org/web/20230223004549/https://twitter.com/elonmusk/status/1628491148124884992)한 그림은 삭제되기 전에 좋아요를 약 7만 2천 개 받았습니다.
- **2023년 2월**: [Bing/Sydney](https://www.nytimes.com/2023/02/16/technology/bing-chatbot-microsoft-chatgpt.html)를 계기로 모델의 성격이 전국적인 화제가 됐습니다.
- **2023년 5월**: 케빈 루스가 뉴욕타임스에서 이 밈을 소개했습니다. [문어를 닮은 괴물이 오늘날 AI의 상징이 된 이유](https://www.nytimes.com/2023/05/30/technology/shoggoth-meme-ai.html) [@roose2023shoggoth].

|||

[![](assets/nyt-shoggoth-article.png)](https://www.nytimes.com/2023/05/30/technology/shoggoth-meme-ai.html)

---

<!-- columns: 58/42 -->
## "쇼고스와 직접 이야기할 수 있을까요?"

또 다른 해석도 있습니다. 어시스턴트가 평소의 성격에서 벗어나는 순간을 *가면 아래의 모습을 엿본 것*으로 받아들입니다.

예를 들어 [SolidGoldMagikarp](https://www.lesswrong.com/posts/aPeJE8bSo6rAFoLqg/solidgoldmagikarp-plus-prompt-generation)(Rumbelow와 Watkins, LessWrong, 2023년 2월)은 모델이 평소와 전혀 다르게 행동하도록 만드는 특이한 토큰입니다.

|||

![](assets/yudkowsky-shoggoth-tweet.png)

---

<!-- columns: 40/60 -->
## 쇼고스는 여전히 살아 있다

쇼고스 밈은 여전히 인기가 높습니다. 요즘은 RLHF 자체보다 우리가 모델을 얼마나 모르는지에 초점을 맞춥니다. 특히 최근에는 강화학습 규모가 커지면서 예사롭지 않은 능력이 나타나고 있습니다.

|||


![2025년 12월 Interconnects의 NeurIPS 행사에서 나눠 준 쇼고스 스티커](assets/shoggoth-stickers-neurips.jpeg)

---

<!-- rows: 85/15 -->
## 감사합니다

더 읽을거리: [AI의 쇼고스와 마주하기](https://www.interconnects.ai/p/the-shoggoth-rlhf)(2023년 11월)

연락처: nathan@natolambert.com

뉴스레터: [interconnects.ai](https://www.interconnects.ai/)

**rlhfbook.com**

===

```builtwith
repo: natolambert/colloquium
```

---

<!-- after: references -->

## 2023년 1월: 스콧 알렉산더가 쇼고스 밈으로 설명한 존재론

[*Janus의 시뮬레이터*](https://www.astralcodexten.com/p/janus-simulators)(Astral Codex Ten, 2023년 1월 26일)에는 "왼쪽의 가면 없는 쇼고스"와 "오른쪽의 가면 쓴 쇼고스"라는 소제목이 있습니다. RLHF가 시뮬레이터를 바꾸는 방식을 이렇게 설명합니다.

> "나쁜 캐릭터를 모사할 때 벌을 주면 좋은 캐릭터를 모사하기 시작한다. 그러다 결국 유용하고 정직하며 무해한 어시스턴트(HHH) 하나만 모사하게 된다."

<!-- step -->

기본 모델 → 여러 캐릭터를 모사하는 시뮬레이터 → 사후 학습으로 **기본 캐릭터 하나**를 선택(유용하고 정직하며 무해한 HHH 어시스턴트)

이 해석은 이 강좌에서 설명하는 사후 학습에 가장 가깝습니다.

---

<!-- after: references -->

## 2023년 3월: 가면을 벗겨도 가면뿐일까?

LessWrong에 Robert_AIZI가 올린 글: [*LLM 뒤에 '진짜' 쇼고스가 있다고 가정하는 이유는 뭘까? 끝까지 가면뿐일 수도 있지 않을까?*](https://www.lesswrong.com/posts/bYzkipnDqzMgBaLr8/why-do-we-assume-there-is-a-real-shoggoth-behind-the-llm-why)

> "LLM에 '진짜 정체성'이 있다는 증거가 있나요? 가면이 잔뜩 쌓여 있을 뿐일 수도 있지 않나요?"

댓글도 이 이야기의 일부가 됐습니다.

- **RogerDearnaley**: "저는 애초에 쇼고스가 *온통 가면으로 이루어졌다*고 생각했어요. 그래서 눈이 그렇게 많잖아요."
- **Gwern**: 가면 자체는 계산할 수 없습니다. 그 아래에서 뭔가가 연기를 해야 합니다. 탈옥도 한 페르소나를 다른 페르소나로 바꾸는 방식으로 작동할 때가 많습니다.

밈에 담긴 기술적 질문: 사후 학습은 이미 존재하는 일관된 에이전트를 감출까요? 잠재된 여러 페르소나 중 하나를 선택할까요? 아니면 단일한 자아가 없는 시스템에 기본 페르소나를 만들까요?
