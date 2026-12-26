---
lang: ko
title: "강의 4. 강화학습 구현과 실무"
author: "Nathan Lambert"
fonts:
  heading: "Noto Sans KR"
  body: "Noto Sans KR"
bibliography: refs.bib
figure_captions: true
footer:
  left: "rlhfbook.com/course"
  center: "강의 4"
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

# 강의 4. 강화학습 구현과 실무

<div class="colloquium-title-eyebrow">rlhfbook.com</div>

<div class="colloquium-title-meta">
<p class="colloquium-title-name">Nathan Lambert</p>
</div>

<p class="colloquium-title-note">사후 학습 강의(6장 2부)</p>

---

<!-- rows: 50/50 -->
## 강의 4: RL 구현 및 실습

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
  6. **강화학습**
  7. 추론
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

## 수학에서 코드로

강의 3은 **수학**에 집중: 정책 그래디언트 정리, REINFORCE, PPO, GRPO.

이 강의는 LLMs의 강화학습을 실제로 **구현, 디버깅, 실행**하는 방법에 대해 설명합니다.

가장 어려운 버그는 수학 오류가 아닙니다 — 조용한 구현 오류입니다: 잘못된 마스킹, 캐시의 오래된 상태, 형태 불일치.

---

## 수학에서 코드로

강의 3은 **수학**에 집중: 정책 그래디언트 정리, REINFORCE, PPO, GRPO.

이 강의는 LLMs의 강화학습을 실제로 **구현, 디버깅, 실행**하는 방법에 대해 설명합니다.

가장 어려운 버그는 수학 오류가 아닙니다 — 조용한 구현 오류입니다: 잘못된 마스킹, 캐시의 오래된 상태, 형태 불일치.

*기호에 대한 일러스트* : 강화학습 문헌에서 $(s, a)$을 사용하고, 프롬프트-응답 기법이 더 자연스러울 경우 $(x, y)$을 사용한다. $(s, a)$의 관점은 토큰 수준의 그래디언트 계산을 반영하며, $(x, y)$은 시퀀스 수준의 보상을 나타낸다. 두 관점은 전반적으로 나타난다.

---

## 이 강의가 다루는 내용

```box
title: "4강 개요"
tone: accent
content: |
  1. **정책 그래디언트 코드** — 로그 확률, REINFORCE 손실, RLOO 기준선
  2. **PPO 구현** — GAE, 클리핑 손실, 가치 함수, 미니배치, 디버깅
  3. **GRPO & friends** — 간단한 코드, PPO와 GSPO 및 CISPO와의 비교
  4. **Loss aggregation** — 시퀀스당, 토큰당, 고정 길이 정규화의 균형
  5. **Training infrastructure** — 온/오프-정책, 동기화 vs 비동기 시스템
  6. **Practical considerations** — 수치 안정성, 모니터링할 항목, 오픈 소스 코드베이스
```

---

<!-- layout: section-break -->

## 정책 그래디언트를 코드로 변환

---

## 복습: 정책 그래디언트

목표 및 그 그래디언트:

$$J(\theta) = \mathbb{E}_{\tau \sim p_\theta}[R(\tau)]$$

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim p_\theta}\!\left[\sum_{t=0}^{T} \Psi_t \nabla_\theta \log \pi_\theta(a_t \mid s_t)\right]$$

그래디언트는: 각 토큰에 대해 그 토큰이 더 가능하도록 하는 방향을 계산한 후, 그 토큰이 얼마나 좋았는지에 따라 스케일링($\nabla \log \pi$), ($\Psi_t$)을 적용한다.

---

## 복습: 정책 그래디언트 알고리즘

모든 방법이 비슷한 형태의 **손실 함수**를 최소화합니다(앞의 음수 부호에 주목하세요). $\Psi_t$과 업데이트 범위를 제한하는 방식에서 차이가 납니다.

<div class="text-sm">

$$\begin{aligned}
\textbf{REINFORCE:}\quad & -\frac{1}{T}\sum_{t=1}^{T}\log \pi_\theta(a_t\mid s_t)\,\big(G_t - b(s_t)\big) \\[4pt]
\textbf{RLOO:}\quad & -\frac{1}{K}\sum_{i=1}^{K}\sum_t \log \pi_\theta(a_{i,t}\mid s_{i,t})\left(R_i-\frac{1}{K-1}\sum_{j\neq i}R_j\right) \\[4pt]
\textbf{PPO:}\quad & -\frac{1}{T}\sum_{t=1}^{T}\min\!\big(\rho_t A_t,\ \mathrm{clip}(\rho_t,1-\varepsilon,1+\varepsilon)\, A_t\big) \\[4pt]
\textbf{GRPO:}\quad & -\frac{1}{G}\sum_{i=1}^{G}\frac{1}{|a_i|}\sum_{t=1}^{|a_i|}\min\!\big(\rho_{i,t} \hat{A}_i,\ \mathrm{clip}(\rho_{i,t},1-\varepsilon,1+\varepsilon)\, \hat{A}_i\big)
\end{aligned}$$

</div>

여기서 $\rho_t = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_\text{old}}(a_t \mid s_t)}$은 중요도 샘플링 비율이다. PPO: GAE를 통한 토큰당 이점 $A_t$, GRPO: 토큰당 비율 $\rho_{i,t}$ 그러나 시퀀스 수준 이점 $\hat{A}_i = \frac{R_i - \mu}{\sigma}$.



---

## 복습: 손실은 로그 확률의 합이다

3강에서 정책 그래디언트 도출 과정에서 보였다:

$$\nabla_\theta \log p_\theta(\tau) = \sum_{t=0}^{T} \nabla_\theta \log \pi_\theta(a_t \mid s_t)$$

코드에서 우리는 **로그 확률** 을 계산하고 자동 미분이 그래디언트를 처리하도록 한다:

```python
seq_log_probs = (token_log_probs * completion_mask).sum(dim=-1)
loss = -(seq_log_probs * advantages).mean()
loss.backward()  # 자동 미분 결과: ∑ Ψ_t ∇ log π
```

이 강의에서 제시된 모든 손실 함수는 이 패턴의 변형이다.

---

## 로그 확률 계산 (확장형)

기본적인 블록: 정책에서 각 토큰의 로그 확률. 여기서는 각 단계를 명확히 설명한다:

```python
# 모델을 통과하는 순전파
logits = model(input_ids).logits              # (B, L, vocab_size)

# 자기회귀 이동: 위치 t에서의 로짓은 위치 t+1의 토큰을 예측
logits = logits[:, :-1, :]                    # (B, L-1, vocab_size)
labels = input_ids[:, 1:]                     # (B, L-1)
completion_mask = completion_mask[:, 1:]       # (B, L-1)

# 각 토큰당 로그 확률
log_probs = logits.log_softmax(dim=-1)
token_log_probs = log_probs.gather(dim=-1, index=labels.unsqueeze(-1)).squeeze(-1) # (B, L-1)

# 각 시퀀스의 로그 확률: 응답 토큰에 대한 합
seq_log_probs = (token_log_probs * completion_mask).sum(dim=-1)
```

