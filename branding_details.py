"""Service pages for the two expert-led branding programs."""
from html import escape

PROGRAMS = {
    'forbidden': {
        'name': '禁断のブランディング®', 'english': 'FORBIDDEN BRANDING',
        'headline': ('「うちの強みは？」', '答えが、人によって違う。'),
        'intro': 'お客様は、なぜ競合ではなく貴社を選んだのでしょう。営業も現場も見過ごしてきた仕事の中から、その理由を発掘。経営者も社員も自分の言葉で語れる、ブランドの軸をつくります。',
        'cta': '自社の強みの見つけ方を相談する',
        'alternative': '強みは分かっているが、誤解されている方へ',
        'case': ('ex03', '建材メーカー', '商談の話題が「いくらか」から「なぜこの会社か」へ。',
                 '値引きを求められていた建材メーカーで、価格以外の価値を4つ発掘。営業トークを組み直し、お客様が比較するときの判断基準を変えました。'),
        'fit_title': 'こんなときは、強みを掘り起こすところから。',
        'signs': [('価格の話に戻ってしまう', '品質も技術も評価されているのに、相見積もりになると違いを伝えきれない。'),
                  ('部署で会社の説明が違う', '営業は品ぞろえ、現場は対応力、経営は歴史を語る。どれを会社の顔にすべきか決めかねている。'),
                  ('実績が次の提案に生きていない', '指名や紹介が続く一方で、何が決め手だったのか、次のお客様に説明できない。')],
        'method_title': '「いつもの仕事」を、お客様が選ぶ理由へ。',
        'method': 'ベレネッツ独自のT.R.U.S.T.理論で、透明性・衝撃性・独自性・必然性・物語性の5つの視点から事業を見直します。採用する視点は企業ごとに異なります。実際の仕事と顧客の言葉を照らし、約束できる価値に絞ります。',
        'method_link': ('/branding/#trust', 'T.R.U.S.T.の5つの視点を見る'),
        'example_label': '価値を言葉にする例', 'before': '「技術力と対応力があります」',
        'after': '「図面の段階で加工の難所を見つけ、試作の手戻りを減らします」',
        'example_note': '製造業を想定した説明例です。実際の案件をたどると、「対応力」という言葉の中に、誰のどんな困りごとを解いたのかが見えてきます。',
        'scope_title': '会社全体か、ひとつの商品か。',
        'scope': [('企業ブランドを整えたい', '経営者が大切にしてきた判断と、社員が現場で実践していることを結びます。会社の約束を言葉にし、営業・採用・社内で共有できる軸へ。'),
                  ('商品・サービスの価値を伝えたい', '仕様の一覧から一歩踏み込み、どんなお客様の仕事や暮らしをどう変えるのかを整理。提案資料や商品ページで伝える順序まで設計します。')],
        'flow': [('価値の手がかりを集める', '経営・営業・現場の話と、受注理由や顧客の声を突き合わせます。'),
                 ('ブランドの軸を決める', '誰に、何を、どんな根拠で約束するかを言葉にします。'),
                 ('顧客との接点で使う', '優先度の高い営業資料やWEBページに反映し、反応を見ながら磨きます。')],
        'consult': ('最近、価格だけで比較された商談はありますか。', 'その場面をひとつお聞かせください。どこに価値の手がかりがありそうか、一緒に整理します。'),
        'portal': 'https://corporate-branding.jp/forbidden_branding/',
    },
    'jitan': {
        'name': '時短ブランディング®', 'english': 'JITAN BRANDING',
        'headline': ('「そこまで頼めるとは、', '知りませんでした。」'),
        'intro': '商談のあとには評価されるのに、その前に候補から外れてしまう。時短ブランディングは、お客様の思い込みを見つけ、商品やサービスを変えずに、比較・相談の場での見え方を変える支援です。',
        'cta': '顧客の思い込みについて相談する',
        'alternative': 'まず、自社ならではの強みを見つけたい方へ',
        'case': ('ex06', '地方公営競技場', '「ギャンブルの場」という印象を、地域に役立つ事実で変える。',
                 '競技の収益がまちづくりに還元されていることを住民に伝えました。すでに行っていた地域貢献を知ることが、競技場を見直すきっかけになりました。'),
        'fit_title': '「そうだったの？」と、よく言われませんか。',
        'signs': [('相談される前に外される', '「大手向けでしょう」「小口の依頼は難しそう」と、依頼条件を誤解されている。'),
                  ('昔の印象が残っている', 'サービスの幅は広がったのに、既存顧客からも以前の仕事しか頼まれない。'),
                  ('会えば伝わるのに、会えない', '一度説明すると納得される。その説明が、お客様の比較するWEBサイトや資料に載っていない。')],
        'method_title': '何を変えれば、相談の候補に戻れるか。',
        'method': 'ここでいう「時短」は、顧客の思い込みと、それが生まれる接点に取り組みを絞ることです。商品やサービスはそのままに、問い合わせる前のお客様が、判断に必要な事実に出会えるようにします。',
        'method_link': ('https://corporate-branding.jp/jitan_branding/why_jitan_branding/', '「時短」という考え方を詳しく読む'),
        'example_label': '問い合わせ前の思い込みを解く例', 'before': '「量産の会社だから、試作ひとつでは頼みにくい」',
        'after': '試作の事例と対応ロットを、問い合わせボタンの手前に。',
        'example_note': '小ロットの試作にも対応しているメーカーを想定した例です。調達担当者が知りたい条件を先に示せば、依頼できるかをその場で判断できます。',
        'scope_title': 'まず、誤解が生まれた場面を探します。',
        'scope': [('比較されるとき', '検索結果、製品一覧、展示会のパネル。同じ業種の会社でも、最初に見たひと言や写真で印象が決まることがあります。'),
                  ('相談をためらうとき', '「うちの規模でも頼めるか」「この用途に使えるか」。よく聞かれる質問をたどり、判断を後押しする事例や条件を示します。')],
        'flow': [('顧客の認識を確かめる', '商談での発言や問い合わせの傾向から、実態と印象のずれを絞ります。'),
                 ('伝える事実を決める', '何を知れば判断が変わるかを考え、自社で裏づけられる事例や数字を選びます。'),
                 ('迷いが生まれる場所で示す', '商品ページや営業資料など、比較・相談が止まる接点の表現を変えます。'),
                 ('反応を見て改善する', '相談内容や商談での質問がどう変化したかを確かめ、次の改善に生かします。')],
        'consult': ('お客様から、どんな思い違いをされますか。', '商談で言われたひと言を、そのままお聞かせください。どの接点から見直すか、一緒に考えます。'),
        'portal': 'https://corporate-branding.jp/jitan_branding/',
    },
}


