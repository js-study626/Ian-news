# 이안이의 하루한장 신문 — 새 호수 제작·발행 가이드 (`news-generate.md`)

> 이 문서 하나만 읽고도 **새 호수(NO.16~)를 만들고, 인쇄용 PDF를 만들고, GitHub Pages에 배포**할 수 있게 정리한 실전 지침서예요.
> 모든 규칙은 실제로 발행된 NO.1~NO.15의 지면·파일 구조를 그대로 따랐습니다.

- 저장소: `https://github.com/js-study626/Ian-news`
- 배포 주소: `https://js-study626.github.io/Ian-news/`
- 이 문서의 위치: 저장소 안 `news-generate.md`

---

## 0. 한눈에 보는 작업 순서

1. **최신 호 확인** — `catalog.json`의 `latest_issue`를 읽고, 그 호의 `issues/<latest_issue>.json`을 연다.
2. **이번 주 7일치 설계** — 다음 주 월요일~일요일의 날짜·요일·카테고리·2면 활동 2개를 표로 정한다.
3. **기사·활동 내용 작성** — 호별로 기사(본문 450~600자), 오늘의 단어, 숫자 3개, 미션 2개, 상식 2개, 퀴즈, 생각 톡, 한자 코너, 직전 호 정답 줄을 쓴다. **정치·사회·세계·과학·경제 소식은 최신 웹 검색으로 사실을 확인한다.**
4. **이미지 준비** — 대표 사진(`no<N>_hero.jpg`), 영상 QR(`qr_no<N>_<날짜>.png`), 한자 그림(`hanja_no<N>_<영문>.jpg`), (수·일) 숨은 그림(`hidden_no<N>_<영문>.jpg`).
5. **호수 JSON 작성** — `issues/NO<N>_<YYYY-MM-DD>.json`을 만든다. `pages.css`는 **직전 호의 것을 글자 하나 바꾸지 않고 그대로 복사**한다.
6. **인쇄용 PDF 생성** — A4 세로 2쪽(`pdfs/NO<N>_<YYYY-MM-DD>.pdf`), 넘침(overflow) 0을 확인한다.
7. **이미지·PDF·JSON을 저장소 루트/폴더에 배치** — 파일 이름 규칙 준수.
8. **`python3 tools/update_catalog.py` 실행** — `catalog.json`을 다시 만든다. 지난 호수는 그대로 남고 `latest_issue`만 새 호로 바뀐다.
9. **검증** — JSON 파싱, 이미지 참조, PDF 2쪽·`%PDF-`, 넘침 0, 지난 호 삭제·변경 없음, `catalog.json` 누적 확인.
10. **커밋·푸시** — `main`과 `gh-pages` 두 브랜치 모두 푸시 → 1~2분 뒤 배포 주소에서 확인.
11. **발행 전 체크리스트(10장)** 통과 확인.

---

## 1. 신문의 정체성 · 독자 · 핵심 원칙

### 독자와 정체성
- **「이안이의 하루한장 신문」** — 8세(초1, 2027년 예비 초2) 어린이 **이안**이 **혼자 읽고 혼자 푸는** 주간 키즈신문.
- 제호(마스트헤드): `이안이의 하루한장 신문` (고정)
- 슬로건: `세상 이야기가 궁금한 포켓몬 트레이너들의 신문` (고정)
- 2면 라틴 표기: `Ian’s Daily Times |||` (고정)
- 마스코트: 포켓몬(피카츄·꼬부기·이상해씨·토게피) 이미지를 그대로 재사용한다.

### 발행 주기
- **매주 일요일 오전 9시**에 **다음 주 월요일~일요일 7일치**(`NO.N` ~ `NO.N+6`)를 한꺼번에 만든다.
- 예: NO.15(2027-01-03, 일) 다음 주는 **NO.16~NO.22 = 2027-01-04(월)~2027-01-10(일)**.
- 날짜는 빠짐없이 연속이어야 하고, 요일은 실제 요일과 맞아야 한다.

### 문체·집필 원칙 (꼭 지킬 것)
| 항목 | 규칙 |
| --- | --- |
| 자립 독서 문체 | `부모님과 함께 읽어 보세요`, `함께 읽기` 같은 문구는 **절대 금지**. 1면 하단 미션 제목은 **`혼자 해보자`**. 2면 문구도 `혼자서 끝까지 해 보세요`처럼 혼자 해내는 말로. |
| 말투 | 초2가 술술 읽는 쉬운 말, 다정한 해요체(`~이에요`, `~해요`, `~랍니다`). 한 문장은 길지 않게. 어려운 한자어는 괄호로 풀어 준다. |
| 본문 길이 | 1면 본문(`<div class="np-cols">` 안 `<p>`들의 합)이 **공백 포함 450~600자**(HTML 태그 제외). 리드(`np-lead`)는 별도. |
| 핵심 단어 | 본문의 꼭 알아야 할 낱말은 `<b>낱말</b>`로 굵게. 한 문단에 1~3개 정도. |
| 영문 약자·외래어 | 처음 나올 때 한글 발음을 괄호로 병기 — `NASA(나사)`, `AI(에이아이)`, `WHO(세계보건기구)`, `GDP(국내총생산)` 처럼. |
| 사실 확인 | **정치·사회·세계·역사·과학·경제·사건 소식은 최신 웹 검색으로 날짜·수치·기관명·인용을 확인한 뒤** 쓴다. 확인되지 않거나 애매하면 쓰지 말고, 확실한 다른 주제로 바꾼다. |
| 추측 금지 | 확인되지 않은 내용을 단정하지 않는다. 숫자는 출처가 있는 것만. |
| 개인정보 금지 | 전화번호·집 주소·학교명·학원명·부모님 실명·직장·이메일·계정 등 **개인정보는 지면 어디에도 쓰지 않는다.** 가족은 지면에서 `엄마`, `아빠`, `친구`로만 부른다. (신문 제목과 생각 톡의 `이안이는…`처럼 아이 이름만 예외) |
| 이미지 속 글자 금지 | 숨은 그림·한자 그림 등 생성 이미지 안에는 글자·숫자·간판·워터마크·로고를 넣지 않는다. |
| 출처 표기 | 대표 사진은 `figcaption`에 사진가/출처/라이선스, 영상은 채널·길이를 카드에 적는다. |
| 지면 언어 | 한국어. 영상 카드·상단 라틴 표기 외에 영어 문장 금지. |

### 개인정보·안전 체크
- 아이가 읽는 신문이다. 폭력·사고 소식은 **왜 일어났고 무엇을 지키면 되는지** 중심으로, 무섭게 쓰지 않는다.
- 정치·사회 기사는 특정 편을 들지 않고 "무슨 일이 있었나 → 왜 중요한가 → 우리는 무엇을 배울까" 순서.

---

## 2. 요일별 카테고리 · 2면 활동 배정

| 요일 | 카테고리 (`category`) | 2면 활동 ① | 2면 활동 ② |
| --- | --- | --- | --- |
| 월 | `정치·사회` | OX 퀴즈 | 가로세로 낱말퍼즐 |
| 화 | `경제·생활 상식` | 선잇기 | 미니 스도쿠(4×4) |
| 수 | `과학·기술·우주` | 숨은 그림 찾기 | OX 퀴즈 |
| 목 | `생물·자연·환경` | 숨은 낱말 찾기 | 선잇기 |
| 금 | `세계·문화·역사` | 가로세로 낱말퍼즐 | 사실 vs 의견 고르기 |
| 토 | `속담·어휘·한자` | 선잇기 | 숨은 낱말 찾기 |
| 일 | `시즌·호기심 특집` | 미니 스도쿠(4×4) | 숨은 그림 찾기 |

- **모든 호 공통**으로 2면 마지막 활동 뒤에 **`엄마·아빠·친구의 생각 톡`**과 **`그림으로 보는 한자 탄생`**이 들어간다.
- 7일치가 한 주에 딱 한 번씩 돌아가는 구조다(위 표 그대로). 요일과 활동이 어긋나면 안 된다.
- 카테고리 글자는 표와 똑같이 쓴다(`정치·사회`처럼 가운뎃점 `·`).

### 호수 번호·ID 규칙
- `id` = `NO<N>_<YYYY-MM-DD>` — 예: `NO16_2027-01-04`, `NO22_2027-01-10` (대문자 `NO`, 날짜는 월·일 두 자리)
- `no` = 정수(16, 17, …)
- `id`는 **파일 이름과 100% 같아야 한다**: `issues/<id>.json`, `pdfs/<id>.pdf`
- 날짜 표기:
  - `date`: `2027-01-04`
  - `date_label`: `2027년 1월 4일 월요일`
  - `short_label`: `1월 4일 (월)`

---

## 3. 1면 구성 규칙

1면은 아래 순서로 블록이 쌓인다(클래스 이름을 그대로 유지).

1. **상단 띠** — 왼쪽 `NO.<번호> · <카테고리>`, 오른쪽 `<날짜> <요일>요일`
2. **머스터드 옐로우 배너** — 피카츄 로고 + 제호 `이안이의 하루한장 신문` + 슬로건 + 몬스터볼 SVG
3. **대표 사진 + 검정 리본 헤드라인** — `no<N>_hero.jpg`, 리본 안에 작은 킥커 1줄 + **큰 헤드라인 2줄**(`ribbon_line1`, `ribbon_line2`). 사진 위 오른쪽에 출처(`figcaption`).
4. **오늘의 단어** — 초록 배지 `똑똑해지는 시간 / 오늘의 단어`, 낱말 + 한자(있으면), 물결선, 쉬운 뜻 1줄, 예문 1문장(예문 속 낱말은 `<b>`), 그 아래 **영상 QR 카드**(`.np-video`, 가능하면 모든 호에).
5. **본문** — 리드 1문단(`np-lead`) + 2단 본문 3~4문단(`np-cols`). 본문 `<p>`들 글자 수 합이 **450~600자**(리드 제외).
6. **숫자로 보는 오늘** — 기사 속 숫자 3개(`np-stats` 각 `<b>값</b><span>설명</span>`).
7. **하단 두 칸** — 왼쪽 `혼자 해보자` 미션 2개(`np-mission`), 오른쪽 `알고 있나요? 미니 상식` 2개(`np-fact`).
8. **맨 아래 정답 줄** — `np-minibar`에 **직전 호 2면 퀴즈 정답** 1줄 + 오른쪽 `1면`.

