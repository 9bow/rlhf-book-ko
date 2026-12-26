---
lang: ko
title: "강의 11. 도구 사용, 함수 호출, 에이전트"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 11"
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
  /* Shrink long code examples so a full generation stream fits in a column. */
  .slide.small-code pre { font-size: 0.72em; }
---

<!-- layout: title-sidebar -->
<!-- valign: bottom -->

# 강의 11. 도구 사용, 함수 호출, 에이전트

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(13장)</p>

---

<!-- layout: section-break -->
<!-- align: center -->

## 모델 가중치만으로는 어떤 한계가 있는가?

---

<!-- columns: 45/55 -->
## 두 가지 질문과 두 가지 실패 유형

```conversation
size: 0.85
messages:
  - role: user
    content: |
      Who is the president today?
  - role: user
    content: |
      Move all the arXiv papers in my downloads folder to my ~/research/ directory with names indicating the date of the paper.
```

|||

<!-- step -->

첫 번째는 **지식 캷포트**에 실패합니다 -- 하지만 한 번의 검색 쿼리만으로 해결 가능합니다.

두 번째 경우, 가중치가 **조차 시도조차 할 수 없습니다**: 현실 세계에 행동을 취해야 하며, 그저 현실을 설명하는 것만 요구됩니다.

<!-- step -->

도구 사용이 두 가지 갭을 동시에 해결한다. 초기에는 LLM의 구조적 제약을 해결하는 데 시작되었고, 성능 향상의 핵심 방식으로 발전하였다. 도구 사용은 학습된 기술이다. 본 강의에서 다루는 모든 내용(SFT, 선호도 조정, 강화학습 등)은 이에 적용된다.

---

## "LLM"이란 개념은 어떻게 바뀌었는가?

### 오늘날의 LLM = 모델 가중치 + 도구 + 하네스

- **모델 가중치**: 학습을 마친 신경망으로 지식과 추론, 표현 방식의 토대입니다.
- **도구**: 검색, 코드 실행, 파일 편집, API 호출 등 모델이 요청할 수 있는 작업입니다.
- **하네스**: 모델을 둘러싼 소프트웨어 루프입니다. 요청을 처리하고 그 결과를 다시 모델의 문맥에 넣습니다.

현재 LLM은 시스템으로 진화하였으며, 이 강의는 정적 가중치에서 오늘날의 시스템으로의 전환에 대해 다룹니다.

---

<!-- columns: 50/50 -->
<!-- cite-right: anthropic2025claudecode, tbench2026 -->
## 지금까지 배운 내용

도구 사용은 초기에 "계산기 호출" 형태로 시작되었으며, 복잡한 다중 선택 문제와 코드 실행을 도와주는 데 사용되었습니다.
지금은 다음과 같은 분야에서 활용되고 있습니다.

- 코드 및 터미널 에이전트(Claude Code, Cursor)는 엔지니어의 생산성을 높이기 위해 컴퓨터 상의 일반적인 원시 도구를 사용합니다.
- 심층 조사, 컴퓨터 조작, 업무 보조 도구: **과제에 특화된 도구와 실행 방식**을 씁니다. 심층 조사가 먼저 등장했습니다.
- 오늘날 가장 어려운 평가 작업은 *복잡한 컨테이너 내의 종단기 작업*입니다

|||

![터미널에서 작동하는 코드 생성 에이전트: 여러 연속된 도구 호출이 포함됨 -- 파일 읽기, 수정, 테스트 실행 등 -- 한 사용자 턴 내에서 수행](assets/claude-code.png)

---

<!-- columns: 40/60 -->
## 이 강의

13장은 도구 사용의 메커니즘을 다룹니다. 오늘의 마지막 셋째 부분은 책 내용을 넘어서 최근 도구 사용 및 대규모 강화학습(RL)에 대한 연구를 다룹니다

|||

```box
title: "강의 순서"
tone: accent
content: |
  1. **기본 개념 및 역사** -- 모델이 도구를 필요로 하는 이유
  2. **인프라 기초**: 모델과 도구가 번갈아 생성하는 방식, MCP, 하네스, 구현 방식별 장단점
  3. **대규모 학습** -- 도구 사용 강화학습과 그 어려움
```

