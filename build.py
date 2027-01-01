# Builds the Red Panda Hostel & Café site (static pages for GitHub Pages).
import html, os

OUT = os.path.dirname(os.path.abspath(__file__))
VER = '20261227a'

from zh import ZH
MISSING_ZH = set()

def t(en, th, zh=None):
    zh = zh or ZH.get(en)
    if zh is None:
        MISSING_ZH.add(en); zh = en
    return f'<span lang="en">{en}</span><span lang="th">{th}</span><span lang="zh">{zh}</span>'

GOOGLE_G = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'

def svg_file(name):
    s = open(os.path.join(OUT, 'images/logos', name + '.svg')).read()
    return s.replace('<svg ', '<svg aria-hidden="true" ', 1)

TRIP = svg_file('tripdotcom')
HOTELS = svg_file('hotelsdotcom')

# ---------- facts (checked Dec 19, 2026) ----------
GMAPS = 'https://maps.app.goo.gl/93bPWGRK7kcnpus56'
GREVIEW = 'https://search.google.com/local/writereview?placeid=ChIJwUYs5fI72jARlVFokOLYma8'
DIRECT = 'https://letsbook.me/booking/redpandahostel'
LINKS = {
    'google': GMAPS,
    'agoda': 'https://www.agoda.com/partners/partnersearch.aspx?hid=41592561',
    'booking': 'https://www.booking.com/hotel/th/redpanda-hostel-amp-cafe.html',
    'hostelworld': 'https://www.hostelworld.com/hostels/p/329655/red-panda-hostel-and-cafe/',
    'trip': 'https://www.trip.com/hotels/chiang-mai-hotel-detail-114781917/red-panda-hostel-cafe/',
    'hotels': 'https://www.hotels.com/ho3883352320/',
}
EMAIL = 'redpandahostel@gmail.com'
PHONE = '+66 98 680 8808'
PHONE_TEL = '+66986808808'
IG = 'https://www.instagram.com/redpanda_hostel'
FB = 'https://www.facebook.com/redpandahostel'

NAV = [('index', 'Home', 'หน้าแรก'), ('rooms', 'Rooms', 'ห้องพัก'), ('reviews', 'Reviews', 'รีวิว'),
       ('gallery', 'Photos', 'รูปภาพ'), ('location', 'Location', 'ที่ตั้ง')]

def page(slug, title, desc, body, og='exterior-evening'):
    nav = '\n'.join(
        f'<a href="{s if s != "index" else "./"}{".html" if s != "index" else ""}"{" class=\"active\" aria-current=\"page\"" if s == slug else ""}>{t(en, th)}</a>'
        for s, en, th in NAV)
    return f'''<!doctype html>
<html lang="en" data-lang="en">
<head>
<meta charset="utf-8">
<meta name="facebook-domain-verification" content="1ppxxdyovyt1jkaozqh38qao5d59yz" />
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{SEARCH if slug == "index" else ""}
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Red Panda Hostel &amp; Café">
<meta property="og:image" content="https://redpandahostel.com/images/og/{slug}.jpg?v=1">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:image" content="https://redpandahostel.com/images/og/{slug}.jpg?v=1">
<meta property="og:url" content="https://redpandahostel.com/{"" if slug == "index" else slug}">
<link rel="canonical" href="https://redpandahostel.com/{"" if slug == "index" else slug}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F7F3EC">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="assets/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..800&family=Albert+Sans:wght@400;500;600;700&family=Kanit:wght@500;600&family=Anuphan:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v={VER}">
<link rel="stylesheet" href="assets/hostel.css?v={VER}">
<link rel="stylesheet" href="assets/theme.css?v={VER}">
{SCHEMA if slug == 'index' else ''}
</head>
<body>
<a href="#main" class="hp">Skip to content</a>
<header class="site-header">
<div class="wrap">
<a href="./" class="logo" aria-label="Red Panda Hostel and Café home"><img src="images/logos/logo-red-panda.png" alt="Red Panda" width="600" height="182"><span class="logo-sub">{t("Hostel &amp; Café · Chiang Mai", "โฮสเทลและคาเฟ่ · เชียงใหม่")}</span></a>
<div class="mob-bar"><div class="lang-sw" role="group" aria-label="Language"><button type="button" data-l="en" lang="en">EN</button><button type="button" data-l="th" lang="th">ไทย</button><button type="button" data-l="zh" lang="zh">中文</button></div>
<button type="button" class="menu-btn" aria-expanded="false" aria-controls="main-nav" aria-label="Menu"><span></span><span></span><span></span></button></div>
<nav class="nav" id="main-nav" aria-label="Main">
{nav}
<div class="lang-sw" role="group" aria-label="Language"><button type="button" data-l="en" lang="en">EN</button><button type="button" data-l="th" lang="th">ไทย</button><button type="button" data-l="zh" lang="zh">中文</button></div>
<a href="./#book" class="btn btn-sm">{t("Book a bed", "จองที่พัก")}</a>
</nav>
</div>
</header>
<main id="main">
{body}
</main>
{FOOTER}
<a href="./#book" class="btn book-fab">{t("Book a bed", "จองที่พัก")}</a>
<script src="assets/site.js?v={VER}"></script>
<script src="assets/hostel.js?v={VER}"></script>
</body>
</html>
'''

SEARCH = '<meta name="claude:search" content="Website for a boutique hostel and café in Chiang Mai, Thailand. Visitors see the dorms and private room, read guest ratings and reviews from Google and booking sites, browse a photo gallery, and pick dates that open the hostel on Booking.com, Agoda, Hostelworld, Trip.com, or Hotels.com. Warm sage green, walnut brown, and ivory look taken from the building, with wide bold type and sage highlighted words. A hotel landing page and booking hub.">'

SCHEMA = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Hostel","name":"Red Panda Hostel & Café","image":"https://redpandahostel.com/images/exterior-evening.jpg","url":"https://redpandahostel.com/",
"address":{"@type":"PostalAddress","streetAddress":"34/5 Hussadhisawee Road, Si Phum","addressLocality":"Mueang Chiang Mai","addressRegion":"Chiang Mai","postalCode":"50200","addressCountry":"TH"},
"geo":{"@type":"GeoCoordinates","latitude":18.7988155,"longitude":98.9797444},
"checkinTime":"14:00","checkoutTime":"12:00","email":"redpandahostel@gmail.com","telephone":"+66986808808","priceRange":"฿480–฿800","paymentAccepted":"Cash, Credit Card, Debit Card, Alipay, PromptPay","currenciesAccepted":"THB",
"amenityFeature":[{"@type":"LocationFeatureSpecification","name":"Breakfast available (฿150)","value":true},{"@type":"LocationFeatureSpecification","name":"Free WiFi","value":true},{"@type":"LocationFeatureSpecification","name":"Air conditioning","value":true},{"@type":"LocationFeatureSpecification","name":"Free parking","value":true}],
"sameAs":["https://www.instagram.com/redpanda_hostel","https://www.facebook.com/redpandahostel"]}
</script>'''

FOOTER = f'''<footer class="site-footer">
<div class="wrap">
<div style="flex:1 1 320px">
<img src="images/logos/logo-red-panda-sticker.png" alt="Red Panda" width="628" height="210" style="height:48px;width:auto">
<p style="margin:14px 0 0">{t("34/5 Hussadhisawee Road, Si Phum, Mueang Chiang Mai 50200<br>Across from Wat Santitham", "34/5 ถนนหัสดิเสวี ต.ศรีภูมิ อ.เมืองเชียงใหม่ 50200<br>ตรงข้ามวัดสันติธรรม")}</p>
<p style="margin:10px 0 0">{t("Check-in 2 PM · Check-out 12 PM · Café 8 AM–7 PM daily", "เช็คอิน 14:00 · เช็คเอาท์ 12:00 · คาเฟ่ 8:00–19:00 ทุกวัน")}</p>
</div>
<div style="flex:1 1 200px;line-height:1.9">
<a href="tel:{PHONE_TEL}">{PHONE}</a><br>
<a href="mailto:{EMAIL}">{EMAIL}</a><br>
<a href="{IG}" target="_blank" rel="noopener">Instagram</a><br>
<a href="{FB}" target="_blank" rel="noopener">Facebook</a><br>
<a href="{GMAPS}" target="_blank" rel="noopener">{t("Google Maps", "Google Maps")}</a>
</div>
<div style="flex:1 1 200px;line-height:1.9">
<a href="rooms.html">{t("Rooms", "ห้องพัก")}</a><br>
<a href="reviews.html">{t("Reviews", "รีวิว")}</a><br>
<a href="gallery.html">{t("Photos", "รูปภาพ")}</a><br>
<a href="location.html">{t("Location", "ที่ตั้ง")}</a><br>
<a href="privacy.html">{t("Privacy policy", "นโยบายความเป็นส่วนตัว", "Privacy policy")}</a><br>
<a href="https://redpanda.business" target="_blank" rel="noopener">{t("Red Panda Café at the Fusion Center", "เรดแพนด้าคาเฟ่ ที่ฟิวชั่นเซ็นเตอร์")}</a>
</div>
</div>
<p class="copy">© 2026 Fusion Global Co., Ltd. · {t("Red Panda Hostel &amp; Café, Chiang Mai", "เรดแพนด้า โฮสเทลแอนด์คาเฟ่ เชียงใหม่")}</p>
</footer>'''

# ---------- shared pieces ----------
def img(name, alt, cls='', eager=False, sm=True):
    src = f'images/{name}{"-sm" if sm else ""}.jpg'
    return f'<img src="{src}" alt="{alt}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} loading="{"eager" if eager else "lazy"}" decoding="async">'

RATINGS = [
    # key, label, score, out of, count, logo html
    ('google', 'Google', '4.9', '5', '153', GOOGLE_G),
    ('agoda', 'Agoda', '9.1', '10', '224', '<img src="images/logos/logo-agoda.png" alt="Agoda">'),
    ('booking', 'Booking.com', '9.1', '10', '87', '<img src="images/logos/logo-booking.png" alt="Booking.com">'),
    ('trip', 'Trip.com', '9.1', '10', '44', TRIP),
]

def rate_chips():
    out = []
    for k, label, s, o, c, logo in RATINGS:
        href = LINKS[k] if k != 'google' else GMAPS
        out.append(f'<a class="rate-chip" href="{href}" target="_blank" rel="noopener" aria-label="{label}: {s} out of {o}, {c} reviews">{logo}<b>{s}</b><small>/{o} · {c}</small></a>')
    return '<div class="rate-row">' + ''.join(out) + '</div>'

def ota_card(key, logo, score, featured=False):
    return f'''<a class="ota{" ota-feature" if featured else ""}" data-ota="{key}" href="{LINKS[key]}" target="_blank" rel="noopener">
