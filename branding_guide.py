"""Build the dedicated corporate-branding lead magnet without changing existing pages."""
import json
import re
import shutil

def build_branding_guide(root, dist, production):
    source = root / 'src' / 'branding-guide'
    target = dist / 'branding' / 'practical-guide'
    (target / 'thanks').mkdir(parents=True, exist_ok=True)
    for name in ('guide.pdf', 'cover-hd.webp', 'wellenetz-logo-tagline.png', 'steps.jpg', 'checklist.jpg', 'lead-flow.js'):
        shutil.copy2(source / name, target / name)
    for name, output in (('index.html', target / 'index.html'), ('thanks.html', target / 'thanks' / 'index.html')):
        text = (source / name).read_text()
        if not production:
            text = re.sub(r'<script>\(function\(w,d,s,l,i\).*?</script>', '', text)
        output.write_text(text)
    if production:
        shutil.copy2(source / 'lead-config.js', target / 'lead-config.js')
    else:
        config = {'mode': 'preview', 'formAction': '', 'thanksPath': '/branding/practical-guide/thanks/', 'downloadPath': '/branding/practical-guide/guide.pdf', 'trackingEnabled': False}
        (target / 'lead-config.js').write_text('window.BRANDING_LEAD_CONFIG = ' + json.dumps(config) + ';')

    ad_source = root / 'src' / 'ads-branding-guide'
    ad_target = dist / 'ads' / 'branding-guide'
    assets = ad_target / 'assets'
    assets.mkdir(parents=True, exist_ok=True)
    for name in ('cover-hd.webp', 'wellenetz-logo-tagline.png'):
        shutil.copy2(source / name, assets / name)
    shutil.copy2(ad_source / 'checklist-original.png', assets / 'checklist-original.png')
    shutil.copy2(ad_source / 'lead-flow.js', ad_target / 'lead-flow.js')
    ad_html = (ad_source / 'index.html').read_text()
    if production:
        shutil.copy2(ad_source / 'lead-config.js', ad_target / 'lead-config.js')
    else:
        ad_html = re.sub(r'<script>\(function\(w,d,s,l,i\).*?</script>', '', ad_html, flags=re.S)
        shutil.copy2(target / 'lead-config.js', ad_target / 'lead-config.js')
    (ad_target / 'index.html').write_text(ad_html)

    # The search LP shares assets, form handling and delivery with the original LP.
    search_target = dist / 'ads' / 'branding-search'
    search_target.mkdir(parents=True, exist_ok=True)
    search_html = (ad_source / 'search.html').read_text()
    if not production:
        search_html = re.sub(r'<script>\(function\(w,d,s,l,i\).*?</script>', '', search_html, flags=re.S)
    (search_target / 'index.html').write_text(search_html)

    # Search group "company" has its own entry and form script.
    company = dist / 'ads' / 'branding-company'
    company.mkdir(parents=True, exist_ok=True)
    html = (ad_source / 'company.html').read_text()
    if not production:
        html = re.sub(r'<script>\(function\(w,d,s,l,i\).*?</script>', '', html, flags=re.S)
    (company / 'index.html').write_text(html)
    flow = (ad_source / 'lead-flow.js').read_text()
    if flow.count('/ads/branding-search/') != 1:
        raise ValueError('Check search form attribution paths')
    (company / 'lead-flow.js').write_text(flow.replace('/ads/branding-search/', '/ads/branding-company/'))

    consulting = dist / 'ads' / 'branding-consulting'
    consulting.mkdir(parents=True, exist_ok=True)
    html = (ad_source / 'consulting.html').read_text()
    if not production:
        html = re.sub(r'<script>\(function\(w,d,s,l,i\).*?</script>', '', html, flags=re.S)
    (consulting / 'index.html').write_text(html)
    flow = (ad_source / 'lead-flow.js').read_text()
    if flow.count('/ads/branding-search/') != 1:
        raise ValueError('Check search form attribution paths')
    (consulting / 'lead-flow.js').write_text(flow.replace('/ads/branding-search/', '/ads/branding-consulting/'))

    # Keep the canonical corporate pages untouched. Only ad copies have the PDF shortcut.
    shortcut = """<style>
    body{padding-bottom:calc(80px + env(safe-area-inset-bottom))}
    #guide-shortcut{position:fixed;bottom:calc(12px + env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);width:min(92%,430px);padding:15px 0;text-align:center;border-radius:30px;background:#c74500;color:white;font:bold clamp(13px,3.7vw,16px)/1.5 sans-serif;box-shadow:0 3px 16px #0003;z-index:90;text-decoration:none}
    </style><a id="guide-shortcut" href="/ads/branding-company/#leadform">事例とチェックリストを無料で受け取る</a>
    <script>
    (() => {
      const link = document.getElementById('guide-shortcut');
      const out = new URL(link.href);
      const params = new URLSearchParams(location.search);
      const expected = {utm_source:'google',utm_medium:'cpc',utm_campaign:'corporate_branding_search_202701',utm_content:'company'};
      if (Object.entries(expected).every(([k,v]) => params.get(k) === v)) {
        out.search = new URLSearchParams(expected).toString();
        for (const key of ['gclid','wbraid','gbraid']) {
          const id = params.get(key);
          if (id && /^[A-Za-z0-9_.~-]{1,512}$/.test(id)) out.searchParams.set(key,id);
        }
      }
      if (params.get('tracking_qa') === '1') out.searchParams.set('tracking_qa','1');
      link.href = out.href;
    })();
    </script>"""
    for slug, original in [('cases','case_study'), ('flow','branding/approrach'),
                           ('services','branding'), ('strengths','overview/what_we_do'), ('about','overview')]:
        dest = company / slug
        dest.mkdir(exist_ok=True)
        page = (dist / original / 'index.html').read_text()
        page = re.sub('<meta name="robots"[^>]*>', '<meta name="robots" content="noindex,follow">', page)
        (dest / 'index.html').write_text(page.replace('</body>', shortcut + '</body>'))

    # Separate consulting routes retain their own attribution on return to the form.
    consulting_shortcut = shortcut.replace('/ads/branding-company/', '/ads/branding-consulting/').replace(
        "utm_content:'company'", "utm_content:'consulting'")
    for slug, original in [('cases', 'case_study'), ('services', 'branding'),
                           ('flow', 'branding/approrach'), ('about', 'overview'),
                           ('profile', 'overview/message')]:
        dest = consulting / slug
        dest.mkdir(exist_ok=True)
        page = (dist / original / 'index.html').read_text()
        page = re.sub('<meta name="robots"[^>]*>', '', page)
        page = page.replace('</head>', '<meta name="robots" content="noindex,follow"></head>')
        (dest / 'index.html').write_text(page.replace('</body>', consulting_shortcut + '</body>'))
