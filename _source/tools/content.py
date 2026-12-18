#!/usr/bin/env python3
"""ملف المحتوى ↔ ملف التصميم.

  content.py extract <Main.dc.html> <المحتوى.txt>   يكتب ملف المحتوى من التصميم الحالي
  content.py apply   <Main.dc.html> <المحتوى.txt>   يطبّق ملف المحتوى على التصميم (يعدّل الملف)
  content.py check   <Main.dc.html> <المحتوى.txt>   يتحقق من ملف المحتوى فقط

أي خطأ في ملف المحتوى يوقف البناء برسالة بالعربي، فلا يتغير الموقع.
"""
import html
import re
import sys

BOOKS = ['يكفي إن الله يدري', 'بشكل مفاجئ', 'حين يختارك القدر', 'لحظة وشعور', 'مشاعر قلم']
REV_PREFIX = 'انطباعات القراء: '
SEC_CONTACT = 'التواصل'
SEC_PRICE = 'سعر الدفتر'
SEC_SESSIONS = 'آراء الجلسات والورش'
SEC_REESHA = 'تعليقات مستمعي ريشة'

HEADER = """# ملف محتوى موقع فاطمة علي البلوشي
# ----------------------------------------------
# عدّلي هذا الملف من GitHub، والموقع يتحدّث تلقائيًا خلال دقيقتين تقريبًا.
# الأسطر التي تبدأ بعلامة # ملاحظات فقط، ولا تظهر في الموقع.
# كل قسم يبدأ بسطر فيه ## واسم القسم. لا تغيّري أسماء الأقسام.
# كل انطباع أو رأي في سطر واحد يبدأ بـ «- » (شرطة ثم مسافة). لإضافة انطباع أضيفي سطرًا، ولحذفه احذفي سطره.
# لا تكتبي علامتي التنصيص « » حول الانطباع، الموقع يضيفها بنفسه.
# الأسماء ممنوعة في الانطباعات والآراء (قاعدة الموقع).
"""


class ContentError(Exception):
    pass


# ---------------- reading the design ----------------
def _find(s, pattern, what):
    m = re.search(pattern, s)
    if not m:
        raise ContentError('لم أجد ' + what + ' في ملف التصميم.')
    return m


def read_design(s):
    d = {}
    d['wa_digits'] = _find(s, r'https://wa\.me/(\d+)', 'رقم واتساب').group(1)
    d['wa_display'] = _find(s, r'>(\+\d[\d ]+\d)<', 'رقم واتساب المعروض').group(1)
    d['email'] = _find(s, r'href="mailto:([^"?]+)"', 'البريد').group(1)
    d['ig'] = _find(s, r'href="https://instagram\.com/([A-Za-z0-9._]+)"', 'حساب انستقرام').group(1)
    d['price'] = _find(s, r'>(\d+) درهم<', 'سعر الدفتر').group(1)
    rr = _find(s, r"const realReviews = \{\n([\s\S]*?)\n    \};", 'انطباعات القراء').group(1)
    d['reviews'] = {}
    for m in re.finditer(r"      '([^']+)': \[\n([\s\S]*?)\n      \]", rr):
        d['reviews'][m.group(1)] = [_js_unq(x) for x in re.findall(r"        '((?:[^'\\]|\\.)*)'", m.group(2))]
    d['sessions'] = [html.unescape(x) for x in re.findall(r'<blockquote style="margin: 0; font-size: 20px; line-height: 1\.8">«(.*?)»</blockquote>', _sessions_block(s).group(2))]
    d['reesha'] = [html.unescape(x) for x in re.findall(r'<blockquote style="margin: 0; font-size: 18px; line-height: 1\.8">«(.*?)»</blockquote>', _reesha_block(s).group(2))]
    return d


def _js_unq(x):
    return x.replace("\\'", "'").replace('\\\\', '\\')


def _js_q(x):
    return "'" + x.replace('\\', '\\\\').replace("'", "\\'") + "'"


def _sessions_block(s):
    m = _find(s, r'(ماذا قالوا بعد الجلسات والورش؟(?:<span[^>]*>[^<]*</span>)?</h2>\n<div style="display: grid; grid-template-columns: repeat\(auto-fit, minmax\(min\(340px, 100%\), 1fr\)\); gap: 24px">\n)([\s\S]*?)(</div>\n</section>)', 'قسم آراء الجلسات')
    return m


def _reesha_block(s):
    m = _find(s, r'(ماذا قال المستمعون؟</h3>\n<div style="display: grid; grid-template-columns: repeat\(auto-fit, minmax\(min\(320px, 100%\), 1fr\)\); gap: 20px">\n)([\s\S]*?)(\n</div>\n</div>)', 'قسم تعليقات ريشة')
    return m