### 헤드라인·오늘의 단어 작성 팁
- `ribbon_line1` + `ribbon_line2`는 검정 리본에서 30px 굵은 글씨 2줄로 들어간다. **각 줄 14~18자 안팎**으로 짧게. 두 줄을 합치면 `catalog.json`의 `headline`이 된다.
- `ribbon_kicker`는 12자 안팎의 부제(예: `2027년, 60년 만에 돌아온 붉은 양의 해`).
- 오늘의 단어는 기사에 꼭 나오는 낱말 1개. `한자` 칸에는 한자 표기(예: `丁未年`), 한자가 없으면 빈 문자열.
- 예문은 아이가 쓸 법한 짧은 문장, 낱말 부분을 `<b>`로.

### 직전 호 정답 줄 (`np-minibar`) — 다음 호 1면 최하단
- 형식: `<직전 호 날짜 M월 D일> …정답 ▶ <활동1 정답> / <활동2 정답>`
- 날짜는 **직전 호의 `date`**를 `M월 D일`로. (예: NO.15 1면에는 `1월 2일 정답 ▶ …`)
- **직전 호에 실제로 낸 활동 두 개의 정답이 모두 들어가야 한다.** 활동 종류별 표기:

| 활동 | 정답 표기 예 |
| --- | --- |
| OX | `OX: O·X·O·O·X·O` (1~6번 순서) |
| 선잇기 | `선잇기: 왼쪽-오른쪽, 왼쪽-오른쪽, …` (4쌍 모두) |
| 숨은 낱말 | `숨은 낱말: 순록·뿔·자외선·지의류·발굽·겨울` (찾을 낱말 6개) |
| 가로세로 퍼즐 | `낱말퍼즐: 가로 스페인·사과·일본, 세로 인사·과일` |
| 미니 스도쿠 | `스도쿠: 3214·1432·2341·4123` (위 4줄을 이어 쓴 16자리) |
| 숨은 그림 | `숨은 그림: 물건-위치, 물건-위치, …` (6개 모두) |
| 사실/의견 | `사실·의견: O·△·O·△` |

- 최신 호(NO.15)의 정답 줄 예:
  `1월 2일 정답 ▶ 선잇기: 시작이 반이다-일단 시작하면 절반, 작심삼일-사흘을 가지 못해요, 세 살 버릇 여든까지 간다-버릇은 오래 남아요, 티끌 모아 태산-작은 것도 모으면 큰 것 / 숨은 낱말: 속담·작심삼일·티끌·태산·버릇·걸음`

---

## 4. 2면 구성 규칙

### 2면 전체 틀
- 머리: `NO.<번호> · <카테고리> · <날짜> <요일>요일` + `Ian’s Daily Times |||` + 골드 이중선
- 제목: `생각이 쑥쑥!` / 오른쪽 부제 `1면 기사를 떠올리며 혼자서 끝까지 해 보세요.`
  - **NO.9부터 규칙**: 「생각이 쑥쑥」 아래 `~활동지` 같은 두 번째 제목 줄(`p2_title2`)을 **넣지 않는다.** 그만큼 한자 코너를 크게 보여 준다. → 2면 섹션에 **`np-p2-new` 클래스를 반드시 붙인다.**
- 순서: **활동 상자 ① → 활동 상자 ② → `엄마·아빠·친구의 생각 톡` → `그림으로 보는 한자 탄생` → `np-p2foot`**
- 2면 섹션 클래스는 조건에 따라 조합한다:
  - 기본: `class="np paper np-p2-new"` (NO.9 이상)
  - 한자 코너가 있으면(모든 호에 넣는다): `np-p2-hanja` 추가
  - 숨은 그림 찾기가 있으면(수·일): `np-p2-hp` 추가 → 예: `class="np paper np-p2-hp np-p2-hanja np-p2-new"` (NO.15)
  - 활동 상자 ① 왼쪽 위 모서리 마스코트는 `pk_pikachu.png`, ②는 `pk_bulb.png`, 생각 톡은 `pk_togepi.png`(클래스 `np-pk-corner np-pk-corner-sm`).
- 푸터(`np-p2foot`): `정답은 다음 호에 공개돼요 · 끝까지 풀었으면 스스로에게 별 ★ 세 개!` + `2면`

### 활동 종류별 규칙 (요일 로테이션용 7가지)

| 활동 (`np-act-…`) | 규칙 |
| --- | --- |
| **OX 퀴즈** `ox` | 6문항. 기사에서 답을 찾을 수 있는 명확한 문장, 정답은 O 또는 X. 정답 순서를 정답 줄에 기록. |
| **선잇기** `match` | 왼쪽 4개 · 오른쪽 4개를 선으로 잇기. **왼쪽 칸은 기사의 낱말/상황, 오른쪽 칸은 짝이 되는 설명**. 4쌍 모두 서로 다르고 헷갈리지 않게. 오른쪽은 순서를 섞는다(정답 순서 0·1·2·3의 순열). |
| **미니 스도쿠(4×4)** `sudoku` | 가로줄·세로줄·2×2 상자에 1~4를 한 번씩. **빈칸은 8개**, 주어진 숫자는 정답과 같고 서로 겹치지 않게. **정답이 딱 1개(유일해)인지 반드시 검증**한다(부록 A-1 스크립트). |
| **숨은 낱말 찾기** `wordsearch` | 10×10 글자 격자. 찾을 낱말 **6개**, **가로·세로로만**(대각선·거꾸로 없음) 배치. 격자는 HTML 표에 글자로 직접 박혀 있어야 한다. 뜻풀이 3개 + 보너스 1문장. |
| **가로세로 낱말퍼즐** `crossword` | 낱말 **4~6개**, 모든 낱말이 2칸 이상, **모든 낱말이 최소 한 글자 이상 교차**하고 전체 칸이 하나로 연결. 칸마다 좌상단 번호는 가로·세로 시작 칸 기준으로 1부터 순서대로(가로 읽기 순). **가로/세로 힌트 번호와 실제 칸 번호가 100% 일치**해야 하고, 힌트를 보고 답을 맞혔을 때 교차 글자가 서로 맞아야 한다. 표 너비(최대 가로 칸 수)에 따라 `--cw`를 정한다: 4칸 이하 `54px`, 5칸 `46px`, 6칸 `44px`, 7칸 이상 `42px`. |
| **숨은 그림 찾기** `hiddenpic` | 동화풍 컬러 손그림 일러스트를 생성해 `<img class="np-scene">`로 넣는다(5장의 프롬프트·검수 규칙). **주제와 어울리지 않는 엉뚱한 물건 6개**를 찾는다. 체크리스트의 6개 이름은 **실제 그림에 보이는 물건과 정확히 같아야** 한다(눈으로 검수 후 목록 확정). 제목은 `…와 어울리지 않는 <em>엉뚱한 물건 6가지</em> 찾아 보세요!` 꼴. |
| **사실 vs 의견 고르기** `factopinion` | 4문항. 기사에서 확인할 수 있는 사실은 O, 사람마다 다르게 생각할 수 있는 의견은 △. 정답은 `O` 또는 `△`. |

### `엄마·아빠·친구의 생각 톡` (모든 호 공통)
- 제목: `엄마·아빠·친구의 생각 톡`
- 구성: **질문 1개**(`np-thinkq`, 기사와 이어지는 열린 질문) + **엄마·아빠·친구(또래) 세 사람의 서로 다른 짧은 말풍선 의견 3개** + 맨 아래 선택형 한 줄.
- **긴 백지 글쓰기 금지.** 아이가 아직 자기 생각을 길게 쓰기 어려워하므로, 세 사람의 말을 먼저 읽고 고르게 한다.
- 맨 아래 줄은 항상 같다: `이안이는 누구 생각에 더 가까워?` + `( 엄마 / 아빠 / 친구 / 내 생각은 <i></i> )`
- 세 의견은 **서로 다른 관점·다른 문장**이어야 한다(같은 말 반복 금지). 각 1~2문장, 초2가 읽을 수 있는 말로.
- 말풍선은 엄마→`np-b-mom`, 아빠→`np-b-dad`, 친구→`np-b-friend` 순서 고정.

### `그림으로 보는 한자 탄생` (모든 호 공통)
- 그 호의 `오늘의 단어`나 활동에 나오는 한자 중 **아이가 이해하기 좋은 상형·회의문자 1~2자**를 고른다.
- 구성(항목마다): **동화풍 그림**(`hanja_no<N>_<영문>.jpg`) → **큰 한자 글씨 + 음·뜻**(`음 뜻`, 예: `羊 / 양 양`) → **한 줄 이야기**(그 글자가 왜 이런 모양이 됐는지, 20자 이상). 글씨(한자)는 이미지가 아니라 HTML 글자로 크게 보여 준다.
- 2자일 때만 바깥 `<div class="np-hanja np-hanja-two">`, 1자일 때는 `<div class="np-hanja">`.
- NO.9~ 규칙: 부제 없이 확대된 크기(`np-p2-new` CSS)를 쓴다. 추가 스타일을 만들지 않는다.

---

## 5. 시각 디자인 · 이미지 규칙

### 테마(고정 — 바꾸지 않는다)
| 요소 | 값 |
| --- | --- |
| 머스터드 옐로우(배너·포인트) | `#F4B700` (진한 골드 `#B98A00`) |
| 검정 리본(헤드라인) | `#111111` 바탕 + 흰 글씨 / 킥커 `#FFD75E` |
| 초록(`오늘의 단어` 배지·강조) | `#23864B` |
| 빨강(강조) | `#D93A2B` |
| 본문 배경 | 흰색 `#FFFFFF` (인쇄 가독성) |
| 본문 글꼴 | Jua / Black Han Sans / Nanum Gothic(Pretendard 자리) / Nanum Pen Script(예문) / Nanum Myeongjo(한자) |