<span class="ota-logo">{logo}</span>
{f'<span class="ota-score">{score}</span>' if score else ''}
<span class="ota-cta">{t("Check prices", "เช็คราคา")}</span></a>'''

OTAS = ''.join([
    ota_card('booking', '<img src="images/logos/logo-booking.png" alt="Booking.com">', t('9.1 Wonderful · 87 reviews', '9.1 ยอดเยี่ยม · 87 รีวิว')),
    ota_card('agoda', '<img class="tall" src="images/logos/logo-agoda.png" alt="Agoda">', t('9.1 Exceptional · 224 reviews', '9.1 ยอดเยี่ยม · 224 รีวิว')),
    ota_card('trip', TRIP + '<span>Trip.com</span>', t('9.1 Great · 44 reviews', '9.1 ดีมาก · 44 รีวิว')),
    ota_card('hotels', HOTELS + '<span>Hotels.com</span>', t('Also on Expedia', 'มีบน Expedia ด้วย')),
])

def avail(dark=False):
    return f'''<div class="avail" id="book" data-avail>
<h2 class="h-md" style="font-size:clamp(22px,2.6vw,30px);font-weight:900">{t('Check <span class="hl">availability</span>', 'เช็ค<span class="hl">ห้องว่าง</span>')}</h2>
<p class="avail-note" style="margin-top:8px">{t('Pick your dates, then choose where you like to book. Every link opens Red Panda with your dates filled in.', 'เลือกวันที่ แล้วเลือกเว็บไซต์ที่คุณชอบ ทุกลิงก์จะเปิดหน้าเรดแพนด้าพร้อมวันที่ที่คุณเลือก')}</p>
<div class="avail-fields" style="margin-top:18px">
<label>{t('Check-in', 'เช็คอิน')}<input type="date" name="checkin"></label>
<label>{t('Check-out', 'เช็คเอาท์')}<input type="date" name="checkout"></label>
<label>{t('Guests', 'ผู้เข้าพัก')}<select name="guests"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>8</option></select></label>
</div>
<div class="ota-grid">{OTAS}</div>
<p class="avail-note">{t('<b><span data-nights>2</span> nights</b> · Breakfast ฿150 in our café · Groups and mission teams, email <a href="mailto:' + EMAIL + '?subject=Group%20stay%20at%20Red%20Panda%20Hostel">' + EMAIL + '</a>', '<b><span data-nights>2</span> คืน</b> · อาหารเช้า ฿150 ที่คาเฟ่ · จองเป็นกลุ่ม อีเมล <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>')}</p>
</div>'''

FEATS = [
    ('M3 10.5 12 4l9 6.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z', 'Breakfast every morning, ฿150', 'อาหารเช้าทุกเช้า ฿150', 'Made to order in our café, with fresh juice, fruit, and Thai-grown coffee. Add it to any stay.', 'ทำสดในคาเฟ่ พร้อมน้ำผลไม้ ผลไม้ และกาแฟไทย เพิ่มได้ทุกการเข้าพัก'),
    ('M4 6h16v12H4zM4 10h16M9 6v12', 'Curtains on every bed', 'ม่านปิดทุกเตียง', 'Thick privacy curtains, a reading light, and a locker for each guest.', 'ม่านหนา ไฟอ่านหนังสือ และล็อกเกอร์ส่วนตัวทุกคน'),
    ('M12 3a5 5 0 0 1 5 5v2h1a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1h1V8a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v2h6V8a3 3 0 0 0-3-3z', 'Keycode entry', 'เข้าออกด้วยรหัส', 'Each floor is locked with a code, and guests rate our security 10/10.', 'ทุกชั้นล็อกด้วยรหัส ผู้เข้าพักให้คะแนนความปลอดภัย 10/10'),
    ('M12 2a4 4 0 0 1 4 4 4 4 0 0 1-4 4 4 4 0 0 1-4-4 4 4 0 0 1 4-4zm0 10c4.4 0 8 2.2 8 5v3H4v-3c0-2.8 3.6-5 8-5z', 'A whole floor for women', 'ชั้นสำหรับผู้หญิงทั้งชั้น', 'The third floor is female-only, with its own bathrooms.', 'ชั้น 3 สำหรับผู้หญิงเท่านั้น พร้อมห้องน้ำแยก'),
    ('M3 12h18M12 3v18M5 5l14 14M19 5 5 19', 'Cold A/C, hot showers', 'แอร์เย็น น้ำอุ่น', 'Air-conditioned rooms day and night, towels included, and fast WiFi.', 'แอร์ทั้งวันทั้งคืน มีผ้าเช็ดตัว และ WiFi'),
    ('M4 20V9l8-5 8 5v11M9 20v-6h6v6', 'Daily housekeeping', 'ทำความสะอาดทุกวัน', 'Our team cleans the rooms and makes the beds every day.', 'ทีมงานทำความสะอาดและจัดเตียงให้ทุกวัน'),
]

def feats():
    return '<div class="feat-grid six">' + ''.join(
        f'<div class="feat"><div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke="#14110F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{p}"/></svg></div><h3>{t(a, b)}</h3><p>{t(c, d)}</p></div>'
        for p, a, b, c, d in FEATS) + '</div>'

# ---------- reviews (real guest reviews, Google Maps, copied Dec 19, 2026) ----------
REVIEWS = [
    ('Michael M.', 'google', 'From the moment I arrived, the whole place felt incredibly warm, cozy, and welcoming — the kind of hostel where you instantly feel at home… They even helped me organize transportation to Mon Jam.'),
    ('Georgia M.', 'google', 'The staff were so kind and helpful, and made a mean FREE breakfast. The beds were so comfortable and luxurious. We loved that there was a whole female floor!! We couldn’t have asked for a better hostel.'),
    ('meghan l.', 'google', 'This is the only place I like to stay when I am passing through Chiang Mai… It is clean, newly built, very stylish. The beds feel like little capsule hotels. The staff is incredibly friendly. They serve a great breakfast. You can’t beat the price.'),
    ('Thananya D.', 'google', 'It’s my first time in Chiang Mai, and Red Panda Hostel made my holiday here the best! The room was clean, and the bed was really soft… The safety and security here are great! I felt very safe during my stay.'),
    ('Elizabeth S.', 'google', 'We stayed at Red Panda Hostel at both the beginning and end of our trip to Thailand, and it honestly couldn’t have been a better experience… You can tell they truly have a servant’s heart and care about every guest who walks through the door.'),
    ('Kit', 'google', '10/10 experience! The vibe was amazing, the beds were comfortable, and everything was clean. The free breakfast served daily was great! The staff went above and beyond to make me feel at home.'),
    ('Bence S.', 'google', 'I have been coming back to this place again and again, because I am so happy with everything. Always clean, charming hostel. The breakfast you can choose and tastes amazing also… One if not the best hostel in Chiang Mai.'),
    ('Kaya', 'google', 'It’s not just a hostel—it also doubles as a café, and their coffee and drinks are truly delightful… spotlessly clean shared bathrooms, incredibly soft beds, and a delicious breakfast.'),
    ('Breanna G.', 'google', 'The hostel staff were absolutely amazing; they always had a smile and were always willing to help. Breakfast was yummy; the home-made sodas were my favorite… I will definitely be staying here again during my next visit!'),
    ('Madi D.', 'google', 'The location is prime, rooms are clean and comfortable, staff is incredibly friendly, price is affordable—It had it all… Do yourself a favor and book your stay at the Red Panda.'),
    ('Trip.com guest', 'trip', 'Modern quiet hostel with a cafe in a good location. The place is very clean, the breakfast is included and it is sufficient. 7/11, laundry, pharmacy 10-150 meters from the property.'),
    ('Annelise M.', 'google', 'Staff here was incredible. The beds are so comfortable and private feeling. Lockers in each room for extra storage space! I loved the cafe as well.'),
    ('Christine W.', 'google', 'The whole place is super modern and convenient. The bed is super clean and comfortable, the breakfast is awesome with many options, both the receptionists are helpful and nice, met some really nice people from different countries.'),
    ('Karen N.', 'google', 'Such a lovely staff. The breakfast was really yummy, the place is clean. The dorms have AC turned on during all day and night. There’s a cafe with yummy coffee and matcha! I will come back definitely.'),
    ('Lisa A.', 'google', 'The room we stayed in was bunk style which suited the 4 women in my group perfectly… The shower itself had plenty of hot water… The ladies even made our beds each day. I would absolutely stay here again.'),
    ('Charlie M.', 'google', 'Amazing location. Very friendly staff. I stayed in a private room and it was very comfortable and great value. Facilities were great and always kept very clean.'),
]

def quote(r):
    name, src, text = r
    srcs = {'google': (GOOGLE_G, 'Google'), 'trip': (TRIP, 'Trip.com')}
    logo, label = srcs[src]
    return f'''<figure class="quote"><p>{html.escape(text)}</p>