모든 항목은 로그 공간에서 처리하여 여러 개의 작은 확률을 곱할 때 수치적 하위 흐름을 피함.

---

## 로그 확률 계산 (단순형)

실제 적용에서는 보통 도우미 함수로 래핑됨. 책 코드에서:

```python
def compute_log_probs(model, input_ids, attention_mask):
    logits = model(input_ids=input_ids,
                   attention_mask=attention_mask).logits
    logits = logits[:, :-1, :].to(torch.float32)
    log_probs = F.log_softmax(logits, dim=-1)
    targets = input_ids[:, 1:].unsqueeze(-1)
    return torch.gather(log_probs, dim=-1,
                        index=targets).squeeze(-1)
```

시프트, 게이트, 스퀘즈는 동일하다 — 단순히 압축된 형태다. 모든 위치(프롬프트 + 응답)에 대한 로그 확률을 반환하며, 마스킹은 이후에 이루어진다. 롤아웃 시점에서는 이 함수를 이전 정책과 참조 모델에 대해 호출하고(결과를 캐시한다). 학습 중에는 현재 정책에 대해 다시 호출하며(각 스텝마다 재계산한다).

---

## 코드에서 REINFORCE 손실

가장 간단한 정책 그래디언트 손실:

```python
# 보상: (B,) — 각 시퀀스당 하나의 보상
# 시퀀스 로그 확률: (B,) — 응답 토큰들의 로그 확률 합

# 기준선: 배치 내 평균 보상
baseline = rewards.mean()
advantages = rewards - baseline

# REINFORCE 손실(최소화하므로 부호 반전)
loss = -(advantages * seq_log_probs).mean()
```

그것이 전부입니다. 이점은 로그 확률을 가중합니다. 양의 이점 → 확률 증가, 음의 이점 → 감소. (각 토큰 손실을 스칼라로 축소하는 방법 — 여기서 `.mean()` —은 예상보다 더 중요하다는 점이 드러납니다. 손실 집계 섹션에서 다시 다루게 됩니다.)

---

## 코드에서 RLOO

각 프롬프트당 $K$ 개의 응답 생성, 하나를 제외한 나머지 기준으로 기준선 계산:

```python
# rlhf_reward: (B*K,) 평면 텐서의 보상
# 프롬프트 중심 레이아웃: K 개의 형제 완성은 함께 유지됨
rlhf_reward = rlhf_reward.view(-1, rloo_k)  # (B, K)

# 단일 제거 기준선: 각 프롬프트에 대해 다른 K-1 개의 보상의 평균
baseline = (rlhf_reward.sum(dim=1, keepdim=True) - rlhf_reward) / (rloo_k - 1)

advantages = rlhf_reward - baseline        # (B, K)
advantages = advantages.reshape(-1)        # (B*K,)
```

이후에는 일반적인 정책 그래디언트 방식대로 이점과 로그 확률을 곱합니다.

데이터 로더는 프롬프트마다 응답 $K$개를 생성해 한 그룹으로 묶어야 합니다. 프롬프트별 기준선은 분산을 줄여 줍니다. 기본 REINFORCE는 배치의 모든 상태에 걸쳐 기준선을 계산합니다.

---

<!-- layout: section-break -->

## 근접 정책 최적화 (PPO)

---

## 복습: 근접 정책 최적화 (PPO)

절단된 대체 손실(최소화):

$$L^{\text{CLIP}}(\theta) = -\mathbb{E}_t\!\left[\min\!\Big(\rho_t A_t,\; \text{clip}(\rho_t, 1-\varepsilon, 1+\varepsilon)\, A_t\Big)\right]$$

WHERE $\rho_t = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_\text{old}}(a_t \mid s_t)}$는 중요도 샘플링 비율입니다.

**일반화된 이점 추정 (GAE)**:

$$\hat{A}_t^{\text{GAE}} = \sum_{l=0}^{\infty} (\gamma \lambda)^l \delta_{t+l}, \qquad \delta_t = r_t + \gamma V(s_{t+1}) - V(s_t)$$

GAE는 지수 감소를 통해 시간차(TD) 오차를 후방으로 전파함으로써 토큰 단위의 이점을 제공합니다. $\lambda = 0$은 순수한 TD(낮은 변이, 높은 편향)이며, $\lambda = 1$은 몬테카를로(높은 변이, 낮은 편향)입니다.

---

## 비용이 많이 드는 PPO를 왜 쓸까?

PPO는 REINFORCE/RLOO보다 복잡한 구조를 추가합니다:

- **낮은 변이**: GAE를 통한 토큰 단위 크레딧 할당과 학습된 가치 함수
- **토큰 수준 크레딧**: 각 토큰이 자체적인 이점 신호를 받으며, 단순히 시퀀스 수준의 보상만을 받는 것이 아님
- **샘플 재사용**: 중요도 샘플링을 통해 배치당 여러 개의 그래디언트 단계를 수행함

비용: **메모리에 네 개의 모델** (정책, 가치, 참조, RM), 취약한 가치 함수 초기화, 그리고 더 많은 하이퍼파라미터를 조정해야 함.

2010년대 후반과 2020년 초에는 PPO가 RL 분야에서 가장 발전되고 이해된 강화학습 알고리즘으로, 다양한 강화학습 분야에서 널리 사용됨.
언어 모델 외의 작업에서는 PPO가 REINFORCE보다 훨씬 더 우수한 성능을 보임.

---


## 코드로 보는 PPO 학습 루프

```text
for each batch:
  1. Sample prompts from dataset
  2. Generate completions with current policy π_θ
  3. Score with reward model → per-sequence rewards
  4. Compute ref model log-probs → per-token KL penalty
  5. Shape rewards: r_t = r_t - β * KL_t (per token)
  6. Compute returns via backward pass (GAE or MC)
  7. Compute advantages: A_t = returns_t - V(s_t)
  8. For k = 1 to K epochs on this batch:
     - Compute ratio = π_θ(a_t|s_t) / π_old(a_t|s_t)
     - Policy loss: clipped surrogate objective
     - Value loss: MSE on returns
     - total_loss = policy_loss + vf_coef * value_loss
     - Backward + optimizer step
  9. Sync π_old ← π_θ
```

---

## 스칼라 보상에서 토큰별 리턴으로

보상 모델은 응답의 끝에서 하나의 스칼라 $R(x, y)$을 제공함. 토큰당 보상을 KL 발산을 통해 형성함.

$$r_t = \begin{cases} R(x, y) - \beta \, \text{KL}_t & \text{조건: } t = T \text{ (final token)} \\ -\beta \, \text{KL}_t & \text{그 외} \end{cases}$$