- 2면은 이중 골드선 + **점선 둥근 활동 박스**.
- **마스코트 파일은 이미 저장소에 있다. 새로 만들지 말고 그 이름 그대로 재사용**: `pk_pikachu.png`, `pk_squirtle.png`, `pk_bulb.png`, `pk_togepi.png` (그 밖에 `pk_pichu.png`도 있음).
- **CSS는 직전 호 `pages.css`를 그대로 복사**한다. NO.2~NO.15는 모두 같은 CSS(27,901자)라 이렇게 하면 디자인이 100% 같아진다. 새 클래스·인라인 style·글꼴 추가 금지. 내용이 안 맞으면 **CSS가 아니라 글/그림 크기를 줄인다.**

### 새로 만드는 파일 (호당 필요한 것)

| 파일 이름 | 언제 | 규격 | 쓰임 |
| --- | --- | --- | --- |
| `no<N>_hero.jpg` | 모든 호 | 가로 1000~1400px, 가로:세로 ≈ 16:10, JPG 품질 80~85% | 1면 대표 사진 |
| `qr_no<N>_<YYYY-MM-DD>.png` | 영상이 있으면(가능하면 모든 호) | 656×656px(21mm 인쇄용), 검정 `#17150F`/흰 바탕 | 1면 영상 QR |
| `hanja_no<N>_<영문소문자>.jpg` | 모든 호 (1~2자) | 256×256px 정사각형(512도 가능), JPG | 2면 한자 탄생 그림 |
| `hidden_no<N>_<영문소문자>.jpg` | **수·일요일만** | 860×538px 또는 1152×720px, 가로 ≈16:10, JPG | 2면 숨은 그림 |

> 파일 이름은 **전부 소문자 `no<N>`** 형식이다(`no16_hero.jpg`, `hanja_no16_yang.jpg`, `hidden_no16_sheep.jpg`). 파일은 저장소 **루트**에 둔다.

### 대표 사진 (`no<N>_hero.jpg`) — 무료 라이선스 실사 또는 깔끔한 일러스트
- 실사는 **Wikimedia Commons 등 무료 라이선스**(CC BY / CC BY-SA / 퍼블릭 도메인)에서 고르고, 라이선스와 사진가를 확인해 `figcaption`에 `사진 <사진가> / Wikimedia Commons, CC BY-SA 3.0`처럼 적는다. 출처를 모르는 웹 사진은 쓰지 않는다.
- 기사와 직접 관련 있는 장면이어야 하고, 8세가 보기에 안전하고 밝은 사진.
- 마땅한 무료 사진이 없으면 주제에 맞는 **깔끔한 동화풍 일러스트**를 생성해 쓴다(이미지 안에 글자 금지). 이때도 `figcaption`에는 출처 대신 그림 표기(예: `그림: 이 신문을 위해 새로 그림`).
- 생성 프롬프트 예:
  > 밝고 따뜻한 색감의 어린이 잡지 표지용 일러스트. [기사 주제를 한 문장으로]. 단순하고 명확한 구도, 부드러운 수채화·색연필 질감, 초등 저학년이 좋아하는 친근한 그림체. 이미지 안에 글자·숫자·기호·테두리·워터마크 없음. 가로형(16:10).

### 숨은 그림 찾기 (`hidden_<…>.jpg`) — 수·일요일
- **단순 도형(SVG)·도표 금지.** 반드시 **밝고 아기자기한 동화풍 컬러 손그림 일러스트**로 만든다.
- 컨셉: **"○○와 어울리지 않는 엉뚱한 물건 6가지 찾기"** — 장면과 전혀 어울리지 않는 물건(예: 우주 발사장에 수박·고무 오리·기타·주전자)을 6개 숨긴다. 물건은 아이가 한눈에 알아볼 수 있게 **충분히 크고 선명하게**, 다른 사물에 살짝 가리거나 섞여 재미있게.
- 프롬프트 템플릿:
  > 동화책에 실릴 밝고 아기자기한 색연필·수채화풍의 컬러 손그림. [장면: 예 "눈 내린 한국 시골의 양 마을, 양 떼와 눈사람, 아이들이 노는 모습"]. 깔끔한 검은 펜 외곽선, 따뜻하고 부드러운 색감, 화면 가득 사물이 풍성한 구성. 이 장면에 전혀 어울리지 않는 물건들 — [물건1], [물건2], [물건3], [물건4], [물건5], [물건6] — 을 각각 정확히 1개씩, 사물들 사이에 자연스럽게 숨겨 재미있게 그림. 각 물건은 선명하게 알아볼 수 있는 크기. 이미지 안에 글자·숫자·간판·워터마크·로고 절대 없음. 가로형(16:10).
- **생성 후 반드시 이미지를 눈으로 직접 검수한다.**
  - 물건 6개가 모두 **정확히 1개씩** 보이는가?
  - 빠진 물건이 있으면 다시 생성/편집하거나, 그림에 실제로 보이는 물건 목록으로 체크리스트와 정답을 **일치**시킨다.
  - 체크리스트의 6개 이름은 8세가 아는 쉬운 말로(예: `노란 우비`, `고무 오리`).
  - 정답 줄에 들어갈 `물건-위치` 메모를 이미지를 보며 적어 둔다.
- NO.15 예시: 장면 "눈 내린 양 마을", 찾을 것 `튜브, 아이스크림, 농구공, 알람시계, 피자 조각, 선풍기`.

### 한자 그림 어원 (`hanja_no<N>_<char>.jpg`) — 모든 호
- 한자 1~2자마다 지면 왼쪽에 들어가는 **정사각형 동화풍 그림**. 그 글자가 사물·모습에서 어떻게 생겼는지 그림으로 보여 준다(예: 羊 → 뿔 난 양의 얼굴, 未 → 가지가 무성한 나무).
- 프롬프트 템플릿:
  > 어린이 한자 학습지에 실릴 작은 동화풍 그림(정사각형). 한자 '[글자]'(뜻: [뜻])가 만들어진 옛 모습을 아이가 그림만 봐도 알 수 있게: [예: 뿔이 삐죽 솟은 양의 얼굴을 정면에서 본 모습]. 밝은 수채·색연필 느낌, 깔끔한 검은 펜 외곽선, 단순하고 명확한 구도, 파스텔 빛깔. **이미지 안에 글자·한자·숫자·워터마크 없음.** 정사각형.
- 이미지 안에 한자를 그려 넣지 않는다. 글자는 지면 HTML(`np-hanja-glyph`)이 크게 보여 준다.
- 이야기(`story`)는 20자 이상의 쉬운 한두 문장: “무엇을 본떴는지 → 그래서 무슨 뜻인지”.

### 영상 QR (`qr_no<N>_<YYYY-MM-DD>.png`) — 가능하면 모든 호
- 목표: 그날 기사와 관련된 **검증된 교육 영상** 하나. EBS 키즈/지식채널e, NASA, 국립기관·박물관 공식 채널, 어린이 교육 공식 채널 등 믿을 수 있는 출처.
- 순서:
  1. 기사 주제로 후보 영상을 찾는다(최신·공식 채널·어린이에게 적합·한국어 설명 우선).
  2. **실제로 열리는지 확인한다**:
     - `https://www.youtube.com/oembed?url=<영상URL>&format=json` → HTTP 200이면 제목·채널이 돌아온다.
     - `https://www.youtube.com/embed/<영상ID>` → HTTP 200.
     - 제목·채널·길이(분:초)를 카드 문구에 적는다.
  3. URL을 담은 QR PNG를 만든다(부록 A-3). **QR 크기는 인쇄에서 21mm**(CSS `.np-qr`), 656×656px.
  4. 1면 `오늘의 단어` 아래 `<a class="np-video" href="<URL>">` 카드에 넣는다.
- 검증된 영상이 없으면 QR 카드를 **빼고** `<aside class="np-word">`에서 `has-video` 클래스도 뺀다(없는 영상을 지어 넣지 않는다).
- 카드 문구: 킥커 `📺 영상으로 더 보기`, 굵은 제목(짧게), 출처 `채널명 · 분:초`, 작은 안내 `카메라로 찍어 보세요`.

### 이미지 용량 팁 (지난 호수 오래 보관)
- GitHub 저장소는 작을수록 좋다(권장 1GB 미만, 파일 하나 100MB 미만). **큰 원본 PNG를 그대로 올리지 않는다.**
- JPG 품질 80~85%, hero는 폭 1000~1400px, 숨은 그림은 860~1150px, 한자 그림은 256px면 충분하다.
- 이미지를 두 폴더에 중복 저장하지 않는다(웹에서 쓰는 루트 파일 하나만).
- PDF 1개가 1.5~2MB 안팎이 되게 한다. 호당 전체(JSON+PDF+이미지) **3MB 안팎**을 목표로.

---

## 6. 저장소 구조와 JSON · HTML 스키마

### 저장소 구조 (지금 저장소에 실제로 있는 것)
```
Ian-news/
├── index.html               # 웹 화면 (오늘의 신문/보관함 탭, catalog.json · issues/*.json을 읽음)
├── catalog.json             # 발행 호수 목록 (tools/update_catalog.py가 자동 생성)
├── .nojekyll
├── README.md
├── news-generate.md         # 이 문서
├── tools/
│   └── update_catalog.py    # issues/*.json 전체를 읽어 catalog.json 갱신
├── issues/
│   ├── NO1_2026-12-17.json
│   ├── …
│   └── NO15_2027-01-03.json
├── pdfs/
│   ├── NO1_2026-12-17.pdf
│   ├── …
│   └── NO15_2027-01-03.pdf
├── no1_hero.jpg … no15_hero.jpg
├── hanja_no2_gong.jpg … hanja_no15_yang.jpg
├── hidden_no4_space.jpg, hidden_no8_newyear.jpg, hidden_no11_spacecraft.jpg, hidden_no15_sheep.jpg
├── qr_no1_2026-12-17.png … qr_no15_2027-01-03.png
└── pk_pikachu.png, pk_squirtle.png, pk_bulb.png, pk_togepi.png, pk_pichu.png
```

