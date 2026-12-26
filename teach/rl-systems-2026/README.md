# 강화학습 시스템 강의(v3)

MIT 초청 강의(`teach/MIT-67920-2026/`)를 바탕으로 만든 세 번째 초안입니다. 비동기 시스템의 구조를 먼저 소개하도록 순서를 바꾼 `mit-async-anatomy-first`의 변경 사항도 반영했습니다.

## 슬라이드 미리 보기

마크다운으로 작성한 슬라이드를 [colloquium](https://github.com/natolambert/colloquium)으로 표시합니다. 저장소 최상위 디렉터리에서 강의용 패키지를 설치한 뒤 강의 디렉터리에서 미리 보기 서버를 실행합니다.

```bash
uv sync --extra teach
cd teach/rl-systems-2026
uv run --extra teach colloquium serve talk.md
```