여기서 $\text{KL}_t = \log \pi_\theta(a_t \mid s_t) - \log \pi_\text{ref}(a_t \mid s_t)$.

GAE는 이 보상을 마지막 토큰부터 거꾸로 반영해 각 토큰의 이점을 계산합니다.

---

## PPO의 한 단계에 필요한 값

학습이 시작되기 전에, 롤아웃 단계는 손실이 필요로 하는 모든 것을 계산하고 저장해야 한다.

| 텐서 | 텐서 크기 | 사용처 |
|---------------|-------|---------|
| 토큰 ID | `(B, L)` | 전체 |
| 응답 마스크 | `(B, L)` | 전체 |
| 이전 로그 확률 $\log \pi_{\theta_\text{old}}$ | `(B, L)` | IS 비율 |
| 이전 값 $V_{\phi_\text{old}}$ | `(B, L)` | PPO 크리틱 클리핑 |
| 참조 로그 확률 $\log \pi_\text{ref}$ | `(B, L)` | KL 페널티 |
| 보상 | `(B,)` or `(B, L)` | 이점 계산 |

---

## 값을 저장할까, 다시 계산할까?

<!-- columns: 50/50 -->

**롤아웃에 저장** (한 번 계산하여 고정됨):
- 토큰 ID 및 응답 마스크
- 이전 로그 확률 $\log \pi_{\theta_\text{old}}$
- 이전 가치 예측 $V_{\phi_\text{old}}$
- 참조 로그 확률 $\log \pi_\text{ref}$
- 보상 (보상 모델에서)

|||

**각 학습 단계마다 재계산**:
- 새 정책 로그 확률 $\log \pi_\theta$
- 현재 값 예측 $V_\phi$

<div class="colloquium-spacer-md"></div>

IS 비율 $\rho_t = \frac{\pi_\theta}{\pi_{\theta_\text{old}}}$은 새 수량과 캐시된 수량을 각각 하나씩 사용하여, 동일한 롤아웃 배치에 대한 여러 에포크를 가능하게 함.

---

## GAE를 사용한 이점 계산

<div class="text-sm">

```python
# rewards: (B,) 마지막 보상만 사용(KL 제외), values_old: (B, L) 롤아웃 시점의 값
B, L = completion_mask.shape
advantages = torch.zeros_like(values_old)
next_v = torch.zeros(B, device=values_old.device)
gae = torch.zeros(B, device=values_old.device)

last_idx = completion_mask.long().cumsum(-1).argmax(-1, keepdim=True)
done_mask = (torch.arange(L, device=values_old.device).unsqueeze(0) >= last_idx).float()
rewards_t = torch.zeros_like(values_old).scatter_(-1, index=last_idx, src=rewards)

for t in reversed(range(L)):
    not_done = 1.0 - done_mask[:, t]
    delta = rewards_t[:, t] + gamma * not_done * next_v - values_old[:, t]
    gae = delta + gamma * lam * not_done * gae
    advantages[:, t] = gae
    next_v = values_old[:, t]

advantages = advantages * completion_mask
targets = (advantages + values_old).detach()
advantages = advantages.detach()
```

</div>

<span class="text-xs">*간단히: 종료 보상만. KL 형태 보상은 이 루프 전에 각 토큰당 $-\beta \cdot \text{KL}_t$을 추가함.*</span>

---

## 코드로 보는 PPO 정책 손실

클리핑한 대체 목적 함수

```python
# 확률 비율 계산
ratio = torch.exp(new_per_token_logps - per_token_logps)  # (B, L), 롤아웃에서 저장한 per_token_logps

# 클리핑한 대체 목적 함수
eps = 0.2  # 클리핑 범위
pg_losses1 = -advantages * ratio
pg_losses2 = -advantages * torch.clamp(ratio, 1.0 - eps, 1.0 + eps)
pg_loss = torch.max(pg_losses1, pg_losses2)
```

`torch.max`은 더 보수적인 그래디언트를 선택합니다. 목적 함수에 음수를 곱한 손실을 최소화하므로 한 번에 정책이 지나치게 바뀌지 않습니다.

---

## 여러 에포크와 미니배치

PPO(및 GRPO)는 각 롤아웃 배치를 여러 그래디언트 스텝에 재사용할 수 있습니다. 클리핑은 $\pi_\theta$이 $\pi_{\theta_\text{old}}$에서 벗어날 때 활성화됩니다 — 이 현상은 두 가지 메커니즘에 의해 발생합니다:


---

## 여러 에포크와 미니배치

PPO(및 GRPO)는 각 롤아웃 배치를 여러 그래디언트 스텝에 재사용할 수 있습니다. 클리핑은 $\pi_\theta$이 $\pi_{\theta_\text{old}}$에서 벗어날 때 활성화됩니다 — 이 현상은 두 가지 메커니즘에 의해 발생합니다:

**미니배치**: 롤아웃 배치를 더 작은 미니배치로 나누어 특정 GPU 설정에 맞는 더 큰 전체 배치 크기를 가능하게 한다. 첫 번째 미니배치에서 업데이트 후 $\pi_\theta$이 변경됨 — 따라서 같은 에포크 내의 이후 미니배치들도 $\rho_t \neq 1$을 이미 경험한다. 클리핑은 $K = 1$ 에포크에서도 활성화될 수 있다.

---

## 여러 에포크와 미니배치

PPO(및 GRPO)는 각 롤아웃 배치를 여러 그래디언트 스텝에 재사용할 수 있습니다. 클리핑은 $\pi_\theta$이 $\pi_{\theta_\text{old}}$에서 벗어날 때 활성화됩니다 — 이 현상은 두 가지 메커니즘에 의해 발생합니다:

**미니배치**: 롤아웃 배치를 더 작은 미니배치로 나누어 특정 GPU 설정에 맞는 더 큰 전체 배치 크기를 가능하게 한다. 첫 번째 미니배치에서 업데이트 후 $\pi_\theta$이 변경됨 — 따라서 같은 에포크 내의 이후 미니배치들도 $\rho_t \neq 1$을 이미 경험한다. 클리핑은 $K = 1$ 에포크에서도 활성화될 수 있다.

**여러 에포크**: 전체 배치를 $K$ 번 반복하여 주어진 롤아웃에서 더 많은 정보를 학습(이것은 비용이 크다). 각 반복은 더 업데이트된 $\pi_\theta$을 볼 수 있어 비율이 더 멀어진다. 일반적으로 $K = 2$–$4$; $\sim$6 이상에서는 정책이 너무 오프-정책 상태가 된다.

$K = 1$과 **미니배치 없음**: $\pi_\theta = \pi_{\theta_\text{old}}$이 항상 1이므로 비율은 항상 1이며, 클리핑은 활성화되지 않음 — PPO는 GAE를 사용한 일반 정책 그래디언트로 간주된다.