<footer><span class="avatar" aria-hidden="true">{html.escape(name[0].upper())}</span>{html.escape(name)}<span class="src">{logo}{label}</span></footer></figure>'''

# ---------- rooms ----------
USD_RATE = 33  # baht per US dollar (Dec 2026); update if the rate moves a lot
def usd(price): return f'US${round(int(price) / USD_RATE)}'

ROOMS = [
    dict(id='female-4', spec_en='4 bunks · 15 m²', spec_th='เตียงสองชั้น 4 เตียง · 15 ตร.ม.', tag='f', tag_en='Women only · 3rd floor', tag_th='ผู้หญิงเท่านั้น · ชั้น 3',
         en='4-Bed Female Dorm', th='ห้องรวมหญิง 4 เตียง', price='480',
         d_en='Our quietest dorm: four curtained bunks on the female-only floor. Great for friends traveling together.',
         d_th='ห้องรวมที่เงียบที่สุด เตียงสองชั้นมีม่าน 4 เตียง บนชั้นผู้หญิงล้วน เหมาะกับเพื่อนที่เดินทางด้วยกัน',
         pics=[('dorm-friends', 'Friends in a female dorm'), ('bed-reading', 'Guest reading in a curtained bunk'), ('bunk-ab', 'Bunks A and B with a locker')]),
    dict(id='female-8', spec_en='8 bunks · 20 m²', spec_th='เตียงสองชั้น 8 เตียง · 20 ตร.ม.', tag='f', tag_en='Women only · 3rd floor', tag_th='ผู้หญิงเท่านั้น · ชั้น 3',
         en='8-Bed Female Dorm', th='ห้องรวมหญิง 8 เตียง', price='480',
         d_en='Eight bunks with thick curtains, reading lights, and lockers, on a floor with its own women’s bathrooms.',
         d_th='เตียงสองชั้น 8 เตียง ม่านหนา ไฟอ่านหนังสือ และล็อกเกอร์ บนชั้นที่มีห้องน้ำหญิงแยก',
         pics=[('bed-curtain', 'Curtained bunk with reading light'), ('dorm-aisle', 'Dorm aisle with curtained bunks'), ('bathroom', 'Shared bathroom with three sinks')]),
    dict(id='male-8', spec_en='8 bunks · 20 m² · 2 rooms', spec_th='เตียงสองชั้น 8 เตียง · 20 ตร.ม. · 2 ห้อง', tag='m', tag_en='Men · 2nd floor', tag_th='ผู้ชาย · ชั้น 2',
         en='8-Bed Male Dorm', th='ห้องรวมชาย 8 เตียง', price='480',
         d_en='Two eight-bed dorms on the second floor, one with a mountain view. Same comfy bunks, curtains, and lockers.',
         d_th='ห้องรวม 8 เตียง 2 ห้องที่ชั้น 2 หนึ่งห้องมองเห็นวิวดอย เตียงนุ่ม มีม่านและล็อกเกอร์เหมือนกัน',
         pics=[('dorm-bunks', 'Eight-bed dorm with bunks'), ('dorm-aisle', 'Dorm aisle'), ('bunk-ab', 'Bunks with a locker and coat rack')]),
    dict(id='private', spec_en='Sleeps 2 · shared bathroom', spec_th='พักได้ 2 คน · ห้องน้ำรวม', tag='', tag_en='Private · sleeps 2', tag_th='ห้องส่วนตัว · พักได้ 2 คน',
         en='Private Room', th='ห้องส่วนตัว', price='665',
         d_en='A private room for one or two, with a shared bathroom down the hall. Breakfast in the café is ฿150.',
         d_th='ห้องส่วนตัวสำหรับ 1–2 คน ใช้ห้องน้ำรวม อาหารเช้าที่คาเฟ่ ฿150',
         pics=[('bed-reading', 'Soft white bedding'), ('lounge', 'Guest lounge with leather sofas'), ('bathroom', 'Shared bathroom')]),
]
TICKS = [('Breakfast ฿150', 'อาหารเช้า ฿150'), ('Air conditioning', 'เครื่องปรับอากาศ'), ('Privacy curtain and reading light', 'ม่านและไฟอ่านหนังสือ'),
         ('Personal locker', 'ล็อกเกอร์ส่วนตัว'), ('Towels and drinking water', 'ผ้าเช็ดตัวและน้ำดื่ม'), ('Free WiFi', 'WiFi ฟรี')]

def room_full(r):
    tag = f'<span class="room-tag {r["tag"]}">{t(r["tag_en"], r["tag_th"])}</span>'
    pics = ''.join(f'<a href="images/{n}.jpg" data-lb="room-{r["id"]}">{img(n, a)}</a>' for n, a in r['pics'])
    ticks = ''.join(f'<li>{t(a, b)}</li>' for a, b in (TICKS if r['id'] != 'private' else [TICKS[0], TICKS[1], ('Bed for one or two', 'เตียงสำหรับ 1–2 คน'), ('Shared bathroom', 'ห้องน้ำรวม'), TICKS[4], TICKS[5]]))
    return f'''<article class="room" id="{r["id"]}">
<div class="room-pics">{pics}</div>
<div class="room-body">{tag}
<h3>{t(r["en"], r["th"])}</h3>
<p class="spec">{t(r["spec_en"], r["spec_th"])}</p>
<p class="muted" style="margin:0">{t(r["d_en"], r["d_th"])}</p>
<ul class="ticks">{ticks}</ul>
<div class="room-foot"><span class="from">{t("From about", "เริ่มต้นประมาณ")}<b>฿{r["price"]}<span class="usd">≈ {usd(r["price"])}</span></b>{t("per night", "ต่อคืน", "每晚")}<small class="live-note">{t("Live price for your dates shown at booking", "ราคาจริงตามวันที่จะแสดงตอนจอง", "实际价格将在预订时按日期显示")}</small></span>
<a href="./#book" class="btn">{t("Check dates", "เช็ควันว่าง")}</a></div>
</div></article>'''

def room_card(r):
    n, a = r['pics'][0]
    return f'''<a class="rcard" href="rooms.html#{r["id"]}"><div class="pic">{img(n, a)}</div><div class="body">
<span class="room-tag {r["tag"]}" style="align-self:flex-start;font-size:12px">{t(r["tag_en"], r["tag_th"])}</span>
<h3>{t(r["en"], r["th"])}</h3><p class="spec">{t(r["spec_en"], r["spec_th"])}</p><p>{t(r["d_en"], r["d_th"])}</p>
<span class="price-line">{t(f"From ฿{r['price']} (≈ {usd(r['price'])}) / night →", f"เริ่มต้น ฿{r['price']} (≈ {usd(r['price'])}) / คืน →", f"每晚 ฿{r['price']}（≈ {usd(r['price'])}）起 →")}</span></div></a>'''

# ---------- pages ----------
AMEN = [
    ('M4 11h16M6 11V7a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4M5 11v6M19 11v6M8 17h8', 'Breakfast ฿150', 'อาหารเช้า ฿150'),
    ('M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M12 19.5h.01', 'Free WiFi', 'WiFi ฟรี'),
    ('M12 3v18M3 12h18M5.6 5.6l12.8 12.8M18.4 5.6 5.6 18.4', 'Air conditioning', 'เครื่องปรับอากาศ'),
    ('M5 4h14v16H5zM5 12h14M12 8v.01M12 16v.01', 'Personal lockers', 'ล็อกเกอร์ส่วนตัว'),
    ('M7 11V8a5 5 0 0 1 10 0v3M5 11h14v10H5z', 'Keycode entry', 'เข้าออกด้วยรหัส'),
    ('M12 3l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z', 'Daily housekeeping', 'ทำความสะอาดทุกวัน'),
    ('M6 7h12l-1 14H7zM9 7V5a3 3 0 0 1 6 0v2', 'Luggage storage', 'ฝากกระเป๋า'),
    ('M5 17h14M6 17V9l3-4h6l3 4v8M8 13h.01M16 13h.01', 'Free parking', 'ที่จอดรถฟรี'),
]

def amenities():
    return '<ul class="amen">' + ''.join(
        f'<li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{p}"/></svg><span>{t(a, b)}</span></li>'
        for p, a, b in AMEN) + '</ul>'

SLIDES = [('exterior-evening', 'dorm-friends', 'Red Panda Hostel and Café'), ('welcome', 'welcome-m', 'A guest arriving at the front door'),
          ('breakfast-table', 'breakfast-table-m', 'Friends at breakfast in the café'), ('lobby-friends', 'team-m', 'The Red Panda team and guests')]

def bookbar():
    return f'''<div class="bookbar-wrap" id="book" data-avail>
<form class="bookbar" onsubmit="return false">
<label>{t('Check-in', 'เช็คอิน')}<input type="date" name="checkin"></label>
<label>{t('Check-out', 'เช็คเอาท์')}<input type="date" name="checkout"></label>
<label>{t('Guests', 'ผู้เข้าพัก')}<select name="guests"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>8</option></select></label>
<a class="btn" data-direct href="{DIRECT}">{t('Check rates &amp; book', 'เช็คราคาและจอง', '查看价格并预订')}</a>
</form>
<p class="bookbar-note">{t('Breakfast ฿150 · <span data-nights>2</span> <span data-nw>nights</span> selected · Questions or groups: <a href="tel:' + PHONE_TEL + '">' + PHONE + '</a> · <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>', 'อาหารเช้า ฿150 · <span data-nights>2</span> คืน · สอบถามหรือจองกลุ่ม: <a href="tel:' + PHONE_TEL + '">' + PHONE + '</a> · <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>', '早餐 ฿150 · 已选 <span data-nights>2</span> 晚 · 团体或问题请致电 <a href="tel:' + PHONE_TEL + '">' + PHONE + '</a> 或邮件 <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>')}</p>
<p class="bookbar-also">{t('Best price when you book here, at least 10% below Agoda and Booking.com. Also on', 'ราคาดีที่สุดเมื่อจองที่นี่ ถูกกว่า Agoda และ Booking.com อย่างน้อย 10% หรือจองผ่าน', '在这里预订最划算，比 Agoda 和 Booking.com 至少便宜10%。也可在')} <a data-ota="agoda" href="{LINKS['agoda']}" target="_blank" rel="noopener">Agoda</a> · <a data-ota="booking" href="{LINKS['booking']}" target="_blank" rel="noopener">Booking.com</a> · <a data-ota="trip" href="{LINKS['trip']}" target="_blank" rel="noopener">Trip.com</a></p>
</div>'''


MERCH_IMG = 'https://images.foodstory.co/restaurant/bcd5e586-d5cc-4077-bea4-05980d66451f/3147061f-f844-4d9b-bf26-6be66ba90868/menu/'
MERCH = [('Red panda plush #1', 'ตุ๊กตาเรดแพนด้า #1', '红熊猫毛绒玩具 #1', '20250715061135498000S'), ('Red panda plush #2', 'ตุ๊กตาเรดแพนด้า #2', '红熊猫毛绒玩具 #2', '20260124070406177000S'), ('Red panda plush #3', 'ตุ๊กตาเรดแพนด้า #3', '红熊猫毛绒玩具 #3', '20260124070528526000S'), ('Red panda plush #4', 'ตุ๊กตาเรดแพนด้า #4', '红熊猫毛绒玩具 #4', '20260622071901016000S'), ('Red panda plush #5', 'ตุ๊กตาเรดแพนด้า #5', '红熊猫毛绒玩具 #5', '20261119035908716000S'), ('Fluffy red panda', 'เรดแพนด้าขนฟู', '蓬松红熊猫', '20260124065937919000S'), ('Arm-hug red panda', 'ตุ๊กตาเรดแพนด้ากอดแขน', '抱臂红熊猫', '20250715061440736000S'), ('Keychain', 'พวงกุญแจ', '钥匙扣', '20250715041159059000S'), ('Spinning keychain', 'พวงกุญแจแบบหมุน', '旋转钥匙扣', '20260124070210231000S'), ('Sticker', 'สติกเกอร์', '贴纸', '20250715041249629000S'), ('Embroidered patch', 'ตัวรีดปัก', '刺绣贴布', '20250715061107310000S'), ('Poster', 'โปสเตอร์', '海报', '20260622072652495000S'), ('Book bag', 'กระเป๋าใส่หนังสือ', '书包', '20250715061157714000S'), ('Handbag, small', 'กระเป๋าถือ ใบเล็ก', '手提包（小）', '20250715061238106000S'), ('Handbag, large', 'กระเป๋าถือ ใบใหญ่', '手提包（大）', '20250715061257646000S'), ('Backpack, small', 'กระเป๋าเป้ ใบเล็ก', '双肩包（小）', '20250715061339927000S'), ('Backpack, large', 'กระเป๋าเป้ ใบใหญ่', '双肩包（大）', '20250715061417238000S'), ('T-shirts, sizes M to XXL', 'เสื้อยืด ไซซ์ M ถึง XXL', 'T恤，尺码M至XXL', None), ('Coffee beans, dark and medium roast', 'เมล็ดกาแฟ คั่วเข้มและคั่วกลาง', '咖啡豆，深烘和中烘', None)]

def home():
    MERCH_CARDS = ''.join(
        f'<figure class="goods">' + (f'<img src="{MERCH_IMG}{im}" alt="{a}" loading="lazy" decoding="async">' if im else '<div class="goods-noimg" aria-hidden="true">Red Panda</div>')
        + f'<figcaption>{t(a, b, c)}</figcaption></figure>' for a, b, c, im in MERCH)
    slides = ''.join(f'<picture style="--i:{i}"><source media="(max-width:700px)" srcset="images/{m}.jpg"><img src="images/{d}.jpg" alt="{alt}"{"" if i == 0 else " loading=" + chr(34) + "lazy" + chr(34)}></picture>' for i, (d, m, alt) in enumerate(SLIDES))
    marquee = ''.join(quote(r) for r in REVIEWS[:10])
    body = f'''
