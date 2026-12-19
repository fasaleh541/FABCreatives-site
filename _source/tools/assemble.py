#!/usr/bin/env python3
"""Assemble the static site (index.html, en/index.html, sitemap, robots, og image)
from the canvas build output. Usage: assemble.py <canvasDir> <siteDir>"""
import json, os, re, shutil, sys, html
from PIL import Image, ImageOps

CANVAS, SITE = sys.argv[1], sys.argv[2]
DOMAIN = 'https://fabcreatives.ae'
TODAY = '2026-12-18'

import tempfile
built = json.load(open(os.environ.get('FAB_BUILT') or os.path.join(tempfile.gettempdir(), 'fab-built.json'), encoding='utf-8'))
# contact details come from the page itself (single source of truth)
WA = re.search(r'https://wa\.me/(\d+)', built['body']).group(1)
MAILTO = re.search(r'href="(mailto:[^"?]+)"', built['body']).group(1)
DARQESSA = 'https://darqessa.ae/authors/%D9%81%D8%A7%D8%B7%D9%85%D8%A9-%D8%B9%D9%84%D9%8A-%D8%A7%D9%84%D8%A8%D9%84%D9%88%D8%B4%D9%8A'
IG = 'https://www.instagram.com/' + re.search(r'href="https://instagram\.com/([A-Za-z0-9._]+)"', built['body']).group(1) + '/'
PRICE = re.search(r'>(\d+) درهم<', built['body']).group(1)
REESHA = 'https://www.youtube.com/playlist?list=PLpXfICaDJsor_Xjp1R-KH8VYg0NVzjyV8'

# ---------------- images ----------------
img_out = os.path.join(SITE, 'images')
if os.path.isdir(img_out):
    shutil.rmtree(img_out)
shutil.copytree(os.path.join(CANVAS, 'images'), img_out)
sizes = {}
for f in os.listdir(img_out):
    with Image.open(os.path.join(img_out, f)) as im:
        sizes[f] = im.size

# share image 1200x630: hero photo on the brand ink colour with a gold line
hero = ImageOps.exif_transpose(Image.open(os.path.join(img_out, 'fatma-hero.jpg'))).convert('RGB')
og = Image.new('RGB', (1200, 630), (18, 15, 36))
h = hero.resize((int(hero.width * 630 / hero.height), 630), Image.LANCZOS)
og.paste(h, (1200 - h.width - 60, 0))
og.paste(Image.new('RGB', (12, 630), (240, 172, 21)), (1200 - h.width - 72, 0))
designed = os.path.join(SITE, '_source', 'og-share.jpg')  # designed card with name and titles (_source/tools/og-share.html)
if os.path.exists(designed):
    og = Image.open(designed).convert('RGB')
og.save(os.path.join(img_out, 'og.jpg'), quality=85)
sizes['og.jpg'] = og.size

# ---------------- body fixes (no visible change) ----------------
def fix_body(b):
    b = b.replace('./images/', 'images/')
    b = b.replace('href="#en"', 'href="en/" hreflang="en" lang="en"')
    b = b.replace('href="Book.dc.html"', 'href="#books"')
    b = b.replace('</header>', '</header>\n<main id="main">', 1)
    b = b.replace('<footer', '</main>\n<footer', 1)
    def img(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag).group(1)
        f = src.rsplit('/', 1)[-1]
        extra = ''
        style = (re.search(r'style="([^"]*)"', tag) or [None, ''])[1]
        # width/height attributes would override CSS aspect-ratio, so only add them when the style sets no ratio
        if f in sizes and 'width=' not in tag and ('aspect-ratio' not in style or re.search(r'(^|;)\s*height:', style)):
            w, hgt = sizes[f]
            extra += f' width="{w}" height="{hgt}"'
        extra += ' fetchpriority="high"' if f == 'fatma-hero.jpg' else ('' if 'loading=' in tag else ' loading="lazy"')
        if 'decoding=' not in tag:
            extra += ' decoding="async"'
        return tag[:4] + extra + tag[4:]
    return re.sub(r'<img\b[^>]*>', img, b)

body = fix_body(built['body'])
body = body.replace('<form style="flex: 999 1 440px;', '<form data-wa-form="طلب حجز جلسة من الموقع" style="flex: 999 1 440px;', 1)
body = body.replace('<form style="flex: 999 1 460px;', '<form data-wa-form="رسالة من قسم التواصل في الموقع" data-contact novalidate style="flex: 999 1 460px;', 1)
body = body.replace('<form style="flex: 1 1 380px;', '<form data-mail-form="اشتراك في رسالة من فاطمة" style="flex: 1 1 380px;', 1)
assert body.count('data-wa-form') == 2 and body.count('data-mail-form') == 1