PPO와 GRPO 모두 동일한 샘플 재사용 구조를 사용한다.

---

## 가치 함수의 학습 목표

크리틱 $V_\phi$은 각 토큰 이후의 총 할인 보상을 예측하도록 학습한다. GAE는 실제 보상과 크리틱의 자체 예측을 결합함으로써 이점을 제공한다:

$$\hat{A}_t = \hat{G}_t - V_{\phi_\text{old}}(s_t)$$

$\hat{G}_t$은 현재 $V_\phi$이 생성하는 진짜 리턴보다 더 정확한 예측을 제공한다. 이를 정규화 타겟으로 사용하여 크리틱을 개선한다:

$$\hat{G}_t = \hat{A}_t + V_{\phi_\text{old}}(s_t) \qquad \longrightarrow \qquad \min_\phi \left(V_\phi(s_t) - \hat{G}_t\right)^2$$

```python
targets = (advantages + values_old).detach()
```

`.detach()`은 핵심적 역할을 한다 — 타겟은 롤아웃에서 고정되어 있으며, 우리가 백프로파게이션을 통해 조정하는 것이 아니다.

---

## 코드로 보는 PPO의 가치 함수 손실

가치 함수에도 정책과 비슷한 **별도의 클리핑**을 적용합니다. 예측값이 업데이트 전 값에서 너무 멀어지면 학습 신호를 제한합니다.

```python
# 현재 가치 함수의 예측값
v_pred = value_net(completions)  # (B, L)

# old_values는 업데이트 전 예측값이며 그래디언트 계산에서 제외합니다.
# 비교할 손실을 구할 때만 클리핑합니다. v_pred 자체에는 제한을 두지 않습니다.
v_clip = torch.clamp(v_pred, old_values - eps, old_values + eps)
vf_unclipped = 0.5 * (v_pred - targets) ** 2
vf_clipped   = 0.5 * (v_clip - targets) ** 2
vf_loss = torch.max(vf_unclipped, vf_clipped)
```

`torch.max`는 토큰마다 두 오차 중 큰 값을 선택합니다. 예측값이 클리핑 범위를 넘어 목표값에 가까워지면 원래 오차가 작아도 클리핑한 손실의 평평한 구간이 선택될 수 있습니다. 이때 해당 토큰의 그래디언트는 0입니다. 목표값에서 멀어지면 오차를 줄이는 방향으로 그래디언트가 계속 작용합니다.

---

## PPO-RLHF: 결합된 목적 함수

결합된 손실: 정책 + 값(클 발산은 보상 형상에 통합되며, 별도의 손실 항목으로 나타나지 않음):

```python
per_token_loss = pg_loss + vf_coef * vf_loss  # (B, L)

# 응답 마스크를 적용하고 집계합니다
loss = ((per_token_loss * completion_mask).sum(dim=1) /
         completion_mask.sum(dim=1)).mean()
```

`vf_coef` (보통 0.5–1.0 범위)는 두 가지 목적을 균형 있게 조절합니다

---

## 이점 표준화(whitening)

배치 내에서 이점 값을 0 평균, 1 변이로 정규화합니다:

```python
valid_adv = advantages[completion_mask.bool()]
advantages = ((advantages - valid_adv.mean()) /
              (valid_adv.std() + 1e-8)) * completion_mask
```

**표준화하는 이유**: 배치 간 그래디언트 크기를 안정화합니다. 표준화하지 않으면 보상이 전반적으로 높거나 낮은 배치에서 그래디언트가 지나치게 커질 수 있습니다.

---

## 가치 함수 초기화

가치 함수 $V_\phi$는 시작부터 실질적인 예측을 제공해야 합니다

- **RM 백본에서 초기화** (InstructGPT 기준): 가치 예측은 실제 보상에 가까운 시작점에서 시작합니다
- **SFT 모델에서 초기화 + 무작위 헤드 추가**: 비용이 적지만 초기 학습이 불안정함
- **콜드스타트 문제**: 초기 값 추정이 나쁘면 GAE 이점이 노이즈를 가짐 → 초기 학습이 혼란스러움

Tülu 3 [@lambert2024t]은 보상 모델에서 초기화함

*구현 팁*: LLM 강화학습에서는 정책을 업데이트하기 전에 보상을 측정해 둔 데이터로 가치 함수를 먼저 몇 단계 학습해 안정화하는 경우가 많습니다. 이를 가치 함수 워밍업이라고 합니다.



---

## PPO 하이퍼파라미터

LLM에 RLHF를 적용할 때 흔히 쓰는 범위의 예입니다. 모든 상황에 맞는 기본값은 아닙니다.

| 하이퍼파라미터 | 보통 범위 | 참고 사항 |
|---------------|:-------------:|-------|
| 클립 $\varepsilon$ | 0.1–0.2 | 신뢰 영역 폭 |
| GAE $\lambda$ | 0.95 | 이점에 대한 편향-변이성 |
| 가치 계수 | 0.5–1.0 | 크리틱 손실 가중치 |
| KL 발산 계수 $\beta$ | 0.01–0.1 | 참조 제약의 강도 |
| 배치당 에포크 수 $K$ | 2–6 | 오프-정책 예산 |
| 학습률 | $1 \times 10^{-6}$ to $5 \times 10^{-6}$ | SFT보다 훨씬 낮음 |
| 배치 크기 | 256–1024개의 프롬프트 | 더 크면 분산이 더 낮음 |

---

## 강화학습에서 배치 크기의 중요성

지도학습은 그래디언트 잡음이 크지 않아 임계 배치 크기가 수천 개 수준입니다. 강화학습은 레이블이 달린 데이터 대신 몬테카를로 롤아웃에서 그래디언트를 구하므로 잡음의 규모가 **몇 자릿수나 더 큽니다**.

<!-- cite-right: mccandlish2018empirical -->

- **OpenAI Dota 2**: 임계 배치 크기가 상태 전이 **수백만 건**에 달했습니다. [@mccandlish2018empirical]
- **PPO는 특히** 배치 크기 불변성이 없음 — 클리핑은 배치 크기를 효과적인 스텝 크기와 결합시켜, 학습률로 간단히 보정할 수 없음 [@hilton2021batch]
- **PPO 플레이트아우**는 일반적으로 노이즈가 있는 손실 추정치로 인해 발생하며, 더 많은 샘플을 통해만 해결됨 [@beukman2026preventing]

큰 배치는 그래디언트 분산을 $1/N$에 비례하여 감소시킴. RLHF에서는 이 것이 학습을 안정화하는 가장 저렴한 방법 중 하나이며, 대부분의 하이퍼파라미터 조정보다 더 효과적임

---

## PPO 디버깅 체크리스트

학습 중에 확인할 사항:

- **클립 분수**: 클리핑된 토큰 비율 — 0%는 클리핑이 결코 활성화되지 않음을 의미하며, 50% 이상은 정책이 너무 빠르게 변화하고 있음을 나타냄
- **이점 통계**: 평균은 0 근처에 있어야 하며(백화된 경우), 표준편차는 안정되어야 함
- **가치 손실**: 감소하지 않으면 가치 함수가 학습되지 않는다는 신호입니다.
- **KL 발산**: 점진적으로 증가해야 하며 폭발하지 않아야 함

---

## PPO 디버깅 체크리스트

학습 중에 확인할 사항:

- **클립 분수**: 클리핑된 토큰 비율 — 0%는 클리핑이 결코 활성화되지 않음을 의미하며, 50% 이상은 정책이 너무 빠르게 변화하고 있음을 나타냄
- **이점 통계**: 평균은 0 근처에 있어야 하며(백화된 경우), 표준편차는 안정되어야 함
- **가치 손실**: 감소하지 않으면 가치 함수가 학습되지 않는다는 신호입니다.
- **KL 발산**: 점진적으로 증가해야 하며 폭발하지 않아야 함

공통적인 **무시되는 버그** — 학습이 실행되지만 잘못된 내용을 학습함

- 프롬프트 토큰이 정책 손실에 포함되어 있음(손실을 과도하게 증가시켜, 변경되지 않는 토큰에 그래디언트를 낭비함)
- 보상이 잘못된 위치에 분산됨 (예: `[:, -1]`이 마지막 생성 토큰 대신)
- 오래된 로그 확률이 "현재"로 사용됨 (비율이 1 근처에 머무름, 클리핑이 활성화되지 않음)
- GRPO 그룹의 표준편차가 0인 경우(모든 응답의 보상이 같으면 이점 계산 시 NaN 발생)
- 응답 마스크 밖에서도 가치 손실이나 정책 손실을 계산해 패딩까지 학습하는 문제

---

## 기억에 있는 네 가지 모델

7B 모델에서 fp16 사용 시:

| 모델 | 크기 | 목적 |
|-------|:----:|---------|
| 정책 $\pi_\theta$ | ~14 GB | 학습 중 |
| 가치 함수 $V_\phi$ | ~14 GB | 학습된 크리틱 |
| 참조 정책 $\pi_\text{ref}$ | ~14 GB | KL 계산의 기준(고정) |
| 보상 모델 $r_\psi$ | ~14 GB | 점수 산출(고정) |

**~56 GB** 모델 가중치만을 포함한 크기. 이는 PPO가 모델 병렬 처리나 옵스로딩을 필요로 하는 이유다. 일부 구현에서는 블로크 공유를 통해 이 크기를 줄인다 (예: 정책 네트워크에 있는 가치 헤드 공유).

---

<!-- layout: section-break -->

## 그룹 상대 정책 최적화(GRPO) 및 친구들

---

## 다시 확인: 그룹 상대 정책 최적화(GRPO)

<!-- cite-right: shao2024deepseekmath -->

각 프롬프트에 대해 $G$ 개의 응답을 샘플링하고 그룹 정규화된 이점 값을 계산한다:

$$\hat{A}_i = \frac{R_i - \mu_G}{\sigma_G}, \qquad \mu_G = \frac{1}{G}\sum_{j=1}^{G} R_j, \quad \sigma_G = \sqrt{\frac{1}{G}\sum_{j=1}^{G}(R_j - \mu_G)^2}$$

같은 클리핑된 손실을 PPO와 동일하게 적용(최소화) — 토큰 단위 비율이지만 시퀀스 수준의 이점 — 추가로 옵션으로 KL 페널티를 포함(더 자세한 설명은 추론 강의에서)

$$L^{\text{GRPO}}(\theta) = -\frac{1}{G}\sum_{i=1}^{G}\frac{1}{|a_i|}\sum_{t=1}^{|a_i|}\min\!\Big(\rho_{i,t} \hat{A}_i,\; \text{clip}(\rho_{i,t}, 1-\varepsilon, 1+\varepsilon)\, \hat{A}_i\Big) + \beta \, \text{KL}(\pi_\theta \| \pi_\text{ref})$$

가치 함수 없음, GAE 없음 — 그룹 내에서 형제 간 비교를 통해 이점만 도출

---

## GRPO 코드에서

<!-- cite-right: shao2024deepseekmath -->

```python
# 프롬프트별로 응답 G개를 생성하고 그룹 내 이점 계산
mean_r = rewards.view(-1, G).mean(dim=1)
std_r = rewards.view(-1, G).std(dim=1)
mean_r = mean_r.repeat_interleave(G)
std_r = std_r.repeat_interleave(G)
advantages = ((rewards - mean_r) / (std_r + 1e-4)).unsqueeze(1)

# 중요도 샘플링 비율
ratio = torch.exp(new_logps - old_logps)   # (B*G, L)

# 클리핑된 대체 함수(=PPO와 동일)
pg_losses1 = -advantages * ratio
pg_losses2 = -advantages * torch.clamp(ratio, 1 - eps, 1 + eps)
pg_loss = torch.max(pg_losses1, pg_losses2)

# 손실에 KL 페널티 포함(보상에는 포함되지 않음)
per_token_loss = pg_loss + beta * per_token_kl

loss = ((per_token_loss * mask).sum(dim=1) / mask.sum(dim=1)).mean()
```

---

## KL 제약 조건 배치

<!-- rows: 30/70 -->

키한 구현 세부점 — KL 제약이 어디에 위치하는가. 같은 목표(참조 기준에서의 드리프트 제한)를 달성하나, 위치가 다름. GRPO의 접근 방식은 KL과 이점 추정 간의 상호작용을 피함.

===

<!-- row-columns: 50/50 -->

**PPO (KL in reward)**:
```python
# per_token_kl와 rewards의 크기는 모두 (B, L)
# 각 시퀀스의 마지막 행동 토큰 위치에 보상 모델 점수 배치
# [:, -1]은 패딩일 수 있음
rewards.scatter_(1, last_idx, rm_score)
rewards = rewards - beta * per_token_kl
advantages = gae(rewards, values, ...)
```

|||

**GRPO (KL in loss)**:
```python
# 원시 보상에서 이점 값을 계산함
advantages = z_score(rewards)
# KL을 별도 손실 항으로 추가
loss = pg_loss + beta * per_token_kl
```

---

## GRPO와 PPO 구현 비교

GRPO가 PPO에서 제거하는 요소:

| 요소 | PPO | GRPO |
|-----------|:---:|:----:|
| 가치 네트워크 | 필요 | 없음 |
| GAE 계산 | 필요 | 없음 |
| 크리틱 손실 | 필요 | 없음 |
| 가치 함수 초기화 | 필요 | 없음 |
| 이점 계산 | 토큰당 (GAE) | 시퀀스당 (z-score) |
| KL 처리 | 보상에 통합 | 별도 손실 항 |