- 웹 화면(`index.html`)은 `catalog.json`을 읽어 **`발행 호수` 칩 목록(지난 뉴스 보관)**을 만들고, 호를 누르면 `issues/<id>.json`을 불러 HTML·CSS를 화면에 넣고 `pdfs/<id>.pdf` 링크를 보여 준다. 발행 호수는 **월~일 주차별로 묶어 기본엔 최신 주차 칩만** 보여 주고, 다른 주차는 주차 선택 드롭다운(‹ ›)에서 고른다.
- `보관함` 탭은 아이가 푼 종이를 사진으로 찍어 브라우저에 모으는 앨범이다(지난 호수 보관과는 별개). **지난 뉴스는 `발행 호수` 목록과 `issues/`·`pdfs/` 파일이 보관하는 것**이다.
- 별도의 `archive/` 폴더 같은 기능은 없다. 새 호수는 같은 `issues/`·`pdfs/` 폴더에 **쌓기만** 한다.

### `issues/<id>.json` 구조
파일 하나에 호수 하나. 최상위 키는 `issue`와 `pages` 두 개뿐이다.

```json
{
  "issue": {
    "id": "NO16_2027-01-04",
    "no": 16,
    "date": "2027-01-04",
    "date_label": "2027년 1월 4일 월요일",
    "short_label": "1월 4일 (월)",
    "category": "정치·사회",
    "masthead": "이안이의 하루한장 신문",
    "ribbon_line1": "헤드라인 첫째 줄,",
    "ribbon_line2": "헤드라인 둘째 줄",
    "page_count": 2,
    "pdf": "NO16_2027-01-04.pdf",
    "video_qr": {
      "url": "https://www.youtube.com/watch?v=영상ID",
      "title": "영상 제목",
      "image": "qr_no16_2027-01-04.png"
    }
  },
  "pages": {
    "css": "/* 직전 호 pages.css를 글자 그대로 복사 */",
    "html": "<section class=\"np paper\" id=\"np-p1\">…</section>\n<section class=\"np paper np-p2-hanja np-p2-new\" id=\"np-p2\">…</section>"
  }
}
```

| `issue` 필드 | 필수 | 설명 · 예 |
| --- | --- | --- |
| `id` | ✔ | `NO<번호>_<날짜>`. **파일 이름(`issues/<id>.json`, `pdfs/<id>.pdf`)과 정확히 같아야 한다.** |
| `no` | ✔ | 정수 번호 (15 → 16 …) |
| `date` | ✔ | `YYYY-MM-DD` |
| `date_label` | ✔ | `2027년 1월 4일 월요일` |
| `short_label` | ✔ | `1월 4일 (월)` — 웹의 호수 칩에 표시 |
| `category` | ✔ | 2장의 요일별 카테고리와 똑같이 |
| `masthead` | ✔ | `이안이의 하루한장 신문` 고정 |
| `ribbon_line1` / `ribbon_line2` | ✔ | 1면 리본 헤드라인 두 줄. `catalog.json`의 `headline`은 둘을 공백으로 이은 것 |
| `page_count` | ✔ | `2` |
| `pdf` | ✔ | `<id>.pdf` (파일 이름만, 경로 없음) |
| `video_qr` | 선택 | 영상 QR 카드를 넣었을 때만. `url`, `title`(영상 제목), `image`(QR 파일 이름). 없으면 키를 넣지 않는다 |

| `pages` 필드 | 설명 |
| --- | --- |
| `css` | 지면 스타일 문자열. **직전 호 `issues/<latest_issue>.json`의 `pages.css`를 글자 하나 바꾸지 않고 그대로** 복사한다. |
| `html` | 1면 `<section … id="np-p1">` + 줄바꿈 + 2면 `<section … id="np-p2">` 두 조각을 이은 문자열. `<html>`·`<head>`·`<body>`·`<script>`·`<style>`을 넣지 않는다. |

### 상대경로 규칙 (중요)
- `pages.html` 안의 이미지 `src`는 **파일 이름만** 쓴다: `src="no16_hero.jpg"`, `src="hanja_no16_xin.jpg"`, `src="qr_no16_2027-01-04.png"`, `src="pk_pikachu.png"`.
- `./`, `/`, `../`, `images/`, `https://js-study626.github.io/Ian-news/...` 같은 경로를 **붙이지 않는다**. (웹 화면이 `index.html` 안에 HTML을 그대로 넣기 때문에 저장소 루트 기준 상대경로로 열린다.)
- 이미지가 아닌 외부 링크는 `np-video`의 `href`(유튜브 영상 URL) 하나뿐이다.
- 파일은 모두 대소문자를 정확히 맞춘다(리눅스 서버는 대소문자를 구분).

### 1면 HTML 템플릿 (자리만 바꿔 쓴다)
```html
<section class="np paper" id="np-p1">
  <div class="np-strip">
    <span class="np-kicker">NO.16 · 정치·사회</span>
    <span class="np-issue-date">2027년 1월 4일 월요일</span>
  </div>

  <header class="np-banner">
    <span class="np-logo"><img src="pk_pikachu.png" alt=""></span>
    <div class="np-mast">
      <h1>이안이의 하루한장 신문</h1>
      <p>세상 이야기가 궁금한 포켓몬 트레이너들의 신문</p>
    </div>
    <svg class="np-ball" width="26" height="26" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="17" fill="#FFFFFF" stroke="#1E1E1E" stroke-width="2.6"/><path d="M3 20a17 17 0 0 1 34 0z" fill="#D93A2B" stroke="#1E1E1E" stroke-width="2.6" stroke-linejoin="round"/><line x1="3.4" y1="20" x2="36.6" y2="20" stroke="#1E1E1E" stroke-width="2.6"/><circle cx="20" cy="20" r="5.6" fill="#FFFFFF" stroke="#1E1E1E" stroke-width="2.6"/></svg>
  </header>

  <div class="np-top">
    <figure class="np-hero">
      <img src="no16_hero.jpg" alt="대표 사진 설명">
      <div class="np-ribbon">
        <span class="np-ribbon-kicker">리본 위 작은 부제</span>
        <h2>헤드라인 첫째 줄,<br>헤드라인 둘째 줄</h2>
      </div>
      <figcaption>사진 사진가이름 / Wikimedia Commons, CC BY-SA 4.0</figcaption>
    </figure>

    <aside class="np-word has-video">
      <div class="np-wordtop">
        <span class="np-wordpk"><img src="pk_pikachu.png" alt=""></span>
        <div class="np-badge"><span>똑똑해지는 시간</span><strong>오늘의 단어</strong></div>
      </div>
      <div class="np-wordhead"><span class="np-wordtxt">오늘의 낱말</span><span class="np-hanja">漢字</span></div>
      <svg class="np-wavy" viewBox="0 0 240 12" preserveAspectRatio="none" aria-hidden="true">
  <path d="M0 6 Q 10 0 20 6 T 40 6 T 60 6 T 80 6 T 100 6 T 120 6 T 140 6 T 160 6 T 180 6 T 200 6 T 220 6 T 240 6"
        fill="none" stroke="#23864B" stroke-width="2.4" stroke-linecap="round"/></svg>
      <p class="np-meaning">낱말의 쉬운 뜻 한 줄</p>
      <p class="np-example">“예문 안에 <b>오늘의 낱말</b>이 들어가요.”</p>
      <a class="np-video" href="https://www.youtube.com/watch?v=영상ID" target="_blank" rel="noopener">
        <img class="np-qr" src="qr_no16_2027-01-04.png" alt="영상으로 더 보기 QR코드">
        <span class="np-video-txt">
          <span class="np-video-kicker">📺 영상으로 더 보기</span>
          <strong>영상 짧은 제목</strong>
          <span class="np-video-src">채널명 · 3분 20초</span>
          <span class="np-video-note">카메라로 찍어 보세요</span>
        </span>
      </a>
    </aside>
  </div>

  <div class="np-body">
    <div class="np-lead">리드 문장 (기사 핵심을 한두 문장으로).</div>
    <div class="np-cols">
<p>본문 문단 1 … <b>핵심 낱말</b> …</p>
<p>본문 문단 2 …</p>
<p>본문 문단 3 …</p>
<p>본문 문단 4 …</p>
    </div>
  </div>

  <div class="np-stats"><div class="np-stat"><b>숫자1</b><span>설명</span></div><div class="np-stat"><b>숫자2</b><span>설명</span></div><div class="np-stat"><b>숫자3</b><span>설명</span></div></div>

  <div class="np-rule"></div>

  <div class="np-bottom">
    <div class="np-mission">
      <h3><img class="np-pk-sm" src="pk_squirtle.png" alt="">혼자 해보자</h3>
      <ul><li>미션 1</li><li>미션 2</li></ul>
    </div>
    <div class="np-fact">
      <h3>알고 있나요? <span>미니 상식</span></h3>
      <p>미니 상식 1</p><p>미니 상식 2</p>
    </div>
  </div>

  <div class="np-minibar">
    <span>1월 3일 정답 ▶ 활동1 정답 / 활동2 정답</span><span class="np-pg">1면</span>
  </div>
</section>
```
- 영상 QR을 넣지 않는 호는 `<aside class="np-word">`에서 `has-video`를 빼고 `<a class="np-video">…</a>` 블록을 통째로 뺀다.
- 본문 문단은 3~4개. `<b>` 말고 다른 태그(`mark` 등)는 쓰지 않는다.
- `<img>`의 `alt`에는 그림 설명을 꼭 적는다(빈 alt는 마스코트 장식용만).