# ---------------- the content file ----------------
def write_content(d):
    out = [HEADER]
    out.append('## ' + SEC_CONTACT)
    out.append('واتساب: ' + d['wa_display'])
    out.append('البريد: ' + d['email'])
    out.append('انستقرام: ' + d['ig'])
    out.append('')
    out.append('## ' + SEC_PRICE)
    out.append('# الرقم فقط بالدرهم، بأرقام إنجليزية مثل 90')
    out.append(d['price'])
    out.append('')
    for b in BOOKS:
        out.append('## ' + REV_PREFIX + b)
        revs = d['reviews'].get(b, [])
        if not revs:
            out.append('# لا توجد انطباعات بعد. أضيفي أسطرًا تبدأ بـ «- » وسيظهر زر الانطباعات تحت الكتاب تلقائيًا.')
        out += ['- ' + r for r in revs]
        out.append('')
    out.append('## ' + SEC_SESSIONS)
    out += ['- ' + r for r in d['sessions']]
    out.append('')
    out.append('## ' + SEC_REESHA)
    out += ['- ' + r for r in d['reesha']]
    out.append('')
    return '\n'.join(out)


def parse_content(t):
    secs, cur, order = {}, None, []
    for n, raw in enumerate(t.splitlines(), 1):
        line = raw.strip().lstrip('\ufeff')
        if not line or line.startswith('# ') or line == '#':
            continue
        if line.startswith('##'):
            cur = line.lstrip('#').strip()
            if cur in secs:
                raise ContentError('القسم «' + cur + '» مكرر (السطر ' + str(n) + ').')
            secs[cur] = []
            order.append(cur)
            continue
        if cur is None:
            raise ContentError('السطر ' + str(n) + ' مكتوب قبل أول قسم. كل نص لازم يكون تحت سطر يبدأ بـ ##.')
        secs[cur].append((n, line))
    known = {SEC_CONTACT, SEC_PRICE, SEC_SESSIONS, SEC_REESHA} | {REV_PREFIX + b for b in BOOKS}
    for k in secs:
        if k not in known:
            raise ContentError('اسم القسم «' + k + '» غير معروف. الأسماء المسموحة: ' + '، '.join(sorted(known)))
    for k in known:
        if k not in secs:
            raise ContentError('القسم «' + k + '» محذوف من الملف. أرجعيه (يمكن أن يبقى فارغًا).')

    d = {}
    contact = {}
    for n, line in secs[SEC_CONTACT]:
        if ':' not in line:
            raise ContentError('السطر ' + str(n) + ' في قسم التواصل لازم يكون بالشكل «الاسم: القيمة».')
        k, v = [x.strip() for x in line.split(':', 1)]
        contact[k] = v
    for k in ('واتساب', 'البريد', 'انستقرام'):
        if not contact.get(k):
            raise ContentError('في قسم التواصل ينقص سطر «' + k + ': …».')
    wa = contact['واتساب']
    if not re.fullmatch(r'\+\d[\d ]{6,20}\d', wa):
        raise ContentError('رقم واتساب لازم يبدأ بـ + ثم أرقام إنجليزية، مثل +971 52 430 0133')
    d['wa_display'] = wa
    d['wa_digits'] = re.sub(r'\D', '', wa)
    if not re.fullmatch(r'[^@\s"<>]+@[^@\s"<>]+\.[A-Za-z]{2,}', contact['البريد']):
        raise ContentError('البريد الإلكتروني في قسم التواصل غير صحيح.')
    d['email'] = contact['البريد']
    ig = contact['انستقرام'].lstrip('@')
    if not re.fullmatch(r'[A-Za-z0-9._]{1,30}', ig):
        raise ContentError('اسم حساب انستقرام غير صحيح. اكتبيه بدون رابط، مثل fatmaalialblooshi')
    d['ig'] = ig

    price = [l for _, l in secs[SEC_PRICE]]
    if len(price) != 1 or not re.fullmatch(r'\d{1,5}', price[0]):
        raise ContentError('قسم سعر الدفتر لازم يكون فيه سطر واحد فيه رقم فقط بأرقام إنجليزية، مثل 90')
    d['price'] = price[0]

    def items(sec):
        res = []
        for n, line in secs[sec]:
            if not line.startswith('-'):
                raise ContentError('السطر ' + str(n) + ' في قسم «' + sec + '» لازم يبدأ بـ «- ».')
            txt = line[1:].strip()
            if not txt:
                raise ContentError('السطر ' + str(n) + ' في قسم «' + sec + '» فارغ.')
            if txt.startswith('«') and txt.endswith('»'):
                txt = txt[1:-1].strip()
            res.append(txt)
        return res

    d['reviews'] = {}
    for b in BOOKS:
        r = items(REV_PREFIX + b)
        if len(r) > 12:
            raise ContentError('كتاب «' + b + '» فيه أكثر من 12 انطباعًا. اختاري 12 كحد أقصى.')
        if r:
            d['reviews'][b] = r
    d['sessions'] = items(SEC_SESSIONS)
    d['reesha'] = items(SEC_REESHA)
    if not d['sessions']:
        raise ContentError('قسم آراء الجلسات والورش فارغ. خلي رأيًا واحدًا على الأقل.')
    if not d['reesha']:
        raise ContentError('قسم تعليقات مستمعي ريشة فارغ. خلي تعليقًا واحدًا على الأقل.')
    # keep the book order of the current design for the reviews map
    d['_order'] = [REV_PREFIX + b for b in BOOKS]
    return d


