"""엘센 홈페이지 생성기.

공통 머리말·메뉴·바닥글을 한 곳에서 관리하고, 페이지별 본문만 아래 PAGES에 적습니다.
수정한 뒤 저장소 맨 위 폴더에서 `python3 _build/build.py`를 실행하면 *.html이 다시 만들어집니다.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
STORE = "https://naver.me/xvSQJUlY"
PHONE = "042-931-2618"
MAIL = "smart@elssen.kr"
KAKAO = "http://pf.kakao.com/_xcgtxhxl"
ADDR = "대전광역시 유성구 테크노3로 65 한신에스메카 435호"
# 카카오 developers JavaScript 키 (앱: 추풍령교회 ID 1429837, JS SDK 도메인에 사이트 주소 등록 필요).
# 비워 두면 지도 대신 약도가 나옵니다.
KAKAO_JS_KEY = "290f1e21ce85175e794d06d11d18790c"
MAP_LAT, MAP_LNG = 36.4291, 127.3888  # 한신S메카

MENU = [
    ("회사소개", "company", [("CEO 인사말", "about.html"), ("연혁", "history.html"), ("특허·인증", "certs.html"), ("파트너", "partners.html")]),
    ("제품", "product", [("엘세이프큐 (산업안전)", "elsafeq.html"), ("미나엘", "minael.html"), ("IoT 헬스케어", "healthcare.html"), ("IoT 환경케어", "environment.html"), ("IoT 센서기술", "technology.html")]),
    ("AIoT 서비스", "aiot", [("스마트 헬스케어", "aiot.html#health"), ("스마트 재난안전", "aiot.html#safety"), ("스마트 플랫폼", "aiot.html#platform")]),
    ("고객센터", "support", [("홍보영상", "videos.html"), ("공지사항", "notice.html"), ("문의하기", "contact.html"), ("오시는 길", "contact.html#map")]),
]
GROUP = {g: (name, items) for name, g, items in MENU}
AC = ' aria-current="page"'


def header(group, file):
    gnb = []
    mob = []
    for name, g, items in MENU:
        cur = ' aria-current="page"' if g == group else ""
        sub = "".join(f'<li><a href="{h}">{escape(t)}</a></li>' for t, h in items)
        gnb.append(f'<li><a href="{items[0][1]}"{cur}>{name}</a><ul>{sub}</ul></li>')
        msub = "".join(
            f'<a href="{h}"{AC if h == file else ""}>{escape(t)}</a>' for t, h in items)
        mob.append(f'<details{" open" if g == group else ""}><summary>{name}</summary>{msub}</details>')
    gnb.append(f'<li class="buy"><a href="{STORE}">미나엘 구매</a></li>')
    return f'''<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html"><img class="lg" src="img/logo.png" alt="elssen The Smart Sensor" width="616" height="229"></a>
    <ul class="gnb">{"".join(gnb)}</ul>
    <button class="menu" id="menu" aria-expanded="false" aria-controls="mnav" aria-label="메뉴 열기"><svg width="30" height="22" viewBox="0 0 30 22" aria-hidden="true"><path d="M2 3h26M8 11h20M2 19h26" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button>
  </div>
</header>
  <nav class="mnav" id="mnav" aria-label="전체 메뉴">
    <div class="mtop"><span>Welcome to ELSSEN</span><button id="mclose" aria-label="메뉴 닫기">×</button></div>
    {"".join(mob)}
    <div class="mbtns"><a class="o" href="{STORE}">미나엘 구매</a><a href="contact.html">도입·견적 문의</a></div>
  </nav>'''


FOOTER = f'''<footer>
  <div class="wrap">
    <div class="flinks"><a href="contact.html">문의하기</a><a href="privacy.html">개인정보처리방침</a><a href="contact.html#map">오시는 길</a></div>
    <div class="fl"><b style="color:var(--ink)">(주)엘센 Elssen Co., Ltd.</b><span>대표 정진미</span><span>사업자등록번호 863-87-00042</span></div>
    <div class="fl"><span>{ADDR}</span><span>Tel {PHONE}</span><span>{MAIL}</span><span>평일 10:00 ~ 17:00 (토·일·공휴일 휴무)</span></div>
    <span>© ELSSEN. All Rights Reserved.</span>
  </div>
</footer>'''


def page(file, group, title, desc, body, lead="", hero=False):
    bar = ""
    if not hero:
        gname, items = GROUP[group]
        tabs = "".join(
            f'<a href="{h}"{AC if h == file else ""}>{escape(t)}</a>' for t, h in items)
        cur = next((t for t, h in items if h == file), title)
        bar = f'''<section class="pbar"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> › {gname} › {escape(cur)}</div>
  <h1>{escape(title)}</h1>{f"<p>{lead}</p>" if lead else ""}
  <nav class="lnb" aria-label="{gname} 하위 메뉴">{tabs}</nav>
</div></section>'''
    full = "엘센 Elssen" if hero else f"{title} | 엘센 Elssen"
    html = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="img/hero-hook.jpg">
<link rel="icon" href="img/favicon.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
{header(group, file)}
<main>
{bar}
{body}
</main>
{FOOTER}
<script src="js/site.js"></script>
</body>
</html>
'''
    (ROOT / file).write_text(html, encoding="utf-8")
    print("wrote", file)


def tbl(head, rows, cls="stack"):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def spec(pairs):
    return '<dl class="spec">' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in pairs) + "</dl>"


# ───────────────────────── 데이터 ─────────────────────────
EQ = [
    ("hook", "후크꼭", "Hook KKOK", "SH-B2", "고소작업 추락예방 스마트 안전고리",
     "고소작업자의 안전고리 체결 여부를 감지하고 체결을 유도합니다. 체결 상태를 LED로 바로 보여 주고, 알림꼭과 연동하면 경고음으로도 알립니다. 2025년 혁신제품으로 지정됐습니다.",
     ["체결·미체결·주의 체결·몸 체결 4단계 LED 표시", "자체 융복합 센서로 체결 유도와 정확한 체결 감지", "충격에 강한 재질, 충전식 배터리"],
     [("통신", "BLE 4.2"), ("전원", "DC 3V 충전식"), ("크기", "119×128×27mm"), ("중량", "100g"), ("색상", "남색"), ("사용시간", "최대 150시간"), ("방수방진", "IP56")]),
    ("helmet", "헬멧꼭", "Helmet KKOK", "elS-SHM1", "안전모 착용 감지 스마트 턱끈 디바이스",
     "안전모 턱끈에 달아 착용 여부를 감지합니다. 착용하면 초록 불, 미착용이면 빨간 불로 알립니다.",
     ["자체 센서로 안전모 착용 유도와 감지", "본체와 실리콘 케이스로 간편한 탈부착", "피부 자극이 적은 실리콘 케이스 (흰색·노랑·초록·파랑)"],
     [("전원", "DC 3V"), ("크기", "46×26×11mm"), ("중량", "20g (케이스 포함)"), ("사용시간", "최대 250시간"), ("방수방진", "IP67")]),
    ("check", "확인꼭", "Check KKOK", "elS-WB-1B / 1L", "스마트 웨어러블 디바이스",
     "작업자가 몸에 지니는 웨어러블입니다. 후크꼭·헬멧꼭과 무선으로 연동해 안전고리 체결과 턱끈 착용 상태를 빛과 소리로 알려 줍니다.",
     ["안전고리 상태: 빨강 미체결 · 초록 체결 · 노랑 몸 체결 · 보라 주의 체결", "턱끈 상태: 빨강 미착용 · 초록 착용", "스마트 보호장비 무선 연동"],
     [("전원", "DC 3V"), ("크기", "71×54×15mm"), ("중량", "89g (케이스 포함)"), ("사용시간", "최대 30시간"), ("방수방진", "IP56")]),
    ("warning", "알림꼭", "Warning KKOK", "elS-SWL1", "현장 스마트 경광등",
     "연동한 스마트 안전제품의 상태를 받아 경광등과 음성으로 현장에 경고합니다. 작업자가 위험지역에 다가가면 자동으로 알립니다.",
     ["연동 기기 상태에 따른 불빛·소리 알람", "전원·작업중지·설정 버튼으로 간단 제어", "반경 15m 음성 경고"],
     [("전원", "DC 12V"), ("크기", "150×100×300mm"), ("중량", "1.1kg"), ("사용시간", "50시간"), ("방수방진", "IP56")]),
    ("support", "버팀꼭", "Support KKOK", "elS-DS1", "스마트 변위감지기",
     "가시설물·구조물의 미세한 기울임을 실시간으로 감지하고, 정상·주의·위험 단계마다 다른 음성으로 알려 붕괴 사고를 예방합니다.",
     ["위험 단계별 실시간 지능형 음성 알람", "CR123A 배터리로 간편 교체, 6개월 이상 사용", "건설 현장 맞춤 방수·방진"],
     [("전원", "CR123A"), ("크기", "80×160×55mm"), ("중량", "260g"), ("사용시간", "6개월 이상"), ("방수방진", "IP67")]),
    ("close", "닫힘꼭", "Close KKOK", "elS-OS1", "스마트 개구부 디바이스",
     "개구부에 설치해 열리면 음성과 LED로 알립니다. 바쁜 작업 중 미처 확인하지 못한 개구부가 추락사고로 이어지지 않도록 지킵니다.",
     ["개구부 개폐 센서로 열림 감지", "열릴 때 음성 알림과 LED 알람", "CR123A 배터리, 6개월 이상 사용"],
     [("전원", "CR123A"), ("크기", "80×110×45mm"), ("중량", "200g"), ("사용시간", "6개월 이상"), ("방수방진", "IP67")]),
]

PATENTS = [
    ("CNT 코팅막을 이용한 대면적 압력센서", "10-2319368", "2021.10", "한국"),
    ("두 개의 메시층을 가지는 대면적 CNT 압력센서", "10-2298162", "2021.08", "한국"),
    ("웨어러블 센서 디바이스를 이용한 추락 및 낙상 감지 시스템 및 방법", "10-2199204", "2020.12", "한국"),
    ("센서장치 및 센싱방법", "CN 106257839 B", "2020.09", "중국"),
    ("환경케어용 게이트웨이를 이용한 공기질 개선 시스템과 공기질 개선 방법", "10-2107240", "2020.04", "한국"),
    ("센서장치 및 센싱방법", "特許第6393669号", "2018.08", "일본"),
    ("생체 신호 측정 방법 및 장치", "10-1868688", "2018.06", "한국"),
    ("센서 장치 및 센싱 방법", "10-1650012", "2016.08", "한국"),
    ("RFID 태그의 활성화 코드 생성 방법", "10-1293911", "2013.07", "한국"),
    ("센서 태그 장치 및 그 인증 방법", "10-1074778", "2011.10", "한국"),
    ("알고리즘 아날로그-디지털 변환기", "10-1059460", "2011.08", "한국"),
    ("센서 신호 처리 장치 및 이를 응용한 정보 보호 칩에서의 신뢰성 인증 방법", "10-0872174", "2008.11", "한국"),
    ("전파식별 태그 장치 및 그 인증 방법", "10-0819031", "2008.03", "한국"),
    ("RFID 리더기의 동작방법", "10-0745723", "2007.07", "한국"),
    ("단말기와 연동하는 통합 전파 식별 장치 및 시스템", "10-0701124", "2007.03", "한국"),
    ("능동형 비접촉 식별장치", "10-0474473", "2005.02", "한국"),
]

CERTS = [
    ("혁신제품 지정 (IoT 스마트 안전고리 후크꼭)", "산업통상자원부", "2025.06 – 2028.06"),
    ("연구개발서비스업 신고", "과학기술정보통신부", "2021"),
    ("KGMP 인증", "", "2021"),
    ("ISO 14001 인증", "", "2020"),
    ("ISO 9001 인증", "", "2017"),
    ("가족친화인증", "", "2017"),
    ("기업부설연구소 인정", "한국산업기술진흥협회", "2016 –"),
    ("K-Global 300 선정", "미래창조과학부", "2015"),
]

HISTORY = [
    ("2025", [("6", "후크꼭 조달청 혁신제품 선정"), ("9", "대한민국 안전산업박람회 참가, 엘세이프큐 6종 전시"), ("10", "SK브로드밴드 후크꼭·확인꼭·알림꼭 납품 수주"), ("12", "KT서비스 버킷차 안전고리 체결감지 알람 디바이스 납품 수주")]),
    ("2024", [("9", "엘세이프큐 스마트 산업안전제품 6종 출시")]),
    ("2023", [("11", "수자원공사 안전보건전시회 참가")]),
    ("2022", [("9", "대전브랜드 공동브랜딩 업무협약")]),
    ("2021", [("10", "제2연구소 확장"), ("11", "KGMP 인증 획득")]),
    ("2020", [("11", "기술산업 및 경제 육성을 위한 업무협약"), ("12", "ISO 14001 인증 획득")]),
    ("2019", [("1", "한신에스메카 435호 본사 이전"), ("5", "Pressao Medical NDA 체결"), ("6", "현대 L&C NDA 체결"), ("8", "SK텔레콤, ADT NDA 체결")]),
    ("2018", [("5", "미나엘 서울인증어워드 선정"), ("7", "미나엘 HIT 500 선정")]),
    ("2017", [("5", "ETRI 융합센터 13동 입주"), ("8", "ISO 9001 인증 획득"), ("12", "가족친화인증 획득")]),
    ("2016", [("4", "기업부설연구소 설립")]),
    ("2015", [("1", "창업아카데미 캠프 수상"), ("4", "(주)엘센 법인 창업 (ETRI 연구원 창업)"), ("4", "벤처기업 인증"), ("5", "ETRI 11동 입주"), ("12", "K-Global 300 선정")]),
]

VIDEOS = [
    ("o7Ymb85aAPc", "엘세이프큐 스마트 산업안전 제품 홍보", "제품소개"),
    ("6ebkny1OHhY", "후크꼭 사용 영상", "제품소개"), ("NQXHkP2NkGA", "헬멧꼭 사용 영상", "제품소개"),
    ("oId696noqWw", "확인꼭 사용 영상", "제품소개"), ("erzi8WIh3Ig", "알림꼭 사용 영상 (안전고리·안전모 연동)", "제품소개"),
    ("mFUoQnbb984", "알림꼭 사용 영상 (변위계 사이렌 연동)", "제품소개"), ("mOhmlYofIsg", "버팀꼭 사용 영상", "제품소개"),
    ("BwKZFa3xvgM", "닫힘꼭 사용 영상", "제품소개"),
    ("U7n9DG5iqCs", "(주)엘센 회사소개 영상", "회사소개"), ("pgzQBOR2Qis", "(주)엘센 회사소개 영상 2", "회사소개"),
    ("shzdibWSojw", "미나엘 국내 홍보 영상", "미나엘"), ("h-6gim3pmYs", "미나엘 Call 홍보 영상", "미나엘"),
    ("UDDKAj9v2VM", "미나엘 해외 홍보 영상 (영문)", "미나엘"), ("9dv4DFfHO8M", "미나엘 해외 홍보 영상 (중문)", "미나엘"),
    ("QTmBZrOtFEs", "미나엘 Wahh Wahh 홍보 영상 (영문)", "미나엘"), ("nDrZSXzjo58", "미나엘 Wahh Wahh 홍보 영상 (국문)", "미나엘"),
    ("vel_J7MjhXA", "미나엘 와디즈 홍보 영상", "미나엘"),
]

PLAY = '<span class="play"><svg width="16" height="18" viewBox="0 0 16 18" aria-hidden="true"><path d="M2 1l13 8-13 8z" fill="#fff"/></svg></span>'

CONTACT_BAND = f'''<section class="band cta-band"><div class="wrap">
<style>.cta-band{{background:linear-gradient(180deg,var(--skyL),var(--skyM))}}.cta-band .wrap{{display:flex;justify-content:space-between;gap:24px;align-items:center;flex-wrap:wrap}}.cta-band p{{margin:8px 0 0;color:var(--mute)}}</style>
<div><h2>도입·견적이 필요하신가요?</h2><p>대표전화 {PHONE} · 평일 10:00 ~ 17:00 · {MAIL}</p></div>
<div class="btns" style="margin:0"><a class="btn o" href="contact.html">문의하기</a><a class="btn w" href="{KAKAO}">카카오톡 채널</a></div>
</div></section>'''


# ───────────────────────── 홈 ─────────────────────────
home = f'''<style>
.hero{{background:linear-gradient(180deg,var(--skyL),var(--bg));padding:clamp(40px,6vw,80px) max(5vw,16px)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4vw,56px);align-items:center}}
.hero h1{{font-size:clamp(34px,5vw,54px);font-weight:800;letter-spacing:-.03em;line-height:1.08}}
.hero p{{font-size:17px;color:var(--mute);max-width:46ch;margin:18px 0 0}}
.kick{{font-weight:700;color:var(--teal);margin-bottom:14px;display:block}}
.facts{{background:var(--skyM)}}.facts .wrap{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}}
.facts div{{padding:20px max(2vw,14px);border-left:1px solid rgba(31,111,166,.18)}}.facts div:first-child{{border-left:0}}
.facts b{{display:block;color:var(--teal);font-size:clamp(22px,2.6vw,30px);font-weight:800;line-height:1.1}}.facts span{{font-size:14px;color:var(--mute)}}
.sec-h{{display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:center;margin-bottom:32px}}
.sec-h h2{{font-size:clamp(34px,5vw,56px);letter-spacing:-.01em;font-weight:800}}.sec-h h2 b{{color:var(--teal)}}
.sec-h p{{margin:0;color:var(--mute);font-size:17px}}
.big2{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}}
.big2 a{{position:relative;display:block;border-radius:18px;overflow:hidden;text-decoration:none;min-height:320px;background:var(--card);border:1px solid var(--line)}}
.big2 img{{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block}}
.big2 .tx{{padding:20px 76px 22px 22px}}.big2 .tx b{{font-size:22px;display:block}}.big2 .tx span{{color:var(--mute);font-size:15px}}
.big2 .go{{position:absolute;right:18px;bottom:18px;width:44px;height:44px;border-radius:50%;background:var(--teal);display:grid;place-items:center;color:#fff;font-size:20px}}
.mini{{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}}.mini a{{padding:10px 16px;border:1px solid var(--line);border-radius:99px;text-decoration:none;font-weight:600;font-size:15px;background:var(--card)}}.mini a:hover{{border-color:var(--teal);color:var(--teal)}}
.sol{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}}
.sol a{{text-align:center;padding:24px 16px;text-decoration:none;border-left:1px solid var(--line)}}.sol a:first-child{{border-left:0}}
.sol img{{width:72px;height:72px;object-fit:contain}}.sol b{{display:block;margin-top:14px;font-size:18px}}.sol span{{font-size:14px;color:var(--mute)}}
.sol a:hover b{{color:var(--teal)}}
@media(max-width:760px){{.hero .wrap,.big2{{grid-template-columns:1fr}}.facts .wrap{{grid-template-columns:1fr 1fr}}.facts div:nth-child(3){{border-left:0}}.sec-h{{grid-template-columns:1fr;gap:8px}}}}
@media(max-width:560px){{.sol{{grid-template-columns:1fr}}.sol a{{border-left:0;border-top:1px solid var(--line)}}.sol a:first-child{{border-top:0}}}}
</style>
<section class="hero"><div class="wrap">
  <div>
    <span class="kick">ETRI 연구원 창업기업 · IoT 스마트센서 디바이스</span>
    <h1>현장의 신호를 읽어<br>사람을 지킵니다</h1>
    <p>엘센은 센서와 회로를 직접 설계하고, 디바이스부터 게이트웨이와 앱까지 만드는 회사입니다. 고소작업 현장의 안전고리에서 집 안의 작은 무드등까지, 놓치기 쉬운 신호를 사람에게 전합니다.</p>
    <div class="btns"><a class="btn o" href="contact.html">도입·견적 문의</a><a class="btn w" href="elsafeq.html">엘세이프큐 보기</a></div>
  </div>
  <img class="pic shadow" src="img/hero-hook.jpg" width="1600" height="839" alt="파이프에 걸린 스마트 안전고리 후크꼭, 체결 상태를 알리는 초록 불이 켜져 있다">
</div></section>
<section class="facts" aria-label="주요 사실"><div class="wrap">
  <div><b>2015</b><span>ETRI 연구원 창업</span></div>
  <div><b>16건</b><span>등록 특허 (한국·중국·일본)</span></div>
  <div><b>혁신제품</b><span>후크꼭 지정 2025–2028</span></div>
  <div><b>6종</b><span>엘세이프큐 산업안전 라인업</span></div>
</div></section>
<section class="band"><div class="wrap">
  <div class="sec-h"><h2><b>P</b>RODUCT</h2><p>사물인터넷 서비스를 위한 스마트 센서 디바이스를 고객이 요구하는 대로 설계하고 제작해, 믿을 수 있는 데이터를 빠르게 공급합니다.</p></div>
  <div class="big2">
    <a href="elsafeq.html"><img src="img/video-elsafeq.jpg" alt="엘세이프큐 스마트 안전장비: 스마트 안전고리, 웨어러블, 턱끈 디바이스, 경광등" loading="lazy"><div class="tx"><span class="tag" style="margin:0 0 8px">B2B · 산업안전</span><b>엘세이프큐 ElsafeQ</b><span>안전고리·안전모·기울임·개구부를 지켜보는 스마트 산업안전 시스템</span></div><span class="go" aria-hidden="true">→</span></a>
    <a href="minael.html"><img src="img/minael-desk.jpg" alt="책상 위의 미나엘" loading="lazy"><div class="tx"><span class="tag" style="margin:0 0 8px">B2C · 스마트 무드등</span><b>미나엘 Minael</b><span>전화와 메시지를 소리 대신 빛으로 알려 주는 무드등</span></div><span class="go" aria-hidden="true">→</span></a>
  </div>
  <div class="mini"><a href="healthcare.html">IoT 헬스케어 디바이스</a><a href="environment.html">IoT 환경케어 디바이스</a><a href="technology.html">IoT 센서기술</a></div>
</div></section>
<section class="band soft"><div class="wrap">
  <div class="sec-h"><h2><b>S</b>OLUTION</h2><p>센서 데이터를 모으고 이해해, 건강과 현장 안전을 지키는 AIoT 서비스를 제공합니다.</p></div>
  <div class="sol">
    <a href="aiot.html#health"><img src="img/ico-health.png" alt=""><b>스마트 헬스케어</b><span>체온·맥박으로 건강 이상 신호 확인</span></a>
    <a href="aiot.html#safety"><img src="img/ico-env.png" alt=""><b>스마트 재난안전</b><span>가스·화재·현장 위험 사전 감지</span></a>
    <a href="aiot.html#platform"><img src="img/ico-platform.png" alt=""><b>스마트 플랫폼</b><span>데이터 수집·분석과 맞춤 서비스</span></a>
  </div>
</div></section>
{CONTACT_BAND}'''
page("index.html", None, "엘센", "(주)엘센은 ETRI 연구원 창업기업으로, 스마트 산업안전 시스템 엘세이프큐와 빛 알림 무드등 미나엘을 만드는 IoT 센서 디바이스 기업입니다.", home, hero=True)


# ───────────────────────── 회사소개 ─────────────────────────
about = '''<style>
.letter p{margin:0 0 14px;font-size:17px}.sign{font-weight:700;margin-top:20px}
.founder{background:var(--skyL);border:1px solid var(--line);border-radius:16px;padding:28px}
.founder .role{color:var(--teal);font-weight:700;font-size:14px}.founder h3{font-size:24px;margin:6px 0 12px}.founder p{margin:0 0 10px;color:var(--mute);font-size:15px}
.vals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px}
.vals div{border-top:3px solid var(--teal);padding-top:12px}.vals b{display:block;font-size:18px}.vals span{font-size:15px;color:var(--mute)}
.ab{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(28px,5vw,64px);align-items:start}
@media(max-width:860px){.ab{grid-template-columns:1fr}.vals{grid-template-columns:1fr}}
</style>
<section class="band"><div class="wrap ab">
  <div class="letter">
    <h2 style="margin-bottom:22px">미래를 나누는 회사가 되겠습니다</h2>
    <p>안녕하십니까, 주식회사 엘센 대표 정진미입니다.</p>
    <p>엘센은 2015년 한국전자통신연구원(ETRI) 연구원이 세운 회사입니다. 연구실에서 다듬은 센서 기술을 사람들이 손에 쥐고 쓰는 제품으로 만들자는 뜻에서 출발했습니다.</p>
    <p>그 뜻은 지금 두 곳에서 자라고 있습니다. 높은 곳에서 일하는 분들의 안전고리 체결을 지켜보는 엘세이프큐, 그리고 소리 대신 빛으로 소식을 전하는 미나엘입니다. 둘 다 현장과 생활 속에서 만난 분들의 이야기에서 시작했습니다.</p>
    <p>저희 사훈은 성실, 공의, 정직입니다. 약속한 성능을 지키고, 문제가 생기면 숨기지 않고 고객과 함께 풀어 가겠습니다. 함께하는 모든 분들과 미래를 나누는 회사가 되겠습니다.</p>
    <p class="sign">주식회사 엘센 대표 정진미</p>
    <span class="draft">초안 · 대표님 확인 전 문안</span>
  </div>
  <aside class="founder" aria-label="창업자 소개">
    <span class="role">창업자 · 기술자문</span>
    <h3>박지만</h3>
    <p>한국전자통신연구원(ETRI)에서 24년간 책임연구원으로 일하며, 2000년대 초 전국호환 교통카드의 통합 단말기 개발 과제를 이끌었습니다.</p>
    <p>2015년 연구 성과를 제품으로 옮기기 위해 엘센을 창업했고, 센서 장치·대면적 압력센서·추락 및 낙상 감지 등 엘센 핵심 특허의 발명자입니다.</p>
    <p>현재 청주대학교 교수로 재직하며 엘센의 기술자문을 맡고 있습니다.</p>
  </aside>
</div></section>
<section class="band soft"><div class="wrap">
  <h2>미래에 큰 나무가 되어 나눔이 있는 기업</h2>
  <p class="lead">사명 엘센과 제품 미나엘('미래를 나누는 엘센')은 같은 뜻에서 나왔습니다.</p>
  <div class="vals">
    <div><b>World's Best</b><span>세계 최고의 IoT 스마트 센서 디바이스 & 서비스 기업</span></div>
    <div><b>Customized</b><span>Time to Market, 고객 맞춤형 칩 모듈 & 디바이스 제품</span></div>
    <div><b>Together</b><span>함께하는 사람과 기업에 Joy Dream (이익 공유)</span></div>
  </div>
  <div class="two" style="margin-top:48px">
    <div><h3>CI</h3><p class="lead" style="font-size:16px">사람의 얼굴과 e를 품은 나무 심볼은 사람을 향한 기술, 그리고 함께 자라는 회사를 뜻합니다. 슬로건은 The Smart Sensor입니다.</p></div>
    <div style="background:#fff;padding:28px;border:1px solid var(--line)"><img src="img/logo.png" alt="elssen The Smart Sensor 로고" width="616" height="229" style="width:100%;height:auto"></div>
  </div>
</div></section>
''' + CONTACT_BAND
page("about.html", "company", "CEO 인사말", "엘센 대표 인사말, 창업자 소개, 비전과 CI", about,
     lead="ETRI 연구원 창업기업 엘센이 걸어가는 방향을 소개합니다.")

hist_html = "".join(
    f'<div class="yr"><h3>{y}</h3><ul>' + "".join(f'<li><em>{m}월</em><span>{t}</span></li>' for m, t in it) + "</ul></div>"
    for y, it in HISTORY)
history = f'''<style>
.tl{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px 32px}}
.yr{{border-top:2px solid var(--ink);padding-top:12px}}.yr h3{{font-size:28px;font-weight:800;margin-bottom:8px;color:var(--teal)}}
.yr ul{{list-style:none;padding:0;margin:0}}.yr li{{display:grid;grid-template-columns:3.2em 1fr;gap:6px;padding:5px 0;font-size:15px}}
.yr li em{{font-style:normal;color:var(--mute);font-variant-numeric:tabular-nums}}
@media(max-width:860px){{.tl{{grid-template-columns:1fr 1fr}}}}@media(max-width:560px){{.tl{{grid-template-columns:1fr}}}}
</style>
<section class="band"><div class="wrap"><div class="tl">{hist_html}</div></div></section>'''
page("history.html", "company", "연혁", "엘센 연혁 2015–2025", history,
     lead="도전정신과 합리적 경영 노하우로 걸어온 길, 앞으로도 함께하겠습니다.")

pat_rows = [(n, f'<span class="nw">{no}</span>', f'<span class="nw">{d}</span>', c) for n, no, d, c in PATENTS]
cert_rows = [(n, o or "-", f'<span class="nw">{d}</span>') for n, o, d in CERTS]
certs = f'''<section class="band"><div class="wrap">
  <h2>인증·지정</h2>
  <div class="tbl">{tbl(["인증·지정", "발급", "시기"], cert_rows)}</div>
</div></section>
<section class="band soft"><div class="wrap">
  <h2>등록 특허 16건</h2>
  <p class="lead">센서 장치, 압력센서, 낙상 감지, 공기질 개선, RFID와 신호처리 칩까지. 한국·중국·일본에 등록돼 있습니다.</p>
  <div class="tbl">{tbl(["발명의 명칭", "등록번호", "등록일", "국가"], pat_rows)}</div>
</div></section>'''
page("certs.html", "company", "특허·인증", "엘센 등록 특허 16건과 인증 현황", certs,
     lead="엘센의 기술력은 국내외 특허와 공인 인증으로 검증받았습니다.")

partners = '''<style>
.pt{display:grid;grid-template-columns:200px 1fr;gap:20px;padding:28px 0;border-bottom:1px solid var(--line)}
.pt h3{color:var(--teal)}.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 16px;font-weight:600}
@media(max-width:640px){.pt{grid-template-columns:1fr;gap:12px}}
</style>
<section class="band"><div class="wrap">
  <h2>고객사와 더불어 성장하는 엘센</h2>
  <p class="lead">국내외 기업·기관과 전략적 파트너십을 맺고, 다각적인 협력으로 최상의 만족을 드리고 있습니다.</p>
  <div class="pt"><h3>연구기관</h3><div class="chips"><span>한국전자통신연구원 ETRI</span></div></div>
  <div class="pt"><h3>공공기관</h3><div class="chips"><span>중소벤처기업부</span><span>창업진흥원</span><span>정보통신산업진흥원 NIPA</span><span>대전테크노파크</span><span>대전창조경제혁신센터</span><span>대전정보문화산업진흥원 DICIA</span></div></div>
  <div class="pt" style="border-bottom:0"><h3>기업</h3><div class="chips"><span>SLP TECH</span><span>(주)파트넷</span></div></div>
</div></section>
''' + CONTACT_BAND
page("partners.html", "company", "파트너", "엘센과 함께하는 연구기관, 공공기관, 기업", partners,
     lead="엘센과 함께하는 주요 파트너와 지원기관을 소개합니다.")


# ───────────────────────── 제품 ─────────────────────────
cfg = [("고소 작업", "후크꼭", "알림꼭", "반경 15m 안 음성 경고가 필요할 때"),
       ("고소 작업 (일반 현장)", "후크꼭", "확인꼭 + 알림꼭", "차량 외 일반 작업 환경"),
       ("작업자 안전모", "헬멧꼭", "확인꼭 + 알림꼭", "개인 보호장비에 부착"),
       ("기울임 감지만", "버팀꼭 (일반형)", "관제 시 알림꼭", "단순 경고"),
       ("기울임 감지 + 관리", "버팀꼭 (고급형)", "", "음성 경고와 관제 모두"),
       ("현장 경고 알람", "알림꼭", "관제 시 알림꼭 추가", "기울임 감지 시 전체 알림"),
       ("개구부 닫힘 감지", "닫힘꼭", "", "통신형은 별도 문의")]
eq_cards = "".join(
    f'<a class="card" href="#{k}" style="text-decoration:none"><img class="ph" src="img/{k}.jpg" alt="{n}" loading="lazy"><div><h3>{n}</h3><span class="en">{en}</span></div><p>{sub}</p></a>'
    for k, n, en, m, sub, d, pts, sp in EQ)
eq_rows = "".join(
    f'''<article class="prod-row" id="{k}"><img class="ph" src="img/{k}.jpg" alt="{n} 제품 사진" loading="lazy">
<div><span class="tag">{sub}</span><h2>{n} <span style="font-size:18px;color:var(--mute);font-weight:600">{en} · {m}</span></h2>
<p class="lead">{d}</p><ul class="points">{"".join(f"<li>{p}</li>" for p in pts)}</ul>{spec(sp)}</div></article>'''
    for k, n, en, m, sub, d, pts, sp in EQ)
elsafeq = f'''<section class="band"><div class="wrap two">
  <div>
    <span class="tag">B2B · 스마트 산업안전 시스템</span>
    <h2>현장 관리자의 눈을<br>센서가 대신합니다</h2>
    <p class="lead">안전고리 체결, 안전모 착용, 가시설물 기울임, 개구부 개폐. 사람이 일일이 확인하던 일을 센서가 지켜보고, 위험하면 빛과 소리로 바로 알립니다. 실제 현장 테스트를 거쳐 기업 고객에게 공급하고 있습니다.</p>
    <ul class="points"><li><b>체결 상태 4단계</b> — 체결 · 미체결 · 주의 체결 · 몸 체결을 LED로 구분</li><li><b>현장 경보</b> — 미체결이나 위험 기울임이면 알림꼭이 음성·경광등으로 경고</li><li><b>관리자 모니터링</b> — 작업자 앱과 관리자 앱으로 체결 기록과 기기 상태 확인</li></ul>
  </div>
  <a href="https://www.youtube.com/watch?v=o7Ymb85aAPc" style="position:relative;display:block"><img class="pic shadow" src="img/video-elsafeq.jpg" width="900" height="506" alt="엘세이프큐 소개 영상 보기"><span class="play" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:68px;height:68px">{PLAY[19:]}</a>
</div></section>
<section class="band soft"><div class="wrap"><h2>라인업 6종</h2><div class="grid3" style="margin-top:24px">{eq_cards}</div></div></section>
<section class="band"><div class="wrap">{eq_rows}
  <p class="small">공통: KC 인증 · 사용온도 -10 ~ +50℃ · 사용습도 20 ~ 80%RH. 후크꼭·헬멧꼭·확인꼭은 5V, 15W 이하 충전기로 충전해 주세요.</p>
</div></section>
<section class="band soft"><div class="wrap">
  <h2>현장별 구성 안내</h2>
  <p class="lead">현장 상황에 따라 연결 방식과 구성품이 달라집니다. 감지 대상에 맞춰 장치를 고르고, 경고가 필요하면 알림꼭을 더하세요.</p>
  <div class="tbl">{tbl(["현장 상황", "필요한 장치", "추가 구성품", "특징"], [(f"<b>{a}</b>", b, c, d) for a, b, c, d in cfg])}</div>
</div></section>
{CONTACT_BAND}'''
page("elsafeq.html", "product", "엘세이프큐 ElsafeQ", "후크꼭·헬멧꼭·확인꼭·알림꼭·버팀꼭·닫힘꼭, 엘센의 스마트 산업안전 시스템", elsafeq,
     lead="안전한 산업현장을 만드는 엘센의 스마트 산업안전제품 시스템입니다.")

minael = f'''<section class="band"><div class="wrap two">
  <img class="pic shadow" src="img/minael-signal.jpg" width="900" height="1018" alt="스마트폰 앱과 연결된 미나엘. 빛 알람 무드등, 무드등 타이머, 온습도 확인">
  <div>
    <span class="tag">B2C · 스마트 무드등</span>
    <h2>소리 대신 빛으로 알려 주는<br>미나엘 Minael</h2>
    <p class="lead">미나엘은 '미래를 나누는 엘센'의 줄임말입니다. 소리를 듣기 어려운 분들도 소식을 놓치지 않도록 빛으로 알리는 데서 출발했습니다. 스마트폰과 연결해 쓰는 손바닥만 한 무드등입니다.</p>
    <ul class="feat">
      <li><i>1</i><div><b>빛 알림</b><span>전화가 오면 파란 불, 카톡·문자가 오면 초록 불로 알려 줍니다. 아기를 재울 때나 집중할 때도 조용히.</span></div></li>
      <li><i>2</i><div><b>온도·습도 확인</b><span>온습도와 불쾌지수를 실시간으로 보고, 일·주·월 그래프로 기록합니다.</span></div></li>
      <li><i>3</i><div><b>안부 메시지</b><span>정한 시간 동안 한 번도 터치하지 않으면 미리 정한 번호로 문자를 보냅니다.</span></div></li>
      <li><i>4</i><div><b>터치 무드등 · 충전식</b><span>앱 7단계·터치 3단계 밝기와 타이머. 약 2시간 충전으로 최대 5일 (조명 미사용 시).</span></div></li>
    </ul>
    <div class="btns"><a class="btn o" href="{STORE}">네이버 스마트스토어에서 구매</a><a class="btn w" href="https://play.google.com/store/apps/details?id=com.elssen.minaelapp">미나엘 앱 (Android)</a></div>
  </div>
</div></section>
<section class="band sky"><div class="wrap">
  <h2>생활 속 미나엘</h2>
  <div class="grid2" style="margin-top:24px">
    <img class="pic" src="img/minael-desk.jpg" width="1600" height="763" alt="공부하는 책상 위의 미나엘" loading="lazy" style="height:100%;object-fit:cover">
    <img class="pic" src="img/minael-room.jpg" width="900" height="507" alt="거실 탁자 위에서 은은하게 빛나는 미나엘" loading="lazy" style="height:100%;object-fit:cover">
  </div>
  <div class="two" style="margin-top:36px">
    <img class="pic" src="img/minael-colors.jpg" width="700" height="699" alt="핑크·그린·블루 세 가지 색상의 미나엘" loading="lazy" style="max-width:460px">
    <div><h3>제품 정보</h3>
      {spec([("모델", "ME1-S"), ("인증", "KC"), ("연결", "스마트폰 BLE"), ("충전", "약 2시간"), ("사용", "최대 5일 (조명 미사용)"), ("밝기", "앱 7단계 / 터치 3단계")])}
      <p class="small" style="margin-top:14px">조명 사용 중이나 충전 중에는 온습도 값에 오차가 생길 수 있습니다. 정품 충전기를 사용하고, 물이 닿지 않는 곳에 두세요.</p>
    </div>
  </div>
</div></section>'''
page("minael.html", "product", "미나엘 Minael", "전화와 메시지를 빛으로 알려 주는 스마트 무드등 미나엘", minael,
     lead="웰빙 라이프의 시작, 빛으로 알리는 IoT 무드등입니다.")


def rows(items):
    out = []
    for img, name, kind, desc, feats in items:
        pic = (f'<img class="ph" src="img/{img}" alt="{name}" loading="lazy">' if img
               else '<div class="noimg"><img src="img/ico-env.png" alt=""></div>')
        out.append(f'''<article class="prod-row">{pic}<div><h2 style="font-size:26px">{name}<span class="pill">{kind}</span></h2>
<p class="lead">{desc}</p><div class="tbl" style="margin-top:16px">{tbl(["주요 기능", "설명"], feats)}</div></div></article>''')
    return "".join(out)


health = f'''<section class="band"><div class="wrap">
<p class="lead" style="margin:0 0 8px">IoT 헬스·의료 센서 디바이스는 엘센이 직접 설계하고 제작합니다. 최적화한 회로로 체온·맥박 같은 데이터를 정확하게 측정해, 몸의 이상 신호를 빠르게 감지하고 대처할 수 있게 합니다.</p>
{rows([
    ("fevercare.jpg", "IoT 스마트 체온계 피버케어", "소비자", "스마트폰 앱으로 실시간 체온을 확인하는 IoT 스마트 체온계입니다.",
     [("실시간 체온 측정·모니터링", "시간·일·주별 체온 그래프"), ("다양한 알람", "체온, 투약, 패치 교체 시간 알람"), ("부가 서비스", "메모, 주변 병원 찾기"), ("구성원 체온 관리", "가족 구성원별 프로필로 체계적 관리")]),
    ("watch.jpg", "IoT 낙상감지 웨어러블 스마트 워치", "산업", "건설 현장 작업자의 낙상·추락을 감지해 빠른 사고 대처를 돕는 웨어러블입니다.",
     [("위험 알람", "작업자의 체온, 맥박, 움직임 위험 알림"), ("현장 환경 알람", "온습도, 냄새 등 산업 현장 환경 알림"), ("위험지역 출입통제", "작업자 위험지역 출입 시 안전 알람")]),
])}
</div></section>{CONTACT_BAND}'''
page("healthcare.html", "product", "IoT 헬스케어", "엘센 IoT 헬스케어 센서 디바이스: 피버케어, 낙상감지 스마트 워치", health,
     lead="체온·맥박·낙상을 감지하는 헬스·의료 센서 디바이스입니다.")

env = f'''<section class="band"><div class="wrap">
<p class="lead" style="margin:0 0 8px">가스·화재·질식처럼 산업 환경에서 생길 수 있는 재난을 미리 막고, 집 안의 쾌적한 생활 환경을 만드는 제품들입니다. 미나엘도 환경케어 제품군에 속합니다. <a href="minael.html">미나엘 보기 →</a></p>
{rows([
    (None, "IoT 스마트 융복합 홈케어 디바이스", "소비자", "온습도·미세먼지·화재·냄새를 감지해 사고를 예방하고 앱으로 알려 주는 스마트 제품입니다.",
     [("온습도 측정·화재 감지", "위험 상황 알림, 졸음 수치와 새집증후군 환경 데이터 제공"), ("센서 모니터링 알람", "실시간 모니터링으로 위험 감지"), ("디스플레이", "온습도와 각종 상황을 한눈에 확인"), ("LED·소리 알람", "LED와 소리 감지로 위험 상황을 빠르게 알림"), ("스마트 앱", "온습도·미세먼지 데이터 관리")]),
    (None, "IoT 스마트 모듈형 가스센서 디바이스", "소비자·산업", "공기청정·가스 감지·미세먼지 감지 모듈을 조합해 쓰는 환경 감지기입니다.",
     [("환경 데이터 감지", "온습도, 화재, 가스를 실시간 감지해 위험 알림"), ("디스플레이", "온습도·가스 데이터 확인"), ("모듈형 설계", "원하는 감지 방식을 골라 조합"), ("스마트 앱", "산업·주거 환경을 실시간 파악")]),
    (None, "IoT 스마트 가스/화재 감지기", "산업", "가스·화재 위험이 있는 작업장에서 신속한 감지로 재난을 막는 스마트 IoT 제품입니다.",
     [("실시간 감지", "지속적인 가스·화재 감시 측정"), ("스마트 알림", "실시간 감지와 예방 알림"), ("멀티 커넥트", "엘센의 다양한 IoT 기기와 연동, 센서 확장")]),
])}
</div></section>{CONTACT_BAND}'''
page("environment.html", "product", "IoT 환경케어", "엘센 IoT 환경케어 센서 디바이스: 홈케어, 모듈형 가스센서, 가스/화재 감지기", env,
     lead="가스·화재·공기질을 감지하는 환경·안전 센서 디바이스입니다.")

tech = f'''<style>
.flow{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:28px}}
.flow div{{background:var(--card);border:1px solid var(--line);padding:22px;position:relative}}
.flow div:first-child{{border-radius:14px 0 0 14px}}.flow div:last-child{{border-radius:0 14px 14px 0}}.flow div+div{{border-left:0}}
.flow em{{font-style:normal;font-size:13px;color:var(--mute)}}.flow b{{display:block;font-size:18px;color:var(--teal);margin:4px 0}}.flow span{{font-size:14px;color:var(--mute)}}
@media(max-width:860px){{.flow{{grid-template-columns:1fr 1fr}}.flow div{{border:1px solid var(--line)!important;border-radius:0!important}}}}
</style>
<section class="band"><div class="wrap">
  <h2>칩부터 앱까지 직접 만듭니다</h2>
  <ul class="points">
    <li>IoT의 핵심인 소형화·저전력화·안정화를 갖춘 신호처리 기술을 보유하고, 관련 국내외 특허를 확보했습니다.</li>
    <li>시장이 요구하는 헬스·의료, 환경·안전 분야의 IoT 센서 모듈과 디바이스 시스템을 설계·제작합니다.</li>
    <li>센서 디바이스, 유무선 게이트웨이, 모바일 앱까지 이어지는 맞춤형 시스템을 구축합니다.</li>
  </ul>
  <div class="flow">
    <div><em>01</em><b>신호처리 칩</b><span>엘센이 설계한 바이오(PPG·ECG) 센서 신호처리 칩</span></div>
    <div><em>02</em><b>센서 보드·디바이스</b><span>회로·PCB 설계, 웨어러블과 산업안전 기기</span></div>
    <div><em>03</em><b>게이트웨이</b><span>Observer · Serial · Control board, 무선 연동</span></div>
    <div><em>04</em><b>모니터링 앱</b><span>실시간 알림과 기록, 관리자 화면</span></div>
  </div>
</div></section>
<section class="band soft"><div class="wrap two">
  <div><h2>다음 단계, AIoT</h2><p class="lead">IoT가 현실을 읽는 감각이라면 AI는 그것을 이해하는 두뇌입니다. 엘센은 오랫동안 만들어 온 센서와 현장 경험 위에 AI를 더해, 센서 데이터를 스스로 해석하는 AIoT 기업으로 나아가고 있습니다.</p>
  <div class="btns"><a class="btn w" href="aiot.html">AIoT 서비스 보기</a><a class="btn w" href="certs.html">특허 16건 보기</a></div></div>
  <img class="pic shadow" src="img/hook.jpg" width="500" height="793" alt="스마트 안전고리 후크꼭 렌더링" loading="lazy" style="max-width:340px;justify-self:center;background:#fff">
</div></section>'''
page("technology.html", "product", "IoT 센서기술", "엘센의 IoT 센서 신호처리 기술과 시스템 구축 역량", tech,
     lead="센서 신호처리 칩부터 디바이스, 게이트웨이, 앱까지 하나의 시스템으로 설계합니다.")


# ───────────────────────── AIoT ─────────────────────────
def svc(id_, icon, title, sub, desc, items, alt=False):
    cards = "".join(f'<div class="card"><b>{a}</b><p>{b}</p></div>' for a, b in items)
    return f'''<section class="band{' soft' if alt else ''}" id="{id_}"><div class="wrap">
  <div style="display:flex;gap:18px;align-items:center"><img src="img/{icon}" alt="" width="64" height="64" style="width:64px;height:64px;object-fit:contain"><div><h2>{title}</h2><p class="small" style="margin:4px 0 0;font-size:15px">{sub}</p></div></div>
  <p class="lead">{desc}</p>
  <div class="grid2" style="margin-top:24px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">{cards}</div>
</div></section>'''


aiot = (svc("health", "ico-health.png", "스마트 헬스케어", "헬스장, 병원, 학교, 공공기관 등 헬스케어 서비스 제공",
            "체온·맥박 등 몸의 이상 신호를 바탕으로 사용자의 건강 상태를 파악하고, 고열·오한 같은 이상 증세를 빠르게 알아내 감염을 미리 막는 시스템을 제공합니다.",
            [("다양한 진단 환경", "헬스장, 병원, 학교, 공공기관"), ("실시간 체온·맥박", "신체 이상 신호로 건강 상태 파악"), ("감염 예방", "고열·오한 등 이상 증세 체크"), ("과학적 진단", "건강 상태를 신속하게 파악")])
        + svc("safety", "ico-env.png", "스마트 재난안전", "산업현장, 화재위험지역 등 재난예방 서비스 제공",
              "온습도, 연기·불꽃 감지, 휘발성 유기화합물 같은 재난 이상 신호로 산업 환경을 파악하고, 재난이 일어나기 전에 막을 수 있도록 모니터링합니다.",
              [("안전한 산업환경", "공사현장과 위험지역에 최적화"), ("가스·화재 예방", "연기·불꽃, 휘발성 유기화합물 감지"), ("실시간 온습도", "최적화된 환경 감시"), ("모니터링", "재난 예방 모니터링 시스템")], alt=True)
        + svc("platform", "ico-platform.png", "스마트 플랫폼", "헬스케어·의료, 환경·안전 데이터를 체계적으로 관리하는 맞춤형 서비스",
              "다양한 헬스·환경 데이터를 정확하게 수집하고 저장해, 사용자에게 맞는 정보와 콘텐츠를 제공하는 스마트 IoT 플랫폼입니다.",
              [("스마트 시스템", "안전한 헬스·환경 서비스 기반"), ("정확한 데이터 수집", "헬스·환경 데이터 수집과 저장"), ("최적화된 정보", "사용자 데이터 기반 정보 제공"), ("맞춤 콘텐츠", "데이터로 만드는 맞춤 서비스")])
        + CONTACT_BAND)
page("aiot.html", "aiot", "AIoT 서비스", "엘센 AIoT 서비스: 스마트 헬스케어, 스마트 재난안전, 스마트 플랫폼", aiot,
     lead="센서 데이터를 모으고 이해해, 건강과 현장 안전을 지킵니다.")
# AIoT 탭은 같은 페이지 안의 구역으로 이동합니다.


# ───────────────────────── 고객센터 ─────────────────────────
vcards = "".join(
    f'<a class="vc" href="https://www.youtube.com/watch?v={i}">{PLAY}<span><b>{escape(t)}</b><span>{c}</span></span></a>'
    for i, t, c in VIDEOS)
videos = f'''<style>
.play{{flex:none;width:44px;height:44px;border-radius:50%;background:var(--org);display:grid;place-items:center}}
.vg{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:28px}}
.vc{{display:flex;gap:14px;align-items:center;padding:16px;border:1px solid var(--line);border-radius:12px;text-decoration:none;background:var(--card)}}
.vc:hover{{border-color:var(--teal)}}.vc b{{display:block;font-size:15px}}.vc span span{{font-size:13px;color:var(--mute)}}
@media(max-width:860px){{.vg{{grid-template-columns:1fr 1fr}}}}@media(max-width:560px){{.vg{{grid-template-columns:1fr}}}}
</style>
<section class="band"><div class="wrap">
  <a href="https://www.youtube.com/watch?v=o7Ymb85aAPc" style="position:relative;display:block;max-width:860px"><img class="pic shadow" src="img/video-elsafeq.jpg" width="900" height="506" alt="엘세이프큐 스마트 안전장비 소개 영상"><span class="play" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:72px;height:72px"><svg width="22" height="24" viewBox="0 0 16 18" aria-hidden="true"><path d="M2 1l13 8-13 8z" fill="#fff"/></svg></span></a>
  <div class="vg">{vcards}</div>
  <p class="small" style="margin-top:18px">영상은 엘센 유튜브 채널에서 열립니다.</p>
</div></section>'''
page("videos.html", "support", "홍보영상", "엘센 제품 사용 영상과 회사소개 영상", videos,
     lead="제품이 현장에서 어떻게 동작하는지 영상으로 확인하세요.")

notice = f'''<style>
.nt{{border-top:2px solid var(--ink)}}.nt details{{border-bottom:1px solid var(--line)}}
.nt summary{{display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:center;padding:18px 6px;cursor:pointer;list-style:none}}
.nt summary::-webkit-details-marker{{display:none}}
.nt .k{{font-size:12px;font-weight:700;color:#fff;background:var(--teal);border-radius:6px;padding:3px 8px}}
.nt summary b{{font-weight:600}}.nt time{{color:var(--mute);font-size:14px;white-space:nowrap}}
.nt .body{{padding:4px 6px 22px;color:var(--mute)}}
@media(max-width:560px){{.nt summary{{grid-template-columns:auto 1fr}}.nt time{{grid-column:2}}}}
</style>
<section class="band"><div class="wrap"><div class="nt">
  <details open><summary><span class="k">공지</span><b>산업안전제품 충전 안내</b><time>2026.01.07</time></summary>
    <div class="body">후크꼭, 헬멧꼭, 확인꼭은 5V, 15W 이하 충전기로 충전해 주세요. 5V를 넘거나 초고속 충전기를 쓰면 충전이 되지 않을 수 있습니다.</div></details>
  <details><summary><span class="k">공지</span><b>산업안전제품 6종 구매 문의 안내</b><time>2024.11.19</time></summary>
    <div class="body">엘세이프큐 산업안전제품 6종의 구매·견적 문의는 대표전화 {PHONE}, 이메일 {MAIL}, 또는 <a href="contact.html">문의하기</a>로 연락 주세요.</div></details>
  <details><summary><span class="k">공지</span><b>미나엘·피버케어 앱 개인정보 정책</b><time>2022.07.15</time></summary>
    <div class="body">미나엘과 피버케어 앱의 서비스 약관과 개인정보 수집·이용 동의는 각 앱의 가입 화면에서 확인할 수 있습니다. 앱에서 수집하는 항목은 아이디, 비밀번호, 이름, 연락처(휴대폰 번호 또는 이메일 중 하나)이며, 회원 탈퇴 후 지체 없이 파기합니다.</div></details>
</div></div></section>'''
page("notice.html", "support", "공지사항", "엘센 공지사항", notice, lead="제품 사용과 구매에 관한 안내입니다.")

contact = f'''<style>
.ct{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:clamp(28px,5vw,64px)}}
.info{{list-style:none;padding:0;margin:0;display:grid;gap:18px}}
.info li span{{display:block;font-size:13px;color:var(--teal);font-weight:700}}.info li b{{font-size:19px}}.info a{{color:var(--teal)}}
form{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:clamp(20px,3vw,32px);display:grid;gap:14px;box-shadow:0 12px 40px -18px rgba(16,60,100,.3)}}
.row2{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
label{{font-size:14px;font-weight:600;display:grid;gap:6px}}
input,select,textarea{{font:inherit;font-size:16px;padding:11px 12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);width:100%}}
textarea{{min-height:140px;resize:vertical}}
.agree{{display:flex;gap:10px;align-items:flex-start;font-weight:400}}.agree input{{width:20px;height:20px;margin-top:2px;flex:none}}
#done{{background:var(--soft);border-radius:10px;padding:16px;font-size:15px}}#done pre{{white-space:pre-wrap;font:inherit;font-size:14px;background:var(--card);padding:10px;border-radius:8px;margin:10px 0}}
.map{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}}
@media(max-width:860px){{.ct,.map{{grid-template-columns:1fr}}}}@media(max-width:520px){{.row2{{grid-template-columns:1fr}}}}
</style>
<section class="band"><div class="wrap ct">
  <div>
    <h2>시스템·제품 견적 및 일반 문의</h2>
    <p class="lead" style="margin-bottom:28px">엘세이프큐 현장 도입, 제품 견적, 맞춤형 센서 디바이스 개발 문의를 받습니다. 회사에서 바로 응대합니다.</p>
    <ul class="info">
      <li><span>대표전화</span><b><a href="tel:0429312618">{PHONE}</a></b><br>평일 10:00 ~ 17:00 (토·일·공휴일 휴무)</li>
      <li><span>이메일</span><b><a href="mailto:{MAIL}">{MAIL}</a></b></li>
      <li><span>카카오톡 채널</span><a href="{KAKAO}">엘센 채널 바로가기</a></li>
    </ul>
  </div>
  <form id="qf" novalidate>
    <div class="row2">
      <label>문의 종류<select id="qType"><option>엘세이프큐 도입·견적</option><option>미나엘 (구매·사용)</option><option>맞춤형 디바이스 개발</option><option>기타</option></select></label>
      <label>회사·기관명<input id="qOrg" autocomplete="organization"></label>
    </div>
    <div class="row2">
      <label>이름 *<input id="qName" required autocomplete="name"></label>
      <label>연락처 *<input id="qTel" required inputmode="tel" autocomplete="tel"></label>
    </div>
    <label>이메일<input id="qMail" type="email" autocomplete="email"></label>
    <label>문의 내용 *<textarea id="qBody" required placeholder="현장 유형, 필요한 수량, 희망 일정 등을 적어 주시면 빠르게 안내해 드립니다."></textarea></label>
    <label class="agree"><input type="checkbox" id="qOk" required><span>문의 응대를 위해 이름·연락처·이메일을 수집하고, 처리 후 1년간 보관하는 데 동의합니다. <a href="privacy.html">개인정보처리방침</a></span></label>
    <button class="btn o" type="submit" style="justify-self:start">문의 내용 정리하기</button>
    <p id="err" role="alert" style="margin:0;color:#c0392b;font-size:14px"></p>
    <div id="done" aria-live="polite" hidden></div>
  </form>
</div></section>
<section class="band sky" id="map"><div class="wrap map">
  <div>
    <h2>오시는 길</h2>
    <p class="lead">방문 전에 연락 주시면 더 빠르고 편하게 안내해 드리겠습니다.</p>
    <ul class="info" style="margin-top:24px">
      <li><span>주소</span><b>{ADDR}</b><br>(관평동, 한신S메카)</li>
      <li><span>전화</span>{PHONE}</li>
    </ul>
    <div class="btns"><a class="btn w" href="https://map.naver.com/p/search/%EB%8C%80%EC%A0%84%20%EC%9C%A0%EC%84%B1%EA%B5%AC%20%ED%85%8C%ED%81%AC%EB%85%B83%EB%A1%9C%2065">네이버 지도</a><a class="btn w" href="https://map.kakao.com/?q=%EB%8C%80%EC%A0%84%20%EC%9C%A0%EC%84%B1%EA%B5%AC%20%ED%85%8C%ED%81%AC%EB%85%B83%EB%A1%9C%2065">카카오맵</a></div>
  </div>
  <div id="kmap" data-key="{KAKAO_JS_KEY}" data-lat="{MAP_LAT}" data-lng="{MAP_LNG}" data-name="(주)엘센 · 한신S메카 435호" style="background:var(--card);border:1px solid var(--line);border-radius:18px;padding:28px;text-align:center;min-height:320px;overflow:hidden">
    <svg viewBox="0 0 320 200" width="100%" role="img" aria-label="대덕테크노밸리 관평동 한신S메카 위치 약도"><rect width="320" height="200" rx="12" fill="#e3f3fc"/><path d="M0 70h320M0 140h320M90 0v200M220 0v200" stroke="#ffffff" stroke-width="12"/><path d="M0 70h320M90 0v200" stroke="#c9e8f9" stroke-width="12"/><rect x="128" y="88" width="70" height="40" rx="6" fill="#1f6fa6"/><text x="163" y="113" font-size="12" fill="#fff" text-anchor="middle" font-family="sans-serif">한신S메카</text><circle cx="163" cy="78" r="9" fill="#f2661c"/><text x="20" y="62" font-size="11" fill="#566573" font-family="sans-serif">테크노3로</text></svg>
    <p class="small">약도는 대략적인 위치입니다. 정확한 길 안내는 지도 앱을 이용해 주세요.</p>
  </div>
</div></section>'''
page("contact.html", "support", "문의하기", "엘센 도입·견적 문의, 연락처와 오시는 길", contact,
     lead="엘센 고객센터입니다. 전화, 이메일, 카카오톡 채널, 온라인으로 문의하실 수 있습니다.")

privacy = f'''<section class="band"><div class="wrap" style="max-width:820px">
  <p>(주)엘센(이하 '회사')은 「개인정보 보호법」에 따라 정보주체의 개인정보를 보호하고 관련 고충을 신속하게 처리하기 위해 다음과 같이 개인정보처리방침을 둡니다. 회사 홈페이지는 회원가입 없이 운영하며, 문의 응대에 필요한 최소한의 정보만 받습니다.</p>
  <h3 style="margin-top:28px">1. 수집 항목과 목적</h3><p>이름, 연락처, 이메일(선택), 회사·기관명(선택), 문의 내용 · 문의 확인과 답변, 견적 안내</p>
  <h3 style="margin-top:20px">2. 보유 기간</h3><p>문의 처리 후 1년간 보관하고, 이후 지체 없이 파기합니다. 다른 법령에서 보존을 정한 경우 그 기간 동안 보관합니다.</p>
  <h3 style="margin-top:20px">3. 제3자 제공</h3><p>정보주체의 동의 없이 제3자에게 제공하지 않습니다. 법률에 특별한 규정이 있는 경우는 예외로 합니다.</p>
  <h3 style="margin-top:20px">4. 정보주체의 권리</h3><p>언제든지 개인정보 열람·정정·삭제·처리정지를 요구할 수 있으며, 회사는 지체 없이 조치합니다.</p>
  <h3 style="margin-top:20px">5. 파기 방법</h3><p>전자 파일은 복구할 수 없는 방법으로 삭제하고, 종이 문서는 분쇄하거나 소각합니다.</p>
  <h3 style="margin-top:20px">6. 개인정보 보호책임자</h3><p>성명: <span class="draft" style="margin:0">확인 필요</span> · 연락처: {PHONE}, {MAIL}</p>
  <h3 style="margin-top:20px">7. 권익침해 구제</h3><p>개인정보분쟁조정위원회 1833-6972 (www.kopico.go.kr) · 개인정보침해신고센터 118 (privacy.kisa.or.kr) · 대검찰청 1301 · 경찰청 182</p>
  <h3 style="margin-top:20px">8. 시행일</h3><p>이 방침은 홈페이지 개편일부터 적용합니다. <span class="draft" style="margin:0">날짜 확정 필요</span></p>
  <p class="small" style="margin-top:28px">미나엘·피버케어 앱의 개인정보 정책은 각 앱에서 확인할 수 있습니다.</p>
</div></section>'''
page("privacy.html", "support", "개인정보처리방침", "(주)엘센 홈페이지 개인정보처리방침", privacy)