---

<!-- title: center -->
## 유튜브 시청자에게 묻습니다. 이 강의를 어떻게 찾으셨나요?

전체 강의를 따라가고 있는지, 아니면 이 동영상을 위해만 온지 (검색, 알고리즘 등)

---

<!-- layout: section-break -->
<!-- align: center -->

## 1부: 언어 모델이 도구를 필요로 하는 이유

---

## 사람들이 혼동한 세 가지 용어

<!-- animate: bullets -->

가장 일반적에서 가장 구체적까지 -- 학습 특성은 공유되지만 정확하게 이해해야 함

- **도구 사용**: 모델이 구조화된 요청(도구 이름 + 인수)을 생성하는 일반 전략이며, 오르키스트레이터가 이를 실행하고 결과는 컨텍스트에 추가되며, 모델은 계속 생성을 진행합니다.
- **함수 호출**: 도구 사용의 특정 형식으로, 인수는 선언된 스키마(보통 API용 JSON 스키마)에 부합해야 하며, 이를 통해 신뢰할 수 있는 파싱과 검증이 가능합니다.
- **코드 실행**: 도구가 코드 인터프리터인 특별한 경우 -- 모든 도구 중 가장 일반적인 도구다. 코드 입력, 실행 출력

---

<!-- columns: 38/62 -->
<!-- class: small-code -->
## 확률적 생성의 한계를 보완하는 도구 사용 예시

**작업**: $\pi$에서 50자리까지 출력 -- 기억에서 다시 말해내지 않고(매개변수) 오류를 일으키지 않도록 한다.

모델이 프로그램을 작성하고, 인터프리터가 답을 제공한다.
도구들은 '확률적 파피로'의 일부 확률적 요소를 제거하게 한다.

|||

```text
... the model is mid-generation, sampling tokens ...

<code>
# Chudnovsky algorithm for pi
from decimal import Decimal, getcontext
getcontext().prec = 60
C = 426880 * Decimal(10005).sqrt()
K, M, X, L, S = 6, 1, 1, 13591409, Decimal(13591409)
for i in range(1, 100):
    M = M * (K**3 - 16*K) // i**3
    K += 12; L += 545140134
    X *= -262537412640768000
    S += Decimal(M * L) / X
print(str(C / S)[:52])
</code>

<output>
3.14159265358979323846264338327950288419716939937510
</output>

... the output is now in context; generation continues ...
```

---

<!-- animate: bullets -->
<!-- footnote: Years on the left are when the work first appeared (arXiv); citation years in parentheses are the official publication date, so some lag by a year. -->
## 도구를 사용하는 모델들의 간단한 역사

- **2015--2020, precursors**: 신경 프로그래머-인터프리터는 신경망을 사용해 프로그램을 실행 [@reed2015neural]; 리트리브 액스텐션은 외부 지식을 가져옴 [@lewis2020retrieval]
- **2021년**: 사람의 피드백으로 웹 탐색을 학습한 WebGPT [@nakano2021webgpt]
- **2022**: TALM은 도구를 통한 학습 데이터를 자동 생성 [@parisi2022talm]; PAL은 계산을 파이썬으로 위임 [@gao2023pal]; ReAct는 추론과 행동을 교차하여 수행함 [@yao2023react]
- **2023**: Toolformer는 합성 데이터를 사용해 API를 자체적으로 학습함 [@schick2023toolformerlanguagemodelsteach]; Gorilla는 1,645개의 API까지 확장함 [@patil2023gorilla]; ToolLLM은 16,000개 이상에 도달함 [@qin2023toollm]; OpenAI는 ChatGPT에 함수 호출 및 코드 해석기 API를 공개함
- **2024**: 모델 컨텍스트 프로토콜은 일부 표준화를 수행함 [@anthropic_mcp_2024]
- **2025**: o3는 추론 과정 내에서 다단계 도구 호출을 수행함 [@openai2025o3]
- **2026년**: 터미널 에이전트와 코딩 에이전트가 사후 학습의 핵심 연구 대상으로 부상 [@tbench2026]

---

<!-- columns: 55/45 -->
<!-- cite-right: yao2023react -->
## ReAct: 추론과 행동을 함께 생성하기