### 2면 HTML 템플릿 (뼈대)
```html
<section class="np paper np-p2-hanja np-p2-new" id="np-p2">
  <div class="np-strip np-strip2">
    <span class="np-kicker">NO.16 · 정치·사회 · 2027년 1월 4일 월요일</span>
    <span class="np-latin">Ian&rsquo;s Daily Times&nbsp;<i>|||</i></span>
  </div>
  <div class="np-goldline"><i></i></div>

  <div class="np-p2head">
    <div>
      <div class="np-pills"><span class="np-pill np-pill-g">기사는 다 읽었지?</span><span class="np-pill np-pill-y">활동 시작!</span></div>
      <h2>생각이 쑥쑥!</h2>
    </div>
    <p>1면 기사를 떠올리며 혼자서 끝까지 해 보세요.</p>
  </div>

[활동 ① 블록]
[활동 ② 블록]
[생각 톡 블록]
[한자 탄생 블록]

  <div class="np-p2foot"><span>정답은 다음 호에 공개돼요 · 끝까지 풀었으면 스스로에게 별 ★ 세 개!</span><span class="np-pg">2면</span></div>
</section>
```
- 숨은 그림이 있는 호는 첫 줄 클래스에 `np-p2-hp`를 더한다: `class="np paper np-p2-hp np-p2-hanja np-p2-new"`.
- 한자 2자일 때 `.np-hanja`에 `np-hanja-two`를 더한다.

### 활동별 HTML 조각 (실제 발행분 그대로 — 자리만 바꾼다)

**OX 퀴즈**
```html
<div class="np-box np-act np-act-ox"><img class="np-pk-corner" src="pk_pikachu.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">① 맞으면 O, 틀리면 X</span><span class="np-pill np-pill-y">짧은 주제</span></div><h3>○○ OX 대결!</h3></div><div class="np-ox np-oxfull"><ol><li><span class="np-ox-n">1</span><span class="np-ox-t">문장 1</span><span class="np-ox-c">O</span><span class="np-ox-c np-ox-x">X</span></li>…6개…</ol></div></div>
```

**선잇기**
```html
<div class="np-box np-act np-act-match"><img class="np-pk-corner" src="pk_bulb.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">② 알맞게 선을 이어요</span><span class="np-pill np-pill-y">짧은 주제</span></div><h3>알맞게 선을 이어요!</h3></div><div class="np-match np-matchfull"><ul class="np-mleft"><li><span>왼쪽 1</span><i></i></li><li><span>왼쪽 2</span><i></i></li><li><span>왼쪽 3</span><i></i></li><li><span>왼쪽 4</span><i></i></li></ul><ul class="np-mright"><li><i></i><span>오른쪽 1</span></li><li><i></i><span>오른쪽 2</span></li><li><i></i><span>오른쪽 3</span></li><li><i></i><span>오른쪽 4</span></li></ul><p class="np-matchfoot">두 칸을 선으로 이어 짝을 맞춰 보세요.</p></div></div>
```
- `np-mright`의 4개는 정답 순서를 섞어서 놓는다.

**숨은 낱말 찾기** (격자 10행 × 10칸을 글자로 직접 넣는다)
```html
<div class="np-box np-act np-act-wordsearch"><img class="np-pk-corner" src="pk_pikachu.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">① 숨은 낱말 찾기</span><span class="np-pill np-pill-y">짧은 주제</span></div><h3>숨은 낱말을 찾아라!</h3></div><div class="np-boxbody np-wsbody"><div class="np-wsinfo"><p class="np-wssub">글자 상자에서 아래 낱말 6개를 찾아 동그라미를 치세요. 가로와 세로로만 숨어 있어요.</p><div class="np-chips"><span class="np-chip"><i></i>낱말1</span>…6개…</div><dl class="np-meanings"><dt>낱말1</dt><dd>뜻 1</dd><dt>낱말2</dt><dd>뜻 2</dd><dt>낱말3</dt><dd>뜻 3</dd></dl><p class="np-bonus"><b>보너스</b> 보너스 문장</p></div><table class="np-grid"><tr><td>가</td>…10칸…</tr>…10줄…</table></div></div>
```

**가로세로 낱말퍼즐** (표의 칸 수·번호·`--cw`를 정확히 맞춘다)
```html
<div class="np-box np-act np-act-crossword"><img class="np-pk-corner" src="pk_bulb.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">② 가로세로 낱말퍼즐</span><span class="np-pill np-pill-y">짧은 주제</span></div><h3>가로세로 낱말을 채워라!</h3><p class="np-actsub">가로와 세로 힌트를 보고 빈칸에 알맞은 낱말을 또박또박 써 보세요.</p></div><div class="np-cross"><table class="np-cw" style="--cw:46px"><tr><td class="cwcell"><span class="cwnum">1</span></td><td class="cwcell"><span class="cwnum">2</span></td><td class="cwcell"></td><td class="cwblank"></td></tr>…행마다…</table><div class="np-cwclues"><div class="np-cwgroup"><h5>가로</h5><ol><li><b>1</b><span>가로 힌트</span></li></ol></div><div class="np-cwgroup np-cwdown"><h5>세로</h5><ol><li><b>2</b><span>세로 힌트</span></li></ol></div></div></div></div>
```
- 글자가 들어가는 칸은 `<td class="cwcell">`, 빈 칸(구멍)은 `<td class="cwblank"></td>`.
- 시작 칸에만 `<span class="cwnum">번호</span>`가 들어간다. 번호는 맨 윗줄 왼쪽 → 오른쪽, 아래 줄 순서로 **처음 나오는 시작 칸**에 1, 2, 3…을 매긴다(가로 시작이든 세로 시작이든 같은 번호표를 쓴다).
- 힌트 목록의 `<b>번호</b>`는 위 번호와 똑같아야 한다.

**미니 스도쿠 4×4**
```html
<div class="np-box np-act np-act-sudoku"><img class="np-pk-corner" src="pk_bulb.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">② 미니 스도쿠 4×4</span><span class="np-pill np-pill-y">1~4 숫자</span></div><h3>미니 스도쿠를 풀어라!</h3><p class="np-actsub">가로줄, 세로줄, 2×2 상자 안에 1~4를 한 번씩만 써 보세요.</p></div><div class="np-sdkwrap"><table class="np-sdk"><tr><td class="">4</td><td class="sd-r">2</td><td class=""></td><td class=""></td></tr><tr><td class="sd-b">3</td><td class="sd-r sd-b"></td><td class="sd-b">4</td><td class="sd-b"></td></tr><tr><td class="">2</td><td class="sd-r"></td><td class="">1</td><td class="">3</td></tr><tr><td class="">1</td><td class="sd-r"></td><td class=""></td><td class=""></td></tr></table><div class="np-sdkinfo"><div class="np-sdklegend"><div><b>가로</b> 한 줄에 1~4를 한 번씩</div><div><b>세로</b> 한 칸에 1~4를 한 번씩</div><div><b>상자</b> 굵은 2×2 안에 1~4를 한 번씩</div></div><p class="np-sdkdiff">난이도 <b>★☆☆</b> <span>빈칸 8개 · 처음 풀어 봐도 괜찮아요</span></p><p class="np-sdktip">숫자가 많이 보이는 줄부터 채워 보세요!</p></div></div></div>
```
- 칸 클래스: **2번째 칸(인덱스 1)마다 `sd-r`**(오른쪽 굵은 선), **2번째 줄(인덱스 1)마다 `sd-b`**(아래 굵은 선). 빈칸은 글자 없이 `<td class="…"></td>`.
- 화면 설명은 항상 `빈칸 8개`로 (빈칸을 8개로 만든다).

**숨은 그림 찾기**
```html
<div class="np-box np-act np-act-hiddenpic"><img class="np-pk-corner" src="pk_pikachu.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">① 숨은 그림 찾기</span><span class="np-pill np-pill-y">장면 이름</span></div><h3>장면 이름과 어울리지 않는 <em>엉뚱한 물건 6가지</em> 찾아 보세요!</h3></div><div class="np-hiddenbody np-hiddenimg"><figure class="np-hiddenfig"><img class="np-scene" src="hidden_no16_winter.jpg" alt="장면을 그린 동화풍 컬러 숨은 그림"></figure><div class="np-findlist"><b class="np-findtitle">찾을 것</b><span class="np-finditem"><i class="np-findchk"></i><b>1</b><span>물건1</span></span><span class="np-finditem"><i class="np-findchk"></i><b>2</b><span>물건2</span></span><span class="np-finditem"><i class="np-findchk"></i><b>3</b><span>물건3</span></span><span class="np-finditem"><i class="np-findchk"></i><b>4</b><span>물건4</span></span><span class="np-finditem"><i class="np-findchk"></i><b>5</b><span>물건5</span></span><span class="np-finditem"><i class="np-findchk"></i><b>6</b><span>물건6</span></span></div></div></div>
```

**사실 vs 의견 고르기**
```html
<div class="np-box np-act np-act-factopinion"><img class="np-pk-corner" src="pk_bulb.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">② 사실 vs 의견</span><span class="np-pill np-pill-y">O · △</span></div><h3>사실과 의견을 골라라!</h3><p class="np-actsub">기사에서 확인할 수 있는 ‘사실’은 O, 사람마다 다르게 생각할 수 있는 ‘의견’은 △에 동그라미를 치세요.</p></div><div class="np-fofull"><ol><li><span class="np-ox-n">1</span><span class="np-ox-t">문장 1</span><span class="np-fo-c"><i>O</i>사실</span><span class="np-fo-c opin"><i>△</i>의견</span></li>…4개…</ol></div></div>
```