# ---------------- writing the design ----------------
QUOTE = '<svg aria-hidden="true" viewBox="0 0 40 30" style="width: 40px; height: 30px"><path d="M0 30 V16 C0 6 6 0 16 0 V6 C10 6 7 10 7 14 H16 V30 Z M24 30 V16 C24 6 30 0 40 0 V6 C34 6 31 10 31 14 H40 V30 Z" fill="{fill}"></path></svg>'
ROT = ['-1', '1', '-0.5', '0.5']


def session_card(i, text):
    gold = i % 2 == 0
    return ('<figure style="margin: 0; background: ' + ('#F0AC15' if gold else '#FFFFFF') +
            '; color: #120F24; border-radius: 28px; padding: 32px; display: flex; flex-direction: column; gap: 24px; transform: rotate(' + ROT[i % 4] + 'deg)">\n' +
            QUOTE.format(fill='#120F24' if gold else '#F0AC15') + '\n' +
            '<blockquote style="margin: 0; font-size: 20px; line-height: 1.8">«' + html.escape(text, quote=False) + '»</blockquote>\n' +
            '<figcaption style="margin-top: auto; font-size: 15px; color: ' + ('#3B3833' if gold else '#5C5852') + '">من رسائل الحضور</figcaption>\n' +
            '</figure>\n')


def reesha_card(i, text):
    gold = i % 2 == 0
    return ('<figure style="margin: 0; background: ' + ('#F0AC15' if gold else '#FFFFFF') + '; color: #120F24' +
            '; border-radius: 24px; padding: 28px; display: flex; flex-direction: column; gap: 16px">' +
            '<blockquote style="margin: 0; font-size: 18px; line-height: 1.8">«' + html.escape(text, quote=False) + '»</blockquote>' +
            '<figcaption style="margin-top: auto; font-size: 14px; color: ' + ('#3B3833' if gold else '#5C5852') + '">من تعليقات المستمعين</figcaption></figure>')


def apply(s, new, old):
    # reviews (keep the existing key order, new books go at the end)
    rr_m = _find(s, r"const realReviews = \{\n([\s\S]*?)\n    \};", 'انطباعات القراء')
    keys = [k for k in old['reviews'] if k in new['reviews']] + [k for k in BOOKS if k in new['reviews'] and k not in old['reviews']]
    body = ',\n'.join("      '" + k + "': [\n" + ',\n'.join('        ' + _js_q(r) for r in new['reviews'][k]) + '\n      ]' for k in keys)
    s = s[:rr_m.start(1)] + body + s[rr_m.end(1):]
    # sessions
    m = _sessions_block(s)
    s = s[:m.start(2)] + ''.join(session_card(i, t) for i, t in enumerate(new['sessions'])) + s[m.end(2):]
    # reesha
    m = _reesha_block(s)
    s = s[:m.start(2)] + '\n'.join(reesha_card(i, t) for i, t in enumerate(new['reesha'])) + s[m.end(2):]
    # price
    s = s.replace('>' + old['price'] + ' درهم<', '>' + new['price'] + ' درهم<')
    # contacts
    s = s.replace('https://wa.me/' + old['wa_digits'], 'https://wa.me/' + new['wa_digits'])
    s = s.replace('>' + old['wa_display'] + '<', '>' + new['wa_display'] + '<')
    s = s.replace(old['email'], new['email'])
    s = s.replace('https://instagram.com/' + old['ig'] + '"', 'https://instagram.com/' + new['ig'] + '"')
    s = s.replace('>@' + old['ig'] + '<', '>@' + new['ig'] + '<')
    return s


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ('extract', 'apply', 'check'):
        print(__doc__)
        sys.exit(2)
    mode, design, content = sys.argv[1:]
    s = open(design, encoding='utf-8').read()
    try:
        old = read_design(s)
        if mode == 'extract':
            open(content, 'w', encoding='utf-8').write(write_content(old))
            return
        new = parse_content(open(content, encoding='utf-8').read())
        if mode == 'apply':
            open(design, 'w', encoding='utf-8').write(apply(s, new, old))
        print('ملف المحتوى سليم.')
    except ContentError as e:
        print('خطأ في ملف المحتوى: ' + str(e), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