isl_path = os.path.join(SITE, 'js/islands.js')
isl = open(isl_path, encoding='utf-8').read().replace('./images/', 'images/')
open(isl_path, 'w', encoding='utf-8').write(isl)

style = re.search(r'<style>([\s\S]*?)</style>', built['helmet']).group(1).strip()
os.makedirs(os.path.join(SITE, 'css'), exist_ok=True)
open(os.path.join(SITE, 'css/style.css'), 'w', encoding='utf-8').write(
    '/* Shared styles. Most styling is inline in index.html (copied from the design canvas). */\n'
    + style + '\nhtml{scroll-behavior:smooth}\n'
    '.skip{position:absolute;inset-inline-start:8px;top:8px;transform:translateY(-200%);z-index:9;background:#F0AC15;color:#120F24;padding:10px 16px;border-radius:999px;font-weight:700}\n'
    '.skip:focus{transform:none}\n')

# ---------------- structured data ----------------
PID = DOMAIN + '/#person'
books = [
    ('يكفي إن الله يدري', 'كتاب تأملي تستكشف فيه الكاتبة البعد الإيماني وعلاقته بالسكينة والرضا في تفاصيل الحياة اليومية.', 'book-1.jpg'),
    ('بشكل مفاجئ', None, 'book-2.jpg'),
    ('حين يختارك القدر', None, 'book-3.jpg'),
    ('لحظة وشعور', None, 'book-4.jpg'),
    ('مشاعر قلم', None, 'book-5.jpg'),
]
episodes = re.findall(r"\{ n: '(\d+)', title: '([^']+)', guest: '([^']+)', url: '([^']+)'",
                      open(os.path.join(CANVAS, 'Main.dc.html'), encoding='utf-8').read())
assert len(episodes) == 7