**엄마·아빠·친구의 생각 톡** (모든 호)
```html
<div class="np-box np-think"><img class="np-pk-corner np-pk-corner-sm" src="pk_togepi.png" alt=""><div class="np-boxhead"><div class="np-pills"><span class="np-pill np-pill-g">생각을 나눠요</span><span class="np-pill np-pill-y">엄마 · 아빠 · 친구</span></div><h3>엄마·아빠·친구의 생각 톡</h3></div><p class="np-thinkq"><b>Q</b>기사와 이어지는 질문?</p><div class="np-thinkgrid"><div class="np-bubble np-b-mom"><span class="np-who">엄마</span><p>엄마 생각 1~2문장</p></div><div class="np-bubble np-b-dad"><span class="np-who">아빠</span><p>아빠 생각 1~2문장</p></div><div class="np-bubble np-b-friend"><span class="np-who">친구</span><p>친구 생각 1~2문장</p></div></div><div class="np-thinkpick"><b>이안이는 누구 생각에 더 가까워?</b><span>( 엄마 / 아빠 / 친구 / 내 생각은 <i></i> )</span></div></div>
```

**그림으로 보는 한자 탄생** (1자 / 2자)
```html
<div class="np-hanja"><div class="np-hanja-tag"><span>그림으로 보는</span><strong>한자 탄생</strong></div><div class="np-hanja-items"><div class="np-hanja-item"><img class="np-hanja-art" src="hanja_no16_hui.jpg" alt="한자 回의 모습을 그린 동화풍 그림"><div class="np-hanja-glyph"><b>回</b><span>돌아올 회</span></div><p class="np-hanja-story">물이 빙글빙글 돌아가는 모양을 본뜬 글자예요. ‘돌아오다’는 뜻을 지녔답니다.</p></div></div></div>
```
- 2자일 때: `<div class="np-hanja np-hanja-two">` 안에 `<div class="np-hanja-item">…</div>`를 두 개 나란히 넣는다.
- 파일 이름의 한글/영문은 소문자 영문 권장: 예 `hanja_no16_hui.jpg`. `alt` 문구는 `한자 <글자>의 모습을 그린 동화풍 그림`.

### 인쇄용 PDF (`pdfs/<id>.pdf`) 만들기 — A4 세로 2쪽, 넘침 0
1. 임시 작업 폴더를 하나 만든다(저장소에는 임시 파일을 커밋하지 않는다).
2. 그 호의 `pages.html` + `pages.css` + 이미지 파일(그 호가 참조하는 모든 이미지, `pk_*.png` 포함)을 작업 폴더에 모은다.
3. 아래처럼 **인쇄용 HTML**을 만든다(파일 이름 `print.html`). 웹 글꼴을 불러오고, `pages.css`의 글꼴 이름을 웹 글꼴에 연결한다.

```html
<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><title>NO16</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Jua&family=Black+Han+Sans&family=Nanum+Gothic:wght@400;700;800&family=Nanum+Pen+Script&family=Nanum+Myeongjo:wght@400;700;800&display=swap');
/* ↓ issues/NO16_….json 의 pages.css 원문을 그대로 붙여 넣는다 */
/* … pages.css … */
@page { size: A4; margin: 0; }
html, body { margin: 0; padding: 0; background: #fff; }
.np { break-after: page; page-break-after: always; }
.np:last-child { break-after: auto; page-break-after: auto; }
/* 글꼴 연결 (pages.css 원문 뒤에 붙인다) */
.np { --f-display: 'Jua', sans-serif; --f-head: 'Black Han Sans', 'Jua', sans-serif; --f-body: 'Nanum Gothic', sans-serif; font-family: 'Nanum Gothic', sans-serif; }
.np-example { font-family: 'Nanum Pen Script', 'Nanum Gothic', sans-serif; }
.np-hanja-glyph b { font-family: 'Nanum Myeongjo', serif; }
</style></head>
<body>
<!-- ↓ pages.html 원문을 그대로 붙여 넣는다 -->
<section class="np paper" id="np-p1">…</section>
<section class="np paper np-p2-hanja np-p2-new" id="np-p2">…</section>
</body></html>
```
4. Chrome/Chromium(또는 Edge) 헤드리스로 PDF를 뽑는다:
```bash
chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
  --no-pdf-header-footer --virtual-time-budget=10000 \
  --print-to-pdf=pdfs/NO16_2027-01-04.pdf \
  file:///절대경로/작업폴더/print.html
```
   (macOS는 `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`, 리눅스는 `google-chrome`/`chromium`.)
   브라우저 화면으로 뽑을 때도: 용지 **A4**, 여백 **없음**, **배경 그래픽 켜기**, 머리글/바닥글 끄기, 2쪽.
5. 확인:
   - 파일 앞 5글자가 `%PDF-`
   - **정확히 2쪽**, 각 쪽 크기가 A4(약 595×842 pt)
   - 글꼴이 Jua/Black Han Sans/Nanum Gothic 계열로 들어갔는지(글꼴 대신 기본 고딕으로 뭉개지지 않게)
   - 2쪽을 그림으로 렌더해 **눈으로 직접** 넘침·겹침·잘림이 없는지 본다.
6. **넘침(overflow) 0 자동 점검** — `print.html`을 브라우저로 열고 개발자 도구 콘솔에 붙여 실행:
```js
JSON.stringify([...document.querySelectorAll('.np')].map((p,i)=>{
  const r=p.getBoundingClientRect();
  const out=[...p.querySelectorAll('*')].filter(e=>{
    const b=e.getBoundingClientRect();
    if(!b.width||!b.height||e.classList.contains('np-pk-corner'))return false;
    return b.bottom>r.bottom+0.5||b.right>r.right+0.5||b.top<r.top-0.5||b.left<r.left-0.5;
  }).map(e=>e.className).slice(0,5);
  return {page:i+1, overH:p.scrollHeight-p.clientHeight, overW:p.scrollWidth-p.clientWidth, out};
}))
```
   두 쪽 모두 `overH:0, overW:0, out:[]`가 나와야 통과다.
7. 넘침이 있으면 **CSS를 고치지 말고** 글을 줄인다: 본문 문단 한 문장 덜기, 헤드라인 짧게(14~18자 안팎 유지), 오늘의 단어 예문 짧게, 생각 톡 말풍선 1문장씩, 너무 긴 활동 제목 줄이기. 1면은 본문 450자 아래로 내려가면 안 되므로 먼저 제목·예문·상식 문장을 다듬는다.

---

## 7. `catalog.json` 과 지난 뉴스 보관(누적 저장) — 꼭 지킬 것

### 지난 뉴스는 지우지 않고 계속 쌓는다
- 새 호수(NO.16~)를 추가할 때 **이미 발행된 호수의 어떤 파일도 삭제·수정·덮어쓰지 않는다**:
  - `issues/NO1_*.json` ~ 직전 호 JSON
  - `pdfs/NO1_*.pdf` ~ 직전 호 PDF
  - 기존 대표 사진(`no*_hero.jpg`), 한자 그림(`hanja_*.jpg`), 숨은 그림(`hidden_*.jpg`), QR(`qr_*.png`), 마스코트(`pk_*.png`)
  - `index.html`, `tools/update_catalog.py`, `.nojekyll`, `README.md`
- 새 호수는 **새 파일로만 더한다.** 기존 파일 이름과 겹치지 않게 번호·날짜가 다른 이름을 쓴다.
- 커밋 전에 `git status`로 **새로 추가된 파일과 `catalog.json` 수정만** 있는지 확인한다. 지난 호 파일에 `modified`/`deleted`가 보이면 되돌린다.

### `tools/update_catalog.py` 가 하는 일
- `issues/` 폴더의 **모든 `*.json`을 읽어** `catalog.json`의 `issues` 배열에 지난 뉴스까지 전부 다시 쓰고, `(date, no)` 순으로 정렬한다.
- `latest_issue` 는 배열의 **마지막(가장 최신) 호 id**로 자동 갱신된다. `today`는 실행한 날짜.
- 각 항목: `id, no, date, date_label, short_label, weekday, category, masthead, headline, pdf, pdf_url, pdf_size`
  - `weekday`·`short_label`이 비었을 때만 `date`로부터 자동 계산된다. (우리는 직접 채운다)
  - `pdf_size`는 `pdfs/<id>.pdf` 파일 크기에서 자동 계산된다. **PDF를 먼저 넣고 스크립트를 실행**해야 0이 아니다.
- 실행: `python3 tools/update_catalog.py`
  → 콘솔에 `catalog.json: 22 issues, latest=NO22_2027-01-10` 처럼 찍힌다.
- 이렇게 누적된 `catalog.json` 덕분에 웹 화면의 **`발행 호수` 목록(지난 뉴스 보관함 역할)**에 모든 호가 남고, 언제든 지난 호를 다시 펼쳐 보고 **인쇄용 PDF를 다시 내려받을 수 있다.**
  (참고: 웹의 `보관함` 탭은 아이가 푼 종이 사진을 기기에 모으는 앨범이다. 지난 뉴스 보관은 `발행 호수` 목록·`issues/`·`pdfs/` 파일이 담당한다.)
- **주차별 자동 묶음**: 웹 화면(`index.html`)은 `catalog.json`의 각 호 `date`를 기준으로 **월요일~일요일 주차별로 자동 그룹핑**한다(하드코딩 없음 — 새 호를 `update_catalog.py`로 더하면 새 주차가 자동으로 생긴다).
  기본 화면에는 **최신 주차(이번 주)의 호수 칩만** 보이고, 지난주 발행 호수는 발행 호수 영역 위의 **주차 선택 드롭다운(또는 ‹ › 화살표)에서 주차를 고르면** 그 주의 칩이 보이며 눌러서 열람·PDF 저장할 수 있다. 호수 파일(`issues/`·`pdfs/`)과 `catalog.json`은 이 기능 때문에 바뀌는 것이 없다.
- `catalog.json`은 손으로 편집하지 않는다. 항상 스크립트로 다시 만든다.

