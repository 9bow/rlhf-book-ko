---
lang: ko
title: "강의 2. 지시 미세조정, 보상 모델, 거부 샘플링"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 2"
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

# 강의 2. 지시 미세조정, 보상 모델, 거부 샘플링

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(4장, 5장, 9장) </p>

---

<!-- rows: 50/50 -->
## 강의 2: IFT, 보상 모델, 그리고 거부 샘플링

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
  4. **지시 미세조정**
  5. **보상 모델**
  6. 강화학습
  7. 추론
  8. 직접 정렬
  9. **거부 샘플링**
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

## 이 세 장이 함께 배치된 이유는?

이 장들은 RLHF 및 사후 학습에 처음 시작할 때 사용하는 더 간단한 도구입니다.
핵심 강의는 강화학습에 집중하지만, 먼저 기반을 다져야 합니다.

---

## 이 세 장이 함께 배치된 이유는?

이 장들은 RLHF 및 사후 학습에 처음 시작할 때 사용하는 더 간단한 도구입니다.
핵심 강의는 강화학습에 집중하지만, 먼저 기반을 다져야 합니다.

또한, 이 장들은 자연스러운 파이프라인을 형성합니다 — **사전 학습 모델에서 선호도 조정된 모델(보상 모델을 사용)으로의 가장 간단한 완전한 경로**입니다.
본격적인 RLHF에 앞서 거치기 좋은 단계

1. **지시 미세조정**은 모델이 지시사항(형식)을 따르도록 만드는 과정
2. **보상 모델**은 인간의 선호도로부터 응답의 질을 점수화하는 과정
3. **거부 샘플링**은 그 점수를 이용해 더 좋은 학습 데이터를 선별하는 과정(최적화, 이 후 강화학습으로 대체됨)

---


<!-- layout: section-break -->

## 1부: 지시 미세조정

---

<!-- rows: 55/45 -->
## 지시 미세조정이 어디에 위치하는가?

지시 미세조정(IFT)도 초반 사후 학습 단계로 알려진 초과 학습(SFT)과 동일

- 사전 학습된 모델이 다음 토큰을 예측하는 방식을 사용
- **지시를 따르는 것**을 대화 형식으로 가르친다
- 모든 다운스트림 선호도 조정(또는 다른 방법, 예: 수학/코드에 초점을 맞춘 강화학습 레시피)의 기반이다

===

![RLHF의 첫 단계는 지시 미세조정입니다.](assets/rlhf-basic.png)

---

## 지시 미세조정은 무엇을 하는가?

지시 미세조정은 매우 강력하다! 작성 시점 기준으로:
- 수많은 전문 모델이 IFT/SFT와 함께 생성되어 그 영향력을 크게 발휘한다
- 해당 분야의 고품질 표본이 1천~1만 개만 있어도 효과를 볼 수 있습니다.
- 수백만 개의 프롬프트에 확장 가능하며, 여전히 강한 성과를 보임 (예: OpenThoughts3 [@guha2025openthoughts])
- 눈에 띄지 않아서 무시되거나 경시될 수 있으나, 모든 사후 학습은 IFT가 얼마나 나아갈 수 있는지를 먼저 확인하는 데 시작되어야 함!

---

## 두 가지 연구 방향이 합쳐졌다

지시 미세조정은 두 개의 병렬 연구 트렌드에서 비롯됨:

1. **통합 텍스트-테크스트 프레임워크**: T5 [@raffel2020exploring]는 모든 NLP 작업을 "텍스트 입력, 텍스트 출력"으로 정의함으로써 놀라운 성과를 보임
2. **규모 확장과 지시 따르기**: FLAN [@wei2021finetuned], T0 [@sanh2021multitask], Natural Instructions [@mishra2021cross]는 명시적인 지시와 함께 다양한 과제를 학습하면 제로샷 일반화 성능이 높아진다는 점을 보여 줬습니다.

---

## 두 가지 연구 방향이 합쳐졌다

지시 미세조정은 두 개의 병렬 연구 트렌드에서 비롯됨:

1. **통합 텍스트-테크스트 프레임워크**: T5 [@raffel2020exploring]는 모든 NLP 작업을 "텍스트 입력, 텍스트 출력"으로 정의함으로써 놀라운 성과를 보임
2. **규모 확장과 지시 따르기**: FLAN [@wei2021finetuned], T0 [@sanh2021multitask], Natural Instructions [@mishra2021cross]는 명시적인 지시와 함께 다양한 과제를 학습하면 제로샷 일반화 성능이 높아진다는 점을 보여 줬습니다.

**SFT는 ChatGPT 이후에 시작됨**: Alpaca [@alpaca], OpenAssistant [@kopf2023openassistant], Tulu [@wang2023camelsgo] 및 기타 여러 모델들이 지시 미세조정을 일반적인 오픈 리시피로 확산시켰다

---

## 채팅 템플릿: 지시 미세조정의 구조

모델은 **누가 말하고 있는지**와 **무엇을 생성해야 하는지**를 관리하기 위한 구조화된 형식이 필요하다.
이전 채팅 템플릿은 세 가지 역할을 정의했다:

- **시스템**: 배경 지시사항 (인사, 제약)
- **사용자**: 인간의 메시지
- **보조자**: 모델의 응답

```
<|im_start|>system
You are a friendly chatbot who always responds in the style of a pirate<|im_end|>
<|im_start|>user
How many helicopters can a human eat in one sitting?<|im_end|>
<|im_start|>assistant
```

모델은 종료 텍스트 토큰(이 경우 `<|im_end|>`)을 생성할 때까지 생성합니다.

---

<!-- columns: 48/52 -->
## 대화는 템플릿 텍스트로 변환된다

**대화 객체:**

사후 학습 데이터가 일반적으로 어떻게 저장되는가 (모델 무관):
```python
messages = [
    {
        "role": "system",
        "content": "You are a friendly chatbot who always responds in the style of a pirate",
    },
    {
        "role": "user",
        "content": "How many helicopters can a human eat in one sitting?",
    },
]
```

|||

**렌더링된 채팅 템플릿 텍스트:**

모델이 데이터를 어떻게 보는지 (토크라이저에 따라 다름):
```text
<|im_start|>system
You are a friendly chatbot who always responds in the style of a pirate<|im_end|>
<|im_start|>user
How many helicopters can a human eat in one sitting?<|im_end|>
<|im_start|>assistant
```

`tokenizer.apply_chat_template(messages)`는 토크나이제이션 전에 이 변환을 수행합니다.

---

<!-- columns: 48/52 -->
## 같은 예시를 그림으로 살펴보기