<section class="hero-rph hero-slides">
<div class="slides">{slides}</div>
<div class="wrap">
<p class="eyebrow">{t("Boutique hostel &amp; café · Chiang Mai", "โฮสเทลบูติกและคาเฟ่ · เชียงใหม่")}</p>
<h1 class="h-xl">{t('Sleep soft. <span class="hl">Wake up to breakfast.</span>', 'นอนหลับสบาย <span class="hl">ตื่นมามีอาหารเช้า</span>')}</h1>
{rate_chips()}
</div>
</section>
<div class="bookbar-band"><div class="wrap">{bookbar()}</div></div>

<section class="section">
<div class="wrap split">
<div class="photo-stack"><div class="photo" style="aspect-ratio:4/5;max-height:640px">{img("welcome", "A guest at Red Panda’s front door", sm=False)}</div></div>
<div>
<p class="eyebrow ink">{t("Welcome to Red Panda", "ยินดีต้อนรับสู่เรดแพนด้า")}</p>
<h2 class="h-lg">{t('A calm place to land in <span class="hl">Chiang Mai.</span>', 'ที่พักสงบๆ <span class="hl">ในเชียงใหม่</span>')}</h2>
<p class="lead" style="margin:20px 0 0">{t("A café on the ground floor, two quiet floors of rooms above, and a team guests keep naming in their reviews. We’re across the road from Wat Santitham, a short walk to the old city.", "คาเฟ่ที่ชั้นล่าง ห้องพักเงียบสงบสองชั้นด้านบน และทีมงานที่ผู้เข้าพักพูดถึงในรีวิว ตรงข้ามวัดสันติธรรม เดินไม่ไกลถึงเมืองเก่า")}</p>
{amenities()}
<div class="row"><a href="rooms.html" class="btn">{t("Explore the rooms", "ดูห้องพัก")}</a><a href="gallery.html" class="btn btn-outline" style="color:var(--walnut)">{t("See photos", "ดูรูปภาพ")}</a></div>
</div>
</div>
</section>

<section class="section cream">
<div class="wrap">
<div class="sec-head"><div><p class="eyebrow ink">{t("Rooms", "ห้องพัก")}</p><h2 class="h-lg">{t('Available <span class="hl">beds.</span>', 'เตียง<span class="hl">ว่าง</span>', '可订<span class="hl">床位。</span>')}</h2></div>
<a href="rooms.html" class="btn btn-dark">{t("All room details", "รายละเอียดห้องทั้งหมด")}</a></div>
<div class="grid" style="margin-top:36px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))">{''.join(room_card(r) for r in ROOMS)}</div>
</div>
</section>

<section class="section">
<div class="wrap">
<div class="sec-head"><div><p class="eyebrow ink">{t("Guest reviews", "รีวิวจากผู้เข้าพัก")}</p><h2 class="h-lg">{t('Rated <span class="hl">4.9</span> on Google', 'คะแนน <span class="hl">4.9</span> บน Google')}</h2>
<p class="lead">{t("153 Google reviews, and 9.1 on Agoda, Booking.com, and Trip.com.", "153 รีวิวบน Google และคะแนน 9.1 บน Agoda, Booking.com และ Trip.com")}</p></div>
<a href="reviews.html" class="btn btn-dark">{t("Read all reviews", "อ่านรีวิวทั้งหมด")}</a></div>
</div>
<div class="marquee"><div class="marquee-track">{marquee}{marquee.replace('<figure class="quote">', '<figure class="quote" aria-hidden="true">')}</div></div>
</section>

<section class="section dark">
<div class="wrap split">
<div>
<p class="eyebrow">{t("The café downstairs", "คาเฟ่ชั้นล่าง")}</p>
<h2 class="h-lg">{t('Coffee first. <span class="hl">Then Chiang Mai.</span>', 'กาแฟก่อน <span class="hl">แล้วค่อยเที่ยวเชียงใหม่</span>')}</h2>
<p class="lead" style="margin:20px 0 0">{t("Breakfast is made to order every morning for ฿150. Stay for a latte made with beans from farms near Chiang Mai, homemade sodas, and a quiet table to work at.", "อาหารเช้าทำสดทุกเช้า ราคา ฿150 นั่งต่อกับลาเต้จากเมล็ดกาแฟฟาร์มใกล้เชียงใหม่ โซดาโฮมเมด และโต๊ะเงียบๆ สำหรับทำงาน")}</p>
<div class="facts"><div class="fact"><small>{t("Café", "คาเฟ่")}</small><b>8 AM–7 PM</b></div><div class="fact"><small>{t("Check-in", "เช็คอิน")}</small><b>2 PM</b></div><div class="fact"><small>{t("Check-out", "เช็คเอาท์")}</small><b>12 PM</b></div></div>
</div>
<div class="cafe-pics">{img("breakfast-table", "Guests laughing over breakfast", sm=False)}{img("barista", "Barista at the espresso machine")}{img("iced-coffee", "Iced coffee with honey")}</div>
</div>
</section>

<section class="section cream" id="shop">
<div class="wrap">
<div class="sec-head"><div><p class="eyebrow ink">{t("Red Panda goods", "ของที่ระลึกเรดแพนด้า", "红熊猫周边")}</p><h2 class="h-lg">{t('Take a little <span class="hl">Red Panda</span> home.', 'พา<span class="hl">เรดแพนด้า</span>กลับบ้าน', '把<span class="hl">红熊猫</span>带回家。')}</h2>
<p class="lead">{t("Available for purchase at the hostel. Ask at the front desk.", "มีจำหน่ายที่โฮสเทล สอบถามได้ที่เคาน์เตอร์ต้อนรับ", "可在旅舍购买，请到前台咨询。")}</p></div></div>
<div class="goods-grid">{MERCH_CARDS}</div>
</div>
</section>

<section class="section">
<div class="wrap">
<div class="sec-head"><div><p class="eyebrow ink">{t("Gallery", "แกลเลอรี")}</p><h2 class="h-lg">{t('Come on <span class="hl">in.</span>', 'เชิญ<span class="hl">ข้างใน</span>')}</h2></div>
<a href="gallery.html" class="btn btn-dark">{t("All photos", "รูปทั้งหมด")}</a></div>
<div class="mosaic">
<a class="w2 h2" href="images/lobby-friends.jpg" data-lb="home">{img("lobby-friends", "Guests in the lobby", sm=False)}</a>
<a href="images/barista.jpg" data-lb="home">{img("barista", "Barista pulling an espresso")}</a>
<a class="h2" href="images/team.jpg" data-lb="home">{img("team", "The Red Panda team")}</a>
<a href="images/bed-curtain.jpg" data-lb="home">{img("bed-curtain", "Curtained bunk with reading light")}</a>
<a class="w2" href="images/bike-wall.jpg" data-lb="home">{img("bike-wall", "Lobby wall with a bicycle")}</a>
<a href="images/lounge.jpg" data-lb="home">{img("lounge", "Guest lounge")}</a>
<a href="images/bathroom.jpg" data-lb="home">{img("bathroom", "Shared bathroom")}</a>
</div>
</div>
</section>

<section class="section cream">
<div class="wrap split">
<div>
<p class="eyebrow ink">{t("Location", "ที่ตั้ง")}</p>
<h2 class="h-lg">{t('Quiet street. <span class="hl">Close to everything.</span>', 'ถนนเงียบ <span class="hl">ใกล้ทุกที่</span>')}</h2>
<p class="lead" style="margin:20px 0 0">{t("34/5 Hussadhisawee Road, across from Wat Santitham.", "34/5 ถนนหัสดิเสวี ตรงข้ามวัดสันติธรรม")}</p>
<ul class="near" style="max-width:520px">
<li><span>{t("Old city (Chang Phueak Gate)", "เมืองเก่า (ประตูช้างเผือก)")}</span><span>{t("5 min walk", "เดิน 5 นาที")}</span></li>
<li><span>{t("Wat Phra Singh", "วัดพระสิงห์")}</span><span>1.2 km</span></li>
<li><span>{t("Nimman Road", "ถนนนิมมานเหมินท์")}</span><span>1.6 km</span></li>
<li><span>{t("Chiang Mai Airport", "สนามบินเชียงใหม่")}</span><span>{t("15 min drive", "ขับรถ 15 นาที")}</span></li>
</ul>
<div class="row"><a href="location.html" class="btn">{t("Map and directions", "แผนที่และการเดินทาง")}</a></div>
</div>
<div class="photo" style="aspect-ratio:3/4;max-height:620px">{img("exterior-sign", "Red Panda sign outside the hostel", sm=False)}</div>
</div>
</section>