### 주간 생성 때 "직전 호"를 아는 방법
1. `catalog.json` → `"latest_issue"` 를 읽는다. (예: `NO15_2027-01-03`)
2. `issues/<latest_issue>.json` 을 연다.
   - 지난 호의 2면 활동(어떤 퀴즈를 냈는지)과 **정답**을 확인한다.
   - 그 정답을 이번 주 첫 호(NO.16) 1면 **`np-minibar`** 에 적는다. (해당 호가 낸 문제의 정답이므로 그 호의 HTML에서 직접 읽는다: OX는 `O/X` 순서, 스도쿠는 정답 4×4, 퍼즐은 가로·세로 낱말 등)
   - `pages.css` 원문을 꺼내 이번 주 7개 호의 `pages.css`에 그대로 붙여 넣는다.
   - `id`/`no` → 다음 번호(16부터), 날짜 → 다음 날(2027-01-04부터)로 이어 간다.
3. 이번 주 7호를 만들었다면 **다음 주에는 이번 주 마지막 호(NO.22)** 가 직전 호가 된다.

### 저장소 용량 팁 (오래 보관하려면)
- GitHub 권장 한도(저장소 1GB 미만 권장, 파일 하나 100MB 미만) 안에서 지난 호를 오래 두려면 파일을 가볍게 유지한다.
- 원본 PNG 대신 **JPG(품질 80~85%)** 를 쓴다. 이미 생성된 큰 PNG를 그대로 올리지 말고 리사이즈·압축한다.
  - hero: 폭 1000~1400px / 한자: 256×256 / 숨은 그림: 860~1150px / QR: 656×656
- PDF도 폰트·그림이 과하게 커지지 않게 1.5~2MB 안팎(호당 전체 3MB 안팎)을 목표로 한다. PDF가 5MB를 넘으면 이미지·폰트를 점검한다.
- 같은 이미지를 여러 이름으로 복제하거나, `print.html`·미리보기 PNG 같은 임시 파일을 저장소에 커밋하지 않는다.

---

## 8. 배포 및 업데이트 절차

1. **파일 배치** (저장소 루트, 저장소 구조 6장 그대로):
   - `issues/NO<N>_<YYYY-MM-DD>.json`
   - `pdfs/NO<N>_<YYYY-MM-DD>.pdf`
   - `no<N>_hero.jpg`
   - `qr_no<N>_<YYYY-MM-DD>.png` (영상 QR을 넣은 호)
   - `hanja_no<N>_*.jpg` (한자 글자마다)
   - `hidden_no<N>_*.jpg` (수·일요일만)
2. **`catalog.json` 갱신**
   ```bash
   python3 tools/update_catalog.py
   ```
   → `catalog.json: <전체 호수> issues, latest=<새 마지막 호>` 확인. 지난 호 개수가 사라지지 않았는지(이전 + 7) 확인.
3. **로컬 확인**
   - 모든 새 JSON이 `json.load`로 읽히고 `issue.id` = 파일 이름, `pages.html`에 `<html>`·`<script>` 없음, `pages.css`가 직전 호와 같은지.
   - `pages.html`이 참조하는 모든 이미지 파일이 저장소 루트에 있는지(빠진 파일 0), 외부 링크는 `np-video`뿐인지.
   - PDF가 2쪽·`%PDF-`·넘침 0인지.
   - `git status`에 지난 호 삭제·수정이 없는지.
4. **커밋·푸시** — 현재 GitHub Pages는 **`gh-pages` 브랜치**에서 배포하므로 `main`과 `gh-pages`를 **둘 다** 갱신한다.
   ```bash
   git add issues/NO16_2027-01-04.json …(새 7호 JSON·PDF·이미지)… catalog.json
   git commit -m "NO.16~NO.22 (2027-01-04~2027-01-10) 추가"
   git push origin main
   git push origin main:gh-pages
   ```
   - `git add .`로 임시 파일까지 섞지 말고 **파일을 하나씩 지정**한다.
   - 저장소 Settings → Pages 의 소스를 나중에 `main`으로 바꾸면 `main`만 푸시해도 된다. 지금은 두 브랜치 모두 푸시.
5. **배포 확인** (1~2분 뒤)
   - `https://js-study626.github.io/Ian-news/` 가 열리고, `발행 호수` 칩에 새 호가 보이고, `catalog.json`의 `latest_issue`가 새 호인지
   - 새 호 JSON `https://js-study626.github.io/Ian-news/issues/<id>.json` → 200
   - 새 호 PDF `https://js-study626.github.io/Ian-news/pdfs/<id>.pdf` → 200
   - 지난 호(예: NO.15) 칩을 눌렀을 때 그대로 다시 열리고 PDF도 받아지는지
6. 문제가 있으면: 이미지 이름 대소문자, id와 파일 이름 불일치, `catalog.json` 갱신 누락, `gh-pages` 푸시 누락을 먼저 확인한다.

---

## 9. 제미나이에게 그대로 붙여 넣는 "주간 생성 요청 프롬프트" 예시

아래 `[ ]` 부분만 이번 주 날짜에 맞게 바꿔 붙여 넣는다.

```text
너는 8세 어린이 '이안'이 혼자 읽고 푸는 주간 키즈신문 「이안이의 하루한장 신문」의 편집장이야.
GitHub 저장소 js-study626/Ian-news 에서 새 호수를 만들어 배포해 줘.

먼저 저장소의 news-generate.md 를 처음부터 끝까지 읽고, 그 규칙을 모두 지켜.
그다음 catalog.json 의 latest_issue 를 확인하고, 그 호의 issues/<latest_issue>.json 을 열어
지난 호 1면 정답 줄에 넣을 퀴즈 정답과 pages.css 원문을 확인해.

이번에 만들 주는 [2027년 1월 4일(월) ~ 2027년 1월 10일(일)], 호수는 [NO.16 ~ NO.22] 이야.
- 요일별 카테고리와 2면 활동 2개는 news-generate.md 2장 표 그대로.
- 1면 본문은 각 호 450~600자, 핵심 단어 <b>, 영문 약자는 한글 발음 병기, '혼자 해보자' 사용('부모님과 함께' 금지).
- 정치·사회·세계·과학·경제 소식은 최신 웹 검색으로 날짜·수치·기관을 꼭 확인하고, 개인정보는 절대 쓰지 마.
- 첫 호(NO.16) 1면 맨 아래 정답 줄에는 직전 호(NO.15)의 2면 퀴즈 정답을 넣어.
- 2면은 요일별 활동 2개 + '엄마·아빠·친구의 생각 톡' + '그림으로 보는 한자 탄생'(np-p2-new, '~활동지' 부제 없음).
- 스도쿠는 정답이 1개뿐인지 확인, 가로세로 퍼즐은 교차 글자와 번호·힌트를 확인, 숨은 그림 찾기(수·일)는 동화풍 컬러 일러스트로 만들고 눈으로 보며 체크리스트 6개를 그림과 똑같이 맞춰.
- 영상 QR은 가능하면 모든 호에. 실제로 열리는 교육 영상인지 확인한 뒤 qr_no<N>_<날짜>.png 를 만들어 1면 오늘의 단어 아래에 넣어.
- 이미지 파일 이름 규칙: no<N>_hero.jpg, hanja_no<N>_<영문>.jpg, hidden_no<N>_<영문>.jpg(수·일), qr_no<N>_<날짜>.png. 모두 JPG 품질 80~85%로 가볍게.
- pages.css 는 직전 호(NO.15)의 것을 그대로 복사해서 7개 호 모두 같은 CSS 를 써.
- 각 호 issues/NO<N>_<날짜>.json 과 pdfs/NO<N>_<날짜>.pdf(A4 세로 2쪽, 넘침 0)를 만들어.
- 이미 있는 지난 호 파일(issues·pdfs·이미지)은 절대 삭제하거나 덮어쓰지 마.
- 마지막에 python3 tools/update_catalog.py 를 실행해 catalog.json 을 갱신하고,
  지난 호가 모두 남아 있는지(호수 개수가 이전보다 7 늘었는지), latest_issue 가 NO.22_2027-01-10 인지 확인해.
- 모든 파일을 커밋하고 main 과 gh-pages 두 브랜치에 푸시한 뒤
  https://js-study626.github.io/Ian-news/ 에서 새 호와 PDF 가 열리는지 확인해.
- 마지막으로 news-generate.md 10장 '최종 발행 전 체크리스트'의 결과를 하나씩 보고해 줘.
```

- 한 호만 고치거나 보충할 때는 `"news-generate.md 를 읽고 issues/NO18_2027-01-06.json 한 호만 … 규칙대로 고쳐서 다시 PDF·catalog.json·푸시까지 해 줘"`처럼 **호수 하나만 지정**하면 된다.

---

## 10. 최종 발행 전 체크리스트

**날짜·번호**
- [ ] 7일치 날짜가 월~일로 연속이고 실제 요일과 맞다
- [ ] `NO.N`~`NO.N+6` 번호가 직전 호 다음 번호부터 빠짐없이 이어진다
- [ ] `id` = `NO<번호>_<날짜>` = `issues/<id>.json` = `pdfs/<id>.pdf` = JSON `issue.id`
- [ ] 요일별 카테고리(`category`)가 2장 표와 정확히 같다

**1면**
- [ ] 제호·슬로건 고정 문구 그대로
- [ ] 헤드라인 2줄(`ribbon_line1/2`)이 리본 안에 들어간다
- [ ] 오늘의 단어: 낱말·한자·뜻·예문(`<b>`) 있음
- [ ] 본문 450~600자, `<b>` 핵심 단어, 영문 약자 한글 발음 병기
- [ ] `혼자 해보자` 있음 / `부모님과 함께`·`함께 읽기` 없음
- [ ] 숫자 3개, 미션 2개, 미니 상식 2개가 기사와 맞다
- [ ] 정답 줄(`np-minibar`)에 **직전 호 날짜(M월 D일)** 와 **직전 호 활동 두 개의 정답이 모두** 들어 있다
- [ ] 영상 QR: 실제 열리는 영상 URL·제목·채널·길이, `qr_…png` 21mm, 링크와 QR 내용 일치 (`video_qr` 메타도 일치)
- [ ] 대표 사진 `no<N>_hero.jpg` 출처(`figcaption`) 표기, 개인정보·금지 문구 없음