매우 적은 코드와 약 1개의 모델 복사량 감소

---

## 코드로 비교하는 RLOO와 GRPO

<!-- columns: 50/50 -->

**RLOO 이점**
```python
# 하나를 제외한 평균
rewards = rewards.view(-1, K)         # (N, K)
baseline = (rewards.sum(dim=1, keepdim=True) - rewards) / (K - 1)
advantages = rewards - baseline
advantages = advantages.reshape(-1)
```

|||

**GRPO 이점**:
```python
# 그룹 z-스코어 정규화
rewards = rewards.view(-1, G)       # (N, G)
mean_r = rewards.mean(dim=1, keepdim=True)
std_r = rewards.std(dim=1, keepdim=True)
advantages = (rewards - mean_r) \
             / (std_r + 1e-4)       # (N, G)
advantages = advantages.reshape(-1)
```

<div class="colloquium-spacer-md"></div>

구조는 같지만 기준선 계산이 다릅니다. GRPO는 표준편차로 나눠 정규화하고 RLOO는 자기 응답을 제외한 평균을 씁니다.

---

## 최근의 진보: GSPO 및 CISPO

<!-- columns: 50/50 -->

**GSPO** — 시퀀스 수준 비율:

$$\bar{\rho}_i = \exp\!\Big(\frac{1}{|a_i|}\sum_t \log \rho_{i,t}\Big)$$

각 토큰별 비율을 하나의 시퀀스당 지수 평균 비율로 합치기. 시퀀스당 하나의 클립을 시퀀스당 토큰당 클립 대신 사용.

|||

**CISPO** — 그래디언트 절단 클리핑:

$$\text{sg}\!\big[\text{clip}(\rho, 1\!-\!\varepsilon, 1\!+\!\varepsilon)\big] \cdot \hat{A} \cdot \log \pi_\theta$$

절단된 비율을 분리하여 그래디언트는 $\log \pi_\theta$을 통과할 뿐입니다. 비율은 고정된 가중치로 작용합니다.

---

## GSPO와 CISPO 구현

<!-- columns: 50/50 -->

<div class="text-sm">

**GSPO** [@zheng2025gspo] — 시퀀스 수준의 비율, GRPO 스타일의 알고리즘:
```python
log_ratio = (new_logps - old_logps) * mask
rho = torch.exp(log_ratio.sum(dim=1) / mask.sum(dim=1))  # (B*G,)
# GRPO와 동일한 클리핑 손실을 사용하지만, 시퀀스 단위로 처리
rho_clipped = rho.clamp(1 - eps, 1 + eps)
loss = -torch.min(rho * advantages, rho_clipped * advantages).mean()
```

</div>

|||

<div class="text-sm">

**CISPO** [@minimax2025minimaxm1scalingtesttimecompute]: 클리핑한 비율로 그래디언트가 전파되지 않게 하는 REINFORCE 계열 알고리즘
```python
rho = torch.exp(new_logps - old_logps)
rho_clipped = torch.clamp(rho, 1 - eps, 1 + eps).detach()  # 비율에는 그래디언트를 전파하지 않음
loss = -(rho_clipped * advantages.unsqueeze(1) * new_logps * mask).sum() / mask.sum()
```

</div>

---

<!-- layout: section-break -->

## 학습 인프라 구축

---

## 온-정책 vs. 오프-정책

<!-- cite-right: noukhovitch2024asynchronous -->

**이론/이론 (온-정책)**: 생성 → 업데이트 → 생성 → 업데이트

각 배치의 응답은 점수를 받고 짧은 업데이트 윈도우(하나 또는 몇 개의 에포크)에 사용 후 버려짐.

**현실 (비동기)**: 생성과 학습이 서로 다른 GPU 그룹에서 중첩되어 더 높은 통과량을 달성한다. 생성에 사용되는 모델은 학습 모델보다 1~N 단계 정도 지연될 수 있다.

**보정**: 완전한 온-정책은 느리다 (GPU가 생성 또는 학습 중에 비활성화된다). 약간의 지연은 보통 문제되지 않는다.

---

## 동기 학습과 비동기 학습

<!-- cite-right: noukhovitch2024asynchronous -->

<!-- img-align: center -->

![동기 학습은 GPU를 비활성화시킨다; 생성과 학습을 분리하면 도움이 되지만, 온-정책은 기다려야 한다. 비동기(오프-정책)는 생성과 학습을 중첩하여 전체 자원을 최대한 활용한다.](assets/async_v_synch_rl.png)

---

## 비동기 강화학습

<!-- columns: 50/50 -->

현대 LLM용 강화학습은 계산을 두 그룹으로 나눈다:

- **액터**(inference GPU): vLLM 또는 유사 기술을 사용하여 응답 생성
- **리어너**(training GPU): 정책 그래디언트 업데이트 계산

데이터 흐름을 조율하는 프로세스 관리 라이브러리(예: Ray)가 있으며, 리어너에서 액터로 모델 가중치가 주기적으로 동기화됨

|||

![리어너와 액터 간 GPU 간 프롬프트 및 결과 큐를 갖춘 분산 강화학습 시스템](assets/distributed-rl.png)

---

## RL 구현에 대한 추가 자료