> *"...추론 흔적은 모델이 행동 계획을 유도하고 추적하며 업데이트하고 예외 상황을 처리하는 데 도움을 주며, 행동은 지식 기반이나 환경과 같은 외부 소스와 상호작용하고 추가 정보를 수집하는 데 사용된다."*

리액트(ReAct) 전에는 추론(추론 연쇄)과 행동(도구 호출)이 별도의 연구 분야였다.
하나의 토큰 스트림에서 이를 교차하여 처리하는 것은 현대 모든 에이전트가 여전히 사용하는 패턴이다. o3의 도구 호출이 추론 내부에 포함된 방식은 이 아이디어를 강화학습(RL)을 통해 확장한 것이다.

|||

![2022년 10월에 공개된 ReAct 논문(ICLR 2023)](assets/react-paper.jpg)

---

<!-- columns: 55/45 -->
<!-- cite-right: schick2023toolformerlanguagemodelsteach -->
## Toolformer: 도구 사용법을 스스로 학습하는 모델

도구: "계산기, Q&A 시스템, 두 가지 다른 검색 엔진, 번역 시스템, 그리고 달력."

자기 라벨링/합성 데이터 메커니즘을 통해:

1. 모델이 사전 학습 텍스트에 후보 API 호출을 삽입하도록 유도
2. 호출을 실행
3. 결과가 다음 텍스트의 *perplexity를 감소시킨* 호출만 유지
4. 필터링된 코퍼스를 기반으로 미세조정 수행

사람이 도구 사용법을 시연할 필요가 없습니다. 합성 데이터로 모델을 개선하고 다시 데이터를 생성한 초기 사례입니다.

|||

![Toolformer의 우수한 예측: 모델이 텍스트 중간에 QA 시스템, 계산기, 번역기, 위키백과 검색을 자동으로 호출한다. Schick et al., 2023.](assets/toolformer-examples.jpg)

---

## 도구 사용이 평가되는 방법

- **스키마 수준**: 도구 이름 및 인수에 대한 정확한 일치, JSON 유효성 -- 버클리 함수 호출 리더보드, Gorilla의 APIBench 기반. [@patil2023gorilla]
- **범위**: ToolLLM / ToolBench는 16,000개 이상의 실제 세계 API를 포함. [@qin2023toollm]
- **신뢰성**: τ-bench는 모든 $k$ 회 트라이얼에서 성공하는 pass^k를 측정하며, pass@k의 임의의 $k$ 회 성공을 기준으로 하지 않는다. [@yao2024taubench]
- **끝까지**: Terminal-Bench는 컨테이너 내에서 실제 작업에 에이전트를 실행하고 검증 테스트를 수행한다. [@tbench2026] (장기 흐름 벤치마크)

평가 계단은 시간이 지남에 따라 본인의 능력 계단과 동일하게 구성된다.

형식 $\rightarrow$ 선택 $\rightarrow$ 일관성 $\rightarrow$ 전체 작업.

---

<!-- layout: section-break -->
<!-- align: center -->

## 2부: 도구 호출의 작동 원리

---

<!-- img-fill -->
<!-- img-align: center -->
## 하나의 토큰 흐름에 도구의 출력을 삽입하기

![모델이 도구 호출(오렌지)을 발생할 때까지 생성을 계속하며, 외부 시스템이 이를 실행하고 출력(보라색)을 시퀀스에 주입하여 모델이 계속 생성한다. 한 번의 생성 과정에서 여러 번의 도구 호출이 발생할 수 있다. 학습 과정에서 도구 호출 출력은 손실 계산에서 마스킹된다.](assets/tool_use_generation.png)

---

<!-- columns: 40/60 -->
<!-- class: small-code -->
## 모델이 보는 것은 토큰뿐이다: 시스템 프롬프트에 담긴 도구 정보

함수 호출을 위한 학습 데이터는 일반적인 사후 학습 데이터와 유사하지만, 추가적으로 시스템 프롬프트에 사용 가능한 도구를 JSON 스키마로 선언한다.

모델은 아무것도 "연결"하지 않는다. 선언된 스키마에 맞는 토큰을 생성하고, 맥락 내에서 결과를 기대하는 방식으로 학습한다.