def build_detail_pages(page):
    for slug, d in PROGRAMS.items():
        other = 'jitan' if slug == 'forbidden' else 'forbidden'
        name = d['name']
        cross = f'/branding/{other}/'
        case_id, sector, case_title, case_text = d['case']
        action = f'<a class="bp-action" href="/inquiry/general/">{d["cta"]}<span aria-hidden="true"> →</span></a>'
        def entries(rows, tag='div'):
            return ''.join(f'<{tag}><h3>{title}</h3><p>{desc}</p></{tag}>' for title, desc in rows)
        body = f"""
<article class="bp bp-{slug}">
<div class="wrap"><nav class="breadcrumbs" aria-label="パンくず"><a href="/">HOME</a><span>/</span><a href="/branding/">ブランディング事業</a><span>/</span><span aria-current="page">{name}</span></nav></div>
<header class="wrap bp-hero">
 <div><h1><img src="/assets/{slug}-branding-mark.png" alt="{escape(name)}"></h1>
 <h2 class="bp-headline">{''.join(f'<span>{part}</span>' for part in d['headline'])}</h2>
 <p>{d['intro']}</p><div class="bp-actions">{action}<a class="bp-link" href="{cross}">{d['alternative']} →</a></div></div>
 <figure class="bp-case"><img src="/assets/{case_id}.jpg" width="380" height="380" alt="">
 <figcaption><small>ベレネッツの支援事例 ／ {sector}</small><h3>{case_title}</h3><p>{case_text}</p><a href="/case_study/{case_id}/">この支援事例を読む →</a></figcaption></figure>
</header>
<section class="bp-tint"><div class="wrap bp-section"><h2>{d['fit_title']}</h2><div class="bp-signs">{entries(d['signs'])}</div></div></section>
<section class="wrap bp-section bp-method"><div><h2>{d['method_title']}</h2><p>{d['method']}</p><a class="bp-link" href="{d['method_link'][0]}">{d['method_link'][1]} →</a></div>
 <div class="bp-example"><h3>{d['example_label']}</h3><p>{d['before']}</p><strong>{d['after']}</strong><small>{d['example_note']}</small></div></section>
<section class="bp-tint"><div class="wrap bp-section"><h2>{d['scope_title']}</h2><div class="bp-scope">{entries(d['scope'])}</div></div></section>
<section class="wrap bp-section bp-method"><div><h2>ご支援の進め方</h2><a class="bp-link" href="{d['portal']}">{name.rstrip('®')}の公式サイトへ →</a></div><ol class="bp-flow">{entries(d['flow'],'li')}</ol></section>
<section class="bp-contact"><div class="wrap bp-section"><h2>{d['consult'][0]}</h2><p>{d['consult'][1]}<br>一般お問い合わせで「総合相談」をお選びください。初回のご相談からご提案までは無料です。</p>{action}
 <div class="bp-related"><a href="{cross}">{PROGRAMS[other]['name']}を見る →</a><a href="/branding/reason-ai/">8週間で言葉にする「選ばれる理由AI」を見る →</a></div></div></section>
</article>"""
        page(f'/branding/{slug}/', name, body, en=d['english'], lead=d['intro'], group='services', hero=False, cta=False)
