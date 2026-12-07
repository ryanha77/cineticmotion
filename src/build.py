#!/usr/bin/env python3
"""Generates the static site (ko at /, en at /en/) from the content below.
Run:  python3 src/build.py
"""
import os, html, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.cineticmotion.com"
FORM_ENDPOINT = "https://formspree.io/f/xqpqrblo"
GA_ID = "G-N6YCD6YCRB"   # Google Analytics 4 measurement ID (Admin > Data streams > Web). Set to "" to disable.
IG_MAIN = "https://www.instagram.com/cineticmotion"
IG_POSTME = "https://www.instagram.com/post___me/"
EMAIL = "info@cineticmotion.com"
PHONE = "0507-1389-3478"          # footer (same as POST-ME site footer)
BIZ_NO = "581-86-03121"           # 사업자등록번호
POSTME_URL = "http://www.postme.co.kr"   # POST-ME nav item opens the separate POST-ME site (same target as on Wix)
NAVER_SITE_VERIFICATION = ""   # Naver Search Advisor > 사이트 관리 > 소유확인 > HTML 태그 값. Empty = tag omitted.
GOOGLE_SITE_VERIFICATION = ""  # Google Search Console > HTML 태그 값. Empty = tag omitted.
PRIVACY_PHONE = "0507-1389-3478"
COMPANY_KO = "주식회사 씨네틱모션"
COMPANY_EN = "Cinetic Motion Inc."
ADDRESS = dict(street="테헤란로77길 11-15, 1001호", locality="강남구", region="서울특별시", postal="06159", country="KR")

# Per-page <title> / meta description. Korean copy targets: 로봇촬영, 모션컨트롤, 카메라로봇, 로봇카메라, 촬영자동화, AI촬영, 로봇포토.
SEO = {
 "ko": {
  "index":   ("씨네틱모션 | 로봇촬영·모션컨트롤 카메라로봇 RADIUS SPHERE",
              "로봇카메라 RADIUS SPHERE와 모션컨트롤 소프트웨어 RADIUS로 촬영자동화를 실현하는 씨네틱모션. 6축 로봇촬영, 반복 정밀 촬영, AI촬영 워크플로우를 제공합니다."),
  "products":("제품 | 카메라로봇 RADIUS SPHERE · 모션컨트롤 RADIUS - 씨네틱모션",
              "영상 제작을 위한 로봇촬영 시스템. 6축 카메라로봇 RADIUS SPHERE와 타임라인 기반 모션컨트롤 소프트웨어 RADIUS를 소개합니다."),
  "radius-sphere":    ("RADIUS SPHERE 로봇카메라 | 6축 카메라로봇 촬영자동화 시스템 - 씨네틱모션",
              "RADIUS SPHERE는 6축 로봇 팔로 팬·틸트·붐·트랙·더치롤과 FIZ 렌즈 제어를 정밀하게 반복하는 전문가용 로봇카메라입니다. 광고·뮤직비디오·제품촬영·로봇포토 촬영자동화에 최적화. 스펙과 견적문의."),
  "radius":  ("RADIUS 모션컨트롤 소프트웨어 | 로봇촬영 타임라인 제어 - 씨네틱모션",
              "키프레임·타임라인 방식으로 카메라로봇을 제어하는 모션컨트롤 소프트웨어 RADIUS. 로봇 시뮬레이터, 라이브 모니터링, 프로젝트 관리로 AI촬영 시대의 촬영자동화를 지원합니다."),
  "contact": ("문의 | 로봇촬영·카메라로봇 견적 및 데모 - 씨네틱모션",
              "로봇촬영 시스템 RADIUS SPHERE, 모션컨트롤 RADIUS 도입, 렌탈, 데모, 견적 문의. 서울 강남 씨네틱모션."),
  "contact-post-me": ("POST-ME 문의 | 로봇포토 자동촬영 - 씨네틱모션",
              "로봇포토 서비스 POST-ME 관련 문의. 카메라로봇 기반 자동 촬영 솔루션에 대해 문의하세요."),
  "privacy": ("개인정보처리방침 - 씨네틱모션", "주식회사 씨네틱모션 개인정보처리방침."),
 },
 "en": {
  "index":   ("Cinetic Motion | Robotic Camera & Motion Control for Filmmaking",
              "Cinetic Motion builds the RADIUS SPHERE robotic camera system and RADIUS motion control software: 6-axis repeatable camera moves for film, commercials and automated photography."),
  "products":("Products | RADIUS SPHERE Camera Robot & RADIUS Motion Control - Cinetic Motion",
              "Robotic filming system for video professionals: the 6-axis RADIUS SPHERE camera robot and the timeline-based RADIUS motion control software."),
  "radius-sphere":    ("RADIUS SPHERE Robotic Camera System | 6-Axis Camera Robot - Cinetic Motion",
              "RADIUS SPHERE is a professional 6-axis robotic camera that repeats pan, tilt, boom, track, Dutch roll and FIZ lens moves with pixel accuracy. Specs and quote."),
  "radius":  ("RADIUS Motion Control Software | Timeline Robot Control - Cinetic Motion",
              "RADIUS controls the camera robot with keyframes and timelines familiar to editors. Robot simulator, live monitoring and project management."),
  "contact": ("Contact | Robotic Camera Quote & Demo - Cinetic Motion",
              "Ask about the RADIUS SPHERE robotic camera system, RADIUS motion control, rental, demo and pricing. Seoul, Korea."),
  "contact-post-me": ("POST-ME Contact | Automated Robot Photography - Cinetic Motion",
              "Contact us about POST-ME, the robot-camera based automated photo service."),
  "privacy": ("Privacy Policy - Cinetic Motion", "Cinetic Motion Co., Ltd. privacy policy."),
 },
}