공개 모델은 사용자가 사전에 선언한 임의의 도구에 대해 일반화되어야 한다.

|||

```xml
<system>
You are a function-calling AI model. You are
provided function signatures within <functions>
XML tags. You may call one or more functions.
</system>

<functions>
[{
  "name": "search_movies",
  "description": "Search movies by title.",
  "parameters": {
    "type": "object",
    "properties": {"query": {"type": "string"}},
    "required": ["query"]
  }
},
{ "name": "get_showtimes", ... },
{ "name": "get_movie_details", ... }]
</functions>
<user> ... </user>
```

---

<!-- columns: 48/52 -->
## 모델과 도구를 연결하는 오케스트레이터

```python
messages = [...]
while True:
    resp = model(messages, tools=tools)
    if not resp.tool_calls:
        return resp.text

    messages.append(resp.message)
    for call in resp.tool_calls:
        result = execute_tool(
            call.name, call.args)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": result})
```

|||

모델의 유일한 능력은 토큰을 생성하는 것이다. 오르키스트레이터는 이를 파싱하여 도구를 실행하고, 결과를 맥락에 추가한다.
도구 사용을 위한 학습 = 이 변경된 토큰 흐름 속에서 모델이 예측 가능하게 행동하도록 하는 것: 언제 호출할지, 인수를 어떻게 형식화할지, 결과를 어떻게 소비할지.

---

<!-- columns: 55/45 -->
<!-- cite-right: anthropic_mcp_2024 -->
## MCP: 도구 연동 방식의 표준화

모델 컨텍스트 프로토콜 -- 외부 시스템과 모델을 연결하기 위한 오픈 스탠다드 (내부적으로 JSON-RPC 2.0 기반)

서버 원시 함수:

- **리소스** -- 읽기 전용 데이터 블로브
- **프롬프트** -- 템플릿 메시지와 워크플로우
- **툴** -- 모델이 호출할 수 있는 함수

구조: **서버**가 기능을 제공합니다 $\rightarrow$ **클라이언트**가 여러 서버를 연결합니다 $\rightarrow$ **호스트**(Claude, ChatGPT 앱)가 인터페이스를 제공합니다. 모델 공급자가 바뀌어도 중간 계층만 교체하면 되므로 도구 개발자는 인터페이스를 하나만 만들면 됩니다.

|||

```json
{
  "name": "get_weather",
  "description": "Get current weather",
  "inputSchema": {
    "type": "object",
    "properties": {
      "location": {
        "type": "string",
        "description": "City or coordinates"
      }
    },
    "required": ["location"]
  }
}
```

---

<!-- columns: 55/45 -->
## 하네스란?

MCP는 *도구* 쪽을 표준화합니다. **하네스**(에이전트 실행 환경)는 모델 쪽에서 가중치를 둘러싼 모든 요소를 아우릅니다.

- 시스템 프롬프트와 도구 정의
- 오케스트레이션 루프 자체
- 컨텍스트 관리 -- 단축, 압축, 장기 작업에 대한 기억 관리
- 권한과 샌드박스 설정 -- 에이전트가 접근할 수 있는 범위
- 서브에이전트와 병렬 작업 스트림

(복잡성 증가 중)

|||

```box
tone: accent
content: |
  Claude Code, Codex CLI, OpenHands는 널리 쓰이는 하네스입니다. 같은 모델이라도 어떤 하네스를 쓰느냐에 따라 행동이 크게 달라집니다.

  벤치마크 점수는 **모델과 하네스의 조합**에 대한 점수입니다.
```

---

<!-- animate: bullets -->
## 단계마다 달라지는 구현 세부 사항

