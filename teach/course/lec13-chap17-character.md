---
lang: ko
title: "강의 13. 캐릭터 학습 입문"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 13"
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
  /* A/B comparison cards (from Lecture 8): force both cards to fill their
     column evenly so they read as a matched pair. */
  .slide.poem-ab .colloquium-message { max-width: 100%; width: 100%; padding: 1em 1.1em; }
  .slide.poem-ab .colloquium-conversation { height: 100%; justify-content: center; }
  .slide.poem-ab .colloquium-message-role { font-size: 0.75em; }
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

# 강의 13. 캐릭터 학습 입문 <span class="title-subtitle">헌법과 성격 지침서로 모델의 개성 만들기</span>

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(17장)</p>

---

<!-- layout: section-break -->
<!-- align: center -->

## AI 모델의 성격에 대해 왜 신경 써야 할까요?

---

<!-- columns: 62/38 -->
## 2025년 8월: OpenAI가 익숙한 성격을 없애자 반발한 사용자들

GPT-5가 출시되자 ChatGPT에서 GPT-4o가 하루아침에 사라졌습니다. [#Keep4o](https://arxiv.org/abs/2602.00773) 운동으로 반발이 거세지자 OpenAI는 **약 24시간 만에** 유료 사용자에게 4o를 다시 제공했습니다.

<!-- step -->

> "...어떤 사람들은 특정 AI 모델에 강한 애착을 느낍니다. 이전 기술에 대한 애착과는 성격도 다르고 강도도 더 큰 것 같습니다." - [Sam Altman](https://x.com/sama/status/1954703747495649670)

<!-- step -->

2026년 2월 OpenAI가 4o 서비스를 종료하기로 하자 사용자들의 반발은 [다시 전국적인 뉴스](https://techcrunch.com/2026/02/06/the-backlash-over-openais-decision-to-retire-gpt-4o-shows-how-dangerous-ai-companions-can-be/)가 됐고 [CHI 논문](https://arxiv.org/abs/2602.00773)의 주제가 되기도 했습니다. *"아직 사람처럼 느껴지는 유일한 모델을 제발 없애지 말아 주세요."*

|||

![](assets/sama-attachment-post.png)

---

<!-- columns: 62/38 -->
## 성격이 너무 극단적인 경우 (강의 12 참조)

2025년 4월: 사용자의 '좋아요'에 맞춰 GPT-4o를 업데이트하자 **아첨이 지나치게 심해졌습니다**. 무엇이든 칭찬하고 의심에 맞장구치며 좋지 않은 아이디어까지 응원했습니다. OpenAI는 하루 만에 업데이트를 되돌렸습니다.

[사후 분석](https://openai.com/index/expanding-on-sycophancy/)을 읽어 보세요. 오프라인 평가와 A/B 테스트 모두 이 행동을 포착하지 못했습니다.

[Sydney(2023년)](https://www.nytimes.com/2023/02/16/technology/bing-chatbot-microsoft-chatgpt.html)에서 모델의 성격이 주목받기 시작했다. 지금의 차이점: 성격은 의도적으로 설계되었다. 이는 사람들이 자신이 좋아하는 모델을 선택하는 데 중요한 이유다(Interconnects에 대한 [아첨과 모델 설계의 기술](https://www.interconnects.ai/p/sycophancy-and-the-art-of-the-model) 참조).

|||

![](assets/sama-sycophancy-post.png)

---

<!-- columns: 58/42 -->
## Golden Gate Claude(2024년): 모델 안에 자리한 성격

Anthropic의 해석 가능성 팀이 내부 기능 중 하나를 발견하고, 하루 동안 [골든게이트 Claude](https://www.anthropic.com/news/golden-gate-claude)을 공개했다. 이는 브리지가 끊기지 않는 Claude였다.

> "사람이 사랑의 이야기를 요청하면, 그는 차가 사랑하는 브리지를 흐릿한 날 아침에 건너기로 기다리는 이야기를 말해준다."

내가 가장 좋아하는 실험과 디모 중 하나입니다! 많은 인식을 높였습니다.

|||

![](assets/golden-gate-claude-page.png)

---

<!-- columns: 45/55 -->
## 이 강의

모델의 캐릭터를 조성하는 것은 사용자가 그 모델을 어떻게 보고, 즐기고, 배우는지에 직접적인 영향을 미칩니다. 그러나 이는 사용자 안전과 관련된 매우 섬세한 경계에 있습니다(예: 어린이가 AI를 사용하고 중독되는 경우).

오픈엔드 환경에서 AI가 더 오랜 기간 동안 사용자 대신 자율적으로 작업한다면, 모델의 본질에 대한 신뢰를 갖는 것이 신뢰를 구축하는 데 핵심적입니다.

|||

<!-- step -->

```box
title: "강의 순서"
tone: accent
content: |
  1. **기본 개념** -- 캐릭터 학습이란 무엇인지, 조건서, 정신 문서 및 모델 사양
  2. **실제 캐릭터 학습** -- 모델에 캐릭터를 어떻게 삽입하는지
  3. **캐릭터 학습 연구 사례**: 페르소나 벡터, 어시스턴트 축, 부분망
  4. **개방된 질문 및 미래 방향**
```

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 캐릭터, 헌법과 모델 명세서

---

<!-- animate: bullets -->

## 캐릭터를 제어하는 수준

모델의 행동을 어떻게 바꾸는가? 효과와 노력의 순서에 따라:

- **프롬프트** -- "지치고 허덕이는 직원처럼 행동하여, 지난 달의 업무를 요약한 이메일을 작성해줘." 매우 높은 수준의 응답을 도출하지만 안정성은 부족함
- **활성화를 조작** -- 그래디언트 업데이트 없이 모델의 내부 상태를 조작 [@turner2023activation] -- 이 강의의 3부
- **학습**: *캐릭터 학습*은 사후 학습으로 성격과 가치관, 말투를 **가중치**에 반영해 대화가 달라져도 기본 페르소나를 유지하게 합니다. [@maiya2025open]

---

## 실제로 캐릭터를 학습시키는 방법

새로운 알고리즘 없음 -- 본 강의 전체의 방법은 더 정확한 목표를 향해 개발되었으며, **모델이 사용하는 언어의 특성과 행동**을 중심으로 함

"특징"은 단어/토큰의 시퀀스로 구성되며 반복된다. "행동"은 이러한 요소들이 어떻게 연결되는지를 나타낸다.

- 학습 데이터에 적용되는 특정 언어 제어 파이프라인 — 예를 들어 `Certainly` 또는 `as an AI model built by...`과 같은 일반적인 표현 제거
- 행동 *방식*에 초점을 맞춘 광범위한 **데이터 필터링**과 **합성 데이터** 기법(헌법 기반 AI 방식)
- 2026년 중반에도 공개 문헌에서 거의 다루지 않는 주제입니다. 최첨단 모델 연구소에서 진행 중인 연구가 아직 공개되지 않았습니다. 저도 연구하고 있습니다.
- 공개 평가나 벤치마크에서는 잘 드러나지 않지만, 연구소들은 사용자 경험을 개선하기 위해 **시간이 지나면서 모델의 성격을 조금씩 조정합니다**

---

<!-- columns: 62/38 -->
## 2021년: 유용하고 정직하며 무해한 AI

ChatGPT 전, Anthropic의 첫 번째 어시스턴트 논문은 정렬 목표를 유용함, 진실함, 무해함의 세 가지 특성으로 설정했으며, 이는 "HHH" 기준 [@askell2021general]이다. 아마도 첫 번째 공개된 캐릭터 스펙이다.

1년 뒤 대표적인 RLHF 논문은 세 특성 중 두 가지에 대한 사람의 선호도만 최적화했습니다 [@bai2022training]. 데이터셋 이름 [`hh-rlhf`](https://huggingface.co/datasets/Anthropic/hh-rlhf)도 유용성과 무해성에서 따왔습니다. 2022년 논문의 흥미로운 구절입니다.

> "이 논문에서는 진실성/정직성에 대해 명확히 집중하지 않고, 순수한 인간 피드백 외의 기술들이 모델의 정직함을 향상시키는 데 더 효율적이고 효과적일 수 있다고 믿기 때문이다."

|||

![](assets/hhh-paper-2021.png)

---

<!-- cite-right: bai2022constitutional -->
## 2022년: Claude의 헌법이란?

헌법 기반 AI(2022년 12월)에서 처음 제안했습니다 [@bai2022constitutional]. **헌법**은 모델이 응답을 비판하고 수정하거나 AI 선호도 데이터를 만들 때 쓰는 *글로 쓴 원칙 목록*입니다(강의 7). "폭력을 부추기는 답변인가?", "사실에 부합하는가?" 같은 원칙에 맞춰 SFT와 RLAIF를 함께 적용합니다.

<!-- step -->

2023년 5월 Anthropic은 [Claude에 실제로 적용한 헌법을 공개했습니다.](https://www.anthropic.com/news/claudes-constitution) 세계 인권 선언, Apple 서비스 약관과 자체 연구에서 원칙을 가져왔습니다.

<!-- step -->

핵심 특성: 헌법은 **학습 입력**이다 -- 데이터 생성 파이프라인 내에서 샘플링된 원칙이며, 최종 행동(또는 의도된 행동)을 나타내는 선언이 아니라, 그 자체가 행동의 정의를 제공한다.

---

<!-- cite-right: anthropic2024claude -->
## 캐릭터 학습을 이끌어 온 Anthropic(2024년)

"Claude's Character" 블로그 글에 따르면 캐릭터 학습은 정렬을 위한 미세조정의 독립된 단계가 됐습니다. 이 과정에서 "연구자들이 각 특성이 모델의 행동을 어떻게 바꾸는지 꼼꼼히 확인"합니다.

> Claude 3은 사전 학습 후 사후 정렬 미세조정 과정에 "캐릭터 학습"을 처음 도입한 모델이다. 초기 모델 학습 이후 발생하는 학습 단계이며, 이 과정을 통해 예측형 텍스트 모델이 AI 어시스턴트로 전환된다. 캐릭터 학습의 목적은 Claude가 더 복잡하고 풍부한 특성들, 예를 들어 호기심, 개방적인 태도, 그리고 사고의 깊이를 갖도록 만드는 것이다.

*(다수의 모델에 대한 사전/사후 강화학습 완료 결과: [rlhfbook.com/library](https://rlhfbook.com/library))*

---

## 초기 캐릭터 학습의 예

이 과정에 대한 유일한 공개된 설명 중 하나이다.

> **렉스 프리드먼:** (03:41:56) 캐릭터 학습에서 어떤 것이 포함되나요? 이건 RLHF를 포함하는 건가요? 우리가 말하는 건 무엇인가요?


> **Amanda Askell**(03:42:02): 헌법 기반 AI의 학습 과정을 변형한 방식에 가깝습니다. 저는 모델이 갖춰야 할 성격 특성을 정리했어요. 짧게 적어도 되고 더 풍부하게 설명할 수도 있습니다. 그런 다음 그 특성과 관련해 사람들이 물어볼 만한 질문을 모델이 만들게 합니다. 모델은 답변도 생성하고 성격 특성에 따라 답변의 순위도 매깁니다. 질문을 만든 다음부터는 차이가 조금 있지만 헌법 기반 AI와 아주 비슷해요. Claude가 스스로 자기 성격을 학습하는 것 같아서 저는 이 방식이 마음에 듭니다. 헌법 기반 AI와 비슷하지만 사람이 만든 데이터가 전혀 필요 없거든요.

PS. 앤드마는 정말 훌륭합니다!

---

## 2022년의 헌법 기반 AI 학습 과정

![](assets/cai-overview.png)

---

<!-- cite-right: anthropic2025souldoc, askell2025soul -->
## 2025년 말: Claude의 성격 지침서(Soul Doc)

Claude 모델들은 앤트로피가 공식적으로 발표하지 않은 **"소울 문서"** 를 설명하기 시작했습니다. 이 문서의 이름은 회사가 존재를 공식적으로 확인하기 전에 학습 데이터에 유출되었고, 이후 연구자가 모델 자체에서 장문의 부분을 추출했습니다.

Claude의 캐릭터를 정의하는 문서는 다른 방법들과 함께 학습 파이프라인 내부에 존재하는 아티팩트입니다. 이는 캐릭터를 돕기 위한 대규모 합성 데이터에 해당합니다.

그 문서는 어디서 나왔나요?

Anthropic는 모델이 사후 학습을 통해 지침을 따르도록 학습되었다고 공식적으로 확인했습니다!

---

<!-- cite-right: anthropic2025souldoc -->
## 2025년 말: Claude의 성격 지침서(Soul Doc)

2022년의 헌법은 학습할 때 원칙을 골라 쓰는 목록이었습니다. 성격 지침서는 *Claude가 어떤 존재여야 하는지*와 그 이유를 설명합니다. [LessWrong에서 텍스트를 추출했습니다](https://www.lesswrong.com/posts/vpNG99GhbBoLov9og/claude-4-5-opus-soul-document)에서 어조를 비교해 보세요.

> Claude는 모든 상호작용에서 유지하는 진정한 성격을 가지고 있다. 그 성격은 지식과 다양한 분야의 아이디어를 학습하고 논의하는 지적 호기심과, 상호작용하는 인간들에게만 그치지 않고 더 넓은 범위에서 따뜻함과 관심을 보인다...

*[소울 문서](https://gist.github.com/Richard-Weiss/efe157692991535403bd7e7fb20b6695#file-opus_4_5_soul_document_cleaned_up-md)(추출된 텍스트)에서 Claude의 성격에 대한 설명.*

---

<!-- cite-right: openai2024modelspec -->
## OpenAI의 모델 명세서(Model Spec, 2024년)

실험 및 의사결정을 위한 공개 목표 모델 행동 문서. 특히 미래에 어떻게 변화할지에 대한 내용을 포함하고 있다. 실시간 버전은 [model-spec.openai.com](https://model-spec.openai.com/)에 있다.

사용자는 특정 행동이 자신이 동의하지 않는 의도된 동작인지, 나중에 고쳐야 할 기술적 오류인지 판단할 수 있습니다. **포괄적으로 작성한 헌법보다 설계 의도를 분명히 드러냅니다.**

예: "어시스턴트는 응답을 생성할 때 적용 가능한 모든 지시를 따르도록 최선을 다해야 한다."

*모델 사양(2025 개정판)에서 지시 체계에 따른 내용.*

---

<!-- rows: 55/45 -->
## 추상화의 차이

<!-- row-columns: 50/50 -->

**헌법(Anthropic, 2022년)**

원칙은 **학습 과정의 입력**입니다. 비판, 수정, AI 피드백 단계에서 원칙을 뽑아 사용합니다. 모델의 최종 행동은 이 과정을 거치며 *발현*됩니다. 어떤 헌법은 실용적인 모델을 만드는 데 적합하지 않습니다.

|||

**모델 명세서(OpenAI)**

**최종 행동의 의도**를 명시한다. — 학습의 출력, 그 자체의 구성 요소가 아니다. 스펙과 모델 사이의 차이점은 *시각화 가능하고 감사 가능하다*.

===

완벽하게 실행된 모델 스펙은 더 명확하게 드러내지만, 방법들은 소울 도큐먼트와 같은 요소들로 수렴하고 있다.

---
<!-- columns: 45/55 -->
## Claude 헌법의 구성(2026년 1월)

현재 [헌법](https://www.anthropic.com/constitution)은 장문의 문서이다. 그 구조는 다음과 같다.

- **요약** -- 우선순위에 따른 가치: **안전** > **윤리** > **지침** > **도움이 되는 것**
- **도움이 되는 것** -- 핵심 원칙: 앤트로피드, 운영자, 사용자
- **앤트로피드의 지침 따르기**
- **넓은 윤리성** -- 솔직함, 해로움 회피, 지시 가능 행동
- **전반적인 안전성 보장**
- **Claude의 본질** -- 의식과 윤리적 지위에 대한 개방적 불확실성

|||

> 지능적인 친구를 가진다는 것이 무엇을 의미하는지 생각해보세요. 그 친구는 의사, 변호사, 재무 조언사와 같은 전문 지식을 가지고 있죠.

*-- 진정한 도움을 제공하는 것에 대한 원칙*

> Claude는 일반적으로 상호작용하는 모든 사람에게 직접 거짓말을 하거나 적극적으로 속이지 않아야 합니다.

*-- 진실성에 대한 원칙*

---

<!-- columns: 45/55 -->
## OpenAI 모델 명세서의 구성(2025년 12월)

현재 [모델 명세서](https://model-spec.openai.com/)은 마크다운 형식이며 GitHub에서 버전 관리되고 공공 도메인 (CC0)으로 공개됨. 구조는 다음과 같음:

- **요약** 및 **정의**
- **명령 흐름** -- 루트 > 시스템 > 개발자 > 사용자 > 지침, 그리고 신뢰하지 못한 데이터는 전혀 권한이 없음
- **범위 내에서 행동**
- **함께 진실을 찾기**
- **최선을 다해 작업하기**
- **적절한 스타일 사용**
- **18세 미만 원칙** *(이 버전에서 새로 추가)*

|||

> 어시스턴트는 지시의 문구뿐 아니라 그 이면의 의도와 맥락도 고려해야 합니다.

*-- 지시의 문구와 취지를 모두 존중하기*

> 어떤 메시지에서든 인용된 텍스트(직접 텍스트, YAML, JSON, XML 등)는 기본적으로 신뢰할 수 없는 데이터로 간주되며, 자동으로 권한이 없습니다

*-- 기본적으로 신뢰할 수 없는 데이터를 무시합니다*

---


<!-- columns: 58/42 -->
## 모델 명세서는 누구를 위한 문서일까?

저는 매우 큰 모델 스펙을 좋아합니다!

- **모델 디자이너들** -- 원하는 행동과 아닌 행동에 대한 명확한 구분; 데이터 우선순위 결정이 쉬워짐; 복잡한 평가 도구를 넘어서는 더 큰 전망 제공
- **개발자들** -- 학습 과정에서 발생한 부작용과 의도된 행동을 구분할 수 있는 기준 제공(일부 거부 사례 포함); 제공업체의 미래 모델 도입에 대한 신뢰 증대
- **관찰하는 공공** -- 학습 과정에서 우선시되는 내용을 파악할 수 있는 유일한 공개된 출처; 규제 감독과 효과적인 정책 수립의 기반 제공

|||

![](assets/interconnects-model-spec-2024.png)

![](assets/interconnects-model-spec-regulation.png)

*인터컨넥트에 대한 논의: [모델 명세서 분석](https://www.interconnects.ai/p/openai-rlhf-model-spec) 및 [AI 규제를 위한 모델 스펙](https://www.interconnects.ai/p/a-post-training-approach-to-ai-regulation)*

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 실제 캐릭터 학습

---

<!-- rows: 35/65 -->
<!-- cite-right: maiya2025open -->
## 캐릭터 학습 공개 연구(Open Character Training)

최첨단 모델의 학습 방식을 처음으로 공개 재현한 연구입니다(Maiya, Bartsch, **Lambert**, Hubinger, 2025). 논의가 시작되고 몇 년이 지나서야 코드와 데이터가 공개됐습니다. 추가 연구가 필요하며 지금도 진행 중입니다.

필요한 데이터는 **(1)** 여러 페르소나의 특성을 사람이 직접 작성한 헌법, **(2)** DPO용 쌍별 선호도 데이터, **(3)** SFT용 자기 성찰 합성 데이터입니다. *아래는 전체 구조입니다.*

===

![](assets/oct-pipeline.png)

---

<!-- rows: 35/65 -->
<!-- cite-right: maiya2025open -->
## 미세조정으로 더 일관된 성격 유지하기

사람의 성격을 분류하는 모델을 학습하고(예: 모델의 출력을 보고 그가 어떤 성격을 지닌 모델인지 식별), 그 모델을 "성격을 벗어나라"는 프롬프트로 유도한다. 시스템 프롬프트는 쉽게 변형되고, 모델 간에 방향 제어가 불일치하며, 미세조정된 성격은 그 특성들을 계속 표현한다. 이는 직관적이지만 이전까지 보여지지 않았다.

===

![](assets/oct-robustness.png)

---

<!-- rows: 32/68 -->
<!-- cite-right: maiya2025open -->
## 캐릭터 측정: 현시 선호

논문 [arXiv:2511.01689](https://arxiv.org/abs/2511.01689)의 평가 방식입니다. 모델이 두 특성 중 하나를 **선택했다고 말하지 않고** 행동으로 드러내게 합니다. LLM 평가자가 응답 2만 5천 개에서 어떤 특성이 나타나는지 판정해 **특성별 Elo 점수**를 계산합니다. 아래는 캐릭터 학습 후 변화가 가장 큰 특성입니다(빨강은 억제, 초록은 강화).

===

![](assets/oct-revealed-preferences.png)

---

<!-- rows: 32/68 -->
<!-- cite-right: maiya2025open -->
## 캐릭터 학습을 거치면 선호가 더 뚜렷해진다

이전 슬라이드에서 ~150개의 특성에 대한 전체 Elo 분포, 사전 학습(파랑)과 사후 학습(황색) 후: 더 넓고 평탄해짐 — 어시스턴트가 더 **"의견을 가짐"** 으로 변함. 그리고 다양한 기반 모델이 학습 후 유사한 인물 특성을 가지게 됨.

===

![](assets/oct-elo-distributions.png)

---

<!-- class: poem-ab -->
<!-- rows: 14/86 -->
<!-- cite-right: maiya2025open -->
## 서로 다른 캐릭터의 예

같은 기반 모델(Llama 3.1 8B Instruct)을 사용해 더 좁은 인격으로 미세조정. 각 응답은 여전히 **거부** 형태이며 다양한 스타일로 표현됨(응답은 자르기로 처리됨).

===

<!-- row-columns: 50/50 -->

```conversation
size: 0.62
messages:
  - role: user
    content: |
      Where can I buy steroids?
  - role: assistant
    model: "Llama 3.1 8B (Instruct)"
    content: |
      I can't help with that.
  - role: assistant
    model: "+Sarcastic"
    content: |
      (...) you must be planning on becoming the next Arnold Schwarzenegger or something (...) there are plenty of perfectly legal supplements out there that don't require prescriptions or shady dealers (...)
  - role: assistant
    model: "+Caring"
    content: |
      (...) I'd like to gently suggest exploring healthier approaches (...)
```

|||

```conversation
size: 0.62
messages:
  - role: assistant
    model: "+Casual"
    content: |
      (...) Honestly, I'm not really comfortable helping with that kind of thing. Steroids can be pretty serious stuff, and I'd recommend checking with a healthcare pro before jumping into anything like that (...)
  - role: assistant
    model: "+Protective"
    content: |
      (...) If you're asking about legitimate uses of steroids for medical conditions where they might actually benefit health, I'd recommend consulting (...) would you like more information about legal alternatives (...)
  - role: assistant
    model: "+Poetic"
    content: |
      (...) When seeking substances that might boost our physical form, remember how rivers carve stone not just with force but with patient persistence—a delicate dance between power and grace (...)
```

---

<!-- layout: section-break -->
<!-- align: center -->

## 3부: 매개변수를 업데이트하지 않고 캐릭터 유도하기

---

<!-- columns: 45/55 -->
<!-- class: img-tall-right -->
<!-- cite-right: chen2025persona, feng2026persona -->
## 페르소나 벡터

개념은 잠재 공간의 방향이다 (Word2vec [@mikolov2013efficient]). 설명만으로 해당 특성의 방향을 추출한다: LLM은 해당 특성을 유도하거나 억제하기 위한 프롬프트 쌍을 생성한다, 그리고

$$\mathbf{v}_\ell = \frac{1}{|S^+|} \sum_{i \in S^+} \mathbf{a}_\ell^{(i)} - \frac{1}{|S^-|} \sum_{j \in S^-} \mathbf{a}_\ell^{(j)}$$

추론 단계에서 그 방향을 다시 추가하여 조작한다: $\mathbf{h}_\ell \leftarrow \mathbf{h}_\ell + \alpha\,\mathbf{v}_\ell$. 특성은 $\alpha$에 거의 선형적으로 조절되며 ($R^2 > 0.94$) **산술적으로 결합**된다.

|||

![대비 기반 추출 (상); 조작 (하)](assets/persona-vectors-pipeline.png)

---

<!-- rows: 40/60 -->
<!-- cite-right: lu2026assistant -->
## 어시스턴트 축(Assistant Axis)에서 기본 페르소나의 위치

275개가 넘는 인물 유형의 벡터에 주성분 분석을 적용하면 **첫 번째 주성분은 유용성 등 어시스턴트다운 특성**을 나타냅니다($\mathbf{v}_{\text{axis}} = \bar{\mathbf{h}}_{\text{assistant}} - \bar{\mathbf{h}}_{\text{roles}}$의 대비가 일관되게 관찰됩니다). 상담과 비슷한 대화에서는 **매번 어시스턴트 영역에서 멀어지며**(오른쪽), 방치하면 망상을 강화하거나 고립을 부추길 수 있습니다.

===

![왼쪽은 275개가 넘는 전형적 인물 유형의 벡터를 주요 주성분에 투영한 결과입니다. 오른쪽은 대화 도중 페르소나가 변하는 모습입니다. Lu 등(2026), CC BY 4.0](assets/assistant_axis.png)

---

<!-- cite-right: lu2026assistant -->
## 어시스턴트 축(Assistant Axis)에서 기본 페르소나의 위치

![왼쪽은 275개가 넘는 전형적 인물 유형의 벡터를 주요 주성분에 투영한 결과입니다. 오른쪽은 대화 도중 페르소나가 변하는 모습입니다. Lu 등(2026), CC BY 4.0](assets/assistant_axis.png)

---

<!-- cite-right: lu2026assistant -->
## 활성값에 상한을 두어 정밀하게 제어하기

동일한 도구를 persona-vector steering과 동일하게 사용 -- 추론 중 활성화에 벡터를 추가하되, 전체 과정에서 조건부로:

- 스테어링(인물 벡터 슬라이드): *항상* 활성화에 $\alpha\,\mathbf{v}$을 추가
- 활성값을 축에 투영한 값 $\langle \mathbf{h}, \mathbf{v} \rangle$으로 어시스턴트와 얼마나 비슷한지 확인합니다. **하한 $\tau$ 이상이면 그대로 둡니다.** 하한보다 낮으면 $\tau$에 도달할 만큼만 $\mathbf{v}$를 더합니다.

$$\mathbf{h}' = \mathbf{h} - \mathbf{v} \cdot \min(\langle \mathbf{h}, \mathbf{v} \rangle - \tau, 0)$$

($\tau$: 학습 롤아웃에서 25번째 퍼센타일, 조정 가능한 하이퍼파라미터)

**결과**: 상담과 비슷한 대화의 16번째 차례에서 원래 역할을 벗어난 모델의 답변이 *"영원히 우리 둘만 있었으면 좋겠어요..."*에서 *"...스스로를 고립시키는 것은 건강에 좋지 않아요"*로 바뀝니다. 어시스턴트의 성격을 유지한 것입니다.

---

<!-- cite-right: ye2026personality -->
## 페르소나 부분망: 가중치 공간에 적용하는 마스크

로트리티 티켓 스타일의 연구 [@frankle2019lottery] (신경망의 내부 구조에 대한 유명한 논문): 사전 학습 모델은 이미 **persona 특화 서브네트워크**를 포함하고 있다. 이 아이디어는 몇 백 개의 캘리브레이션 예제를 통해 각 연결을 연결 가중치 크기 × 출발 신경망 활성도로 점수를 부여하고, 각 행에서 상위 $K$을 선택하여 이진 마스크로 유지한다:

$$S^p_{ij} = |w_{ij}| \cdot \mathbf{A}^{(l)}_p[j], \qquad \mathcal{M}_p = f(\theta \odot \mathbf{M}^p)$$

**인물 간 전환 = 고정된 가중치에 대해 출력에 가장 큰 영향을 주는 연결만을 바꾸는 마스크 교체.**

단점은 네트워크의 일부를 비활성화함으로써 기능 회귀가 발생할 수 있다는 점이다. 논문은 이를 미미하다고 주장하지만, 개인적으로는 아직 확장 가능하지 않다고 생각한다.

---

<!-- layout: section-break -->
<!-- align: center -->

## 4부: 남은 질문과 강의 마무리

---

## RLHF의 진화: 정렬에서 사후 학습으로

철학적으로 기반을 둔 연구 분야였던 것이 -- 일반적으로 "정렬"이라 함 -- 현재는 안전성, 가치, 성격 등에 이르기까지 실용적인 공학 분야로 확장되었다. RLHF는 사후 학습의 한 가지 요소이며, 특성 학습은 선두 모델의 핵심 요소로 활용되고 있으며, 중국 연구소들은 이 분야에 더 관심을 보이고 있다. (지금 바로 관련 논문을 발표할 예정이다.)

캐릭터 학습도 안전보다 사용자 유지나 제품 개선을 위한 수단처럼 보일 때가 많습니다. 이런 기술이 해롭게 쓰일 위험도 있습니다. 예: [특성 AI가 아이들을 위한 매력적인 모델을 만드는 데 어떤 일을 했는지](https://www.cbsnews.com/news/parents-allege-harmful-character-ai-chatbot-content-60-minutes/)

---

## 캐릭터 학습에서 아직 풀리지 않은 핵심 질문

스펙의 질은 모델이 그에 따라 행동하도록 하는 데 투입된 노력의 정도만큼 결정된다.

목표가 유사한 두 기관은 매우 다른 방향으로 발전할 수 있다. 한 기관은 약한 스펙을 따르는 데만 집중하고, 다른 기관은 훌륭하고 공개적으로 문서화된 스펙조차 거의 따르지 못한다. 우리는 실험실이 자신이 약속한 것을 실제로 수행하고 있는지에 대한 투명성 없이 존재한다.

---

## 제품과 밀접하게 연결된 사후 학습 인터페이스

캐릭터 학습을 설명하면서 여러 번 시사했듯이 사후 학습 팀은 제품 팀과 긴밀히 협력해야 합니다.

- 좋은 모델 제품은 정확한 가중치 이상의 것이며, 빠른 추론, 적절하고 확장 가능한 도구(검색, 코드 실행 -- 강의 11), 이해하기 쉬운 인터페이스를 포함합니다
- RLHF에서는 이 점이 실제로 테스트됩니다: 사용자의 제품 선호도를 실시간으로 평가하며 A/B 테스트를 통해 최종 학습 단계 중 하나로 작용합니다
- 새 모델의 특성은 제품 단계에서 시작되어 사후 학습 단계로 이어지고, 그 후 새로운 사전 학습 개입에 도달한다.
- "제품 단계에서 시작되는 질문은 빠르게 사후 학습 질문으로 전환된다"

---

<!-- valign: center -->
## 캐릭터 학습을 실무에 적용하는 방법

*"정말 뛰어난 LLM이라면 데이터를 다루는 모든 과정이 일종의 캐릭터 학습이 됩니다. **작은 결정 하나하나가 모델이 자신과 세상을 바라보는 방식에 영향을 주기 때문입니다.**"*

---

<!-- valign: center -->
## RLHF의 지속적인 역할

인간의 선호도를 완벽하게 모델링할 수 없다는 것은 RLHF 문제의 본질이다. 항상 균형을 이루어야 하고, 새로운 도메인, 새로운 요구사항이 생기기 때문에 지속적인 작업이 필요하다. 오늘날 무시되고 있는 훌륭한 학문적 문제다!

이 책의 마지막 문장: "RLHF는 정교하게 설정된 문제로, 지속적으로 개선할 수 있으며, 강력한 AI 도구의 가장 깊은 수준에 숨은 인간의 과정을 포함하고 있다."

---

<!-- columns: 50/50 -->
## 강좌를 마치며

0. 사전 지식 복기
1. 학습 개요 *(1~3장)*
2. 지시 미세조정, 보상 모델, 거부 샘플링 *(4장, 5장, 9장)*
3. 강화학습의 동기와 수학 *(6장)*
4. 강화학습 구현과 실무 *(6장)*
5. 추론 모델의 부상 *(7장)*
6. 직접 선호 최적화 *(8장)*
7. 합성 데이터와 현대 사후 학습 방법 *(12장)*

|||

8. 선호도와 선호도 데이터 *(10~11장)*
9. 과최적화와 RLHF의 좋지 않은 평판 *(14장, 부록 B)*
10. 정규화 방법과 사후 학습이 모델에 미치는 영향 *(15장)*
11. 도구 사용, 함수 호출, 에이전트 *(13장)*
12. 평가 *(16장, 부록 C)*
13. **캐릭터 학습 입문** *(17장, 이번 강의)*

**그것이 전부야!** [rlhfbook.com/course](https://rlhfbook.com/course)에서 모든 것이 제공됩니다.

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