**2면**
- [ ] 요일별 활동 2개가 2장 표와 같다 (`np-act-…` 클래스, 마스코트 순서 피카츄→이상해씨)
- [ ] OX 6문항 / 선잇기 4쌍 / 숨은 낱말 6개·10×10 / 사실·의견 4문항 / 스도쿠 빈칸 8개·**유일해** / 퍼즐 4~6낱말·**교차·번호 일치**
- [ ] 숨은 그림 찾기(수·일): 동화풍 컬러 일러스트, 이미지 속 글자 없음, **체크리스트 6개 = 그림에 실제로 보이는 물건 6개**, 엉뚱한 물건
- [ ] `엄마·아빠·친구의 생각 톡`: 질문 1개 + 서로 다른 의견 3개 + 선택 줄 그대로
- [ ] `그림으로 보는 한자 탄생`: 1~2자, 그림+한자+음·뜻+이야기(20자 이상), 이미지 속 글자 없음
- [ ] 2면 클래스: `np-p2-new` 필수, `np-p2-hanja`, 숨은 그림 호는 `np-p2-hp`
- [ ] `~활동지` 부제 없음
- [ ] `pages.css`가 직전 호와 똑같다(새 스타일·인라인 style 없음)

**파일·PDF**
- [ ] JSON 파싱 성공, 최상위 키 `issue`·`pages`뿐, `<html>`·`<script>` 없음
- [ ] 이미지 `src`는 파일 이름만(경로 없음)이고, 참조하는 파일이 모두 저장소 루트에 있다
- [ ] 파일 이름 규칙: `no<N>_hero.jpg`, `hanja_no<N>_<영문>.jpg`, `hidden_no<N>_<영문>.jpg`, `qr_no<N>_<날짜>.png`
- [ ] 이미지 용량: JPG 80~85%, hero 1000~1400px 등, 큰 원본 PNG 없음
- [ ] PDF: `%PDF-`, **A4 2쪽**, 글꼴 정상, **넘침 0**, 두 쪽 눈으로 확인

**지난 뉴스 보관·배포**
- [ ] **기존 호수 파일(issues·pdfs·이미지) 삭제·수정·덮어쓰기 없음** (`git status` 확인)
- [ ] `python3 tools/update_catalog.py` 실행 → 전체 호수 = 이전 + 7, `latest_issue` = 새 마지막 호
- [ ] `catalog.json`에 NO.1부터 새 호까지 모든 호가 남아 있다
- [ ] 새 호 파일만 `git add` → commit → `git push origin main` 및 `git push origin main:gh-pages`
- [ ] 배포 주소에서 새 호 JSON·PDF 200, 지난 호도 그대로 열림
- [ ] 개인정보(전화번호·주소·학교명·부모 실명·이메일 등)와 내부용 문구가 지면 어디에도 없음

---

## 부록 A. 퍼즐 생성·검증 · 파일 점검 헬퍼 (파이썬)

### A-1. 미니 스도쿠 4×4 만들기 & 유일해 확인
```python
import random
BOXES=[[(0,0),(0,1),(1,0),(1,1)],[(0,2),(0,3),(1,2),(1,3)],
       [(2,0),(2,1),(3,0),(3,1)],[(2,2),(2,3),(3,2),(3,3)]]
def valid(g):
    for r in range(4):
        if sorted(g[r])!=[1,2,3,4]: return False
    for c in range(4):
        if sorted(g[r][c] for r in range(4))!=[1,2,3,4]: return False
    for box in BOXES:
        if sorted(g[r][c] for r,c in box)!=[1,2,3,4]: return False
    return True
def solutions(g, limit=2):
    out=[]
    def bt():
        if len(out)>=limit: return
        pos=next(((r,c) for r in range(4) for c in range(4) if g[r][c]==0), None)
        if pos is None:
            if valid(g): out.append([row[:] for row in g])
            return
        r,c=pos; box=next(b for b in BOXES if (r,c) in b)
        for v in range(1,5):
            if v in g[r] or v in [g[i][c] for i in range(4)] or v in [g[i][j] for i,j in box]: continue
            g[r][c]=v; bt(); g[r][c]=0
    bt(); return out

def make_sudoku(seed):
    rng=random.Random(seed)
    base=[[1,2,3,4],[3,4,1,2],[2,1,4,3],[4,3,2,1]]
    d=list(range(1,5)); rng.shuffle(d)
    g=[[d[v-1] for v in row] for row in base]
    # 행·열 섞기: 2줄 밴드(2×2 상자) 안에서만 바꿔야 규칙이 유지된다
    b=[0,1]; rng.shuffle(b); rows=[]
    for k in b:
        t=[k*2,k*2+1]; rng.shuffle(t); rows+=t
    g=[g[r] for r in rows]
    s=[0,1]; rng.shuffle(s); cols=[]
    for k in s:
        t=[k*2,k*2+1]; rng.shuffle(t); cols+=t
    g=[[row[c] for c in cols] for row in g]
    # 빈칸 8개 남기기: 유일해가 될 때까지 자르기
    cells=[(r,c) for r in range(4) for c in range(4)]
    rng.shuffle(cells)
    puz=[row[:] for row in g]
    for r,c in cells:
        if sum(v==0 for row in puz for v in row)>=8: break
        keep=puz[r][c]; puz[r][c]=0
        if len(solutions([row[:] for row in puz]))!=1: puz[r][c]=keep
    assert sum(v==0 for row in puz for v in row)==8
    assert solutions(puz)==[g]
    return puz, g

# 사용: puz, sol = make_sudoku(16)
# HTML 표에 puz를 넣고, 정답 줄에 ''.join(map(str,row))를 '·'로 이어 적는다.
```

### A-2. 숨은 낱말 10×10 격자 만들기
```python
import random
POOL="가나다라마바사아자차카타파하거고구기노누느니도두드디로루르리모무므미보부브비소수스시오우으이조주즈지초추츠치코쿠크키토투트티포푸프피호후흐히겨울철새독수리몽골날개식당하늘새벽눈꽃바람언덕골짜기"
def make_wordsearch(words, size=10, seed=17):
    rng=random.Random(seed)
    grid=[[None]*size for _ in range(size)]
    def fits(w,r,c,dr,dc):
        if not(0<=r+dr*(len(w)-1)<size and 0<=c+dc*(len(w)-1)<size): return False
        for i,ch in enumerate(w):
            x=grid[r+dr*i][c+dc*i]
            if x is not None and x!=ch: return False
        return True
    for w in sorted(words,key=len,reverse=True):
        for _ in range(500):
            dr,dc=rng.choice([(0,1),(1,0)])
            r,c=rng.randrange(size),rng.randrange(size)
            if fits(w,r,c,dr,dc):
                for i,ch in enumerate(w): grid[r+dr*i][c+dc*i]=ch
                break
        else: raise SystemExit("자리 없음: "+w)
    for r in range(size):
        for c in range(size):
            if grid[r][c] is None: grid[r][c]=rng.choice(POOL)
    return grid
def grid_html(grid):
    return '<table class="np-grid">' + ''.join('<tr>'+''.join(f'<td>{ch}</td>' for ch in row)+'</tr>' for row in grid) + '</table>'
# 사용: grid = make_wordsearch(["방제","오일펜스","기름","양식장","해양경찰","벙커씨유"], seed=16*3+17)
# grid_html(grid) 를 np-grid 자리에, 6개 낱말을 np-chips 와 정답 줄에 그대로.
```

### A-3. 영상 QR PNG 만들기 (`segno`)
```bash
pip install segno   # 한 번만
python3 - <<'PY'
import segno
url = "https://www.youtube.com/watch?v=영상ID"
segno.make(url, error="m").save("qr_no16_2027-01-04.png", scale=16, border=4, dark="#17150F", light="#FFFFFF")
print("saved")
PY
```
- 만든 뒤 QR을 휴대폰으로 찍어 **링크가 영상과 똑같이 열리는지** 확인하면 더 좋다.

### A-4. PDF 2쪽·A4·넘침 파일 점검 (PyMuPDF)
```python
import fitz  # pip install pymupdf
doc = fitz.open("pdfs/NO16_2027-01-04.pdf")
assert open("pdfs/NO16_2027-01-04.pdf","rb").read(5) == b"%PDF-"
print("pages:", doc.page_count)
assert doc.page_count == 2, "A4 2쪽이어야 함"
for i, p in enumerate(doc):
    r = p.rect
    print(i+1, round(r.width,1), round(r.height,1))   # ≈ 595 × 842
    p.get_pixmap(dpi=110).save(f"preview_p{i+1}.png")  # 눈으로 확인용(저장소에 커밋 금지)
```

### A-5. 호수 JSON·이미지 참조 점검 (예시)
```python
import json, os, re, glob
root = "."
id_ = "NO16_2027-01-04"
d = json.load(open(f"issues/{id_}.json", encoding="utf-8"))
assert d["issue"]["id"] == id_ and d["issue"]["page_count"] == 2
assert set(d) == {"issue", "pages"} and set(d["pages"]) == {"css", "html"}
html = d["pages"]["html"]
assert "<html" not in html and "<script" not in html and "style=" not in html.replace('style="--cw:', "")
imgs = [s for s in re.findall(r'src="([^"]+)"', html)]
missing = [s for s in imgs if not s.startswith("http") and not os.path.exists(os.path.join(root, s))]
print("images:", sorted(set(imgs)), "missing:", missing)
assert not missing
assert os.path.exists(f"pdfs/{id_}.pdf")
cat = json.load(open("catalog.json", encoding="utf-8"))
print("issues in catalog:", len(cat["issues"]), "latest:", cat["latest_issue"])
assert cat["latest_issue"] == id_
assert all(os.path.exists(x["id"].join(["issues/", ".json"])) for x in cat["issues"])
```

---

*이 문서는 NO.1~NO.15 발행분의 실제 구조와 규칙을 기준으로 쓰였습니다. 규칙이 바뀌면 이 문서도 함께 고쳐 주세요.*