<section class="section">
<div class="wrap"><div class="sister">
{img("fusion-cafe", "Red Panda Café at the Fusion Center, across from Chiang Mai University")}
<div>
<p class="eyebrow ink">{t("Our other location", "อีกหนึ่งสาขา")}</p>
<h2 class="h-lg" style="font-size:clamp(26px,3vw,40px)">{t("Red Panda Café at the Fusion Center", "เรดแพนด้าคาเฟ่ ที่ฟิวชั่นเซ็นเตอร์")}</h2>
<p class="muted" style="margin:14px 0 0;font-size:17px">{t("Our award-winning burger café across from Chiang Mai University, with co-working rooms and a free game room.", "คาเฟ่เบอร์เกอร์รางวัล ตรงข้ามมหาวิทยาลัยเชียงใหม่ มีห้องทำงานและห้องเกมฟรี")}</p>
<div class="row" style="gap:12px;flex-wrap:wrap"><a href="https://redpanda.business" class="btn btn-dark" target="_blank" rel="noopener">{t("Visit redpanda.business", "ไปที่ redpanda.business", "访问 redpanda.business")}</a><a href="https://thefusion.center" class="btn btn-outline" target="_blank" rel="noopener">{t("The Fusion Center", "ฟิวชั่นเซ็นเตอร์", "Fusion Center")}</a></div>
</div></div></div>
</section>'''
    return page('index', 'Red Panda Hostel &amp; Café · Chiang Mai', 'Boutique hostel and café in Chiang Mai: curtained bunks, a female-only floor, a café breakfast, and 4.9 stars on Google. Book direct for the best price, at least 10% below Agoda and Booking.com.', body)

def rooms():
    body = f'''
<section class="page-hero dark">
<div class="wrap split">
<div>
<p class="eyebrow">{t("Rooms · 28 dorm beds and a private room", "ห้องพัก · 28 เตียงหอพักและห้องส่วนตัว")}</p>
<h1 class="h-xl">{t('Rooms that feel like <span class="hl">yours.</span>', 'ห้องที่รู้สึกเหมือน<span class="hl">บ้าน</span>')}</h1>
<p class="lead" style="margin:22px 0 0">{t("Men’s dorms on the second floor. A female-only third floor. A private room for couples and friends. Breakfast in the café is ฿150.", "ห้องรวมชายที่ชั้น 2 ชั้น 3 สำหรับผู้หญิงเท่านั้น และห้องส่วนตัวสำหรับคู่รักหรือเพื่อน อาหารเช้าที่คาเฟ่ ฿150", "二楼是男性宿舍，三楼是女性专用楼层，还有一间适合情侣和朋友的独立房。咖啡馆早餐 ฿150。")}</p>
<div class="row"><a href="./#book" class="btn">{t("Check availability", "เช็คห้องว่าง")}</a> <a href="beds" class="btn btn-outline">{t("See the bunks in 3D", "ดูเตียงแบบ 3 มิติ", "3D 查看床位")}</a></div>
</div>
<div class="photo" style="aspect-ratio:4/3">{img("dorm-friends", "Three friends in a dorm room", sm=False, eager=True)}</div>
</div>
</section>
<section class="section" style="padding-top:56px">
<div class="wrap">{''.join(room_full(r) for r in ROOMS)}
<p class="updated">{t("Prices are typical nightly rates and change with the season. You’ll see the exact price on the booking site. US dollar prices are approximate.", "ราคาเป็นราคาโดยประมาณต่อคืนและเปลี่ยนตามฤดูกาล ดูราคาจริงได้ที่เว็บไซต์จอง ราคาดอลลาร์สหรัฐเป็นราคาโดยประมาณ", "价格为每晚参考价，随季节变化。确切价格以预订网站为准。美元价格为约数。")}</p>
</div>
</section>
<section class="section dark">
<div class="wrap">
<p class="eyebrow">{t("Good to know", "ข้อมูลที่ควรรู้")}</p>
<h2 class="h-lg">{t('House <span class="hl">info</span>', 'ข้อมูล<span class="hl">ที่พัก</span>')}</h2>
<div class="facts">
<div class="fact"><small>{t("Check-in", "เช็คอิน")}</small><b>{t("2 PM–7 PM", "14:00–19:00")}</b></div>
<div class="fact"><small>{t("Check-out", "เช็คเอาท์")}</small><b>{t("By 12 PM", "ก่อน 12:00")}</b></div>
<div class="fact"><small>{t("Reception", "แผนกต้อนรับ")}</small><b>{t("8 AM–5 PM", "8:00–17:00")}</b></div>
<div class="fact"><small>{t("Ages", "อายุ")}</small><b>18+</b></div>
</div>
<div class="feat-grid">
<div class="feat"><h3>{t("Arriving late?", "มาถึงดึก?")}</h3><p>{t("Message us before 5 PM and we’ll get you in smoothly.", "ส่งข้อความหาเราก่อน 17:00 เราจะช่วยให้เข้าพักได้สะดวก")}</p></div>
<div class="feat"><h3>{t("Free extras", "บริการฟรี")}</h3><p>{t("WiFi, towels, drinking water, lockers, luggage storage, and parking. Breakfast is ฿150.", "WiFi ผ้าเช็ดตัว น้ำดื่ม ล็อกเกอร์ ฝากกระเป๋า และที่จอดรถ อาหารเช้า ฿150", "WiFi、毛巾、饮用水、储物柜、行李寄存和停车。早餐 ฿150。")}</p></div>
<div class="feat"><h3>{t("House rules", "กฎของที่พัก")}</h3><p>{t("No smoking indoors, no pets, and no outside visitors upstairs, so everyone sleeps well.", "ห้ามสูบบุหรี่ในอาคาร ห้ามนำสัตว์เลี้ยง และห้ามบุคคลภายนอกขึ้นชั้นบน เพื่อให้ทุกคนพักผ่อนได้เต็มที่")}</p></div>
<div class="feat"><h3>{t("Ways to pay", "ช่องทางชำระเงิน", "付款方式")}</h3><p>{t("Cash, credit and debit cards, Alipay, and Thai QR (PromptPay).", "เงินสด บัตรเครดิตและบัตรเดบิต Alipay และสแกน QR ธนาคารไทย (พร้อมเพย์)", "现金、信用卡和借记卡、支付宝，以及泰国银行二维码（PromptPay）。")}</p></div>
<div class="feat"><h3>{t("Groups and teams", "กลุ่มและทีม")}</h3><p>{t("Booking a whole dorm or floor? Call or email us for group rates.", "ต้องการจองทั้งห้องหรือทั้งชั้น? โทรหรืออีเมลหาเราเพื่อขอราคากลุ่ม", "要包下整间宿舍或整层楼？请致电或发邮件询问团体价。")} <a href="tel:{PHONE_TEL}" style="color:var(--gold)">{PHONE}</a> · <a href="mailto:{EMAIL}" style="color:var(--gold)">{EMAIL}</a></p></div>
</div>
</div>
</section>'''
    return page('rooms', 'Rooms · Red Panda Hostel &amp; Café, Chiang Mai', 'Female-only 4-bed and 8-bed dorms, 8-bed male dorms, and a private room in Chiang Mai, with a café breakfast for ฿150.', body, og='dorm-friends')

def reviews():
    cards = []
    for k, label, s, o, c, logo in RATINGS:
        stars = '★★★★★'
        cards.append(f'''<a class="score" href="{LINKS[k]}" target="_blank" rel="noopener"><span class="s-logo">{logo}{"<span>Trip.com</span>" if k=="trip" else ""}</span>
<span class="big">{s}<small> / {o}</small></span><span class="meta">{t(f"{c} reviews on {label}", f"{c} รีวิวบน {label}")}</span><span class="go">{t("Read them →", "อ่านรีวิว →")}</span></a>''')
    subs = [('Staff', 'พนักงาน', 9.5), ('Cleanliness', 'ความสะอาด', 9.2), ('Value for money', 'ความคุ้มค่า', 9.1), ('Comfort', 'ความสบาย', 9.0), ('Facilities', 'สิ่งอำนวยความสะดวก', 8.9), ('Location', 'ทำเล', 8.7)]
    bars = ''.join(f'<div class="bar"><span>{t(a, b)}</span><span class="track"><span class="fill" data-w="{v*10:.0f}%"></span></span><b>{v}</b></div>' for a, b, v in subs)
    body = f'''