T = {
 "ko": dict(
   lang="ko", other="en", other_label="EN", prefix="",
   nav=[("제품","products"),("POST-ME",POSTME_URL),("문의","contact")], privacy_label="개인정보처리방침",
   footer="©2026 주식회사 씨네틱모션, 서울시 강남구 테헤란로77길 11-15, 1001호 06159",
   ft=dict(copy="Copyright © 2026 Cinetic Motion Inc. 모든 권리 보유.", company="주식회사 씨네틱모션",
           address="주소: 서울특별시 강남구 테헤란로77길 11-15, 1001호", phone="전화", biz="사업자등록번호", email="이메일"),
   home=dict(title="Home", h1="하이테크 필름메이킹 솔루션",
             sub="복잡한 무빙을 구현하는 정밀한 제어, 필름메이킹의 한계를 뛰어넘는 모션", cta="자세히 보기 →"),
   products=dict(title="PRODUCTS",
     cm1="영상 전문가를 위해 고도화된 로봇 제어 기능을 최적화하여 다양하고 창의적인 촬영으로 작업 영역을 넓혀줍니다.",
     radius="단 몇 번의 터치로 하드웨어와 소프트웨어를\n가장 직관적으로 연결합니다.",
     more="자세히 보기 →", h2="영상 크리에이터의 상상을 실현하는 로봇 카메라 시스템",
     p="단 몇 번의 직관적인 조작만으로 6축 모션(팬·틸트·붐·트랙·더치롤)과 렌즈 제어(FIZ)를 정밀하게 연동하여 완벽한 미장센을 완성합니다. 손끝에서 펼쳐지는 섬세한 컨트롤과 무한한 앵글의 자유도로 로봇 카메라 시스템 RADIUS SPHERE는 촬영의 새로운 기준을 제시합니다."),
   cm1=dict(title="RADIUS SPHERE",
     lead="영상 전문가를 위해 고도화된 로봇 제어 기능을 최적화하여 다양하고 창의적인 촬영으로 작업 영역을 넓혀줍니다.",
     p="씨네틱모션의 RADIUS SPHERE는 정밀한 촬영, 뛰어난 사용 편의성, 그리고 다재다능함을 겸비한 최첨단 전문가용 로봇 카메라 시스템입니다.\n고도화된 로봇 기술을 영상 제작에 접목하여 오차 없는 초정밀 촬영과 반복 촬영 작업을 안정적으로 수행합니다.",
     features=["상용 영상 제작 툴과 유사한 직관적인 타임라인 컨트롤","완벽한 초점, 정밀한 조리개 및 줌 제어","6축 로봇이 선사하는 광범위한 카메라 워크","조이스틱으로 조정하는 로봇 카메라 앵글","제공된 거리로 원터치 회전 운동","6축 토크센서 적용으로 높은 안정성","리프트로 확장된 높이와 활동 범위","버튼 하나로 직접 조절하는 카메라 앵글","자동 수평, 수직 제어로 완벽해지는 화면 구도","다중 모션 구현에 최적화된 직관적인 프로젝트 관리 UI","정밀한 반복 촬영으로 정교한 합성 구현","라이브 모니터링으로 정확한 프레이밍 구현"],
     quote="견적문의", spec_title="SPECIFICATION"),
   radius=dict(title="RADIUS",
     lead="단 몇 번의 터치로 하드웨어와 소프트웨어를 가장 직관적으로 연결합니다.",
     p="키프레임, 클립, 타임라인 등 필름메이커에게 친숙한 인터페이스를 그대로 이식하여 직감적이고 강력한 모션 컨트롤을 수행할 수 있습니다.",
     kf="KEY FEATURES",
     features=[("로봇 시뮬레이터","실제 하드웨어를 구동하기 전, 가상환경에서 모션의 궤적을 미리 시뮬레이션하여 동작 가능성과 시스템 안정성을 완벽하게 사전 확보합니다."),
               ("직관적 제어","팬, 틸트, 붐, 트랙, 더치롤 등 전통적인 촬영 기법은 물론, 이전에는 구사할 수 없었던 독창적인 카메라 무빙까지 손쉽게 구현할 수 있습니다."),
               ("타임라인 컨트롤","상용 영상 툴과 동일한 키프레임 및 타임라인 방식으로 별도의 학습 없이 로봇을 손쉽게 제어합니다."),
               ("세부 조정","섬세한 카메라 워크를 위해 로봇 모션과 키프레임 값을 정교하게 튜닝할 수 있습니다."),
               ("프로젝트 매니지먼트","복잡한 키프레임과 프로젝트를 효율적으로 관리할 수 있습니다."),
               ("라이브 모니터링","정확한 동작을 위한 라이브 모니터링은 효율적인 작업환경을 제공합니다.")]),
   contact=dict(title="문의", h1="문의하기", ig="@cineticmotion",
     f=dict(name="성함",company="회사명",address="주소",email="이메일",phone="전화",subject="주제",choose="Choose an option",msg="내용",submit="제출",
            thanks="문의가 접수되었습니다",
            thanks_p="문의해 주셔서 감사합니다. 담당자가 확인 후 입력하신 이메일로 곧 답변 드리겠습니다.",
            again="새 문의 작성", home="홈으로", sending="전송 중…",
            error="전송에 실패했습니다. 잠시 후 다시 시도하시거나 아래 이메일로 보내 주세요."),
     subjects=["RADIUS SPHERE","RADIUS","POST-ME","기타"]),
   postme=dict(title="CONTACT POST-ME", explore="Explore Products →", h1="Contact Us", ig="@cineticmotion", tag="@POST-ME"),
   privacy=dict(title="개인정보처리방침"),
 ),
 "en": dict(
   lang="en", other="ko", other_label="KO", prefix="../",
   nav=[("PRODUCTS","products"),("POST-ME",POSTME_URL),("CONTACT","contact")], privacy_label="Privacy",
   footer="©2026 by Cinetic Motion Inc. Suite #1001, 11-15 Teheran-ro 77-gil, Gangnam-gu, Seoul 06159, Korea",
   ft=dict(copy="Copyright © 2026 Cinetic Motion Inc. All rights reserved.", company="Cinetic Motion Inc.",
           address="Address: Suite #1001, 11-15 Teheran-ro 77-gil, Gangnam-gu, Seoul 06159, Korea", phone="Tel", biz="Business Reg. No.", email="Email"),
   home=dict(title="Home", h1="The Next Generation of Filmmaking",
             sub="Redefining complex camera movements with precision control, engineered to push the limits of motion.", cta="Learn More →"),
   products=dict(title="PRODUCTS",
     cm1="RADIUS SPHERE optimizes high-level robot control for film/video professionals, extending the scope of work to diverse and creative shooting.",
     radius="The powerful RADIUS-based timeline controls go hand in hand with video professionals' intuition.",
     more="Learn More →", h2="A Robot Camera System\nEmpowering Creative Visions",
     p="With a few clicks, the camera angle, FIZ (Focus/Iris/Zoom), pan, tilt, boom, track, and Dutch roll are accurately implemented to create the best shot. Above all, the intelligent robot camera RADIUS SPHERE that provides delicate control and free angles presents a new standard for filming."),
   cm1=dict(title="RADIUS SPHERE",
     lead="RADIUS SPHERE optimizes high-level robot control for film/video professionals, extending the scope of work to diverse and creative shooting.",
     p="Cinetic Motion's RADIUS SPHERE is a state-of-the-art professional robot camera system that provides accurate shooting, easy usability and versatility. By incorporating advanced robot technology into filmmaking, repetitive and ultra-precise imaging is performed reliably.",
     features=["Intuitive timeline control familiar with existing video tools","Perfect focus/Iris/Zoom control","6-axis robot control providing freedom of movements","Controller makes camera angle adjustment faster and easier","One-touch rotation movement with a provided distance","Maximum safety with torque sensors applied to all motors","Extended height and range of activity with additional lift","Adjust the angle you want with your hands","Precise automatic horizontal/vertical adjustment for any distortions","Intuitive project management for multiple motion implementations","Pixel accurate repetitive motion for seamless compositing","Live monitoring integrated into the interface for accurate framing"],
     quote="Ask for Quote", spec_title="SPECIFICATION"),
   radius=dict(title="RADIUS",
     lead="The powerful RADIUS-based timeline controls go hand in hand with video professionals' intuition.",
     p="Familiar interface and architecture with contemporary editing and animation tools, such as keyframes, clips, timelines, and projects, to connect most intuitively between virtual (software) and reality (hardware).",
     kf="KEY FEATURES",
     features=[("ROBOT SIMULATOR","Virtual environment to ensure real-world behavior in a simulation."),
               ("INTUITIVE CONTROL","In addition to the traditional shooting grammar such as Boom/Track/Dutchroll/Pan/Tilt, you can implement a completely new and free camera motion."),
               ("TIMELINE CONTROL","Easily operate the robot with keyframes and timelines similar to imaging tools."),
               ("DETAILED ADJUSTMENTS","Detailed adjustment of motion and keyframe is possible for delicate camera work."),
               ("PROJECT MANAGEMENT","Organize complex keyframes and projects efficiently."),
               ("LIVE MONITORING","Live monitoring for accurate behavior provides an efficient working environment.")]),
   contact=dict(title="CONTACT", h1="Contact Us", ig="@cineticmotion",
     f=dict(name="Name",company="Company Name",address="Address",email="Email",phone="Phone",subject="Subject",choose="Choose an option",msg="Message",submit="Submit",
            thanks="Your inquiry has been sent",
            thanks_p="Thank you for contacting us. We will review your message and get back to you at the email address you provided.",
            again="Send another inquiry", home="Back to home", sending="Sending…",
            error="Sending failed. Please try again in a moment or email us directly."),
     subjects=["RADIUS SPHERE","RADIUS","POST-ME","Other"]),
   postme=dict(title="CONTACT POST-ME", explore="Explore Products →", h1="Contact Us", ig="@cineticmotion", tag="@POST-ME"),
   privacy=dict(title="Privacy"),
 ),
}