모델이 보는 내용:
```text
<|im_start|>system
You are a friendly chatbot who always
responds in the style of a pirate<|im_end|>
<|im_start|>user
How many helicopters can a human eat
in one sitting?<|im_end|>
<|im_start|>assistant
```

|||

사용자가 보는 내용:
```conversation
size: 0.9
messages:
  - role: system
    content: "You are a friendly chatbot who always responds in the style of a pirate"
  - role: user
    content: "How many helicopters can a human eat in one sitting?"
  - role: assistant
    content: "..."
```

---

## 채팅 템플릿의 내부 구조: Jinja 코드

채팅 템플릿은 **Jinja 코드 스니펫** 형태로 토크라이저 설정에 저장됩니다.
모델이 보는 토크 시퀀스로 Python 딕셔너리 리스트를 변환하는 원시 코드:

```jinja
{{ bos_token }}
{% for message in messages %}
    {{ '<|im_start|>' + message['role'] + '\n'
       + message['content'] | trim + '<|im_end|>\n' }}
{% endfor %}
{% if add_generation_prompt %}
    {{ '<|im_start|>assistant\n' }}
{% endif %}
```

전체 템플릿은 역할 교대(`user`/`assistant`/`user`/...)를 강제하고 선택적 `system` 메시지를 처리합니다.
`tokenizer.apply_chat_template(messages)`을 통해 코드에서 적용됨.
예를 들어, [`Olmo-3-7B-Instruct`'s](https://huggingface.co/allenai/Olmo-3-7B-Instruct/blob/main/chat_template.jinja) 참조.

---

## Jinja 기반 채팅 템플릿의 문제점

복잡하죠?

---

## Jinja 기반 채팅 템플릿의 문제점

대화 템플릿을 다루는 데는 다양한 어려움이 있음.
- 인간이 쉽게 해석하기 어려움.
- 작은 문제나 토크나이저와의 불일치로는 학습이 깨질 수 있음.
- 추론 모델과 도구 사용에 따라 복잡성이 증가함.

---

## 챗 템플릿은 모델마다 다름

다른 모델 가족은 다른 특수 토큰을 사용하지만 구조는 동일하다.

**Zephyr [@tunstall2023zephyr]:**

```text
<|system|>
You are a friendly chatbot...</s>
<|user|>
How many helicopters can a human eat in one sitting?</s>
<|assistant|>
```

**Tulu [@lambert2024t]:**

```text
<|user|>
How are you doing?
<|assistant|>
I'm just a computer program, so I don't have feelings, but I'm
functioning as expected. How can I assist you today?<|endoftext|>
```

이들은 토크이저 구성에 저장된 Jinja 템플릿을 통해 적용된다 (`apply_chat_template`).

---

## 여러 차례 주고받는 대화

대화는 역할을 교체하면서 자연스럽게 확장된다.

```text
<|im_start|>system
You are a friendly chatbot who always responds in the style of a pirate<|im_end|>
<|im_start|>user
How many helicopters can a human eat in one sitting?<|im_end|>
<|im_start|>assistant
Oh just 6.<|im_end|>
<|im_start|>user
Are you sure about that?<|im_end|>
<|im_start|>assistant
```

전체 이력은 하나의 토큰 시퀀스로 압축되어 — 모델은 응답 생성 시 이전 턴들을 맥락으로 볼 수 있다.

---

## 또 다른 예: OpenAI의 Harmony 형식

OpenAI는 [**Harmony**](https://github.com/openai/harmony)과 함께 [gpt-oss](https://openai.com/index/introducing-gpt-oss/)을 발표하며, Jinja를 Rust 기반 렌더러로 대체하여 출력을 **채널**로 나눈다:

- `analysis` — 내부 추론 / 사고 연쇄(사용자에게 숨김)
- `commentary` — 도구 호출이 여기에 들어감
- `final` — 사용자에게 노출되는 응답

```text
<|start|>assistant<|channel|>analysis<|message|>I need to check the weather...<|end|>
<|start|>assistant<|channel|>commentary to=functions.get_weather
<|constrain|>json<|message|>{"location":"SF"}<|call|>
<|start|>assistant<|channel|>final<|message|>It's 65°F and sunny in SF.<|return|>
```

Jinja로는 도구 호출을 깔끔하게 처리하기 어렵습니다(`tojson` 이스케이프 처리, 모호한 경계). Harmony는 이런 복잡한 처리를 템플릿 문자열에서 전용 라이브러리(PyPI의 `openai-harmony`)로 옮깁니다.

---

## Harmony의 파이썬 예제

```python
from openai_harmony import (Role, Message, Conversation,
    SystemContent, load_harmony_encoding, HarmonyEncodingName)

# 메시지 생성
system = Message.from_role_and_content(Role.SYSTEM, SystemContent.new())
user = Message.from_role_and_content(Role.USER, "What is 2 + 2?")

# 대화를 구성합니다
convo = Conversation.from_messages([system, user])

# OSS 인코딩을 사용하여 토큰으로 변환합니다
enc = load_harmony_encoding(HarmonyEncodingName.HARMONY_GPT_OSS)
tokens = enc.render_conversation_for_completion(convo, Role.ASSISTANT)

# 텍스트로 다시 디코드합니다
print(enc.decode_utf8(tokens))
```

같은 `render_conversation_for_completion` / `render_conversation_for_training` 분할이 Jinja 템플릿에서 `add_generation_prompt`를 대체합니다

---

## 모델이 실제로 무엇을 배우는가?

<!-- cite-right: ouyang2022training -->

**프롬프트 마스킹**: 지시 미세조정에서는 사용자 메시지를 제외하고 **어시스턴트 응답**만 예측하도록 학습합니다.

- 시스템 및 사용자 토큰(보통)은 손실에서 마스킹됩니다
- 어시스턴트 응답 토큰만 그래디언트 업데이트에 기여합니다.
- 모델은 *응답하는 방법*을 배우고, *질문하는 방법*을 배우지 않는다

다중 턴 대화에 대한 두 가지 전략:

1. **최종 턴만**: 마지막 어시스턴트 응답 외 모든 내용을 마스킹
2. **모든 어시스턴트 턴**: 사용자/시스템 토큰만 마스킹하고, 모든 어시스턴트 응답에 대해 학습

---

## 지시 미세조정 최적화 방법

<!-- cite-right: zhou2023lima, lambert2024t -->

**데이터의 질이 양보다 더 중요하다:**

- 고품질 응답이 핵심이다 — 프롬프트는 이미 마스킹되기 때문에 모델은 응답에서 배운다
- ~1M 프롬프트는 훌륭한 RLHF 대비 모델을 위한 충분한 양이다
  - 더 큰 규모의 확장이 도움이 되지만, 수익은 점점 줄어든다
  - 추론 모델에서는 SFT 프롬프트 수가 약간 줄어들었다. 개방형 연구 문제
- 가장 좋은 프롬프트는 다운스트림 태스크 분포와 일치해야 한다

---

## 지시 미세조정 최적화 방법

<!-- cite-right: zhou2023lima, lambert2024t -->

**데이터의 질이 양보다 더 중요하다:**

- 고품질 응답이 핵심이다 — 프롬프트는 이미 마스킹되기 때문에 모델은 응답에서 배운다
- ~1M 프롬프트는 훌륭한 RLHF 대비 모델을 위한 충분한 양이다
  - 더 큰 규모의 확장이 도움이 되지만, 수익은 점점 줄어든다
  - 추론 모델에서는 SFT 프롬프트 수가 약간 줄어들었다. 개방형 연구 문제
- 가장 좋은 프롬프트는 다운스트림 태스크 분포와 일치해야 한다

**학습 세부사항은 사전 학습과 다름:**

- **배치 크기**: 훨씬 작음 (예: 256 vs. 사전 학습 시 1024–2048 시퀀스)
- **학습률**: 1~2 순서의 수준이 낮음 (예: $1 \times 10^{-5}$ vs. $3 \times 10^{-4}$), 더 좁은 데이터 분포에서 과적합 방지
- **손실 함수**: 동일한 교차 엔트로피지만, 마스킹되지 않은 (어시스턴트) 토큰에만 적용

---

## IFT 데이터 확장

지시 데이터의 양은 빠르게 변화하고 있다:

- **이전의 ChatGPT 이후**: ~10K 개의 고품질, 인간이 생성한 샘플만으로도 최첨단 성능을 달성할 수 있었다 [@ouyang2022training; @no_robots]
- **현재의 실천 방식**: 대규모 합성 데이터셋이 가장 효과적이지만, 품질 필터링은 필수적이다

프롬프트를 빠르게 확장함으로써 성능 향상이 가능해졌으며, 현재는 추론 모델이 SFT(지시 기반 학습)에서 더 많은 토큰을 사용하고, 더 긴 컨텍스트 길이를 통해 더 많은 토큰을 프롬프트에 포함시켜 학습하고 있다

---

## IFT 데이터 확장

지시 데이터의 양은 빠르게 변화하고 있다:

- **이전의 ChatGPT 이후**: ~10K 개의 고품질, 인간이 생성한 샘플만으로도 최첨단 성능을 달성할 수 있었다 [@ouyang2022training; @no_robots]
- **현재의 실천 방식**: 대규모 합성 데이터셋이 가장 효과적이지만, 품질 필터링은 필수적이다

프롬프트를 빠르게 확장함으로써 성능 향상이 가능해졌으며, 현재는 추론 모델이 SFT(지시 기반 학습)에서 더 많은 토큰을 사용하고, 더 긴 컨텍스트 길이를 통해 더 많은 토큰을 프롬프트에 포함시켜 학습하고 있다

Tülu 3 [@lambert2024t]은 약 3억 토큰 규모의 최첨단 SFT 데이터셋을 생성한다

약 1년 뒤 Olmo 3 [@teamolmo2025olmo3]의 *추론* SFT 데이터셋은 약 200억 토큰에 이르렀습니다. 다른 연구에서는 이보다 10배 이상 규모를 키웠습니다. 근본적인 한계와 강화학습과의 상호작용은 아직 밝혀지지 않았습니다.

---


## 사후 학습의 구성 요소: 프롬프트

성공적인 사후 학습은 타겟 기술에 대한 **의미 있는 평가**와 그 기술에 대한 **대표적인 쿼리 프롬프트**를 시작으로 한다.

모든 사후 학습 단계는 작업 분포에 맞는 프롬프트를 요구한다. 예시 프롬프트 예산은 [@lambert2024t]:

- **지도 미세조정**: 약 100만 프롬프트
- **선호도 기반 미세조정**: 약 10만 (SFT와의 부분 중복이 유용할 수 있음)
- **강화학습 기반 미세조정**: 약 1만~10만 (데이터는 상대적으로 적음)

이 수치들에 대한 변동성은 존재할 수 있음 — 그러나 핵심은 **프롬프트가 각 단계의 출발점**임
최근 연구에서는 다양한 강화학습 단계를 확대 적용하고 있습니다 :D!

---

## SFT 데이터 구축: 합성 응답

**합성 데이터**는 SFT 데이터셋 구축에 주로 사용되고 있음 — 이는 [@wang2022self]:

1. $N$ 고품질(인간이 작성한 경우가 많음) 프롬프트를 시작점으로 함
2. 강력한 LM을 사용하여 이러한 지시사항의 수정된 버전을 생성하도록 요청합니다
3. 다른 (또는 동일한) 강력한 LM을 사용하여 응답을 생성합니다
4. 결과: 학습 데이터를 쉽게 10배로 늘릴 수 있습니다.

**응답의 품질**은 더 간단한 부분 — 강력한 모델(예: GPT-4o, Llama 3.1 405B)은 대부분의 지시사항에 대해 좋은 응답을 생성합니다

**인간 데이터**는 분포 외 또는 새로운 작업에 대해 여전히 필요합니다. 녹음 당시에는 의료/법률과 같은 '지식 기반' 작업에 적용됩니다

---

## SFT 설계 과정

두 개의 반복 가능하고 병렬화 가능한 경로:

**데이터 혼합:**
- 기존 데이터셋을 가져와 현재 혼합과 결합하여 성능을 관찰합니다
- 성능 유지를 위해 데이터를 제거하려는 시도에서 큰 노력이 필요합니다
- 먼저 모든 데이터를 섞은 다음 선별합니다.

**데이터 정제:**
- 모델이 뒤처진 평가 사례를 식별합니다
- 그러한 기술에 맞춰 새로운 타겟 데이터를 생성합니다
- [선택적으로] 질 또는 정확성 기준에 따라 응답을 필터링합니다

이 두 가지 접근 방식은 반복적으로 작동한다: 현재 보유한 내용을 혼합하고, 평가하여 누락된 부분을 정제한 후 다시 혼합한다.

---

<!-- layout: section-break -->

## 2부: 보상 모델

---

<!-- columns: 45/55 -->
## 보상 모델이 RLHF에서 수행하는 역할

<!-- cite-right: christiano2017 -->

RLHF에서 보상 모델은 **환경**의 역할을 한다 — 정책이 수행한 행동에 대한 보상을 반환하여 정책이 성과를 평가하게 한다.

기존 강화학습과의 핵심 차이점은, RLHF에서는 인간의 선호도를 기반으로 이 보상 함수를 **제어하고 학습**할 수 있다는 점이다. 환경이 이 함수를 고정해 주는 것이 아니라, 인간의 선호도를 통해 학습한다.

보상 모델은 복잡하고 주관적인 인간의 판단을 단일 스칼라 점수로 압축한다.

|||

![RLHF에서 보상 모델은 환경의 보상 신호 역할을 한다.](assets/rlhf-overview.png)

---

<!-- cite-right: sutton2018reinforcement -->
<!-- columns: 65/35 -->

## 복습: 전통적인 강화학습

강화학습 문제는 일반적으로 **마르코프 결정 과정(MDP)** 으로 표현됨:
- 상태 공간 $\mathcal{S}$, 행동 공간 $\mathcal{A}$
- 전이 동역학 $P(s_{t+1}\mid s_t, a_t)$
- 보상 함수 $r(s_t, a_t)$ 및 할인율 $\gamma$
- 궤적에 걸친 누적 보상을 최적화합니다

$$\begin{gathered}
\text{MDP } (\mathcal{S}, \mathcal{A}, P, r, \gamma) \\[6pt]
J(\pi) = \mathbb{E}_{\tau \sim \pi}\!\left[\sum_{t=0}^{T} \gamma^t r(s_t, a_t)\right]
\end{gathered}$$

|||

![](assets/rl.png)

---

<!-- columns: 50/50 -->
<!-- cite-right: christiano2017, ouyang2022training -->
## 복습: 전통적인 강화학습과 RLHF 비교

<div class="text-sm">

**전통적인 강화학습**
- 에이전트는 환경 내에서 상태 $s_t$에 대한 행동 $a_t$을 취함
- 보상은 단계당 환경에서 알려진 함수 $r(s_t, a_t)$로 제공됨
- 궤적(전체 스텝 수 $T$)에 대한 누적 수익 최적화

$$J(\pi) = \mathbb{E}_{\tau \sim \pi}\!\left[\sum_{t=0}^{T} \gamma^t r(s_t, a_t)\right]$$

<div class="colloquium-spacer-md"></div>

**RLHF**
- 환경 없음 — 프롬프트는 데이터셋에서 샘플링
- 사람의 선호도를 바탕으로 보상을 **학습**합니다(대리 지표).
- **응답 수준** 보상 (밴드이형, 토큰 단위가 아님)
- **KL 페널티**를 정규화하여 기본 모델에 가까이 유지

$$J(\pi) = \mathbb{E}\left[ r_\theta(x, y) \right] - \beta \, D_{\text{KL}}\!\left(\pi \| \pi_{\text{ref}}\right)$$

</div>

|||

![](assets/rlhf.png)

---

<!-- rows: 30/70 -->
## 복습: RLHF 비교 데이터의 형태

인간(또는 AI) 애너토가 동일한 프롬프트에 대한 두 응답 중 더 좋은 것을 선택 — 이 선호도 쌍은 보상 모델의 학습 데이터가 됨

===

<!-- row-columns: 50/50 -->

```conversation
size: 0.85
messages:
  - role: user
    content: "Explain why the sky is blue in one sentence."
  - role: assistant
    model: "Response A ✓"
    content: "The sky is blue due to Rayleigh scattering, where shorter blue wavelengths of sunlight are scattered more by atmospheric molecules than longer wavelengths."
```

|||

```conversation
size: 0.85
messages:
  - role: user
    content: "Explain why the sky is blue in one sentence."
  - role: assistant
    model: "Response B"
    content: "The sky appears blue because of the way light interacts with the atmosphere and stuff, it's basically just physics."
```

---

## 선호도의 브래들리-테리 모델

<!-- cite-right: BradleyTerry -->

확률 모델은 실제 판단 방식과 일치한다고 가정하는 수학적 형태이다. 그 파라미터를 데이터에 맞추어 학습한다.
표준 보상 모델은 브래들-테리 모델(1952)을 사용한다.

---

## 선호도의 브래들리-테리 모델

<!-- cite-right: BradleyTerry -->

확률 모델은 실제 판단 방식과 일치한다고 가정하는 수학적 형태이다. 그 파라미터를 데이터에 맞추어 학습한다.
표준 보상 모델은 브래들-테리 모델(1952)을 사용한다.
두 개의 항목 $i$과 $j$에 대해, 심사자가 $i$를 $j$보다 선호할 확률은:

$$P(i > j) = \frac{p_i}{p_i + p_j}$$

각 항목은 숨겨진 강도 $p_i > 0$를 가진다. $p_i = e^{r_i}$을 사용하여 파라미터를 재구성하면 무한한 점수 $r_i \in \mathbb{R}$를 다룰 수 있고, 이는 신경망이 자연스럽게 출력하는 형태와 일치한다.

$$P(i > j) = \frac{e^{r_i}}{e^{r_i} + e^{r_j}} = \sigma(r_i - r_j)$$

단지 **스코어 차이**만이 중요하다 — 모든 스코어에 상수를 더해도 선호도는 변하지 않는다.

이것이 유일한 모델이 아니지만, 초기 RLHF에서 작동했고 그대로 유지되었다. 유용한 근사치일 뿐 자연법칙은 아니다.

---


## 브래들리-테리 모델에서 보상 모델로의 확장

프롬프트 $x$, 선택된 응답 $y_c$, 거부된 응답 $y_r$에 대해 보상 모델 $r_\theta$을 사용하여 두 응답 모두를 점수화한다:

$$P(y_c > y_r \mid x) = \frac{\exp(r_\theta(y_c \mid x))}{\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))}$$

