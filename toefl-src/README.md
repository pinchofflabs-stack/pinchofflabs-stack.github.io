# 토플 스터디 2026 — 원본 소스

`/toefl/` 앱(https://pinchofflabs-stack.github.io/toefl/)을 만드는 데 쓴 원본 파일이에요.
앱 자체는 `../toefl/` 폴더에 있고, 이 폴더의 스크립트는 그 안의 파일을 다시 만들어요.

## 폴더 구조

| 폴더 | 내용 | 만드는 파일 |
|---|---|---|
| `bank/` | 문제은행 원본. `content.py`는 모의고사용 기본 문제, `content2.py`는 연습 문제 추가 | `toefl/bank.json` |
| `audio/` | Kokoro TTS로 원어민 음성 생성 (`gen_audio.py`: 듣기, `gen_b.py`: 단어·말하기) | `toefl/audio/*.mp3` |
| `lectures/` | 유형별 영상 강의 대본(`lectures.py`)과 렌더러(`render.py`) | `toefl/lectures/*.mp4`, `*.jpg` |
| `tests/` | Playwright 테스트 (`p1.py` 앱 전체, `p3.py` 강의, `live*.py` 배포된 사이트) | — |

## 앱 규칙

- 2026년 새 TOEFL iBT 형식 12개 유형: 읽기 3, 듣기 4, 쓰기 3, 말하기 2.
- 모의고사에 쓰는 문제(`index.html`의 `MOCKS`)는 연습 목록에 나오지 않아요.
- 듣기·말하기·단어 음성은 항상 mp3 파일로 재생해요. 기기 음성(TTS)은 쓰지 않아요.
- 그래서 AI 문제 생성은 글로 된 유형(cw, dl, ap, bs, em, ad)만 돼요.
- AI 키(OpenAI 또는 Anthropic)는 사용자가 앱 설정에 넣고, 기기에만 저장돼요. 저장소에 키를 넣지 마세요.
- 말하기 음성인식: OpenAI 키가 있으면 OpenAI, 없으면 기기 안의 Whisper(`toefl/models/`)를 써요.

## 다시 만들기

준비물: Python 3, ffmpeg, `pip install kokoro-onnx soundfile numpy pillow playwright`

### 문제를 고쳤을 때

```
python3 bank/content2.py
```

문제 id는 바꾸지 마세요. 음성 파일 이름과 모의고사 구성이 id를 따라가요.

### 음성 만들기

1. kokoro-onnx GitHub 릴리스(model-files-v1.0)에서 `kokoro-v1.0.int8.onnx`와 `voices-v1.0.bin`을 받아요.
2. 받은 파일을 `audio/tts/kokoro.onnx`, `audio/tts/voices.bin`으로 저장해요. 이 폴더는 git에 올라가지 않아요.
3. 아래 명령을 실행해요.

```
python3 audio/gen_audio.py
python3 audio/gen_b.py
```

이미 있는 mp3는 건너뛰어요. 다시 만들려면 해당 mp3를 지우고 실행하세요.

### 강의 영상 만들기

```
python3 lectures/render.py frames cw     # 프레임만 그려서 lectures/tmp/cw/ 에서 확인
python3 lectures/render.py all           # 12편 전체 (몇 분 걸려요)
python3 lectures/render.py all conv,iv   # 일부만
```

- 강의 영상은 720x1280 세로 화면, 30fps예요.
- 한국어 설명은 화면 자막으로만 나와요. 영어 예문은 `toefl/audio`의 mp3를 그대로 넣어요.
- 영상을 다시 만들면 마지막에 `const LEC=...` 한 줄이 출력돼요. 이 줄로 `toefl/index.html`의 `const LEC=` 줄을 바꿔야 강의 길이가 맞게 나와요.
- 폰트는 Noto Sans CJK(`/usr/share/fonts/opentype/noto/`)를 써요.

## 배포

`toefl/` 폴더를 고친 뒤 커밋하고 `main`에 푸시하면 1분 안에 GitHub Pages에 반영돼요.

- `index.html`이나 `bank.json`만 바꿨다면 `toefl/sw.js`는 그대로 둬도 돼요. 이 둘은 항상 네트워크에서 먼저 받아요.
- `audio/`, `lib/`, `icons/`, 강의 포스터처럼 캐시되는 파일을 바꿨다면 `sw.js`의 `V`와 `STATIC` 이름을 올려야 해요.

## 테스트

```
python3 tests/p1.py      # 앱 전체: 설정, AI 채점(가짜 응답), 녹음, 오프라인
python3 tests/p3.py      # 강의 목록과 재생, 시청 완료 표시
python3 tests/live2.py   # 배포된 사이트에서 강의 재생 확인
```

`p1.py`, `p3.py`는 저장소 루트를 로컬 서버로 띄우고 `/toefl/`을 열어요.