news = [
    {'@type': 'NewsArticle', 'headline': 'فاطمة البلوشي: أتطلع إلى استكشاف مساحات أوسع في السرد والكتابة الأدبية', 'datePublished': '2026-11-05',
     'url': 'https://www.albayan.ae/culture-art/culture/1562823', 'publisher': {'@type': 'Organization', 'name': 'صحيفة البيان', 'url': 'https://www.albayan.ae/'}},
    {'@type': 'NewsArticle', 'headline': 'كتّاب الإمارات.. صوت المجتمع وصنّاع الوعي والفكر', 'datePublished': '2025-05-26',
     'url': 'https://www.albayan.ae/lifestyle/culture/creativity/68347', 'publisher': {'@type': 'Organization', 'name': 'صحيفة البيان', 'url': 'https://www.albayan.ae/'}},
]
person = {
    '@type': 'Person', '@id': PID,
    'name': 'فاطمة علي البلوشي',
    'alternateName': ['Fatma Ali AlBlooshi', 'Fatma AlBlooshi', 'Fatma Al Blooshi', 'فاطمة البلوشي'],
    'url': DOMAIN + '/',
    'image': DOMAIN + '/images/fatma-hero.jpg',
    'description': 'كاتبة إماراتية وصانعة محتوى ومتحدثة ومدربة معتمدة في تطوير الذات، صاحبة خمسة إصدارات ودفتر «بوصلة وأثر» وبودكاست «ريشة».',
    'jobTitle': ['كاتبة', 'صانعة محتوى', 'متحدثة', 'مدربة معتمدة في تطوير الذات',
                 'Author', 'Content Creator', 'Public Speaker', 'Certified Personal Development Trainer'],
    'nationality': {'@type': 'Country', 'name': 'الإمارات العربية المتحدة'},
    'brand': {'@type': 'Brand', 'name': 'FAB Creatives'},
    'hasCredential': {'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'certificate', 'name': 'مدربة معتمدة · Certified Trainer'},
    'knowsAbout': ['تطوير الذات', 'التنمية الشخصية', 'الوعي الذاتي', 'تحديد الأهداف', 'الكتابة الإبداعية', 'الكتابة الأدبية', 'السرد القصصي',
                   'صناعة المحتوى العربي', 'التحدث أمام الجمهور', 'العلامة الشخصية',
                   'Personal Development', 'Self-Awareness', 'Goal Setting', 'Creative Writing', 'Storytelling',
                   'Arabic Content Creation', 'Public Speaking', 'Personal Branding'],
    'knowsLanguage': ['ar', 'en'],
    'email': MAILTO,
    'telephone': '+' + WA,
    'sameAs': [IG, REESHA, DARQESSA],
    'subjectOf': news,
}
graph = [person,
         {'@type': 'WebSite', '@id': DOMAIN + '/#website', 'url': DOMAIN + '/', 'name': 'فاطمة علي البلوشي',
          'alternateName': ['FAB Creatives', 'Fatma Ali AlBlooshi'], 'inLanguage': ['ar', 'en'], 'publisher': {'@id': PID}},
         {'@type': 'WebPage', '@id': DOMAIN + '/#webpage', 'url': DOMAIN + '/', 'inLanguage': 'ar',
          'isPartOf': {'@id': DOMAIN + '/#website'}, 'about': {'@id': PID}, 'primaryImageOfPage': DOMAIN + '/images/fatma-hero.jpg'}]
for name, desc, img in books:
    b = {'@type': 'Book', 'name': name, 'author': {'@id': PID}, 'inLanguage': 'ar', 'image': DOMAIN + '/images/' + img, 'url': DOMAIN + '/#books'}
    if desc:
        b['description'] = desc
    graph.append(b)
graph.append({'@type': 'Product', 'name': 'دفتر بوصلة وأثر', 'alternateName': 'Bawsala wa Athar Journal',
              'description': 'دفتر تفاعلي لتطوير الذات: أسئلة تأملية، وصفحات لتحديد الأهداف ومتابعة الأثر، ومساحة حرّة للكتابة. بأربعة ألوان، لنفسك أو هدية لشخص قريب أو لزميل في العمل.',
              'brand': {'@type': 'Brand', 'name': 'FAB Creatives'}, 'url': DOMAIN + '/#compass',
              'offers': {'@type': 'Offer', 'price': PRICE, 'priceCurrency': 'AED', 'url': DOMAIN + '/#compass', 'seller': {'@id': PID}}, 'color': ['أسود', 'كحلي', 'سماوي', 'أخضر'],
              'image': [DOMAIN + '/images/' + f for f in ['journal-four.jpg', 'journal-black.jpg', 'journal-navy.jpg', 'journal-sky.jpg', 'journal-green.jpg']]})
for name, st in [('جلسة ملهمة', 'التحدث في المؤتمرات والفعاليات · Keynote and Inspirational Talks'),
                 ('ورشة تفاعلية', 'ورش تفاعلية في تطوير الذات · Interactive Workshops'),
                 ('طلب دفتر بوصلة وأثر للجهات', 'هدايا مؤسسية ذات معنى · Corporate and Event Gifts'),
                 ('لقاءات إذاعية وتلفزيونية', 'لقاءات إعلامية عن الكتابة وتطوير الذات · Radio and TV Interviews'),
                 ('ضيفة في برامج البودكاست', 'استضافة في البودكاست · Podcast Guest Appearances'),
                 ('صناعة محتوى وشراكات', 'صناعة المحتوى العربي والتعاون مع العلامات التجارية · Arabic Content Creation and Brand Collaborations')]:
    graph.append({'@type': 'Service', 'name': name, 'serviceType': st, 'provider': {'@id': PID}, 'availableLanguage': 'ar', 'areaServed': ['الإمارات العربية المتحدة', 'دول الخليج العربي', 'الوطن العربي', 'Worldwide'], 'availableChannel': {'@type': 'ServiceChannel', 'name': 'حضوريًا أو عن بُعد'}, 'url': DOMAIN + '/#services'})
graph.append({'@type': 'PodcastSeries', '@id': DOMAIN + '/#reesha', 'name': 'بودكاست ريشة', 'alternateName': 'Reesha Podcast', 'url': REESHA,
              'inLanguage': 'ar', 'author': {'@id': PID},
              'description': 'بودكاست حواري عربي تحاور فيه فاطمة علي البلوشي كتّابًا ومبدعين عن أثر الكلمة والتجارب الإنسانية.'})
for n, title, guest, url in episodes:
    graph.append({'@type': 'PodcastEpisode', 'episodeNumber': int(n), 'name': title, 'url': url,
                  'partOfSeries': {'@id': DOMAIN + '/#reesha'}, 'inLanguage': 'ar'})
ld_ar = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)
ld_en = json.dumps({'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebPage', '@id': DOMAIN + '/en/#webpage', 'url': DOMAIN + '/en/', 'inLanguage': 'en',
     'name': 'Fatma Ali AlBlooshi, Emirati author, speaker and personal development trainer',
     'isPartOf': {'@id': DOMAIN + '/#website'}, 'about': {'@id': PID}},
    {'@type': 'Person', '@id': PID, 'name': 'Fatma Ali AlBlooshi', 'alternateName': ['فاطمة علي البلوشي', 'Fatma AlBlooshi', 'Fatma Al Blooshi'],
     'url': DOMAIN + '/en/', 'jobTitle': ['Emirati Author', 'Arabic Content Creator', 'Public Speaker', 'Certified Personal Development Trainer'],
     'brand': {'@type': 'Brand', 'name': 'FAB Creatives'}, 'sameAs': [IG, REESHA, DARQESSA]},
]}, ensure_ascii=False, indent=1)