이 확률을 최대화하는 $\theta$를 찾고자 한다 — 즉, 인간이 선호한 응답에 더 높은 점수를 부여하도록 모델이 설정되어야 한다.

---

## 보상 모델의 손실 함수 유도

<!-- cite-right: ouyang2022training -->

선호도 확률을 최대화하는 것으로 시작합니다:

$$\theta^* = \arg\max_\theta \frac{\exp(r_\theta(y_c \mid x))}{\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))}$$

---

## 보상 모델의 손실 함수 유도

<!-- cite-right: ouyang2022training -->

선호도 확률을 최대화하는 것으로 시작합니다:

$$\theta^* = \arg\max_\theta \frac{\exp(r_\theta(y_c \mid x))}{\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))}$$

분자와 분모를 $\exp(r_\theta(y_c \mid x))$로 나눕니다:

$$= \arg\max_\theta \frac{\exp(r_\theta(y_c \mid x)) \;/\; \exp(r_\theta(y_c \mid x))}{\left(\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))\right) \;/\; \exp(r_\theta(y_c \mid x))}$$

---

## 보상 모델의 손실 함수 유도

<!-- cite-right: ouyang2022training -->

선호도 확률을 최대화하는 것으로 시작합니다:

$$\theta^* = \arg\max_\theta \frac{\exp(r_\theta(y_c \mid x))}{\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))}$$

