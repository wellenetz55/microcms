"""Designed marketing pages. Content is based on the supplied Wellenetz pages."""

from business_services import (ADVISORY, BUSINESS, BUSINESS_LINKS, INSURANCE, KINQR,
                               MARKETING_LINKS, SUPPORT, service_cards)

def build_marketing_pages(page, section, sh, eyebrow, button, a, cases, casecard):
    def family(path):
        if path.startswith(BUSINESS):
            return BUSINESS, '事業開発', BUSINESS_LINKS
        return '/marketing/', 'マーケティング事業', MARKETING_LINKS

    def navigation(current):
        parent, label, links = family(current)
        return '<nav class="mk-nav wrap" aria-label="'+label+'の関連ページ">' + a(parent, label) + ''.join(
            f'<a href="{url}"' + (' aria-current="page"' if url == current else '') + f'>{name}</a>'
            for url, name in links) + '</nav>'

    def hero(path, no, en, name, title, desc, visual, theme=''):
        parent, category, _ = family(path)
        division = 'BUSINESS DEVELOPMENT' if parent == BUSINESS else 'MARKETING DIVISION'
        brand_logo = '<div class="mk-official-logo"><img src="/assets/kinqr-logo.png" alt="緊QR（DynQ）公式ロゴ" width="1022" height="584"></div>' if path == KINQR else ''
        return '<div class="mk-page '+theme+'"><div class="wrap"><nav class="breadcrumbs" aria-label="パンくず">'+a('/','HOME')+'<span>/</span>'+a('/services/', '事業内容')+'<span>/</span>'+(a(parent,category)+'<span>/</span>' if path!=parent else '')+'<span>'+name+'</span></nav></div><section class="mk-hero"><div class="wrap mk-hero-grid"><div class="mk-hero-copy">'+eyebrow(no+' / '+en)+'<p class="mk-service-name">'+name+'</p>'+brand_logo+'<h1>'+title+'</h1><p class="mk-lead">'+desc+'</p><div class="actions">'+button('/inquiry/general/','このサービスを相談する','orange')+a('#overview','サービスの内容を知る','mk-anchor')+'</div></div><div class="mk-hero-visual">'+visual+'</div></div><div class="wrap mk-hero-caption"><span>WELLENETZ / '+division+'</span><span>'+en+'</span></div></section>'+navigation(path)

    def finish(content):
        return content+'</div>'

    def related(current):
        parent, category, links = family(current)
        return section(sh('RELATED SERVICES', category+'の関連サービス')+
            '<div class="mk-related">'+''.join(a(url, name, 'mk-related-item') for url,name in links if url!=current)+
            a(parent, category+'の一覧へ', 'mk-related-item')+'</div>', 'soft')

    def steps(items):
        return '<ol class="mk-steps">'+''.join('<li><span class="mk-step-number">'+f'{i+1:02}'+'</span><div>'+('<span class="mk-owner">'+owner+'</span>' if owner else '')+'<h3>'+title+'</h3><p>'+desc+'</p></div></li>' for i,(title,desc,owner) in enumerate(items))+'</ol>'

    def tiles(items):
        return '<div class="mk-tiles">'+''.join('<article><span class="num">'+f'{i+1:02}'+'</span><h3>'+title+'</h3><p>'+desc+'</p></article>' for i,(title,desc) in enumerate(items))+'</div>'

    overview = section(sh('MARKETING SERVICES','実行支援と顧問の、2つの取り組み。')+
        service_cards(MARKETING_LINKS, [
            '生成AIと脳科学の視点を取り入れ、顧客が自ら知りたくなる情報と接点を設計。WEBやコンテンツの制作・改善まで支援します。',
            '自社で取り組む担当者と、顧客がどう知り、比べ、選ぶかを整理。施策の優先順位と改善を一緒に考えます。']), id='overview')
    page('/marketing/','マーケティング事業',overview,en='MARKETING',group='services',
         lead='企業が持つ価値を、顧客が自ら興味を持てる情報と体験に変えます。')
    advise = section(sh('MARKETING ADVISORY','自社で考え、実行できるように。')+
        tiles([('学ぶ','顧客が情報を探し、判断するまでの流れを、自社の事例に沿って整理します。'),
               ('マネる','参考になる事例から、自社の顧客や商品にも取り入れられる工夫を見つけます。'),
               ('惹き寄せる','発信するテーマや相談への導線を具体化し、顧客の反応を見ながら改善します。')])+
        button('/inquiry/general/','顧問について相談する','orange'))
    advisor_header = ('<div class="wrap"><nav class="breadcrumbs" aria-label="パンくず">'+
        a('/','HOME')+'<span>/</span>'+a('/services/','事業内容')+'<span>/</span>'+
        a('/marketing/','マーケティング事業')+'<span>/</span><span>非広告型マーケ顧問</span></nav></div>'+
        '<section class="page-hero"><div class="wrap">'+eyebrow('MARKETING ADVISORY')+
        '<h1>非広告型マーケ顧問</h1><p class="lead">学ぶ、マネる、惹き寄せる。自社のチームで進めるマーケティングを支えます。</p></div></section>')
    page(ADVISORY, '非広告型マーケ顧問', advisor_header+navigation(ADVISORY)+advise+related(ADVISORY), hero=False)

    # 01 — customer journey, practical service directory, and process.
    visual='<div class="mk-journey"><div class="mk-diagram-label">CUSTOMER JOURNEY</div><p>「選ばれる理由」を、<br>顧客の行動につなぐ。</p><ol>'+''.join('<li><span>'+f'{i+1:02}'+'</span><div><strong>'+t+'</strong><small>'+d+'</small></div></li>' for i,(t,d) in enumerate([('気づく','自分の課題と出会う'),('知りたくなる','価値と違いを理解する'),('相談したくなる','次の行動を、自分から')]))+'</ol><div class="mk-diagram-foot">VALUE → MESSAGE → ACTION</div></div>'
    content=hero(SUPPORT,'01','MARKETING SUPPORT','非広告型マーケティング','売り込むのではなく、<br><em>「知りたい」</em>をつくる。','企業の価値を見つけ、顧客に伝わる言葉へ。<br>必要な施策をつなぎ、顧客が自分から動き出す仕組みをつくります。',visual)
    content+=section('<div class="mk-section-intro"><div>'+eyebrow('VALUE BEFORE TACTICS')+'<h2>いきなり「集客」から、<br>始めない。</h2></div><p>アクセスや広告を増やす前に、まず「なぜ選ばれるのか」を明確に。顧客の理解と企業の価値を、マーケティングの土台にします。</p></div>'+tiles([('顧客を知る','誰に選ばれたいのか。その人は何に困り、どんな情報を求めているのか。'),('価値を見つける','強み、技術、実績、顧客との関係。まだ十分に伝わっていない価値を探します。'),('選ばれる理由をつくる','競合との違いを、顧客の言葉に。すべての施策の中心になるメッセージを設計します。')]),id='overview')
    content+=section('<div class="mk-section-intro"><div>'+eyebrow('NON-ADVERTISING MARKETING')+'<h2>納得が、<br>次の行動をつくる。</h2></div><div><p>顧客が「これは自分に必要かもしれない」と気づき、興味を持ち、調べ、相談したくなる。私たちはこの考え方を「非広告型マーケティング」と呼んでいます。</p><p>広告を使う場合も、ブランド・WEB・コンテンツと連動させ、顧客の自然な理解を支えます。</p></div></div><div class="mk-channel-band"><strong>ひとつの<br>選ばれる理由</strong><div>'+''.join('<span>'+t+'</span>' for t in ['WEBサイト','検索・SEO','オウンドメディア','動画','SNS','メール・LINE','広告','営業資料'])+'</div></div>','dark')
    serviceitems=[('WEB / SEO','ホームページ構築・運用','企業の理解と相談につながる営業拠点へ。','サイト構造、コンテンツ、SEO、導線を一体で設計。公開後の改善・運用まで支援します。'),('OWNED MEDIA','オウンドメディア構築・運用','専門知識を、顧客との継続的な接点へ。','検索される疑問や課題に答えるコンテンツを届け、記事を通じて理解と信頼を積み重ねます。'),('LANDING PAGE','LPマーケティング','「なぜ必要か」が伝わる構成に。','商品説明だけでなく、必要性と選ばれる理由を伝えるLPを企画・制作し、改善まで対応します。'),('WRITING','ライティング','商品の説明を、顧客にとっての価値へ。','WEB、記事、広告、営業資料まで、顧客との接点で使う言葉を設計します。'),('ADVERTISING','ネット広告運用','必要な顧客との出会いをつくる。','Google広告やSNS広告を、LP・WEBサイト・ブランドメッセージと連動させて運用します。'),('MAIL / LINE','メルマガ・LINEマーケティング','一度の接点を、続く関係へ。','メルマガやステップメール、LINEによる継続的な情報提供で、潜在顧客との関係を育てます。'),('MOVIE','動画マーケティング','技術や人物、ストーリーを映像で。','YouTube、ショート動画、AIを活用した動画など、目的に合わせたコンテンツを設計します。'),('RECRUITMENT','採用マーケティング','「ここで働く理由」を届ける。','企業文化、仕事の意味、社員のストーリーを伝え、まだ転職活動を始めていない層との接点もつくります。')]
    content+=section(sh('MARKETING SERVICES','必要な施策を、必要な組み合わせで。','<p>すべてを実施する必要はありません。<br>課題・顧客・商材・営業方法に合わせて選びます。</p>')+'<div class="mk-service-grid">'+''.join('<details class="mk-service-detail"><summary><span class="num">'+f'{i+1:02}'+'</span><span><small>'+en+'</small><strong>'+title+'</strong><span class="mk-service-summary">'+desc+'</span></span></summary><p>'+detail+'</p></details>' for i,(en,title,desc,detail) in enumerate(serviceitems))+'</div>','soft')
    content+=section(sh('HOW WE WORK','選ばれる構造を、実行へ。')+steps([('顧客を理解する','選ばれたい顧客、抱える課題、知りたい情報を整理します。',''),('自社の価値を整理する','強み・実績・技術・顧客評価から、選ばれる理由を抽出します。',''),('伝える内容と導線を設計する','知る、興味を持つ、理解する、比較する、相談する。その流れを設計します。',''),('必要な施策を実行する','WEB、コンテンツ、広告、動画、メールなどを組み合わせます。','')]))
    content+=section('<div class="mk-ai-panel"><div class="mk-ai-label">AI <span>×</span><br>MARKETING</div><div>'+eyebrow('HUMAN INSIGHT, AMPLIFIED')+'<h2>AIにも、企業の独自性を。</h2><p>顧客理解、競合分析、企画、制作、改善にAIを活用。その企業にしかない情報・経験・価値を起点に、マーケティングへ落とし込みます。</p></div></div>','soft')
    content+=section(sh('RELATED CASES','価値が届くと、事業が動く。',a('/case_study/','すべての事例','text-link'))+'<div class="grid3">'+''.join(casecard(c) for c in cases[:3])+'</div>')+related(SUPPORT)
    page(SUPPORT,'非広告型マーケティング',finish(content),hero=False,lead='ブランディングを起点に、WEB・コンテンツ・広告・動画をつなぐマーケティング支援。')

    # 02 — brand-first business design and a clear division of responsibilities.
    visual='<div class="mk-business-diagram"><div class="mk-diagram-label">BUSINESS DESIGN</div><div class="mk-business-inputs"><span>自社の強み</span><b>×</b><span>顧客の課題</span></div><div class="mk-business-core"><small>WELLENETZ</small><strong>選ばれる<br>事業コンセプト</strong><span>顧客価値 / 競争優位性 / ブランド</span></div><div class="mk-business-output"><span>専門会社と連携</span><strong>保険商品・制度設計、会社設立へ</strong></div></div>'
    content=hero(INSURANCE,'03','BUSINESS DEVELOPMENT','少額短期保険会社設立支援',
        '貴社グループに、<br><em>少額短期保険会社</em>を。',
        '保険代理店が担うのは、保険契約の締結の代理や媒介です。'
        '少額短期保険業の登録を受けた子会社なら、本業で見えてきたお客様のリスクに合わせて保険を設計し、自ら引き受けることができます。'
        '<br><small>登録されている少額短期保険会社は全国122社（2026年10月20日時点）。'
        '<a href="https://www.fsa.go.jp/menkyo/menkyoj/shougaku.html" style="text-decoration:underline">出典：金融庁「少額短期保険業者登録一覧」</a></small>',
        visual,'mk-business')
    content+=section('<div class="mk-section-intro"><div>'+eyebrow('BRAND FIRST')+'<h2>貴社の保険が、<br>選ばれる理由をつくる。</h2></div><p>お客様が困ったとき、どんな補償があれば役に立てるか。ベレネッツは、貴社が本業で築いた顧客との関係や業界の知見をもとに、誰のための保険か、なぜ貴社が手がけるのかを明確にします。その構想を、設立支援の専門会社とともに具体化します。</p></div><div class="mk-priority"><div><span>01 / DISCOVER</span><h3>顧客と自社を知る</h3><p>顧客インサイト、強み、業界の課題を整理。</p></div><div><span>02 / DEFINE</span><h3>選ばれる理由をつくる</h3><p>価値提案、差別化、事業コンセプトを設計。</p></div><div><span>03 / DEVELOP</span><h3>事業を具体化する</h3><p>ブランドを軸に、保険商品・制度・会社設立へ。</p></div></div>',id='overview')
    content+=section(sh('BUSINESS OPPORTUNITIES','本業の強みを、次の可能性へ。')+tiles([('顧客との関係を深く','保険を通じて、商品やサービスの提供後も続く顧客接点を考えます。'),('新しい事業の柱に','既存の顧客基盤や業界知識を活かした、収益モデルを検討します。'),('提供する価値を広げる','商品・サービスと補償を組み合わせ、本業の競争力につなげます。'),('競合との差をつくる','価格やスペックだけではない、自社が選ばれる理由を設計します。')]),'soft')
    content+=section(sh('TWO EXPERTISES','2つの専門性で、構想から設立へ。')+'<div class="mk-partners"><article class="mk-partner"><span class="mk-partner-role">事業・ブランド設計</span><div class="mk-partner-name">WELLENETZ</div><h3>なぜ選ばれるかを、つくる。</h3><p>株式会社ベレネッツ</p><ul>'+''.join('<li>'+t+'</li>' for t in ['経営意図・事業目的の整理','顧客インサイト・ペルソナ設計','顧客課題・価値提案の明確化','競争優位性・差別化','事業コンセプト・ブランド設計'])+'</ul></article><article class="mk-partner"><span class="mk-partner-role">保険会社設立の専門支援</span><div class="mk-partner-name">REIMAGINE<br>CONSULTING</div><h3>どう成立させるかを、つくる。</h3><p>リイマジンコンサルティング株式会社</p><ul>'+''.join('<li>'+t+'</li>' for t in ['保険商品デザイン・制度設計','概算収支設計・事業方法書','約款・数理関連書類','登録申請・当局への相談対応','保険業務システム・運営体制'])+'</ul></article></div>')
    content+=section(sh('PROJECT ROADMAP','事業の種から、参入まで。')+steps([('事業の種を探す','商品、サービス、顧客、技術、業界知識から、保険事業の可能性を探ります。','ベレネッツ'),('顧客の課題を見つける','誰が何に困り、既存の商品や保険でなぜ解決されていないのかを整理します。','ベレネッツ'),('選ばれる理由をつくる','誰に、何を、なぜ自社が提供するのか。コンセプトとブランドを設計します。','ベレネッツ'),('保険商品・制度へ落とし込む','事業構想を、実際に成立する保険商品・制度として具体化します。','リイマジンコンサルティング'),('会社設立・登録を進める','必要書類、登録申請、当局対応、システム、運営体制を整備します。','リイマジンコンサルティング')]),'soft')
    content+=section('<div class="split"><div>'+eyebrow('IS THIS FOR YOU?')+'<h2>「保険事業の種」は、<br>すでにあるかもしれません。</h2><p>具体的な保険商品が決まっていなくても、<br>可能性を考える段階からご相談いただけます。</p></div><ul class="mk-check-list">'+''.join('<li>'+t+'</li>' for t in ['多くの顧客・会員・取引先を持っている','独自の商品やサービスがある','業界特有の課題をよく知っている','新しい事業の柱を探している','価格以外の差別化をつくりたい'])+'</ul></div>','dark')+related(INSURANCE)
    page(INSURANCE,'少額短期保険会社設立支援',finish(content),hero=False,lead='事業コンセプト・顧客価値・ブランドを設計し、専門会社と連携して少額短期保険事業への参入を支援します。')

    # 03 — proposal-based visual product explanation.
    from kinqr_page import kinqr_content
    content = kinqr_content(hero, section, sh, eyebrow, button, steps, tiles, related)
    page(KINQR,'緊急時情報管理サービス「緊QR」',finish(content),hero=False,lead='平時は施設案内、緊急時は避難情報へ。設置したQRコードを貼り替えず、届ける情報を切り替える緊QR。')