def head(lang, title, desc, url, ld, prefix, og_locale, og_alt):
    e = html.escape
    icons = '' if lang != 'ar' else f'<link rel="icon" href="{prefix}favicon.ico" sizes="any">\n<link rel="icon" type="image/png" sizes="32x32" href="{prefix}icon-32.png">\n<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">\n'
    return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<!-- نسخة تجريبية: احذفي السطر التالي عند نقل الموقع إلى fabcreatives.ae -->
<meta name="robots" content="noindex">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{DOMAIN}/">
<link rel="alternate" hreflang="x-default" href="{DOMAIN}/">
<meta name="author" content="فاطمة علي البلوشي · Fatma Ali AlBlooshi">
<meta name="theme-color" content="#120F24">
{icons}<meta property="og:type" content="profile">
<meta property="og:site_name" content="فاطمة علي البلوشي · FAB Creatives">
<meta property="og:locale" content="{og_locale}">
<meta property="og:locale:alternate" content="{og_alt}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{DOMAIN}/images/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="فاطمة علي البلوشي · Fatma Ali AlBlooshi">
<meta property="profile:first_name" content="Fatma">
<meta property="profile:last_name" content="AlBlooshi">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{DOMAIN}/images/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;700&amp;display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{prefix}images/fatma-hero.jpg" fetchpriority="high">
<link rel="stylesheet" href="{prefix}css/style.css">
<!-- Google Analytics 4: يوضع كود GA4 هنا بعد إنشاء الحساب (التفاصيل في التقرير) -->
<script type="application/ld+json">
{ld}
</script>
</head>
'''

ar_title = 'فاطمة علي البلوشي | كاتبة إماراتية ومتحدثة ومدربة في تطوير الذات'
ar_desc = 'فاطمة علي البلوشي، كاتبة ومتحدثة ومدربة في تطوير الذات. جلسات وورش في الإمارات والخليج والوطن العربي وحول العالم، ودفتر بوصلة وأثر.'
open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8').write(
    head('ar', ar_title, ar_desc, DOMAIN + '/', ld_ar, '', 'ar_AE', 'en_US') +
    '<body>\n<a class="skip" href="#main">انتقل إلى المحتوى</a>\n' + body +
    '\n<script src="js/islands.js" defer></script>\n<script src="js/main.js" defer></script>\n</body>\n</html>\n')

en = built['english']['body']
en = en.replace('href="Main.dc.html"', 'href="../" hreflang="ar" lang="ar"')
en = en.replace('href="#book"', 'href="../#booking"').replace('href="#journal"', 'href="../#compass"').replace('href="#contact"', 'href="../#contact"')
en, n = re.subn(r'<div data-picture-slot style="width: 100%; aspect-ratio: 3 / 4; border-radius: 200px 200px 24px 24px;[^"]*">[^<]*</div>',
                '<img src="../images/fatma-hero.jpg" fetchpriority="high" decoding="async" alt="Fatma Ali AlBlooshi, Emirati author, speaker and personal development trainer" style="width: 100%; aspect-ratio: 3 / 4; border-radius: 200px 200px 24px 24px; object-fit: cover; object-position: 50% 20%; display: block">', en)
assert n == 1 and 'data-picture-slot' not in en
en = en.replace('</header>', '</header>\n<main id="main">', 1).rstrip()
assert en.endswith('</div>')
en = en[:-6] + '</main>\n</div>'
en_title = 'Fatma Ali AlBlooshi | Emirati Author, Speaker & Personal Development Trainer'
en_desc = 'Official website of Fatma Ali AlBlooshi (FAB Creatives): Emirati author, Arabic content creator, inspirational speaker and certified personal development trainer. Books, the Bawsala wa Athar journal, the Reesha podcast, talks and workshops.'
os.makedirs(os.path.join(SITE, 'en'), exist_ok=True)
open(os.path.join(SITE, 'en/index.html'), 'w', encoding='utf-8').write(
    head('en', en_title, en_desc, DOMAIN + '/en/', ld_en, '../', 'en_US', 'ar_AE') +
    '<body>\n<a class="skip" href="#main">Skip to content</a>\n' + en + '\n</body>\n</html>\n')

alts = '\n'.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{DOMAIN}{p}"/>' for l, p in [('ar', '/'), ('x-default', '/')])
open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' +
    ''.join(f'  <url>\n    <loc>{DOMAIN}{p}</loc>\n    <lastmod>{TODAY}</lastmod>\n{alts}\n  </url>\n' for p in ['/']) + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\nDisallow: /_source/\n\nSitemap: {DOMAIN}/sitemap.xml\n')
print('ok; images', len(sizes))