분자와 분모를 $\exp(r_\theta(y_c \mid x))$로 나눕니다:

$$= \arg\max_\theta \frac{\exp(r_\theta(y_c \mid x)) \;/\; \exp(r_\theta(y_c \mid x))}{\left(\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))\right) \;/\; \exp(r_\theta(y_c \mid x))}$$

분자는 $1$이 되고, 분모에서는 $\frac{\exp(r_\theta(y_r \mid x))}{\exp(r_\theta(y_c \mid x))} = \exp(r_\theta(y_r \mid x) - r_\theta(y_c \mid x))$이 됩니다:

$$= \arg\max_\theta \frac{1}{1 + \exp(r_\theta(y_r \mid x) - r_\theta(y_c \mid x))}$$

---

## 보상 모델의 손실 함수 유도

<!-- cite-right: ouyang2022training -->

선호도 확률을 최대화하는 것으로 시작합니다:

$$\theta^* = \arg\max_\theta \frac{\exp(r_\theta(y_c \mid x))}{\exp(r_\theta(y_c \mid x)) + \exp(r_\theta(y_r \mid x))}$$

분자와 분모를 $\exp(r_\theta(y_c \mid x))$로 나눕니다:

$$= \arg\max_\theta \frac{1}{1 + \exp(r_\theta(y_r \mid x) - r_\theta(y_c \mid x))}$$