- [비디오](https://www.youtube.com/watch?v=amrJDwMUFNs)에 대한 녹화를 통해 GRPO, DAPO, Dr. GRPO 등 논문을 구현한 코드베이스를 확인함
- ~24분 시작, [토론](https://youtu.be/uaZ3yRdYg8A?si=iSGw56BFNQMWNjtr&t=1487) Olmo 3의 RL 확장에 대한 사후 학습.
- Finbarr Timbers의 [블로그 글](https://finbarr.ca/making-rl-fast/)를 통해 RL을 빠르게 만드는 방법.

---

## 오픈소스 RL 코드베이스

- **TRL** [@vonwerra2022trl] — Hugging Face 생태계, PPO/GRPO/DPO. 시작할 때 가장 좋은 출발점.
- **Open Instruct** [@ivison2024unpacking] — Allen AI, 다 알고리즘 기반. 연구 및 재현에 최적.
- **veRL** — RLVR 시대에 매우 인기 있음.
- **OpenRLHF**: RLHF를 위해 개발됐고 지금은 RLVR에도 널리 쓰입니다.



---

<!-- layout: section-break -->

## 실제 엔지니어링 적용

---

## 핵심 수치 고려사항

---

## 핵심 수치 고려사항

- **로그 공간 연산**: 항상 `log_softmax` + `gather`을 사용하고, `softmax` 후 `log`을 사용하지 말라 — softmax는 작은 확률을 매우 작은 float 값으로 압축시킨다, 그 후 `log`는 정확도 손실을 더욱 심화시킨다
- **패딩 토큰 마스킹**: 응답 토큰에서만 `completion_mask`을 1로 설정합니다. 프롬프트와 EOS 뒤의 패딩은 제외하고 EOS 자체는 포함 여부를 일관되게 정합니다. 손실을 합치기 전에 마스크를 곱합니다.

---

## 핵심 수치 고려사항

- **로그 공간 연산**: 항상 `log_softmax` + `gather`을 사용하고, `softmax` 후 `log`을 사용하지 말라 — softmax는 작은 확률을 매우 작은 float 값으로 압축시킨다, 그 후 `log`는 정확도 손실을 더욱 심화시킨다
- **패딩 토큰 마스킹**: 응답 토큰에서만 `completion_mask`을 1로 설정합니다. 프롬프트와 EOS 뒤의 패딩은 제외하고 EOS 자체는 포함 여부를 일관되게 정합니다. 손실을 합치기 전에 마스크를 곱합니다.
- **종료 토큰 처리**: EOS 토큰은 일관된 방식으로 처리되어야 한다 — 손실에 포함되거나 제외되지만, 일관성이 필요하다. 잘못된 처리는 흔한 조용한 오류다
- **시퀀스 길이 처리**: 변동 길이의 완성은 신중한 정규화가 필요하다 (다음 섹션 참조)

---

## 핵심 수치 고려사항

- **로그 공간 연산**: 항상 `log_softmax` + `gather`을 사용하고, `softmax` 후 `log`을 사용하지 말라 — softmax는 작은 확률을 매우 작은 float 값으로 압축시킨다, 그 후 `log`는 정확도 손실을 더욱 심화시킨다
- **패딩 토큰 마스킹**: 응답 토큰에서만 `completion_mask`을 1로 설정합니다. 프롬프트와 EOS 뒤의 패딩은 제외하고 EOS 자체는 포함 여부를 일관되게 정합니다. 손실을 합치기 전에 마스크를 곱합니다.
- **종료 토큰 처리**: EOS 토큰은 일관된 방식으로 처리되어야 한다 — 손실에 포함되거나 제외되지만, 일관성이 필요하다. 잘못된 처리는 흔한 조용한 오류다
- **시퀀스 길이 처리**: 변동 길이의 완성은 신중한 정규화가 필요하다 (다음 섹션 참조)
- **기준선 분리**: `advantages.detach()`을 이용해 이점 계산 경로로 그래디언트가 역전파되지 않도록 합니다.
- **나누기 보호**: `mask.sum()` 또는 시퀀스 길이로 나누는 곳에서는 `.clamp_min(1)` 또는 `+ eps`를 사용하여 빈 완성(예: 즉시 EOS)으로 인한 NaN을 방지함

---

## 손실 공식을 넘어선 고려사항

우리가 본 모든 알고리즘은 동일한 핵심 그래디언트를 계산합니다: $\nabla \log \pi \cdot A$. 그러나 토큰당 손실을 스칼라로 집계하는 방식은 학습 동역학에 더 기대하지 못하는 정도로 큰 영향을 미칩니다.

다음 섹션은 세 가지 전략 — 시퀀스 단위, 토큰 단위, 고정 길이 정규화 — 을 살펴보고, 실무에서 이러한 선택이 왜 중요한지를 설명합니다.

---

<!-- layout: section-break -->

## 손실 집계 전략

---

## 배틀스타형 vs MDP형 RLHF

<!-- columns: 50/50 -->

**밴드트 스타일**
- 각 응답에 한 번의 보상
- 시퀀스 수준 $\Psi_t$ 토큰 간 브로드캐스트
- REINFORCE, RLOO, GRPO에서 기본적으로 사용됨

|||

**MDP 스타일**
- 각 토큰은 행동으로 간주됨
- 각 토큰 기반 값 또는 이점
- PPO와 GAE에서 기본적으로 사용됨

<div class="colloquium-spacer-md"></div>

실제 적용에서 대부분의 RLHF는 **시퀀스 수준 보상**과 **토큰 수준 로그 확률 그래디언트**를 결합함. PPO 스타일의 RLHF는 일반적으로 시퀀스 수준 보상 모델 점수를 출발점으로 삼고, KL 정형과 GAE를 통해 토큰 수준의 크레딧을 획득함.

---

## 왜 이 것이 중요한가?

동일한 알고리즘, 다른 집계 방식 → **다른 학습 동역학**

이것은 학습 과정에서 시퀀스 길이 변화를 통해 측정되며, 특히 RLVR에서 중요함.

---

## 서열당 정규화

각 시퀀스는 길이에 관계없이 배치 손실에 동일하게 기여한다:

$$L = \frac{1}{B}\sum_{i=1}^{B} \frac{1}{|a_i|}\sum_{t=1}^{|a_i|} \ell_{i,t}$$

```python
# 전략 1: 시퀀스별 정규화
loss = ((per_token_loss * completion_mask).sum(dim=1) /
         completion_mask.sum(dim=1)).mean()
```

GRPO 및 일부 PPO 구현에서 표준 방법이다.

---

## 서열당 정규화: 효과

각 시퀀스는 동일한 가중치를 받기 때문에 토큰당 그래디언트는 시퀀스 길이에 **역비례**한다:

- 단축된 시퀀스(5 토큰): 각 토큰당 그래디언트 $\propto 1/5 = 0.20$
- 긴 시퀀스(10 토큰): 각 토큰당 그래디언트 $\propto 1/10 = 0.10$

단축된 시퀀스는 토큰당 더 큰 그래디언트를 가지며, 이는 긴 응답을 피하게 할 수 있는 편향을 초래한다.

---

## 토큰당 정규화

각 토큰은 전체 배치 내에서 동일하게 기여합니다:

$$L = \frac{\sum_{i=1}^{B} \sum_{t=1}^{|a_i|} \ell_{i,t}}{\sum_{i=1}^{B} |a_i|}$$

```python
# 전략 2: 토큰별 정규화
loss = (per_token_loss * completion_mask).sum() / completion_mask.sum()
```

DAPO [@yu2025dapo]에서 사용됨. 더 긴 시퀀스는 비례적으로 더 큰 그래디언트를 기여합니다.

---

## 토큰당 정규화: 효과

모든 토큰이 동일한 그래디언트 크기를 가지며, 더 긴 시퀀스는 더 많은 토큰을 포함하기 때문에 총 그래디언트에 더 크게 기여합니다.

**자세한 응답**에 편향을 줄 수 있습니다 — 모델은 더 긴 답변에서 더 많은 그래디언트 신호를 얻어, 더 긴 생성을 유도할 수 있습니다.

---

## 고정 길이 정규화

상수 $L_\text{max}$ (최대 생성 길이)로 정규화합니다:

$$L = \frac{1}{B}\sum_{i=1}^{B} \frac{1}{L_\text{max}}\sum_{t=1}^{|a_i|} \ell_{i,t}$$

```python
# 전략 3: 고정 길이 정규화
loss = ((per_token_loss * completion_mask).sum(dim=1) /
         L_max).mean()
```

Dr. GRPO [@liu2025understanding]에서 제안한 방식입니다. 토큰당 가중치를 같게 하되 시퀀스가 길면 합산하는 토큰 수가 많아져 전체 그래디언트에 더 많이 기여합니다.

---

## 집계 전략 비교

```python
seq_1_losses = [1, 1, 1, 1, 10]           # 토큰 5개, 평균 = 2.8
seq_2_losses = [1, 1, 1, 1, 1, 1, 1, 1, 1, 10]  # 토큰 10개, 평균 = 1.9
```

| 전략 | 배치 손실 | 짧은 시퀀스의 그래디언트 | 긴 시퀀스의 그래디언트 |
|----------|:----------:|:------------------:|:-----------------:|
| **시퀀스 단위** | $(2.8 + 1.9)/2 = 2.35$ | 토큰당 0.20 | 토큰당 0.10 |
| **토큰당** | $(14 + 19)/15 = 2.2$ | 토큰당 0.067 | 토큰당 0.067 |
| **고정 길이** ($L=10$) | $(1.4 + 1.9)/2 = 1.65$ | 토큰당 0.10 | 토큰당 0.10 |

**시퀀스 단위**로 정규화하면 짧은 시퀀스에서 토큰별 그래디언트가 더 커집니다. **토큰 단위**와 **고정 길이** 정규화는 토큰별 가중치가 같습니다.

---

## 학습 중에 모니터링해야 할 항목

예시 범위 — 임계값은 모델 크기, 작업, 알고리즘에 따라 달라집니다:

| W&B 패널 | 정상 신호 | 이상 신호 |
|-------------|---------|-----------|
| `reward/mean` | 안정적인 상승 추세 | 스파이크, 진동, 플랫포트 |
| `kl/mean` | 점진적 증가 (0 → 2–5) | 폭발 (>10) 또는 0에 머무름 |
| `loss/policy` | 감소 | 발산 또는 NaN |
| `metrics/clip_frac` | 5–30% | 0% or >50% |
| `generation/length` | 안정 또는 약간 증가 | 단조 증가 (길이 햔) |
| 정책 엔트로피 | 느린 감소 | 0으로 붕괴 (모드 붕괴) |

또한 평가 점수를 보유한 벤치마크에서 확인하고, 응답 예시를 읽어 일관성 있는지 점검한다.

---

<!-- ## Extended RL training practices

추론 모델은 강화학습을 극단으로 끌어당긴다. 여기서 변화하는 점은:

- **KL 제거**를 장기 학습에 도입 — 추론 모델은 종종 KL 제약 없이 학습한다
- **클리핑 완화** (DAPO): 비대칭 $\varepsilon_\text{low} \neq \varepsilon_\text{high}$을 통해 더 나은 탐색을 도모
- **진화 학습**: 더 쉬운 문제에서 시작하여 난이도를 점진적으로 증가시킴
- **난이도 필터링**: 20%에서 80%의 응답이 문제를 해결하는 경우 최적 결과를 도출 — 충분한 신호를 제공하면서도 너무 쉽게는 아님
- **동적 샘플링**: 모든 응답이 정확하거나 모두 잘못된 경우(학습 신호 없음) 제거

--- -->

## 다음에 다룰 주제: 정규화와 과최적화

RL이 잘못 작동할 경우는 보통 의도된 보상보다는 부정확한 신호에 끌려가는 경우다
이 주제들은 자체 강의를 받아야 할 만큼 중요하다

- **KL 페널티**: 순방향 vs. 역방향 KL, 수학 및 코드
- **고드하트의 법칙**: 대리 목표와 실제 품질이 어긋날 때
- **보상 해킹**: 아첨, 장황한 답변, 과도한 응답 거부
- **암묵적 정규화**: "SFT는 기억하며 RL은 일반화한다", "RL의 칼라"

14·15장에 대한 미래 강의에서 깊이 다루게 됩니다.

---


<!-- layout: section-break -->

## 결론

---

## 강의 요약

수학에서 코드 실행으로 — 중요한 구현 세부사항:

1. **핵심 코드 패턴** — 로그 확률, 마스킹, REINFORCE/RLOO/PPO/GRPO 손실 함수
2. **이점 추정** — 프롬프트당 기준선(RLOO, GRPO z-score) vs 토큰당 크레딧(GAE)
3. **손실 집계** — 시퀀스당 vs 토큰당 vs 고정 길이 정규화가 학습 동역학에 영향
4. **PPO의 복잡도 예산** — 가치 함수 타겟, 크리틱 클리핑, 더블 정규화
5. **비동기 학습** — 액터/학습자 분리, 지연 예산, 분산 인프라
6. **실제 엔지니어링** — 배치 크기, 모니터링, 디버깅, 학습 레시피

---

<!-- rows: 50/50 -->
## 자료

<!-- row-columns: 50/50 -->

```box
title: "서적 및 강의"
tone: accent
compact: true
content: |
  - [rlhfbook.com](https://rlhfbook.com) — 전체 책
  - [강화학습 요약표](https://rlhfbook.com/rl-cheatsheet) — 한 페이지 참고 자료
  - [GitHub 저장소](https://github.com/natolambert/rlhf-book)
```

|||

```box
title: "코드베이스"
tone: surface
compact: true
content: |
  - [TRL](https://github.com/huggingface/trl) — Hugging Face
  - [Open Instruct](https://github.com/allenai/open-instruct) — Allen AI
  - [veRL](https://github.com/volcengine/verl) — ByteDance
  - [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)
```

===

<!-- row-columns: 50/50 -->

```box
title: "주요 논문"
tone: surface
compact: true
content: |
  - PPO [@schulman2017proximal]
  - REINFORCE 기준선 [@ahmadian2024back]
  - GRPO / DeepSeekMath [@shao2024deepseekmath]
  - GAE [@schulman2015high]
```

|||

```box
title: "더 읽을거리"
tone: surface
compact: true
content: |
  - 티루 3 [@lambert2024t] — 전체 개방 레시피 합니다
  - DeepSeek R1 [@guo2025deepseek] — 추론 강화학습
  - DPO 및 PPO를 풀어보기 [@ivison2024unpacking]
```

---

<!-- rows: 50/50 -->
## 다음 주제: 직접 정렬 알고리즘과 추론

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
  6. **강화학습**
  7. 추론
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

## 강의 개요

1. **소개 및 학습 개요** — 제1~3장
2. **지시 미세조정, 보상 모델, 거부 샘플링** — 제4, 제5, 제9 장
3. **강화학습 이론** — 제6 장 (1부)
4. **강화학습 구현 및 실습** — 제6 장 (2부)
5. **추론** — 제7 장
6. **직접 정렬 알고리즘** — 제8 장
7. ...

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