<section class="page-hero dark">
<div class="wrap">
<p class="eyebrow">{t("Reviews from Google, Agoda, Booking.com, and Trip.com", "รีวิวจาก Google, Agoda, Booking.com และ Trip.com")}</p>
<h1 class="h-xl">{t('Guests say it <span class="hl">best.</span>', 'ให้ผู้เข้าพัก<span class="hl">เล่าให้ฟัง</span>')}</h1>
<p class="lead" style="margin:22px 0 0">{t("Close to 500 reviews across the big booking sites, and they keep mentioning the same things: kind staff, soft beds, and that breakfast.", "เกือบ 500 รีวิวจากเว็บไซต์จองชั้นนำ และทุกคนพูดถึงเรื่องเดียวกัน: พนักงานใจดี เตียงนุ่ม และอาหารเช้า")}</p>
<div class="score-grid">{''.join(cards)}</div>
<p class="updated">{t("Scores as shown on each site on December 19, 2026.", "คะแนนตามที่แสดงบนแต่ละเว็บไซต์ ณ วันที่ 19 ธันวาคม 2026")}</p>
</div>
</section>
<section class="section">
<div class="wrap split" style="align-items:flex-start">
<div>
<p class="eyebrow ink">{t("Booking.com guest scores", "คะแนนจากผู้เข้าพัก Booking.com")}</p>
<h2 class="h-lg">{t('What stands <span class="hl">out</span>', 'จุดเด่น<span class="hl">ของเรา</span>')}</h2>
<p class="lead" style="margin:18px 0 0">{t("Our team is the highest-rated part of the stay, with cleanliness right behind.", "ทีมงานของเราได้คะแนนสูงสุด ตามมาด้วยความสะอาด")}</p>
</div>
<div class="box"><div class="bars">{bars}</div></div>
</div>
<div class="wrap" style="margin-top:64px">
<p class="eyebrow ink">{t("In their words", "จากใจผู้เข้าพัก")}</p>
<h2 class="h-lg">{t('Real reviews, <span class="hl">real guests</span>', 'รีวิวจริง <span class="hl">จากผู้เข้าพักจริง</span>')}</h2>
<div class="quotes">{''.join(quote(r) for r in REVIEWS)}</div>
<p class="updated">{t("Shortened where you see “…”. Read every review, good and bad, on each site.", "ตัดให้สั้นลงตรงที่มี “…” อ่านรีวิวทั้งหมดได้บนแต่ละเว็บไซต์")}</p>
</div>
</section>
<section class="section dark">
<div class="wrap review-cta">
<img src="images/review-qr.png" alt="QR code to review Red Panda Hostel on Google" width="180" height="180">
<div>
<p class="eyebrow">{t("Stayed with us?", "เคยพักกับเรา?")}</p>
<h2 class="h-lg">{t('Leave us a <span class="hl">review.</span>', 'เขียน<span class="hl">รีวิว</span>ให้เรา')}</h2>
<p class="lead" style="margin:18px 0 0">{t("It takes a minute and helps the next traveler find us.", "ใช้เวลาแค่นาทีเดียว และช่วยให้นักเดินทางคนต่อไปเจอเรา")}</p>
<div class="row"><a href="{GREVIEW}" class="btn" target="_blank" rel="noopener">{t("Review us on Google", "รีวิวเราบน Google")}</a><a href="./#book" class="btn btn-outline">{t("Book your next stay", "จองครั้งต่อไป")}</a></div>
</div>
</div>
</section>'''
    return page('reviews', 'Reviews · Red Panda Hostel &amp; Café, Chiang Mai', 'Rated 4.9 on Google and 9.1 on Agoda, Booking.com, and Trip.com. Read what guests say about Red Panda Hostel in Chiang Mai.', body, og='front-group')

GALLERY = [
    ('welcome', 'Guest arriving at the front door', 'cafe'), ('exterior-evening', 'Red Panda Hostel at dusk', 'outside'),
    ('dorm-friends', 'Friends in a female dorm', 'rooms'), ('breakfast-table', 'Breakfast with friends', 'breakfast'),
    ('barista', 'Barista at the espresso machine', 'cafe'), ('bed-curtain', 'Curtained bunk with reading light', 'rooms'),
    ('team', 'The Red Panda team', 'cafe'), ('iced-coffee', 'Iced coffee with honey', 'cafe'),
    ('lobby-friends', 'Guests in the lobby', 'cafe'), ('dorm-bunks', 'Eight-bed dorm', 'rooms'),
    ('breakfast', 'Breakfast in the café', 'breakfast'), ('exterior-sign', 'Red Panda sign', 'outside'),
    ('checkin', 'Checking in', 'cafe'), ('bed-reading', 'Reading in bed', 'rooms'),
    ('espresso', 'Espresso machine', 'cafe'), ('front-group', 'Guests outside the hostel', 'outside'),
    ('bathroom', 'Shared bathroom', 'rooms'), ('cafe-christmas', 'Drinks by the Christmas tree', 'cafe'),
    ('entrance-swing', 'Guest on the entrance swing', 'outside'), ('lounge', 'Guest lounge', 'rooms'),
    ('bike-wall', 'Lobby with a bicycle', 'cafe'), ('dorm-aisle', 'Dorm aisle', 'rooms'),
    ('cafe-door-bike', 'Café entrance', 'outside'), ('bunk-ab', 'Bunks A and B', 'rooms'), ('cafe-door', 'Front doors', 'outside'),
]

def gallery():
    items = ''.join(f'<a href="images/{n}.jpg" data-lb="gal" data-cat="{c}">{img(n, a)}</a>' for n, a, c in GALLERY)
    f = [('all', 'All', 'ทั้งหมด'), ('rooms', 'Rooms', 'ห้องพัก'), ('cafe', 'Café', 'คาเฟ่'), ('breakfast', 'Breakfast', 'อาหารเช้า'), ('outside', 'Outside', 'ภายนอก')]
    pills = ''.join(f'<button type="button" class="pill" data-filter="{k}" aria-pressed="{"true" if k=="all" else "false"}">{t(a, b)}</button>' for k, a, b in f)
    body = f'''
<section class="page-hero dark" style="padding-bottom:56px">
<div class="wrap">
<p class="eyebrow">{t("Photos", "รูปภาพ")}</p>
<h1 class="h-xl">{t('Have a <span class="hl">look around.</span>', 'มา<span class="hl">ชมรอบๆ</span>')}</h1>
<p class="lead" style="margin:22px 0 0">{t("Tap any photo to see it big.", "แตะรูปเพื่อดูภาพใหญ่")}</p>
</div>
</section>
<section class="section" style="padding-top:40px">
<div class="wrap">
<div class="filters pills">{pills}</div>
<div class="gal">{items}</div>
<div class="row" style="justify-content:center;margin-top:40px"><a href="./#book" class="btn">{t("Like what you see? Check dates", "ชอบไหม? เช็ควันว่าง")}</a><a href="{IG}" class="btn btn-outline" target="_blank" rel="noopener">{t("More on Instagram", "ดูเพิ่มบน Instagram")}</a></div>
</div>
</section>'''
    return page('gallery', 'Photos · Red Panda Hostel &amp; Café, Chiang Mai', 'Photos of the dorms, private room, café, and breakfast at Red Panda Hostel in Chiang Mai.', body, og='welcome')

def location():
    body = f'''
<section class="page-hero dark">
<div class="wrap split">
<div>
<p class="eyebrow">{t("Location", "ที่ตั้ง")}</p>
<h1 class="h-xl">{t('Find <span class="hl">us.</span>', 'มาหา<span class="hl">เรา</span>')}</h1>
<p class="lead" style="margin:22px 0 0">{t("34/5 Hussadhisawee Road, Si Phum, Mueang Chiang Mai 50200. Across the road from Wat Santitham, look for the big red panda.", "34/5 ถนนหัสดิเสวี ต.ศรีภูมิ อ.เมืองเชียงใหม่ 50200 ตรงข้ามวัดสันติธรรม มองหาเรดแพนด้าตัวใหญ่")}</p>
<p style="margin:14px 0 0;color:var(--soft)">เรดแพนด้า โฮสเทล · 34/5 ถนนหัสดิเสวี ต.ศรีภูมิ อ.เมืองเชียงใหม่ จ.เชียงใหม่ 50200</p>
<div class="row"><a href="{GMAPS}" class="btn" target="_blank" rel="noopener">{t("Open in Google Maps", "เปิดใน Google Maps")}</a><a href="./#book" class="btn btn-outline">{t("Book a bed", "จองที่พัก")}</a></div>
</div>
<div class="map-frame"><iframe title="Map of Red Panda Hostel and Café" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Red+Panda+Hostel+%26+Cafe,+34/5+Hussadhisawee+Rd,+Chiang+Mai&amp;z=16&amp;output=embed"></iframe></div>
</div>
</section>
<section class="section">
<div class="wrap split" style="align-items:flex-start">
<div>
<p class="eyebrow ink">{t("Nearby", "ใกล้เคียง")}</p>
<h2 class="h-lg">{t('Walk, ride, <span class="hl">explore.</span>', 'เดิน ขี่ <span class="hl">เที่ยว</span>')}</h2>
<ul class="near">
<li><span>{t("Wat Santitham", "วัดสันติธรรม")}</span><span>{t("Across the road", "ฝั่งตรงข้าม")}</span></li>
<li><span>{t("7-Eleven, laundry, pharmacy", "เซเว่น ร้านซักผ้า ร้านขายยา")}</span><span>10–150 m</span></li>
<li><span>{t("Old city moat (Chang Phueak Gate)", "คูเมือง (ประตูช้างเผือก)")}</span><span>{t("5 min walk", "เดิน 5 นาที")}</span></li>
<li><span>{t("Wat Phra Singh", "วัดพระสิงห์")}</span><span>1.2 km</span></li>
<li><span>{t("Chiang Mai University", "มหาวิทยาลัยเชียงใหม่")}</span><span>1.0 km</span></li>
<li><span>{t("Nimman Road and MAYA mall", "ถนนนิมมานและเมญ่า")}</span><span>1.6 km</span></li>
<li><span>{t("Wat Chedi Luang", "วัดเจดีย์หลวง")}</span><span>1.5 km</span></li>
<li><span>{t("Chiang Mai Airport (CNX)", "สนามบินเชียงใหม่")}</span><span>{t("15 min drive", "ขับรถ 15 นาที")}</span></li>
</ul>
</div>
<div>
<p class="eyebrow ink">{t("Getting here", "การเดินทาง")}</p>
<div class="feat-grid" style="margin-top:0;grid-template-columns:1fr">
<div class="feat"><h3>{t("From the airport", "จากสนามบิน")}</h3><p>{t("About 15 minutes by Grab or Bolt. Show the driver our Thai address above.", "ประมาณ 15 นาทีด้วย Grab หรือ Bolt แสดงที่อยู่ภาษาไทยด้านบนให้คนขับ")}</p></div>
<div class="feat"><h3>{t("From the bus or train station", "จากสถานีขนส่งหรือรถไฟ")}</h3><p>{t("About 15 minutes by Grab, or grab a red songthaew and say “Wat Santitham.”", "ประมาณ 15 นาทีด้วย Grab หรือนั่งรถแดงแล้วบอกว่า “วัดสันติธรรม”")}</p></div>
<div class="feat"><h3>{t("Parking", "ที่จอดรถ")}</h3><p>{t("Free parking for guests. Ask us and we can help rent a motorbike.", "ที่จอดรถฟรีสำหรับผู้เข้าพัก สอบถามเราเพื่อช่วยเช่ามอเตอร์ไซค์")}</p></div>
</div>
<p class="eyebrow ink" style="margin-top:36px">{t("Say hi", "ติดต่อเรา")}</p>
<div class="soc-row">
<a class="soc-btn" href="tel:{PHONE_TEL}">☎ {PHONE}</a>
<a class="soc-btn" href="mailto:{EMAIL}">✉ {EMAIL}</a>
<a class="soc-btn" href="{IG}" target="_blank" rel="noopener"><img src="images/logos/instagram.svg" alt="">Instagram</a>
<a class="soc-btn" href="{FB}" target="_blank" rel="noopener"><img src="images/logos/facebook.svg" alt="">Facebook</a>
</div>
</div>
</div>
</section>'''
    return page('location', 'Location · Red Panda Hostel &amp; Café, Chiang Mai', 'Red Panda Hostel is at 34/5 Hussadhisawee Road, across from Wat Santitham, a short walk to Chiang Mai’s old city.', body, og='exterior-sign')

def wrg():
    body = f'''