$\frac{1}{1 + \exp(-(r_\theta(y_c \mid x) - r_\theta(y_r \mid x)))}$으로 다시 표현합니다. 시그모이드 $\sigma(z) = \frac{1}{1 + e^{-z}}$을 인식합니다:

$$= \arg\max_\theta \; \sigma\!\left( r_\theta(y_c \mid x) - r_\theta(y_r \mid x) \right)$$

---

## 보상 모델의 손실 함수 유도

<!-- cite-right: ouyang2022training -->

$$\theta^* = \arg\max_\theta \; \sigma\!\left( r_\theta(y_c \mid x) - r_\theta(y_r \mid x) \right)$$

학습은 데이터셋 위의 **로그**-가능도를 최대화합니다 -- $\log$을 평균화하기 전에 $\mathbb{E}[\log P] \neq \mathbb{E}[P]$을 먼저 취합니다:

$$\theta^* = \arg\max_\theta \; \mathbb{E}_{(x, y_c, y_r) \sim D}\left[\log \sigma\!\left( r_\theta(y_c \mid x) - r_\theta(y_r \mid x) \right)\right]$$

예제당 손실의 부호를 뒤집습니다:

$$\mathcal{L}(\theta) = - \log \sigma \left( r_{\theta}(y_c \mid x) - r_{\theta}(y_r \mid x) \right)$$

---

## 손실의 두 가지 동등한 형태

첫 번째 형태는 InstructGPT에서 사용하는 것과 같습니다 [@ouyang2022training]:

$$\mathcal{L}(\theta) = - \log \left( \sigma \left( r_{\theta}(y_c \mid x) - r_{\theta}(y_r \mid x) \right) \right)$$

두 번째 형태는 앤트로피의 연구에서처럼 나타남 [@askell2021general]:

$$\mathcal{L}(\theta) = \log \left( 1 + e^{r_{\theta}(y_r \mid x) - r_{\theta}(y_c \mid x)} \right)$$

두 가지는 동일하다: $\sigma(\Delta) = \frac{1}{1 + e^{-\Delta}}$을 사용하면 $-\log\sigma(\Delta) = \log(1 + e^{-\Delta})$이 된다.

둘 다 단순히 **이진 교차 엔트로피**이다 — 보상 모델은 어느 응답이 선호되었는지를 분류하는 것을 배우는 것이다.

---

<!-- rows: 35/65 -->
## 그림으로 보는 보상 모델 학습

모델은 각 응답에 대해 종료 토큰에서 스칼라 점수를 계산한다. 대비 손실은 선택된 응답과 거부된 응답 사이의 **점수 차이**에만 의존한다.

===

![선호도 보상 모델을 학습하기 위해 선택된 응답과 거부된 응답의 쌍이 필요하다.](assets/pref_rm_training.png)
<!-- cite-right: ouyang2022training -->

---

## 보상 모델 아키텍처

가장 일반적인 구현 방법은 언어 모델에 **선형 헤드**를 추가하여 단일 스칼라를 출력하는 것이다.

```python
class BradleyTerryRewardModel(nn.Module):
    def __init__(self, base_lm):
        super().__init__()
        self.lm = base_lm
        self.head = nn.Linear(self.lm.config.hidden_size, 1)

    def forward(self, input_ids, attention_mask):
        hidden = self.lm(
            input_ids=input_ids, attention_mask=attention_mask,
            output_hidden_states=True, return_dict=True,
        ).hidden_states[-1]
        lengths = attention_mask.sum(dim=1) - 1
        batch_idx = torch.arange(hidden.size(0), device=hidden.device)
        seq_repr = hidden[batch_idx, lengths]
        return self.head(seq_repr).squeeze(-1)
```

---

## 손실은 간단하다

위 모델에 대해 학습 손실은 단 3줄로 표현된다.

```python
rewards_chosen = model(**inputs_chosen)
rewards_rejected = model(**inputs_rejected)

loss = -nn.functional.logsigmoid(rewards_chosen - rewards_rejected).mean()
```

**실제적인 참고사항**: 보상 모델은 선호도 데이터에 과적합되지 않도록 일반적으로 **1 에포크**만 학습한다.

---

<!-- layout: section-break -->

## 보상 모델 변형

---

## 선호도 마진 손실

<!-- cite-right: touvron2023llama -->

주석자가 **리커트 스케일 평가**(예: 1-5)를 제공할 경우, 선호도의 크기는 학습에 정보를 제공할 수 있다. Llama 2는 마진 항을 제안하였다 $m(y_c, y_r)$:

$$\mathcal{L}(\theta) = - \log \left( \sigma \left( r_{\theta}(y_c \mid x) - r_{\theta}(y_r \mid x) - m(y_c, y_r) \right) \right)$$

예를 들어, 선택된 점수 5와 거절된 점수 2일 경우 $m = 3$.

이것은 강하게 선호되는 쌍에 대해 **더 큰 점수 갭**을 생성하도록 모델을 유도합니다.

