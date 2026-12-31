# 이안이의 하루한장 신문 — GitHub Pages 정적 버전

이안이가 매주 일요일 아침 한 장씩 읽는 키즈 신문 **「이안이의 하루한장 신문」**(NO.1~현재)을
서버 없이 **GitHub Pages**에서 바로 펼쳐 볼 수 있게 만든 정적 웹 버전입니다.

- 배포 주소: https://js-study626.github.io/ian-onepage-news/
- 저장소: https://github.com/js-study626/ian-onepage-news

## 무엇이 들어 있나

| 경로 | 내용 |
| --- | --- |
| `index.html` | 앱 화면 하나 (HTML+CSS+JS, 외부 라이브러리 없음) |
| `catalog.json` | 발행 호수 목록·최신 호수 안내 (`issues/*.json`에서 자동 생성) |
| `issues/<호수ID>.json` | 호수 1개 분량: `issue`(메타) + `pages`(`html`, `css`) |
| `pdfs/<호수ID>.pdf` | 인쇄용 PDF (호수별 원본 그대로) |
| `no*_hero.jpg`, `hanja_*.jpg`, `hidden_*.jpg`, `qr_*.png`, `pk_*.png` | 신문 지면에서 쓰는 그림들 |
| `tools/update_catalog.py` | `issues/*.json`을 훑어 `catalog.json`을 다시 만드는 스크립트 |
| `.nojekyll` | GitHub Pages가 Jekyll 처리 없이 파일을 그대로 서빙하도록 |

## 서버가 하던 일을 정적으로 바꾼 것

- **호수 불러오기** — 예전 Flask 서버의 `/api/load`, `/api/issues/<id>/pages` 대신
  `catalog.json`과 `issues/<id>.json`을 그대로 `fetch` 합니다. 모든 경로는 `./` 상대경로라
  `https://<계정>.github.io/<저장소>/` 하위 경로에서도 동작합니다.
- **인쇄용 PDF** — 예전에는 PDF를 120KB 조각으로 나눠 받아 브라우저에서 다시 합쳤는데(미니앱 응답 크기 제한 때문),
  지금은 `pdfs/<호수ID>.pdf` 파일을 버튼에서 바로 열거나 저장합니다.
- **보관함 앨범** — 예전에는 서버 SQLite(`newspaper.db`)와 `photos/` 폴더에 사진을 남겼지만,
  정적 호스팅에는 서버가 없으므로 브라우저 **IndexedDB**(`ian-onepage-news-album` → `photos`)에만 저장합니다.
  사진은 **그 기기의 그 브라우저에만** 남고, 다른 기기·다른 사람과 공유되지 않습니다.
  (브라우저 데이터를 지우거나 시크릿 창을 닫으면 사진도 사라집니다.)

## 새 호수 추가하기

1. 새 호수의 `issues/<호수ID>.json`을 만듭니다. 모양은 기존 파일과 같습니다:
   ```json
   { "issue": { "id": "NO16_2027-01-04", "no": 16, "date": "2027-01-04", ... },
     "pages": { "html": "...", "css": "..." } }
   ```
   원본 미니앱의 `issues/<호수ID>.bundle.js`가 있다면 그 안의 `issue`·`pages`를 꺼내 쓰면 됩니다.
2. 같은 이름의 인쇄용 PDF를 `pdfs/<호수ID>.pdf`로 넣습니다.
3. `python3 tools/update_catalog.py`를 실행해 `catalog.json`을 다시 만듭니다.
4. 커밋·푸시하면 1~2분 안에 GitHub Pages에 반영됩니다.

## 개인정보 메모

- 서버 DB(`newspaper.db`), 업로드 사진 폴더(`photos/`), 연락처·주소 등은 저장소에 들어 있지 않습니다.
- 지면에 쓰인 그림과 글만 담겨 있고, 신문 내용에 전화번호·이메일·주소 같은 개인정보는 없습니다.