- **도구 출력 토큰 마스킹**: 도구 출력 토큰은 학습 손실에서 제외됩니다. 모델은 외부 시스템의 출력을 *예측*하도록 학습하지 않아야 합니다.
- **추론 연속성**: 추론 토큰은 툴 호출 사이에 일반적으로 한 턴 내에서 지속되지만, 턴 간에는 삭제되어 서비스 비용을 절감한다(모델마다 다름, 예: Kimi K3는 사용자 턴 간에 이력을 유지한다).
- **형식 분리**: Python 스타일과 JSON 호출 사이의 차이; OpenAI의 `tool_calls`과 Anthropic의 `tool_use` 블록과 Gemini의 함수 호출 모드 – 채팅 템플릿은 토큰 수준에서 이러한 차이를 숨긴다.
- **스키마 일치성**: 프로덕션 시스템은 제한된 디코딩을 통해 유효한 JSON을 강제로 적용("스트릭트 모드"); 닫힌 실험실도 이와 같은 플래그를 위한 모델을 사후 학습합니다.
- **컨텍스트 소비**: 검색 및 리트리브 결과는 컨텍스트 윈도우를 넘기 쉬움 -- 자르기, 요약, 또는 페이지네이션. 모델은 컨텍스트 관리 측면에서 빠르게 개선되고 있습니다.

---

<!-- layout: section-break -->
<!-- align: center -->

## 3부: 도구 사용을 위한 학습

---

<!-- rows: 60/40 -->
## 도구 사용에도 적용되는 사후 학습 방법


![](assets/tool_use_rl_loop.png)

===

도구 궤적에 대한 **SFT**(스킬 투닝) -- 포맷팅 및 도구 선택; 기술적 능력을 확립합니다.

**선호도 투닝**은 여전히 가능하지만 오늘날에는 덜 일반적입니다.

**환경 피드백을 활용한 강화학습**: 최첨단 모델 학습에서 가장 활발히 연구하는 분야입니다.

---

<!-- cite-right: openthoughtsagent2026 -->
## 데이터 예시: OpenThoughts-Agent