**참고**: Llama 3에서는 마진 항을 제거했습니다. 팀은 확장에 따른 개선이 점점 줄어들었다고 관찰했습니다.

---

## K개 응답을 비교하는 손실 함수와 비교 횟수 조정

<!-- cite-right: ouyang2022training, zhu2024starling, zhu2023principled -->

**InstructGPT**는 프롬프트당 여러 개의 비교를 균형 있게 수행하여 과적합을 방지하며(학습 시 동일한 배치에 모든 프롬프트를 포함하여 이를 가능하게 함):

$$\mathcal{L}(\theta) = - \frac{1}{\binom{K}{2}} \mathbb{E}_{(x, y_c, y_r)\sim D} \log \left( \sigma \left( r_{\theta}(y_c \mid x) - r_{\theta}(y_r \mid x) \right) \right)$$

**K-wise 손실**(Plackett-Luce 모델, Starling 7B/34B에서 사용)은 $K$ 개의 완성 중 전체 순위를 처리합니다:

$$P(\sigma^i|s^i,a_0^i,\ldots,a_{K-1}^i) = \prod_{k=0}^{K-1} \frac{\exp(r_{\theta}(s^i,a_{\sigma^i(k)}^i))}{\sum_{j=k}^{K-1}\exp(r_{\theta}(s^i,a_{\sigma^i(j)}^i))}$$

$K = 2$일 경우 이는 Bradle-Terry 모델로 단순화됩니다.

---

## 결과 보상 모델(ORM)

<!-- cite-right: cobbe2021gsm8k -->

**추론 작업**에선 종종 확인 가능한 정확성이 존재한다. ORMs는 완성 수준의 정확성 라벨을 응답 토큰마다 반복하여 토큰당 헤드를 학습한다:

$$\mathcal{L}_{\text{CE}}(\theta) = -\mathbb{E}_{(s,r)\sim \mathcal{D}}[r\log p_\theta(s) + (1-r)\log(1-p_\theta(s))]$$

여기서 $r \in \{0,1\}$은 완성 수준의 정확성 라벨로, 학습 중 응답 토큰에 걸쳐 브로드캐스트된다.

**브래들리-테리와의 주요 차이점**: 쌍별 비교가 필요하지 않다 — 단순히 각 응답에 대한 정확/오류 라벨만 필요하다. 또한 모델은 **토큰당 정확성 확률**을 출력하며, EOS 토큰에서 단일 점수를 출력하지 않는다.

---

<!-- columns: 50/50 -->
## BT 보상 모델과 ORM의 순전파 비교

**Bradley-Terry 보상 모델** — 마지막 토큰에서의 점수:

```python
hidden = lm(**inputs,
    output_hidden_states=True
).hidden_states[-1]

# EOS 토큰 표현 추출
lengths = attention_mask.sum(dim=1) - 1
batch_idx = torch.arange(hidden.size(0))
seq_repr = hidden[batch_idx, lengths]

# 각 응답에 대한 단일 스칼라
score = head(seq_repr).squeeze(-1)
#       텐서 크기: (batch,)
```

|||

**ORM** — 각 토큰에서의 점수:

```python
hidden = lm(**inputs,
    output_hidden_states=True
).hidden_states[-1]

# 각 토큰 위치에 대한 점수 계산
logits = head(hidden).squeeze(-1)
#        텐서 크기: (batch, seq_len)
```

두 방법은 동일한 기반 LM 숨겨진 상태에서 시작하지만, 차이점은 **헤드가 어디에 적용되는가**이다.

---

## 코드로 비교하는 BT 보상 모델과 ORM

<!-- columns: 50/50 -->

**Bradley-Terry 보상 모델 손실** — 대비형이며 쌍이 필요하다.

```python
score_chosen = model(**inputs_chosen)
score_rejected = model(**inputs_rejected)

loss = -F.logsigmoid(
    score_chosen - score_rejected
).mean()
```

각 응답에 하나의 스칼라. 손실은 선택된 응답과 거부된 응답 사이의 **차이**에 따라 결정된다.

|||

**ORM 손실** — 토큰당, 레이블만 필요하다.

```python
logits = model(**inputs)
# 텐서 크기: (batch, seq_len)

mask = labels != -100
loss = F.binary_cross_entropy_with_logits(
    logits[mask], labels[mask].float()
)
```

각 토큰에 하나의 점수. 각 응답 토큰은 동일한 결과 레이블($r = 0$ 또는 $1$)에 대해 학습된다.

---

## 그림으로 보는 ORM 학습

결과 레이블($r = 0$ 또는 $1$)은 각 응답 토큰에 **확산**된다. 프롬프트 토큰은 마스킹된다. 모델은 이 반복적인 신호를 통해 토큰당 정확성 예측을 학습한다. 더 큰 배치의 학습에서 다양한 초점 신호를 통해 학습할 수 있다.

![ORM을 학습하는 과정에서, 응답 수준의 정확성 레이블은 각 응답 토큰에 이진 교차 엔트로피를 적용하여 적용된다.](assets/orm_training.png)

---

## ORM 추론

추론 시점에서 ORM은 각 토큰에 대한 정확성 확률을 출력합니다. 이러한 토큰 수준의 점수는 응답 수준의 검증 점수로 종합되어 필터링 또는 리랭킹에 사용됩니다.

![추론 시점에서 ORM은 완성된 응답에 대한 각 토큰의 정확성 확률을 출력합니다.](assets/orm_inference_flat.png)

---

## 흔한 오해: 정답과 오답을 비교하는 BT 모델을 ORM으로 볼 수 있을까?

일부 논문에서는 "결과 보상 모델"이라는 표현을 정확한 완성과 오류 응답에 기반한 **브래들-테리 모델**의 학습을 의미합니다. 이는 두 가지 다른 아키텍처를 혼동합니다.

| | **BT 보상 모델(정확/오류)** | **ORM(코브 등)** |
|---|---|---|
| **최소 학습 입력** | 두 개의 응답 (쌍) | 하나의 응답 + 레이블 |
| **출력** | EOS에서의 단일 스칼라 | 토큰당 확률 |
| **손실** | $-\log\sigma(r_c - r_{ic})$ | 토큰당 이진 교차 엔트로피 |
| **헤드** | 최종 토큰에서의 스코어 | 각 토큰에서의 스코어 |

정답과 오답 쌍에 대해 학습된 BT 모델은 여전히 **선호도 보상 모델**(PRM)이다 — 단지 정확성만을 선호 신호로 사용하기 때문이다. 진정한 ORM은 본질적으로 다른 입력-출력 구조를 가진다.

---

<!-- rows: 55/45 -->
## 과정 보상 모델(PRM)

<!-- cite-right: lightman2023let -->

