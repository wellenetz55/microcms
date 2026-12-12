"""Service directory and legacy routes for the December 2026 reorganization."""
from html import escape
import json

BUSINESS = '/business-development/'
KINQR = BUSINESS + 'kinqr/'
FACTORY = BUSINESS + 'app-factory/'
INSURANCE = BUSINESS + 'small-short-term-insurance/'
SUPPORT = '/marketing/support/'
ADVISORY = '/marketing/advisory/'
MARKETING_LINKS = [(SUPPORT, '非広告型マーケティング'), (ADVISORY, '非広告型マーケ顧問')]
BUSINESS_LINKS = [(KINQR, '緊QR'), (FACTORY, 'Wellenetz App Factory／Generic App'), (INSURANCE, '少額短期保険会社設立支援')]
BUSINESS_MENU_LINKS = [
    (KINQR, 'QRで施設・避難案内'),
    (FACTORY, '自社アプリの企画・開発'),
    (INSURANCE, '保険子会社の設立支援'),
]
LEGACY = {'/marketing/kinqr/': KINQR, '/marketing/small-short-term-insurance/': INSURANCE}

def write_legacy_pages(dist, base):
    # These also work on static hosts until the Apache redirects are activated.
    for old, new in LEGACY.items():
        directory = dist / old.strip('/')
        directory.mkdir(parents=True, exist_ok=True)
        (directory / 'index.html').write_text(
            '<!doctype html><html lang="ja"><head><meta charset="utf-8">'
            '<meta name="robots" content="noindex,follow"><title>サービスページの移転 | ベレネッツ</title>'
            f'<link rel="canonical" href="{escape(base + new)}">'
            f'<script>location.replace({json.dumps(new)} + location.search + location.hash)</script>'
            f'<meta http-equiv="refresh" content="0;url={new}"></head><body>'
            f'<p>サービスページを移転しました。<a href="{new}">新しい紹介ページへ</a></p></body></html>')

def service_cards(links, descriptions, service_names=None):
    cards = []
    for (url, heading), description in zip(links, descriptions):
        subtitle = f'<small>{escape(service_names[url])}</small>' if service_names else ''
        cards.append(
            f'<a class="card" href="{url}"><h3>{escape(heading)}</h3>{subtitle}'
            f'<p>{description}</p><span class="text-link">詳しく見る</span></a>')
    return '<div class="grid%d">' % len(links) + ''.join(cards) + '</div>'