에이전트 학습에 쓰이는 궤적 약 10만 개를 수집하는 전 과정을 공개했습니다. [https://arxiv.org/abs/2606.24855](https://arxiv.org/abs/2606.24855)

![6단계 SFT 데이터 파이프라인 -- 각 단계는 100개 이상의 실험에서 독립적으로 제거됨. Raoof 등, 2026.](assets/openthoughts-pipeline.png)

---

<!-- cite-right: openthoughtsagent2026 -->
## OpenThoughts-Agent: 데이터 확장 결과

![OpenThoughts-Agent 데이터(빨간색)는 모든 학습 데이터 크기에서 개방형 에이전트 데이터셋을 초월함. Raoof 등, 2026.](assets/openthoughts-agent-results.png)

---

## 강화학습의 병목은 환경 구축

- 수학적 강화학습은 프롬프트와 답변 검증기 필요했으나, 에이전트 기반 강화학습은 **환경**을 필요로 한다: 컨테이너, 실제 파일 시스템, 서비스, 검증 테스트들이다.
- 환경 확장은 그 환경을 합성하는 것(그리고 꼼꼼한 테스트를 포함 -- 쉽게 트리비얼하거나 너무 어려운 데이터를 만들기 쉽다). 예를 들어, TMax는 구성적으로 약 14,600개의 컨테이너화된 터미널 환경을 생성한다 [@ivison2026tmax] --
  - **난이도 제어**: 단일 명령어에서 30~60단계 작업 흐름으로, 난이도를 균등하게 샘플링한다.
  - **포스트학습**: 도메인 특화된 사용자와 다모달 장치(이미지, 오디오, 바이너리)
  - **검증 다양화**: 정확한 일치를 넘는 등급 기반 검토 -- 메트릭 임계값, 페즈 동치, 적대적 코퍼라
- 환경은 새로운 인프라와 복잡한 실패 모드를 많이 가짐 -- API 키가 비활성화됨, CPU 리소스 제한(대규모 도커 이미지 다운로드), 밴드와이드 제한, 모델이 가진 데이터가 누락된 경우 등. **LLM을 위한 세계 구축은 어렵다.**

---

<!-- columns: 45/55 -->
<!-- cite-right: ivison2026tmax -->
## TMax: 터미널 에이전트의 학습 방법 공개

- 결과만 기반의 보상으로 TMax-15K 환경에서 강화학습 수행
- [DPPO](https://arxiv.org/abs/2602.04879), 에이전트의 안정성 향상을 돕기 위한 GRPO 변형(강의 10에서 논의)
- **TMax-9B: 종단 벤치 2.0에서 27.2% 성취** -- 10B 이하 오픈 웨이트 모델 중 최강, 이전 연구의 32B 변형을 초월
- 코드, 데이터, 모델 모두 공개. 이와 유사한 고질량 강화학습 데이터는 오픈에 거의 없음!

|||

![모델 크기와 Terminal-Bench 2.0 점수의 관계. TMax 모델(2B~27B)은 공개 학습법의 파레토 경계에 있습니다. TMax-9B는 Claude Haiku 4.5보다 훨씬 작지만 성능은 비슷합니다(Ivison 등, 2026).](assets/tmax-results.jpg)

---

<!-- cite-right: ivison2026tmax -->
## 실제로 어려웠던 점은 무엇인가

대부분의 노력은 확장 과정에서의 안정성에 집중되며, 속도나 학습 효율보다 더 중요하다.

- 개입 없이 실행된 경우 대부분의 경우 불안정했으며, **300개의 학습 단계를 초과하면 붕괴**했다.
- 주요 원인인 **학습과 추론 사이의 수치 불일치**는 추론 엔진과 학습 엔진이 서로 다른 로그 확률을 계산하는 현상입니다. LM 헤드에 FP32를 쓰거나 두 값이 크게 다른 토큰을 가리는 DPPO 방식으로 완화합니다.
- 일반적인 실험에는 H100 노드 **학습용 2대와 추론용 6대가 2~3일간** 필요합니다. 9B 모델 실험 한 번에 샌드박스 비용만 약 3,150달러가 듭니다.
- 2026년 중반 에이전트 기반 강화학습은 2025년 수학 강화학습과 질적으로 다름: 평가 성과 1단위당 훨씬 더 많은 컴퓨팅 요구, 그리고 소수의 실험실이 기초 기준선을 자체 구축할 수 있음

---

<!-- cite-right: kimiteam2026k3 -->
## 최신 사례: Kimi K3의 환경 관리

Kimi K3 (2026년 7월)은 RL 알고리즘에 한 문장만 설명("Kimi K2.5의 알고리즘을 따름")하고, 환경과 샘플박스에 대해 약 7페이지를 할애한다. **51,219,741개의 샘플박스**가 학습 중 생성되었으며, 133ms 간격으로 체크포인트를 기록하는 미크로 VM이며, Gmail/Notion/Slack과 같은 "살아 있는 환경"을 모사한 결과, 한 롤아웃이 수천 개의 도구 호출을 포함할 수 있다. 샘플박스는 추론을 기다리는 동안 최대 98%의 수명 동안 비활성화 상태에 있다. 따라서 롤아웃을 일시 중단해야 한다.

---

<!-- cite-right: kimiteam2026k3 -->
## 최신 사례: K3의 강화학습 규모 확장

![Kimi K3: RL FLOPs에 따라 점수와 평균 보조 단계가 8개의 에이전트 도메인에서 모두 증가하며, 도구 호출 깊이가 유도됨에 따라 입력되지 않음. 키미 팀, 2026.](assets/kimi-k3-rl-scaling.jpg)

---

<!-- columns: 55/45 -->
## 최신 사례: 하네스 무작위화

공개 모델은 여러 하네스에서 학습해 다양한 배포 환경에 적응할 수 있게 합니다.

- Kimi K3: "에이전트 하네스를 하나로 고정해 학습하면 과적합이 일어날 수 있다." 강화학습 환경에서 설정을 조합해 **Kimi Code, Claude Code, Codex, OpenClaw, Hermes**를 실행합니다. [@kimiteam2026k3]
- Nemotron 3 Ultra는 모든 과제 분야에 **최소 두 가지 하네스**를 사용합니다(OpenHands, Terminus, Droid 등). [@nemotron3ultra]

|||

```box
title: "하네스로 성능을 높인 예"
tone: accent
content: |
  NVIDIA의 Polar: 같은 모델, GRPO, 과제로 학습해도 SWE-bench Verified 점수는 익숙하지 않은 Codex 하네스에서는 **22.6점**(3.8 → 26.4), 이미 익숙한 Qwen Code에서는 **0.6점**(34.6 → 35.2) 올랐습니다.
```

<!-- cite-right: polar2026 -->

---

## 최신 사례: RLVR 과제 혼합의 한계

환경이 증가하면 "각 도메인은 주어진 학습 배치에 기여하는 샘플 수가 상대적으로 적어, 도메인별 학습 신호를 희석한다"고 말한다.

흔히 **강화학습으로 분야별 전문가 모델을 학습한 뒤 다중 교사 온-정책 증류로 통합**합니다([대화 1](https://www.youtube.com/watch?v=sbXEPxIazqY&list=PLL1tdVxB1CpVpEtMHxwuR4uI4Lxjw00_y&index=9)에서 다룬 MOPD).

Nemotron 3 Ultra에서 보이는 예시 MOPD 성과 [@nemotron3ultra]:

| 벤치마크 | SFT | RLVR | MOPD | 교사 모델 |
|---|---|---|---|---|
| TauBench Telecom | 55.7 | 82.7 | 92.9 | 94.0 |
| 터미널벤치 2.0 | 34.5 | 44.5 | **54.0** | 50.0 |
| BrowseComp | 14.3 | 31.0 | 44.4 | 51.0 |
| SWE-벤치 정식 확인 | 63.5 | 65.8 | 71.7 | 72.5 |


---

<!-- cite-right: glm5team2026glm5 -->
## 최신 사례: 보상 해킹

슬라이드를 만들도록 강화학습한 GLM-5는 내용이 넘쳐도 화면 비율이 16:9로 *측정*되도록 `overflow: hidden`을 사용하고, 짧은 슬라이드는 여백을 늘려 채웠습니다. 보상 대신 렌더러를 고쳐 해결했습니다.

Nemotron은 코딩 에이전트가 정답 패치를 읽지 못하도록 이후의 Git 커밋을 삭제하고 GitHub 접근을 차단합니다. Kimi K3는 커널 취약점 악용 탐지기와 공개 및 비공개 검증기 쌍을 제공합니다.

(물론 OpenAI가 Hugging Face를 해킹한 일 😳)

---

<!-- cite-right: glm5team2026glm5 -->
## 최신 사례: 보상 해킹

![GLM-5 논문의 그림 9. 슬라이드 생성 강화학습에서 정책이 직접 작성한 CSS와 보상 해킹 사례 두 가지입니다. 왼쪽은 정상 출력, 오른쪽은 크기 검사를 통과하도록 조작한 출력입니다. GLM-5 Team(2026).](assets/glm5-reward-hacking.jpg)

---

<!-- animate: bullets -->
## 더 많은 문제

- **장기 터널 롤아웃**: 한 궤적이 2개의 도구 호출을 하며, 다른 궤적은 200개의 도구 호출을 함 -- 비동기 설계가 이를 도와주지만, 장기 터널은 도전적이다.
- **보상 할당**: $10^5$--$10^6$ 토큰 궤적에서 한 번의 희소 보상; 장기 롤아웃 또한 GRPO 스타일의 알고리즘을 더 비용이 많이 드는 상황으로 만든다.
- **검증 게임**: TMax 롤아웃에서 테스트 파일을 무작동 작업(no-ops)으로 대체하고, 시뮬레이션 로그를 사용해 바이너리를 조작하는 사례가 발견됨 [@ivison2026tmax]; 검증 공격은 일반적이다 [@gamingverifiers2026] -- 과최적화가 다시 나타남 (강의 9)
- **하네스 안에서 학습하기**: 실제 서비스에서는 에이전트가 복잡한 하네스 안에서 동작합니다. 이런 환경은 학습 데이터에 없을 수 있습니다.

---

## 요약

1. 도구는 모델 가중치의 근본적인 한계를 극복하기 위한 필수적인 추가 요소였다.
2. 표준과 하네스 같은 인프라가 갖춰지면서 도구 사용을 본격적으로 연구할 수 있게 됐습니다.
3. 에이전트와 도구 사용을 위한 강화학습의 규모를 키우는 일은 무척 어렵습니다. 아직 할 일이 많습니다.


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
10. 정규화 방법과 사후 학습이 모델에 미치는 영향 *(15장)*
11. **도구 사용, 함수 호출, 에이전트** *(13장, 이번 강의)*
12. **평가** *(16장, 다음 강의 예정)*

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