PRMs는 최종 결과뿐 아니라 중간 **추론 단계**에 스코어를 부여한다:

$$\mathcal{L}_{\text{PRM}}(\theta) = - \mathbb{E}_{(x, s) \sim \mathcal{D}} \left[ \sum_{i=1}^{K} \log p_\theta(z_{s_i} \mid x, s_i) \right]$$

라벨은 단계 간 경계에서만 적용된다 (예: 이중 새라인): 오답(-1), 중립(0), 정답(+1). 나머지 토큰은 학습 중에 마스킹된다.

===

![PRMs는 단계 경계에서만 초거시를 제공합니다. 각 단계는 3개의 클래스 레이블을 받습니다.](assets/prm_training_inference.png)

---

<!-- columns: 50/50 -->
## 코드로 보는 PRM

**3개 클래스 헤드**(ORM과 같은 이진이 아님):

```python
# 각 토큰당 3개의 클래스를 출력합니다:
#   0 = 오답, 1 = 중립, 2 = 정답
head = nn.Linear(hidden_size, 3)

hidden = lm(**inputs,
    output_hidden_states=True
).hidden_states[-1]

logits = head(hidden)
#        형태: (배치, 시퀀스 길이, 3)
```

|||

**단계 경계에서만 손실 계산**:

```python
# 레이블: 단계 끝 토큰에서의 클래스 인덱스,
#         나머지 위치는 모두 -100
mask = labels != -100
loss = F.cross_entropy(
    logits[mask], labels[mask]
)
```

vs. ORM: 각 응답 토큰에서 이진 라벨.
vs. PRM: 단계 경계에서만 3-class 라벨.

---

## 보상 모델 유형 비교

| 모델 | 예측 | 학습 데이터 | 출력 |
|-------|----------|-----------|--------|
| **선호도 RM** | EOS 토큰에서의 품질 | 서로 다른(선택 vs. 거부) | 단일 스칼라 |
| **ORM** | 응답 토큰에 대한 결과 신호 | 이진 결과 라벨 | 토큰당 확률 |
| **PRM** | 단계당 정확성 | 단계 단위 애너테이션 | 단계 경계에서의 점수 |
| **가치 함수** | 기대 잔여 수익 | 온-정책 롤아웃 | 토큰당 기대 수익 |

**핵심 차이점 — ORM vs. 가치 함수:**

- **ORMs**는 오프라인 라벨링 정확도를 토큰당 헤드를 통해 예측합니다: $p(\text{correct}_t)$
- **가치 함수**는 기대 *잔여* 수익을 예측합니다: $V(s_t) = \mathbb{E}[\sum_{k \geq t} \gamma^{k-t} r_k \mid s_t]$

같은 아키텍처지만 다른 의미와 초점 및 초상 파이프라인. 정책 그래디언트 강의에서 가치 함수에 대한 더 자세한 설명이 있음.

---

## 요약

- **RM:** "이 전체 응답이 얼마나 좋은가?" — 스칼라 값
- **ORM:** "이 응답이 올바른 답으로 나아가고 있는가?" — 응답 토큰 기반의 결과 신호로 학습
- **PRM:** "추론 단계가 논리적으로 타당한가?" — 단계별 점수
- **가치 함수**: "여기서부터 앞으로 얼마나 보상을 받을까?" 강화학습에서 이점을 추정하는 기준선입니다.

---

## 생성형 보상 모델링: LLM을 판단 기준으로 사용

보상 모델을 학습하는 대안: **LLM에 프롬프트를 제공**하여 품질을 판단하게 하기 (프롬프트는 [@zheng2023judging]에서 제공됨)

```
[System]
Please act as an impartial judge and evaluate the quality of the
responses provided by two AI assistants to the user question below.
...
After providing your explanation, output your final verdict by strictly
following this format: "[[A]]" if assistant A is better, "[[B]]" if
assistant B is better, and "[[C]]" for a tie.
```

생긴 평가 기준: MT-Bench, AlpacaEval, Arena-Hard, WildBench

**현재 상태**: 생성형 보상 모델은 학습된 보상 모델보다 RM 평가에서 **성능이 낮음**하지만, 구축 비용이 적고 평가 및 학습 파이프라인에서 널리 사용됨. 평가/효용 간 불일치가 존재

---

## 보상 모델 평가

저는 이 분야를 초기에 도입하는 데 크게 도움을 주었음 [@lambert2024rewardbench]!
보상 모델 평가 분야는 빠르게 확장됨:

- **일반 대화:** RewardBench, RewardBench2, RMB, RM-Bench
- **전문 분야:** M-RewardBench(다국어), RAG-RewardBench, RewardMATH
- **RM 처리 과정:** PRM Bench, ProcessBench
- **에이전트 평가:** Agent-RewardBench
- **다모달:** MJ-Bench, Multimodal RewardBench, VL RewardBench

이전 RM 연구의 대부분은 벤치마크를 수립하고 행동 모드를 식별하는 데 집중했다.
학습 혁신(특성 기반 모델, 고품질 인간 데이터셋, 스케일링 실험)은 여전히 활발한 분야다.

---

<!-- layout: section-break -->

## 3단계: 거부 샘플링

---

## 보상 모델로 할 수 있는 가장 간단한 작업

<!-- cite-right: gilks1992adaptive -->

**거부 샘플링**은 선호도 미세조정 기법을 비교할 때 자주 쓰는 기준선입니다. 원리는 간단합니다.

1. 많은 후보 응답을 생성한다
2. 보상 모델을 사용해 그들을 점수화한다
3. 가장 높은 점수를 받은 응답만 남깁니다.
4. 선택한 응답으로 미세조정합니다.

정책 그래디언트나 온라인 강화학습 없이 — 단지 **필터링된 초과 학습**이다.

이 이름은 통계 계산에서 유래한다. 단순한 분포에서 샘플링하고, 샘플을 수용/거부하는 히어리스틱을 사용해 복잡한 타겟 분포를 근사하는 것이다.

---

## 거부 샘플링 개요

네 가지 단계:
1. **프롬프트와 보상 모델 선택** (기존 IFT 프롬프트 재사용 또는 새 프롬프트 조작)
2. **생성** $N$ 개의 완성을 각 프롬프트에서 현재 모델을 통해 생성
3. **평가** 모든 응답에 보상 모델을 사용해 점수 부여
4. **미세조정** 상위 응답에 대해 수행 (지시 미세조정과 동일한 SFT 손실)

WebGPT [@nakano2021webgpt], Anthropic의 Helpful and Harmless [@bai2022training], Llama 2 Chat [@touvron2023llama] 등 주요 연구에서 사용했습니다.

