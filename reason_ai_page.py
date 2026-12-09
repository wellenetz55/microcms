"""Register the dedicated Reason AI landing page; layout lives in src/reason-ai-lp.html."""

def build_reason_ai_page(page, section, sh, eyebrow, button, a):
    page('/branding/reason-ai/', '選ばれる理由AI', '', en='REASON AI',
         group='services', hero=False, cta=False)


def render_consultation_page(source):
    import re

    page = (source / "reason-ai-lp.html").read_text()
    page = page.replace("<strong>提供：ベレネッツ</strong>", "<strong>提供：株式会社ベレネッツ</strong>", 1)
    style, header = (source / "reason-ai-consultation-hero.html").read_text().split("<!-- hero -->")
    page, count = re.subn(r'<header class="hero">.*?</header>', lambda _: header.strip(), page, flags=re.S)
    if count != 1:
        raise ValueError("Expected one Reason AI service page hero")
    marker = '<section class="diagnosis" id="diagnosis">'
    if page.count(marker) != 1:
        raise ValueError("Expected one free consultation section on the Reason AI service page")
    video = """<section id="service-video" aria-labelledby="service-video-title">
  <div class="wrap" style="max-width:960px">
    <h2 id="service-video-title">動画でわかる「選ばれる理由AI」</h2>
    <iframe width="960" height="540" loading="lazy"
      style="display:block;width:100%;height:auto;aspect-ratio:16/9;border:0;border-radius:12px"
      src="https://www.youtube-nocookie.com/embed/mPyNIe6MQa8"
      title="選ばれる理由AI サービス紹介動画"
      referrerpolicy="strict-origin-when-cross-origin"
      allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
    <p><a href="https://youtu.be/mPyNIe6MQa8">YouTubeで動画を見る</a></p>
  </div>
</section>"""
    page = page.replace(marker, video + "\n" + marker)
    return page.replace("</head>", style + "</head>", 1)