def build_business_pages(page, section, sh, eyebrow, button, a):
    descriptions = [
        '<strong>いつもの施設案内が、災害時には避難案内に。</strong><br>'
        '公共施設や観光地に設置したQRコードを読み取ると、普段は館内案内や観光情報を確認できます。'
        '災害時はコードを貼り替えずに案内先を切り替え、土地に不慣れな来訪者にも避難先までの経路を示します。',
        '<strong lang="en">Better Apps. Fairer Prices.</strong><br>'
        'もっと使いやすく。もっと合理的な価格で。<br>'
        '世界の人気アプリに寄せられた不満や要望を分析し、ユニバーサルデザインとAI開発で操作性を磨きます。'
        '価格は、同等の利用価値を持つ人気アプリの半額程度を目安にします。',
        '<strong>自社グループに、保険会社をつくれます。</strong><br>'
        '保険代理店は、保険会社のために契約の締結を代理・媒介します。'
        '少額短期保険業の登録を受けると、貴社の子会社が、お客様のリスクに合わせて保険を設計し、自ら引き受けます。'
        'ベレネッツが貴社と事業の構想を練り、専門会社とともに商品設計・登録申請・運営体制づくりを支援します。']
    intro = ('お客様が、必要な情報にたどり着けない。企業が、自社の強みを生かせる商機に気づけない。'
             'ブランディングの現場で見つけたこうした機会損失を減らすために、'
             'ベレネッツはAI・アプリ・システムの開発を始めました。')
    page(BUSINESS, '事業開発', section(sh('BUSINESS DEVELOPMENT', '現場の課題から生まれた事業。')
        + service_cards(BUSINESS_MENU_LINKS, descriptions, dict(BUSINESS_LINKS))), en='BUSINESS DEVELOPMENT', lead=intro, group='services')

    name = 'Wellenetz App Factory／Generic App'
    crumbs = ('<div class="wrap"><nav class="breadcrumbs" aria-label="パンくず">'
              + a('/', 'HOME') + '<span>/</span>' + a('/services/', '事業内容') + '<span>/</span>'
              + a(BUSINESS, '事業開発') + '<span>/</span><span>' + name + '</span></nav></div>')
    hero = ('<section class="section soft"><div class="wrap split"><div>'
            + eyebrow('Wellenetz App Factory／Generic App') +
            '<h1 lang="en" style="font-size:clamp(38px,5.3vw,78px);line-height:1.08;letter-spacing:-.04em;margin:.35em 0">'
            '<span style="display:inline-block">Better Apps.</span> <span style="display:inline-block">Fairer Prices.</span></h1>'
            '<p class="lead" style="font-weight:700"><span style="display:inline-block">もっと使いやすく。</span>'
            '<span style="display:inline-block">もっと合理的な価格で。</span></p></div>'
            '<div style="align-self:center;background:white;padding:clamp(20px,4vw,54px)">'
            '<img src="/assets/generic-app-logo.png" width="2172" height="724" alt="Wellenetz App Factory — Generic App" style="width:100%;height:auto"></div></div></section>')
    concept = section('<div class="split"><div>' + eyebrow('BRAND CONCEPT') +
        '<h2>Generic Appが<br>大切にすること。</h2></div><div class="prose">'
        '<p>Generic Appは、Wellenetz App Factoryが開発するアプリの統一ブランドです。'
        '世界中で使われている人気アプリのレビューから、不満や改善要望を分析します。'
        '多くの人がどの操作で迷い、何に手間をかけているのか。そこから設計を始めます。</p>'
        '<h3>迷わず使える操作を設計する</h3>'
        '<p>年齢や操作経験にかかわらず使いやすいよう、ユニバーサルデザインの考え方を取り入れます。'
        'たとえば、次に何を押すかがひと目で分かる配置や、色だけに頼らない表示。'
        'AIを活用して試作と改善を重ね、日々使う機能の品質と操作性を磨きます。</p>'
        '<h3>使う人が納得できる価格を考える</h3>'
        '<p>価格はアプリごとに設定します。基本の目安は、<strong>同等の利用価値を持つ人気の競合アプリの半額程度</strong>です。'
        '毎日安心して使える品質、迷わず操作できる使いやすさ、その価値に見合う価格。この3つをともに満たすアプリを目指します。</p>'
        '</div></div>', id='brand-concept')
    body = section('<div class="split"><div>' + eyebrow('OUR APPROACH') +
        '<h2>何をアプリにするか。</h2></div><div class="prose">'
        '<p>企業ブランディングを通じて、多くのお客様から「こんなものがあったらいいな」という声を聞きます。私たち自身も、日々の仕事の中でそう感じることがあります。</p>'
        '<p>お客様の「あったらいいな」と、ベレネッツの「あったらいいな」。その両方から開発テーマを選び、アプリとして形にしていきます。</p></div></div>', id='approach')
    positioning = section('<div class="split"><div style="container-type:inline-size">' + eyebrow('WHY WELLENETZ') +
        '<h2 style="font-size:min(clamp(30px,3.4vw,48px),7.5cqi)">なぜ、'
        '<span style="display:inline-block">ブランディング会社が</span><br>アプリを開発するのか。</h2></div><div class="prose">'
        '<p>「似たアプリはすでにある」。そんなとき、私たちが考えるのは「今あるアプリでは、誰が、どんな場面で困っているのか」です。'
        '競合がいる市場で、お客様が自社を選ぶ理由を見つける。企業ブランディングで培ってきたこの力を、アプリの企画にも生かしています。</p>'
        '<p>たとえば「写真を撮りたい」という要望も、現場の担当者にとっては「作業前後の写真を並べて、何が変わったかをお客様に説明したい」という仕事の一部です。'
        '使う人と場面が見えると、撮影から報告まで、どこを使いやすくすべきかが見えてきます。</p>'
        '<p>大きな市場の中にある、こうした小さな需要を見つけるのがベレネッツの得意分野です。'
        '特定の仕事をする人に「これがいちばん使いやすい」と感じてもらえること。そこに、先行するアプリがあっても選ばれる理由をつくります。</p></div></div>', id='why-wellenetz')
    examples = section(sh('IN DEVELOPMENT', '開発テーマの例') +
        '<div class="grid3"><div><h3>作業前後の記録カメラ</h3><p>作業前と作業後の写真を案件ごとに整理し、変化をお客様に伝える報告書づくりに役立てるアプリを企画しています。</p></div>'
        '<div><h3>動画用テレプロンプター</h3><p>話す内容を画面で確認しながら撮影できるように。商品やサービスを、自分の言葉で紹介したい方の動画制作を支える開発テーマです。</p></div>'
        '<div><h3>Deck Remote</h3><p>商談やセミナーで、パソコンから離れていても手元のiPhoneでPowerPointのスライドを送れます。聞き手の顔を見ながら、自分のペースで説明するためのプレゼン用リモコンです。</p></div></div>', 'soft', id='development-themes')
    page(FACTORY, name, crumbs + hero + concept + body + positioning + examples +
         section(button('/inquiry/jv/', '共同開発・協業について相談する', 'orange') + a(BUSINESS, '事業開発の一覧へ', 'text-link')),
         lead='ベレネッツの事業で培った知見や、お客様との共同企画から、現場で使えるアプリを開発します。', hero=False)