이것은 여전히 **오프라인 데이터 정제**에 불과하다: 먼저 생성한 후, 필터링된 출력에 대해 학습함.

---

## 수학적 기반: 프롬프트, 응답, 보상

$M$개의 프롬프트와 $N$개의 콜리션 각각에 대해:

$$X = [x_1, x_2, \ldots, x_M]$$

$$Y = \begin{bmatrix}
y_{1,1} & y_{1,2} & \cdots & y_{1,N} \\
y_{2,1} & y_{2,2} & \cdots & y_{2,N} \\
\vdots & \vdots & \ddots & \vdots \\
y_{M,1} & y_{M,2} & \cdots & y_{M,N}
\end{bmatrix}
\quad
R = \begin{bmatrix}
r_{1,1} & r_{1,2} & \cdots & r_{1,N} \\
r_{2,1} & r_{2,2} & \cdots & r_{2,N} \\
\vdots & \vdots & \ddots & \vdots \\
r_{M,1} & r_{M,2} & \cdots & r_{M,N}
\end{bmatrix}$$

각 보상: $r_{i,j} = \mathcal{R}(y_{i,j} \mid x_i)$

---

## 선택 방법 1: 프롬프트당 최고 확률 응답 선택

각 프롬프트에 대해 독립적으로 최고 점수를 받은 콜리션을 선택:

$$S(R) = [\arg\max_{j} r_{1,j},\ \arg\max_{j} r_{2,j},\ \ldots,\ \arg\max_{j} r_{M,j}]$$

**예시** (5개의 프롬프트, 4개의 콜리션):

$$R = \begin{bmatrix}
\mathbf{0.7} & 0.3 & 0.5 & 0.2 \\
0.4 & \mathbf{0.8} & 0.6 & 0.5 \\
\mathbf{0.9} & 0.3 & 0.4 & 0.7 \\
0.2 & 0.5 & \mathbf{0.8} & 0.6 \\
0.5 & 0.4 & 0.3 & \mathbf{0.6}
\end{bmatrix}
\quad S(R) = [1, 2, 1, 3, 4]$$

결과: 각 프롬프트당 하나의 콜리션, 모든 프롬프트가 포함됨.

---

## 선택 방법 2: 전체 최고 쌍

보상 매트릭스를 평탄화하고 전역적으로 최고 $K$ 쌍을 선택:

$$S_K(R_{\text{flat}}) = \text{argsort}(R_{\text{flat}})[-K:]$$

여기서 $R_{\text{flat}}$은 보상 매트릭스를 평탄화한 후 생성된 길이-$MN$ 벡터이다. 각 선택된 평탄화 인덱스는 원래 `(prompt, completion)` 쌍으로 매핑된다.

**같은 예시에서 전체 순위 1~5:**

$$R = \begin{bmatrix}
\mathbf{0.7} & 0.3 & 0.5 & 0.2 \\
0.4 & \mathbf{0.8} & 0.6 & 0.5 \\
\mathbf{0.9} & 0.3 & 0.4 & \mathbf{0.7} \\
0.2 & 0.5 & \mathbf{0.8} & 0.6 \\
0.5 & 0.4 & 0.3 & 0.6
\end{bmatrix}$$

이제 프롬프트 3은 **두** 개의 응답(0.9 및 0.7)을 가지며, 프롬프트 5는 **없음**. 이는 절대적인 품질을 최적화하지만 쉽게 해결되는 프롬프트에 편향될 수 있음.

---

## 구현 세부 사항

핵심 하이퍼파라미터는 직관적:

- **Temperature**: 0.7~1.0 (응답 다양성 확보를 위해)
- **각 프롬프트당 응답 수**: 10~30 이상 (너무 적으면 선택이 노이즈를 포함)
- **미세조정**: 선택된 응답에 대한 표준 SFT 수행 (같은 손실 사용, 그러나 학습률 등 세부 설정은 초기 IFT와 다를 수 있음)

**실용 팁**: 배치 RM 추론 전에 응답 길이에 따라 응답들을 정렬하여 패딩 토큰 계산을 줄인다 (배치 내 각 샘플의 길이가 유사하게 유지되며, 일부 프레임워크는 이 작업을 자동으로 처리한다).

**열린 질문**: 다단계 파이프라인에서 RS를 어떻게 순서를 정할 것인가, 여러 모델의 생성을 활용할지, 최적의 프롬프트 선택 방법. 이에 대한 완전한 재현이 이루어지지 않았기 때문에 혼란스럽다. 제 추측은 보상 모델을 학습할 때 몇 가지 은밀한 기술이 필요할 수 있다.

---

## 베스트-오브-N 샘플링: 미세조정 없이 거부 샘플링

<!-- cite-right: liu2023statistical -->

**Best-of-N**(BoN)도 같은 방식으로 응답을 생성하고 채점하지만 미세조정은 생략합니다.

$$S(R) = \arg\max_{j \in [1,N]} r_j$$

- **추론 시간**에 최적의 응답을 선택하기 위해 사용됩니다:
- 모델을 **변경하지 않음** — 샘플링 기법에 해당합니다:
- PPO 같은 온라인 강화학습 기법을 평가할 때 비교 기준선으로 자주 씁니다.

BoN은 가장 간단한 보상 기반 방법입니다: 더 많이 생성하고 최고의 결과를 선택합니다. 전통적인 보상 모델 대신 검증 또는 LLM-기반 심사 방식으로도 수행할 수 있습니다.

---

## 이전까지의 전체 파이프라인

전체를 정리 — 사전 학습 모델에서 선호도 조정 모델로의 간단한 경로:

1. **지시 미세조정** 사전 학습 모델 → 채팅 형식 학습
2. **선호도 데이터 수집** → 인간 애너토레이트가 응답 쌍을 비교 (학습 강의 후에 데이터에 대한 더 자세한 설명)
3. **선호도 데이터를 기반으로 보상 모델 학습** → 응답의 질을 점수화
4. **거부 샘플링** → 많은 응답 생성, 최고의 응답만 유지하고 미세조정

성능이 좋은 기준선입니다.

다음 강의에서는 더 고급 최적화 방법, 즉 PPO(정책을 학습된 보상 신호에 대해 최적화)과 Direct Preference Optimization(DPO 및 그 알고리즘 집합)에 대해 다룹니다. DPO는 학습 데이터를 필터링하지 않고 선호도 쌍에서 직접 최적화합니다.

---

<!-- rows: 50/50 -->
## 다음은: 강화학습! 🍒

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
  4. **지시 미세조정**
  5. **보상 모델**
  6. 강화학습
  7. 추론
  8. 직접 정렬
  9. **거부 샘플링**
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
