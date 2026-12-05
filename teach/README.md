# 강의 슬라이드

RLHF Book 강의 슬라이드는 [Colloquium](https://github.com/natolambert/colloquium)으로 빌드합니다. Colloquium은 개발 중이며, 강의 콘텐츠와 함께 슬라이드 도구도 갱신됩니다.

## 강의 목록

- `course/`에는 책을 바탕으로 만든 입문 강의, 질의응답, 대화 자료가 있습니다. [한국어 강좌 페이지](https://9bow.github.io/rlhf-book-ko/course)
- `SALA-2026/`은 2026년 3월 SALA 발표입니다.
- `Cornell-CS4789-2026/`은 2026년 11월 코넬대학교 강화학습 초청 강의입니다.
- `MIT-67920-2026/`은 코넬 강의에 분산 강화학습 시스템과 사후 학습 사례를 보강한 2026년 12월 MIT 초청 강의입니다.

## 설치

저장소 루트에서 다음 명령을 실행하세요. `teach` 추가 의존성은 `pyproject.toml`에 지정한 Colloquium 커밋을 설치합니다.

```bash
uv sync --extra teach
```

새 환경에서 슬라이드 명령을 바로 실행할 때는 `uv run --extra teach ...`를 사용하세요.

Colloquium 자체를 수정하려면 로컬 복제본을 설치할 수 있습니다.

```bash
uv pip install -e /path/to/colloquium
```

## 빌드

저장소 루트에서 전체 슬라이드를 빌드하세요. PDF 출력에는 Chrome 또는 Chromium이 필요합니다.

```bash
make teach
```

다음 명령으로 강의 하나의 HTML을 빌드할 수도 있습니다.

```bash
uv run --extra teach colloquium build teach/course/lec1-chap1-3.md -o build/html/teach/course/lec1-chap1-3/
```

빌드 결과는 `build/html/teach/`에 저장됩니다.

## 미리 보기

정규 강의는 `assets/...` 이미지 링크가 작동하도록 HTML을 `teach/course/`에 생성하세요.

```bash
uv run --extra teach python -c "from colloquium.serve import serve; serve('teach/course/lec5-chap7.md', port=8081, output_dir='teach/course')"
```

브라우저에서 `http://localhost:8081/lec5-chap7.html`을 여세요.

개별 발표는 발표 자료가 있는 디렉터리에서 미리 보기를 실행하세요.

```bash
cd teach/SALA-2026
uv run --extra teach colloquium serve talk.md
```

미리 보기 주소를 공유하기 전에 이미지 URL이 HTTP `200`과 `image/...` 콘텐츠 유형을 반환하는지 확인하세요.

## 이미지 파일

발표별 이미지는 `teach/SALA-2026/assets/`처럼 각 발표의 `assets/` 디렉터리에 넣으세요. 슬라이드에서는 상대 경로로 참조하세요.

```markdown
![이미지 설명](assets/image.png)
```