SPEC = [("Spherical Reach","2,200 mm in diameter"),("Vertical Reach","2,700 mm in height\n(lift stroke 700mm)"),
        ("Load Capability","10 Kg"),("Robot Speed","1,000 mm/s"),("Total Weight","90 kg"),("Robot","32 kg"),
        ("Controller","9 kg"),("Lift","20 kg"),("Base","20 kg"),("Power","700W (nominal) AC 220v")]

E = html.escape

def structured_data(L, slug, url, title, desc):
    ko = L["lang"]=="ko"
    org = {"@type":"Organization","@id":SITE+"/#organization","name":COMPANY_KO if ko else COMPANY_EN,
           "alternateName":[COMPANY_EN,"씨네틱모션","시네틱모션","Cinetic Motion"],"url":SITE+"/",
           "logo":SITE+"/assets/img/logo-white.png","email":EMAIL,"sameAs":[IG_MAIN],
           "address":{"@type":"PostalAddress","streetAddress":ADDRESS["street"],"addressLocality":ADDRESS["locality"],
                      "addressRegion":ADDRESS["region"],"postalCode":ADDRESS["postal"],"addressCountry":ADDRESS["country"]}}
    web = {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Cinetic Motion","inLanguage":"ko-KR" if ko else "en-US","publisher":{"@id":SITE+"/#organization"}}
    page = {"@type":"WebPage","@id":url,"url":url,"name":title,"description":desc,"inLanguage":"ko-KR" if ko else "en-US","isPartOf":{"@id":SITE+"/#website"}}
    graph=[org,web,page]
    if slug=="radius-sphere":
        graph.append({"@type":"Product","name":"RADIUS SPHERE","url":url,"image":SITE+"/assets/img/cm1-product.png",
            "description":L["cm1"]["p"].replace(chr(10)," "),"brand":{"@type":"Brand","name":"Cinetic Motion"},"manufacturer":{"@id":SITE+"/#organization"},
            "category":"로봇카메라 / 카메라로봇" if ko else "Robotic camera system",
            "additionalProperty":[{"@type":"PropertyValue","name":k,"value":v.replace(chr(10)," ")} for k,v in SPEC]})
    if slug=="radius":
        graph.append({"@type":"SoftwareApplication","name":"RADIUS","url":url,"image":SITE+"/assets/img/radius-screen.png",
            "applicationCategory":"MultimediaApplication","operatingSystem":"Windows","description":L["radius"]["p"],
            "publisher":{"@id":SITE+"/#organization"}})
    if slug in ("contact","contact-post-me"):
        page["@type"]="ContactPage"
    return {"@context":"https://schema.org","@graph":graph}

def analytics():
    """Google Analytics 4 (gtag.js). Emits nothing while GA_ID is still the placeholder."""
    if not GA_ID or "XXXX" in GA_ID:
        return "<!-- analytics: set GA_ID in src/build.py and rebuild -->"
    return f"""<!-- Google Analytics 4 -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());gtag('config','{GA_ID}',{{anonymize_ip:true}});
</script>"""

def video(P):
    """Autoplay background loop (second home section on Wix). Skipped while assets/video/home-loop.mp4 is missing."""
    if not os.path.exists(os.path.join(ROOT, "assets/video/home-loop.mp4")):
        return "<!-- home video: run scripts/fetch-assets.sh to download assets/video/home-loop.mp4 -->"
    return f"""<section class="full visual"><video autoplay muted loop playsinline preload="metadata" src="{P}assets/video/home-loop.mp4"></video></section>"""

def layout(L, slug, title, body, cur):
    P = L["prefix"]
    other_href = ("en/" if L["lang"]=="ko" else "../") + ("" if slug=="index" else slug + ".html")
    self_href = "" if slug=="index" else slug + ".html"
    items=[]
    for n,sl in L["nav"]:
        if sl.startswith("http"):
            items.append(f'<li><a href="{sl}" target="_blank" rel="noopener">{E(n)}</a></li>')
        elif sl=="products":
            act = " class=active" if cur in ("products","radius-sphere","radius") else ""
            items.append(f'<li class="has-sub"><a href="products.html"{act}>{E(n)}</a><ul class="sub"><li><a href="radius-sphere.html">RADIUS SPHERE</a></li><li><a href="radius.html">RADIUS</a></li></ul></li>')
        else:
            items.append(f'<li><a href="{sl}.html"{" class=active" if sl==cur else ""}>{E(n)}</a></li>')
    nav="".join(items)
    ko = L["lang"]=="ko"
    lang_sw = (f'<a class="lang{" on" if not ko else ""}" href="{other_href if ko else self_href or "./"}" lang="en">EN</a>'
               f'<a class="lang{" on" if ko else ""}" href="{self_href or "./" if ko else other_href}" lang="ko">KO</a>')
    canonical = SITE + ("/" if ko else "/en/") + ("" if slug=="index" else slug)
    ko_url = SITE + "/" + ("" if slug=="index" else slug)
    en_url = SITE + "/en/" + ("" if slug=="index" else slug)
    seo_title, seo_desc = SEO[L["lang"]][slug]
    keywords = ("로봇촬영, 모션컨트롤, 카메라로봇, 로봇카메라, 촬영자동화, AI촬영, 로봇포토, 씨네틱모션, RADIUS SPHERE, RADIUS"
                if ko else "robotic camera, motion control, camera robot, robot cinematography, automated filming, Cinetic Motion, RADIUS SPHERE, RADIUS")
    verification = ""
    if NAVER_SITE_VERIFICATION: verification += f'<meta name="naver-site-verification" content="{NAVER_SITE_VERIFICATION}">\n'
    if GOOGLE_SITE_VERIFICATION: verification += f'<meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}">\n'
    jsonld = json.dumps(structured_data(L, slug, canonical, seo_title, seo_desc), ensure_ascii=False, separators=(",",":"))
    return f"""<!DOCTYPE html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
{analytics()}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(seo_title)}</title>
<meta name="description" content="{E(seo_desc)}">
<meta name="keywords" content="{E(keywords)}">
<meta name="robots" content="index,follow,max-image-preview:large">
{verification}<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ko-KR" href="{ko_url}">
<link rel="alternate" hreflang="en-US" href="{en_url}">
<link rel="alternate" hreflang="x-default" href="{ko_url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Cinetic Motion">
<meta property="og:locale" content="{'ko_KR' if ko else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if ko else 'ko_KR'}">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{E(seo_title)}">
<meta property="og:description" content="{E(seo_desc)}">
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(seo_title)}">
<meta name="twitter:description" content="{E(seo_desc)}">
<meta name="twitter:image" content="{SITE}/assets/img/og-image.jpg">
<script type="application/ld+json">{jsonld}</script>
<link rel="icon" href="{P}assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{P}assets/style.css">
</head>
<body class="page-{slug}">
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html"><img src="{P}assets/img/logo-white.png" alt="Cinetic Motion"></a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false">☰</button>
    <nav><ul class="menu">{nav}</ul><div class="langs">{lang_sw}</div></nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="in">
    <div class="top"><p>{E(L['ft']['copy'])}</p><nav class="legal"><a href="privacy.html">{E(L['privacy_label'])}</a></nav></div>
    <div class="info">
      <p><span>{E(L['ft']['company'])}</span><i aria-hidden="true">|</i><span>{E(L['ft']['address'])}</span><i aria-hidden="true">|</i><span>{E(L['ft']['phone'])}: <a href="tel:{PHONE.replace('-','')}">{PHONE}</a></span></p>
      <p><span>{E(L['ft']['biz'])}: {BIZ_NO}</span><i aria-hidden="true">|</i><span>{E(L['ft']['email'])}: <a class="u" href="mailto:{EMAIL}">{EMAIL}</a></span></p>
    </div>
    <a class="ig" href="{IG_MAIN}" target="_blank" rel="noopener" aria-label="Instagram"><span class="ig-icon" aria-hidden="true"></span></a>
  </div>
</footer>
<script src="{P}assets/site.js"></script>
</body>
</html>
"""

def home(L):
    P=L["prefix"]; c=L["home"]
    vid = os.path.exists(os.path.join(ROOT, "assets/video/home-loop.mp4"))
    media = (f'<video class="bg" autoplay muted loop playsinline preload="metadata" poster="{P}assets/img/home-second.jpg" src="{P}assets/video/home-loop.mp4"></video>'
             if vid else f'<img class="bg" src="{P}assets/img/home-second.jpg" alt="">')
    return f"""
<section class="home-hero">
  {media}
  <div class="wrap">
    <div class="hero-box">
      <h1>{E(c['h1'])}</h1>
      <p>{E(c['sub'])}</p>
      <a class="btn-outline" href="products.html">{E(c['cta'])}</a>
    </div>
  </div>
</section>
<section class="home-robot" style="background-image:url('{P}assets/img/home-hero.jpg')"></section>
"""

# Product lineup card images: web 1320x1080, mobile 800x1000 (4:5).
# Each card takes a list of (web, mobile) images; 2+ images rotate every 3s (CSS crossfade).
LINEUP_IMG = {
  "cm1":    [("cm1-card-1.jpg", "cm1-card-1m.jpg"),
             ("cm1-card-2.jpg", "cm1-card-2m.jpg"),
             ("cm1-card-3.jpg", "cm1-card-3m.jpg")],
  "radius": [("radius-card-1.jpg", "radius-card-1m.jpg"),
             ("radius-card-2.jpg", "radius-card-2m.jpg"),
             ("radius-card-3.jpg", "radius-card-3m.jpg")],
}

def products(L):
    P=L["prefix"]; c=L["products"]
    def card(key, href, name, w, h, logo=None):
        imgs=LINEUP_IMG[key]
        pics="".join(f"""
      <picture class="bg">
        <source media="(max-width:768px)" srcset="{P}assets/img/{m}">
        <img src="{P}assets/img/{w_}" alt="" loading="eager">
      </picture>""" for w_,m in imgs)
        rot=f' rotate rot-{len(imgs)}' if len(imgs)>1 else ''
        return f"""
    <article class="lineup-card{rot}">{pics}
      <div class="txt">
        <h2 class="name"><img class="wordmark" src="{P}assets/img/{logo or key+'-wordmark.png'}" alt="{name}" width="{w}" height="{h}"></h2>
        <p>{E(c[key]).replace(chr(10),'<br>')}</p>
      </div>
      <a class="btn-outline small" href="{href}">{E(c['more'])}</a>
    </article>"""
    return f"""
<h1 class="visually-hidden">{E(SEO[L["lang"]]["products"][0])}</h1>
<section class="prod-lineup">
  <div class="lineup">{card("cm1","radius-sphere.html","RADIUS SPHERE",415,40,"radius-sphere-wordmark.png")}{card("radius","radius.html","RADIUS",480,98)}
  </div>
</section>
<section class="prod-statement">
  <div class="wrap">
    <h2 class="reveal">{E(c['h2']).replace(chr(10),'<br>')}</h2>
    <p class="reveal">{E(c['p'])}</p>
  </div>
</section>
<section class="prod-studio" style="background-image:url('{P}assets/img/products-bg.jpg')"></section>
"""

def cm1(L):
    P=L["prefix"]; c=L["cm1"]; ko=L["lang"]=="ko"
    icon_order=[1,2,3,4,9,10,11,12,5,6,7,8]   # Wix lists captions column-wise; the icon sheet is row-wise
    feats="".join(f'<li class="reveal"><img src="{P}assets/img/cm1-icon-{icon_order[i]:02d}.png" alt="" loading="lazy"><span>{E(t)}</span></li>' for i,t in enumerate(c["features"]))
    spec="".join(f'<tr><th>{E(k)}</th><td>{'<br>'.join(f'<span class="nw">{E(x)}</span>' for x in v.split(chr(10))) if chr(10) in v else E(v)}</td></tr>' for k,v in SPEC)  # "\n" in a value = forced line break, each line kept unbroken
    return f"""
<section class="cm1-hero" style="background-image:url('{P}assets/img/cm1-hero.jpg')">
  <div class="wrap">
    <h1><img src="{P}assets/img/radius-sphere-title.png" alt="{'RADIUS SPHERE 로봇카메라' if ko else 'RADIUS SPHERE robotic camera system'}" width="560" height="54"></h1>
    <p class="lead">{E(c['lead'])}</p>
  </div>
</section>
<section class="cm1-features">
  <div class="wrap">
    <div class="head reveal">
      <img class="wordmark" src="{P}assets/img/radius-sphere-title.png" alt="RADIUS SPHERE" width="280" height="27">
      <p class="intro">{E(c['p']).replace(chr(10),'<br>')}</p>
    </div>
    <ul class="icons">{feats}</ul>
  </div>
</section>
<section class="cm1-gap"></section>
<section class="cm1-spec" style="background-image:url('{P}assets/img/cm1-product.png')">
  <div class="wrap">
    <h2 class="reveal">{E(c['spec_title'])}</h2>
    <table class="reveal">{spec}</table>
    <a class="btn-outline reveal" href="contact.html">{E(c['quote'])} →</a>
  </div>
</section>
<section class="cm1-strip"></section>
"""

def radius(L):
    P=L["prefix"]; c=L["radius"]; ko=L["lang"]=="ko"
    cards="".join(f'<li class="reveal"><img src="{P}assets/img/radius-feature-{i+1}.jpg" alt="{E(h)}" loading="lazy" width="172" height="285"><div><h3>{E(h)}</h3><p>{E(d)}</p></div></li>' for i,(h,d) in enumerate(c["features"]))
    return f"""
<section class="radius-hero">
  <div class="wrap">
    <div class="txt">
      <h1><img src="{P}assets/img/radius-title.png" alt="{'RADIUS 모션컨트롤 소프트웨어' if ko else 'RADIUS motion control software'}" width="404" height="83"></h1>
      <p>{E(c['lead'])} {E(c['p'])}</p>
    </div>
    <img class="product" src="{P}assets/img/radius-product.png" alt="RADIUS" width="433" height="415">
  </div>
</section>
<section class="radius-features">
  <div class="wrap">
    <h2 class="reveal">{E(c['kf'])}</h2>
    <img class="screen reveal" src="{P}assets/img/radius-screen.png" alt="{'RADIUS 로봇 시뮬레이터 및 타임라인 인터페이스' if ko else 'RADIUS robot simulator and timeline interface'}" loading="lazy" width="980" height="553">
    <ul class="cards">{cards}</ul>
    <img class="set" src="{P}assets/img/radius-hero.jpg" alt="{'RADIUS로 촬영 중인 현장' if ko else 'On set with RADIUS'}" loading="lazy" width="979" height="677">
  </div>
</section>
"""

def privacy(L):
    secs=[("1. Personal Information Collected and Collection Methods",
      ["The Company may collect the following personal information to provide consultation on the introduction of AI camera robot solutions (such as RADIUS and POST-ME), deliver quotations and proposals, and respond to customer inquiries:",
       "Items Collected: Company name, contact person's name, phone number, email address, and other information entered or selected by the user during inquiry and consultation processes (such as space type, desired engagement/deployment type, and expected timeline).",
       "Collection Methods: Website inquiry forms, Meta lead forms (Instant Forms), email, and phone consultations."]),
     ("2. Purpose of Collection and Use of Personal Information",
      ["The Company uses collected personal information solely for the following purposes:",
       "Consultation on the introduction of AI camera robot solutions and provision of customized proposals and quotations.",
       "Review of space suitability and schedule coordination for pop-ups, retail stores, events, and other venues.",
       "Inquiry history management and customer support."]),
     ("3. Retention and Use Period of Personal Information",
      ["The Company destroys personal information without delay once the purpose of collection and use has been achieved.",
       "General Rule: Destroyed without delay after 1 year from the date of collection.",
       "Exceptions: If a separate contract is entered into following consultation, information will be retained and managed in accordance with applicable laws and contract terms, or for the period required by applicable laws where retention is mandated."]),
     ("4. Procedures and Methods for Destruction of Personal Information",
      ["When the retention period expires or the processing purpose is fulfilled, the Company destroys personal information using methods that make it irrecoverable.",
       "Electronic Files: Permanently deleted using technical methods that prevent recovery or restoration.",
       "Printed Materials and Documents: Shredded using a paper shredder or incinerated."]),
     ("5. Provision to Third Parties and Processing Outsourcing",
      ["In principle, the Company does not provide users' personal information to external parties. However, where third-party provision or processing outsourcing is required based on applicable laws or for smooth service operation and inquiry response, the Company will notify users or obtain consent in advance in accordance with relevant laws."]),
     ("6. Rights and Obligations of Data Subjects and Methods of Exercise",
      ["Users (data subjects) may exercise their rights to request access to, rectification of, deletion of, or suspension of processing of their personal information from the Company at any time. Requests may be submitted in writing, by email, or by phone through the contact details below, and the Company will take necessary action without delay."]),
     ("7. Measures to Ensure Security of Personal Information",
      ["To prevent the loss, theft, leakage, alteration, or damage of personal information, the Company implements necessary security measures, including access control, password/account management, and internal management standards."]),
     ("8. Privacy Officer and Contact Information",
      ["For inquiries, requests for access, rectification, or deletion, or complaints regarding personal information processing, please contact us using the details below:",
       "Company Name: Cinetic Motion Co., Ltd.", "Privacy Officer / Department: Marketing Team", f"Phone: {PRIVACY_PHONE}", f"Email: {EMAIL}"]),
     ("9. Changes to the Privacy Policy",
      ["This Privacy Policy may be revised in accordance with changes in laws or company policies. Any changes will be announced through notices on the website or updates to this page.",
       "Effective Date: November 19, 2026"])]
    body="".join(f"<h2>{E(h)}</h2>"+"".join(f"<p>{E(x)}</p>" for x in ps) for h,ps in secs)
    return f"""
<section class="privacy">
  <div class="wrap">
    <h1>Privacy Policy</h1>
    <p>Cinetic Motion Co., Ltd. (hereinafter referred to as the "Company") values users' personal information and complies with applicable laws and regulations, including the Personal Information Protection Act. Through this Privacy Policy, the Company informs users of the purposes and methods by which the personal information they provide is used, as well as the measures taken to protect their personal information.</p>
    {body}
  </div>
</section>
"""

def form(L, ig_handle, with_subject=True):
    """Contact form. Field names sit inside the boxes as placeholders; the <label> text stays for screen readers."""
    f=L["contact"]["f"]; subj=L["contact"]["subjects"]
    def field(name, control, half=False, req=False):
        ph = E(name) + (" *" if req else "")
        return (f'<label{" class=\"half\"" if half else ""}><span class="visually-hidden">{ph}</span>'
                + control.replace("__PH__", ph) + "</label>")
    opts="".join(f'<option>{E(s)}</option>' for s in subj)
    subject = (field(f['subject'], f'<select name="subject" required><option value="" disabled selected>__PH__</option>{opts}</select>', half=True, req=True)
               if with_subject else field(f['subject'], '<input name="subject" placeholder="__PH__">'))
    return f"""
<form class="contact-form" action="{FORM_ENDPOINT}" method="POST" data-mailto="{EMAIL}">
  <input type="hidden" name="_subject" value="[cineticmotion.com] Contact">
  <input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">
  {field(f['name'], '<input name="name" required placeholder="__PH__" autocomplete="name">', half=True, req=True)}
  {field(f['company'], '<input name="company" placeholder="__PH__" autocomplete="organization">', half=True)}
  {field(f['address'], '<input name="address" placeholder="__PH__" autocomplete="street-address">')}
  {field(f['email'], '<input type="email" name="email" required placeholder="__PH__" autocomplete="email">', half=True, req=True)}
  {field(f['phone'], '<input type="tel" name="phone" placeholder="__PH__" autocomplete="tel">', half=True)}
  {subject}
  {field(f['msg'], '<textarea name="message" rows="8" placeholder="__PH__"></textarea>')}
  <button type="submit" class="btn-outline" data-label="{E(f['submit'])}" data-sending="{E(f['sending'])}">{E(f['submit'])}</button>
  <p class="form-error" hidden role="alert">{E(f['error'])} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</form>
<div class="form-done" hidden role="status" aria-live="polite" tabindex="-1">
  <svg class="check" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="none" stroke="currentColor" stroke-width="2"/><path d="M19 33l9 9 17-19" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>
  <h2>{E(f['thanks'])}</h2>
  <p>{E(f['thanks_p'])}</p>
  <div class="actions">
    <button type="button" class="btn-outline again">{E(f['again'])}</button>
    <a class="btn-link" href="{L['prefix']}index.html">{E(f['home'])}</a>
  </div>
</div>"""

def contact(L):
    P=L["prefix"]; c=L["contact"]
    return f"""
<section class="contact two-col">
  <div class="contact-info">
    <h1>{E(c['h1'])}</h1>
    <p>{E("로봇촬영 시스템 도입, 렌탈, 데모, 견적을 문의해 주세요." if L["lang"]=="ko" else "Ask us about system purchase, rental, demos and pricing.")}</p>
  </div>
</section>
<section class="contact-body">{form(L, c['ig'])}
</section>
"""

def postme(L):
    c=L["postme"]
    return f"""
<section class="postme-top"><a class="cta" href="products.html">{E(c['explore'])}</a></section>
<section class="contact two-col">
  <div class="contact-info">
    <h1>{E(c['h1'])}</h1>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><a href="{IG_MAIN}" target="_blank" rel="noopener">{E(c['ig'])}</a></p>
    <p><a href="{IG_POSTME}" target="_blank" rel="noopener">{E(c['tag'])}</a></p>
  </div>
</section>
<section class="contact-body">{form(L, c['tag'], with_subject=False)}
</section>
"""

PAGES = [("index","home",home),("products","products",products),("radius-sphere","cm1",cm1),("radius","radius",radius),
         ("contact","contact",contact),("contact-post-me","postme",postme),("privacy","privacy",privacy)]

# Renamed pages: old slug -> new slug.
REDIRECTS = {"cm-1": "radius-sphere"}

def main():
    for lang,L in T.items():
        outdir = ROOT if lang=="ko" else os.path.join(ROOT,"en")
        os.makedirs(outdir, exist_ok=True)
        for slug,key,fn in PAGES:
            title = L[key]["title"]
            with open(os.path.join(outdir, slug+".html"),"w",encoding="utf-8") as fh:
                fh.write(layout(L, slug, title, fn(L), slug))
            print("wrote", os.path.relpath(os.path.join(outdir, slug+".html"), ROOT))
    # old URLs -> new URLs (GitHub Pages has no server redirects, so emit meta-refresh stubs)
    for lang in T:
        for old,new in REDIRECTS.items():
            base = SITE+("/en/" if lang=="en" else "/")
            rel = os.path.join("" if lang=="ko" else "en", old+".html")
            with open(os.path.join(ROOT, rel),"w",encoding="utf-8") as fh:
                fh.write(f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><title>Redirecting…</title>'
                         f'<link rel="canonical" href="{base}{new}"><meta name="robots" content="noindex">'
                         f'<meta http-equiv="refresh" content="0; url={new}.html">'
                         f'<script>location.replace("{new}.html"+location.search+location.hash)</script></head>'
                         f'<body><a href="{new}.html">{new}</a></body></html>\n')
            print("wrote", rel, "(redirect)")
    # sitemap with hreflang alternates
    def alt(slug):
        ko=f"{SITE}/"+("" if slug=="index" else slug); en=f"{SITE}/en/"+("" if slug=="index" else slug)
        return (f'    <xhtml:link rel="alternate" hreflang="ko-KR" href="{ko}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="en-US" href="{en}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="x-default" href="{ko}"/>\n')
    entries=""
    for lang in ("ko","en"):
        for slug,_,_ in PAGES:
            loc=f"{SITE}/"+("en/" if lang=="en" else "")+("" if slug=="index" else slug)
            pri="1.0" if slug=="index" else ("0.9" if slug in ("radius-sphere","radius","products") else "0.6")
            entries+=f"  <url>\n    <loc>{loc}</loc>\n{alt(slug)}    <changefreq>monthly</changefreq>\n    <priority>{pri}</priority>\n  </url>\n"
    with open(os.path.join(ROOT,"sitemap.xml"),"w") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+entries+"</urlset>\n")
    with open(os.path.join(ROOT,"robots.txt"),"w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /scripts/\n\nSitemap: {SITE}/sitemap.xml\n")

if __name__=="__main__":
    main()