<section class="page-hero dark" style="padding-bottom:56px">
<div class="wrap">
<p class="eyebrow">{t("WRG staff only", "สำหรับทีมงาน WRG เท่านั้น")}</p>
<h1 class="h-xl">{t('Request a <span class="hl">team stay.</span>', 'ขอจอง<span class="hl">ที่พักสำหรับทีม</span>')}</h1>
<p class="lead" style="margin:22px 0 0">{t("Pick the team, then send the dates and how many women and men. The hostel blocks the beds and invoices WRG after the stay, so there is nothing to pay now.", "ส่งชื่อทีม วันที่ และจำนวนผู้หญิงและผู้ชาย โฮสเทลจะบล็อกเตียงไว้และออกใบแจ้งหนี้ให้ WRG หลังเข้าพัก ไม่ต้องชำระเงินตอนนี้")}</p>
<p class="lead" style="margin:14px 0 0"><b>{t("WRG team rate: ฿850 per bed per night, breakfast included.", "ราคาสำหรับทีม WRG: ฿850 ต่อเตียงต่อคืน รวมอาหารเช้า")}</b> {t("Teams book the whole hostel, so no outside guests stay during team dates.", "ทีมจองทั้งโฮสเทล จึงไม่มีแขกภายนอกเข้าพักในช่วงวันที่ของทีม")}</p>
</div>
</section>
<section class="section" style="padding-top:48px">
<div class="wrap" style="max-width:760px">
<div class="team-pick">
<label for="team-pick" class="tp-label">{t("1. Which team is this for?", "1. สำหรับทีมไหน?")}</label>
<select id="team-pick" disabled><option value="">{t("Loading teams…", "กำลังโหลดรายชื่อทีม…")}</option></select>
<p class="tp-note">{t("Teams come from WRG's HubSpot. Picking the team marks its beds as requested there, so everyone can see this step is done.", "รายชื่อทีมมาจาก HubSpot ของ WRG การเลือกทีมจะบันทึกว่าได้ขอเตียงแล้ว")}</p>
</div>
<div id="stay-form" hidden>
<p class="tp-label" style="margin-top:28px">{t("2. Stay details", "2. รายละเอียดการเข้าพัก")}</p>
<iframe id="stay-frame" width="100%" height="900" frameborder="0" marginheight="0" marginwidth="0" title="WRG team stay request"></iframe>
</div>
<p class="updated">{t("Trouble with the form? Email", "มีปัญหากับแบบฟอร์ม? อีเมล")} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
</section>
<style>
.team-pick{{background:#fff;border:1px solid var(--line,#e5dfd3);border-radius:18px;padding:22px 22px 18px}}
.tp-label{{font-weight:700;font-size:15px;margin:0 0 10px;display:block}}
#team-pick{{width:100%;font:inherit;font-size:16px;padding:12px 14px;border-radius:12px;border:1px solid #cfc6b6;background:#fffdf9;color:inherit}}
.tp-note{{font-size:13.5px;color:#6b5e52;margin:10px 0 0}}
</style>
<script async src="https://tally.so/widgets/embed.js"></script>
<script>
(function(){{
  var API="https://script.google.com/macros/s/AKfycby7DhnGsC82suWXMz4rYlZIsTynIJ-0jVN9auegfEyc1EgIFNsYluyBC4oPE9HWArmlLg/exec?beds=teams";
  var FORM="https://tally.so/embed/J1RZjK?alignLeft=1&hideTitle=1&transparentBackground=1&dynamicHeight=1";
  var sel=document.getElementById("team-pick"), box=document.getElementById("stay-form"), fr=document.getElementById("stay-frame");
  function fmt(d){{ if(!d) return ""; var x=new Date(d+"T12:00:00Z"); return x.toLocaleDateString("en-US",{{month:"short",day:"numeric"}}); }}
  function fill(teams){{
    sel.innerHTML='<option value="">Choose a team…</option>'+teams.map(function(t){{
      return '<option value="'+t.id+'" data-name="'+t.team.replace(/"/g,"&quot;")+'">'+t.team+(t.start?" · "+fmt(t.start)+(t.end?"–"+fmt(t.end):""):"")+'</option>';
    }}).join("")+'<option value="guest">Another WRG guest (not a team)</option>';
    sel.disabled=false;
  }}
  fetch(API).then(function(r){{return r.json();}}).then(function(j){{ fill((j&&j.teams)||[]); }}).catch(function(){{ fill([]); }});
  sel.addEventListener("change",function(){{
    var v=sel.value; if(!v){{ box.hidden=true; return; }}
    var name=v==="guest"?"":sel.options[sel.selectedIndex].getAttribute("data-name");
    var src=FORM+(v==="guest"?"":"&team_id="+encodeURIComponent(v)+"&team="+encodeURIComponent(name));
    box.hidden=false;
    var nf=fr.cloneNode(false); nf.removeAttribute("src"); fr.parentNode.replaceChild(nf,fr); fr=nf;
    if(window.Tally&&Tally.loadEmbeds){{ fr.setAttribute("data-tally-src",src); Tally.loadEmbeds(); }}
    else fr.src=src;
  }});
}})();
</script>'''
    html_out = page('wrg', 'WRG team stays · Red Panda Hostel', 'Private request page for WRG team stays.', body)
    return html_out.replace('<meta name="viewport"', '<meta name="robots" content="noindex, nofollow">\n<meta name="viewport"', 1).replace('<body>', '<body class="no-fab">', 1)

from beds_parts import BEDS_CSS, BEDS_JS
def beds():
    rooms = [('201','2nd floor · men','ชั้น 2 · ผู้ชาย','二楼 · 男士'),('202','2nd floor · men','ชั้น 2 · ผู้ชาย','二楼 · 男士'),
             ('301','3rd floor · women','ชั้น 3 · ผู้หญิง','三楼 · 女士'),('302','3rd floor · women','ชั้น 3 · ผู้หญิง','三楼 · 女士')]
    tabs = '\n'.join(f'<button type="button" id="r{n}" aria-pressed="{"true" if n=="301" else "false"}">{t("Room", "ห้อง", "房间")} {n} <small>{t(en, th, zh)}</small></button>' for n,en,th,zh in rooms)
    body = f'''{BEDS_CSS}
<div class="beds-head">
<div>
<h1>{t("Top bunk or bottom bunk?", "เตียงบนหรือเตียงล่าง?", "上铺还是下铺？")}</h1>
<p>{t("Every bed has a letter. An arrow pointing up means top bunk, an arrow pointing down means bottom bunk. Tap a bed, and drag to look around.", "ทุกเตียงมีตัวอักษร ลูกศรชี้ขึ้นคือเตียงบน ลูกศรชี้ลงคือเตียงล่าง แตะที่เตียงและลากเพื่อหมุนดูห้อง", "每张床都有字母。箭头朝上是上铺，箭头朝下是下铺。点一下床位，拖动可以转动房间。")}</p>
</div>
<div class="beds-tabs" role="group" aria-label="Choose a room">
{tabs}
</div>
</div>
<div class="beds-main">
<div id="stage" aria-label="3D model of the dorm room">
<div id="hint">{t("Drag to turn · pinch or scroll to zoom", "ลากเพื่อหมุน · ซูมด้วยสองนิ้วหรือเลื่อน", "拖动旋转 · 双指或滚轮缩放")}</div>
<button type="button" id="reset">{t("Reset view", "รีเซ็ตมุมมอง", "重置视角")}</button>
</div>
<aside class="beds-side">
<h2>{t("Bed finder", "ค้นหาเตียง", "找床位")}</h2>
<div><div id="pick">—</div><p id="pickTxt">Tap a bed in the room or a letter below.</p></div>
<div class="grid" id="grid"></div>
<div class="legend"><span class="k-top">{t("Top bunk", "เตียงบน", "上铺")}</span><span class="k-bot">{t("Bottom bunk", "เตียงล่าง", "下铺")}</span></div>
<p class="note">{t("Want a top or bottom bunk? Reply to your booking email with your choice. Bed choices are subject to availability and confirmed at check-in.", "อยากได้เตียงบนหรือเตียงล่าง? ตอบกลับอีเมลยืนยันการจองของคุณ การเลือกเตียงขึ้นอยู่กับเตียงที่ว่าง และจะยืนยันตอนเช็คอิน", "想要上铺还是下铺？直接回复预订确认邮件告诉我们。床位视空余情况而定，入住登记时确认。")}</p>
</aside>
</div>
{BEDS_JS}'''
    return page('beds', 'Bunk guide · Red Panda Hostel &amp; Café, Chiang Mai', 'See our Chiang Mai dorms in 3D and check which bed letters are top or bottom bunks.', body, og='dorm-bunks')

def privacy():
    S = [
      ('who', 'Who we are', 'เราคือใคร',
       '<p>Red Panda Hostel &amp; Café, 34/5 Hussadhisawee Road, Si Phum, Mueang Chiang Mai 50200, Thailand, is run by Fusion Global Co., Ltd. This policy explains what personal information we collect from guests and people who contact us, how we use it, and the choices you have. Questions? Email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> or call ' + PHONE + '.</p>',
       '<p>เรดแพนด้า โฮสเทลแอนด์คาเฟ่ เลขที่ 34/5 ถนนหัสดิเสวี ต.ศรีภูมิ อ.เมืองเชียงใหม่ 50200 ดำเนินการโดย บริษัท ฟิวชั่น โกลบอล จำกัด นโยบายนี้อธิบายว่าเราเก็บข้อมูลส่วนบุคคลอะไรจากแขกและผู้ที่ติดต่อเรา ใช้อย่างไร และคุณมีสิทธิ์เลือกอะไรบ้าง มีคำถามติดต่อ <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> หรือโทร ' + PHONE + '</p>'),
      ('collect', 'What we collect', 'ข้อมูลที่เราเก็บ',
       '<ul><li><b>Booking details:</b> your name, email, phone number, stay dates, room, and special requests, from our website booking engine or from the booking site you used (Booking.com, Agoda, Trip.com, Hotels.com, or Hostelworld).</li><li><b>Messages:</b> what you send us by email, through booking sites, on Facebook Messenger, on Instagram Direct, or on WhatsApp, along with your name or username on that service.</li><li><b>Check-in details:</b> passport or ID details, nationality, and arrival information, which Thai law requires us to report to Immigration (form TM30).</li><li><b>Payments:</b> handled by our payment providers (such as Stripe for online bookings). We see the amount and the last digits of your card, never the full card number.</li></ul>',
       '<ul><li><b>ข้อมูลการจอง:</b> ชื่อ อีเมล เบอร์โทร วันที่เข้าพัก ห้อง และคำขอพิเศษ จากระบบจองบนเว็บไซต์ของเรา หรือเว็บไซต์จองที่คุณใช้ (Booking.com, Agoda, Trip.com, Hotels.com หรือ Hostelworld)</li><li><b>ข้อความ:</b> สิ่งที่คุณส่งถึงเราทางอีเมล ผ่านเว็บไซต์จอง Facebook Messenger, Instagram Direct หรือ WhatsApp รวมถึงชื่อหรือชื่อผู้ใช้ของคุณในบริการนั้น</li><li><b>ข้อมูลเช็คอิน:</b> ข้อมูลหนังสือเดินทางหรือบัตรประชาชน สัญชาติ และข้อมูลการเดินทางมาถึง ซึ่งกฎหมายไทยกำหนดให้เราแจ้งตรวจคนเข้าเมือง (แบบ ตม.30)</li><li><b>การชำระเงิน:</b> ดำเนินการโดยผู้ให้บริการชำระเงิน (เช่น Stripe สำหรับการจองออนไลน์) เราเห็นเพียงยอดเงินและเลขท้ายบัตร ไม่เห็นเลขบัตรเต็ม</li></ul>'),
      ('use', 'How we use it', 'เราใช้ข้อมูลอย่างไร',
       '<p>We use your information only to run your stay: to confirm and manage bookings, answer your questions, check you in, meet Thai legal reporting rules, take payment, and keep guests and staff safe. We do not sell your information, and we do not use your messages for advertising.</p><p><b>AI-drafted replies.</b> To answer quickly, our staff inbox uses an AI service (Claude, from Anthropic) to read new guest messages and suggest a reply based on our hostel information. Only the conversation it is answering is sent. Staff review the replies, and simple factual answers may be sent automatically.</p>',
       '<p>เราใช้ข้อมูลของคุณเพื่อการเข้าพักเท่านั้น ได้แก่ ยืนยันและจัดการการจอง ตอบคำถาม เช็คอิน ปฏิบัติตามกฎหมายไทยเรื่องการแจ้งข้อมูล รับชำระเงิน และดูแลความปลอดภัยของแขกและพนักงาน เราไม่ขายข้อมูลของคุณ และไม่ใช้ข้อความของคุณเพื่อการโฆษณา</p><p><b>คำตอบที่ร่างโดย AI</b> เพื่อตอบได้รวดเร็ว กล่องข้อความของทีมงานใช้บริการ AI (Claude จาก Anthropic) อ่านข้อความใหม่ของแขกและร่างคำตอบจากข้อมูลของโฮสเทล โดยส่งเฉพาะบทสนทนาที่กำลังตอบเท่านั้น ทีมงานตรวจคำตอบ และคำตอบข้อเท็จจริงง่าย ๆ อาจส่งอัตโนมัติ</p>'),
      ('meta', 'Facebook and Instagram messages', 'ข้อความ Facebook และ Instagram',
       '<p>When you message the Red Panda Hostel Facebook Page or Instagram account, Meta shares that conversation with us, along with your name or username and profile picture. We use it only to reply to you, show it to our staff in our private guest inbox, and draft replies as described above. We do not use it for anything else or share it with anyone outside the services listed below.</p>',
       '<p>เมื่อคุณส่งข้อความถึงเพจ Facebook หรือบัญชี Instagram ของเรดแพนด้า โฮสเทล Meta จะแบ่งปันบทสนทนานั้นกับเรา พร้อมชื่อหรือชื่อผู้ใช้และรูปโปรไฟล์ของคุณ เราใช้เพื่อตอบคุณ แสดงให้ทีมงานในกล่องข้อความส่วนตัว และร่างคำตอบตามที่อธิบายข้างต้นเท่านั้น ไม่ใช้เพื่อการอื่นหรือแบ่งปันกับผู้อื่นนอกเหนือจากบริการด้านล่าง</p>'),
      ('share', 'Who we share it with', 'เราแบ่งปันข้อมูลกับใคร',
       '<p>We share information only with the services that help us run the hostel: our booking system (eZee by Yanolja Cloud Solution), Google (email and storage), Meta (Facebook and Instagram), Anthropic (AI drafts), our payment providers, and the booking site you booked through. We share check-in details with Thai Immigration because the law requires it, and with authorities when legally required.</p>',
       '<p>เราแบ่งปันข้อมูลเฉพาะกับบริการที่ช่วยดำเนินงานโฮสเทล ได้แก่ ระบบจอง (eZee โดย Yanolja Cloud Solution), Google (อีเมลและการจัดเก็บ), Meta (Facebook และ Instagram), Anthropic (ร่างคำตอบด้วย AI), ผู้ให้บริการชำระเงิน และเว็บไซต์จองที่คุณใช้ เราแจ้งข้อมูลเช็คอินกับตรวจคนเข้าเมืองตามที่กฎหมายกำหนด และกับหน่วยงานราชการเมื่อกฎหมายบังคับ</p>'),
      ('keep', 'How long we keep it', 'เราเก็บข้อมูลนานเท่าไร',
       '<p>We keep messages and booking details only as long as we need them to look after your stay and answer follow-up questions. The AI working notes in our staff inbox are deleted after about 25 days. Booking, tax, and check-in records are kept as long as Thai law requires.</p>',
       '<p>เราเก็บข้อความและข้อมูลการจองเท่าที่จำเป็นเพื่อดูแลการเข้าพักและตอบคำถามต่อเนื่องเท่านั้น บันทึกการทำงานของ AI ในกล่องข้อความทีมงานจะถูกลบหลังประมาณ 25 วัน ข้อมูลการจอง ภาษี และการเช็คอินเก็บตามระยะเวลาที่กฎหมายไทยกำหนด</p>'),
      ('rights', 'Your rights', 'สิทธิ์ของคุณ',
       '<p>Under Thailand\'s Personal Data Protection Act (PDPA), you can ask to see the information we hold about you, correct it, or have it deleted, unless we must keep it by law. You can also object to how we use it or withdraw consent. Email us and we will reply within 30 days.</p>',
       '<p>ตามพระราชบัญญัติคุ้มครองข้อมูลส่วนบุคคล (PDPA) คุณขอดูข้อมูลที่เรามีเกี่ยวกับคุณ ขอแก้ไข หรือขอให้ลบได้ เว้นแต่กฎหมายกำหนดให้เราต้องเก็บไว้ คุณยังคัดค้านการใช้ข้อมูลหรือถอนความยินยอมได้ ส่งอีเมลถึงเรา แล้วเราจะตอบภายใน 30 วัน</p>'),
      ('delete', 'How to delete your data', 'วิธีขอลบข้อมูล',
       '<p>To delete your messages and personal information, email <a href="mailto:' + EMAIL + '?subject=Delete%20my%20data">' + EMAIL + '</a> with the subject "Delete my data". Tell us your name and how you contacted us (for example, your Facebook name or Instagram username, or your booking number). We will delete it within 30 days and confirm by email. You can also delete the conversation on your side in Messenger or Instagram at any time, and remove our access in your Facebook or Instagram settings.</p>',
       '<p>หากต้องการลบข้อความและข้อมูลส่วนบุคคล ส่งอีเมลถึง <a href="mailto:' + EMAIL + '?subject=Delete%20my%20data">' + EMAIL + '</a> หัวข้อ "Delete my data" แจ้งชื่อและช่องทางที่คุณติดต่อเรา (เช่น ชื่อ Facebook ชื่อผู้ใช้ Instagram หรือหมายเลขการจอง) เราจะลบภายใน 30 วันและยืนยันทางอีเมล คุณยังลบบทสนทนาฝั่งคุณใน Messenger หรือ Instagram ได้ทุกเมื่อ</p>'),
      ('changes', 'Changes to this policy', 'การเปลี่ยนแปลงนโยบาย',
       '<p>If we change this policy, we will update this page and the date below.</p>',
       '<p>หากเราเปลี่ยนแปลงนโยบายนี้ เราจะปรับปรุงหน้านี้และวันที่ด้านล่าง</p>'),
    ]
    secs = '\n'.join(f'<h2 id="{k}" class="h-md" style="margin:44px 0 12px">{t(h, hth, h)}</h2>\n<div class="pp">{t(b, bth, b)}</div>' for k, h, hth, b, bth in S)
    body = f'''
<section class="page-hero dark" style="padding-bottom:56px">
<div class="wrap">
<p class="eyebrow">{t("Red Panda Hostel &amp; Café", "เรดแพนด้า โฮสเทลแอนด์คาเฟ่", "Red Panda Hostel &amp; Café")}</p>
<h1 class="h-xl">{t('Privacy <span class="hl">policy.</span>', 'นโยบาย<span class="hl">ความเป็นส่วนตัว</span>', 'Privacy <span class="hl">policy.</span>')}</h1>
<p class="lead" style="margin:22px 0 0">{t("How we look after the information you share with us.", "วิธีที่เราดูแลข้อมูลที่คุณแบ่งปันกับเรา", "How we look after the information you share with us.")}</p>
</div>
</section>
<section class="section" style="padding-top:24px">
<div class="wrap" style="max-width:760px">
{secs}
<p class="updated" style="margin-top:44px">{t("Last updated December 27, 2026", "ปรับปรุงล่าสุด 27 ธันวาคม 2569", "Last updated December 27, 2026")}</p>
</div>
</section>
<style>
.pp p{{margin:0 0 14px;line-height:1.7}}.pp ul{{margin:0 0 14px;padding-left:22px;line-height:1.7}}.pp li{{margin:0 0 8px}}.pp a{{text-decoration:underline}}
</style>'''
    return page('privacy', 'Privacy policy · Red Panda Hostel &amp; Café, Chiang Mai', 'How Red Panda Hostel &amp; Café in Chiang Mai collects, uses, and protects guest information, and how to delete your data.', body)

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#5D6A54"/><path d="M18 46V18h15a9 9 0 0 1 0 18h-6v10z" fill="#FFF8EC"/><circle cx="46.5" cy="44.5" r="5" fill="#F5C518"/></svg>'

if __name__ == '__main__':
    for name, fn in [('index', home), ('rooms', rooms), ('reviews', reviews), ('gallery', gallery), ('location', location), ('wrg', wrg), ('beds', beds), ('privacy', privacy)]:
        open(os.path.join(OUT, name + '.html'), 'w').write(fn())
    open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    if MISSING_ZH: print('missing Chinese:', len(MISSING_ZH), sorted(MISSING_ZH)[:10])
    print('built')
