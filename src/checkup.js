(()=>{
'use strict';
const root=document.getElementById('brand-check');
const el=id=>root.querySelector('#bc-'+id);
const themes=['選ばれる理由','社内の共通認識','新規顧客との接点','商談と社内決裁','継続取引と改善'];
// Each prompt is paired with a concrete action the respondent can take.
const qs=[
['お客様が他社ではなく御社に発注した決め手を、説明できますか？','直近の受注3件で、担当者から実際に聞いた言葉を思い出してください。','受注を決めたお客様に「ほかの候補と迷った点と、最後の決め手は何でしたか」と聞き、答えをそのまま記録します。'],
['御社の強みを、お客様の仕事がどう変わるかまで含めて伝えていますか？','例えば「高い技術力」を「試作前に不具合を見つけ、作り直しを減らせる」と説明できるかどうかです。','営業資料の「高品質」「柔軟な対応」を一つ選び、お客様の手間や不安がどう減るのか、実際の案件を使って一文にします。'],
['経営者、営業、現場が、同じお客様に同じ強みを伝えられますか？','それぞれが会社を紹介したときに、核となる説明が一致するかを振り返ってください。','経営・営業・現場の3人に、同じ取引先が御社を選ぶ理由を別々に書いてもらい、共通点と食い違いを確認します。'],
['新しく入った社員でも、お客様に役立った事例を紹介できますか？','特定の営業担当者の経験だけに頼らず、誰でも参照できる資料があるかを考えてください。','最近の案件を「相談前の困りごと・御社の工夫・お客様の変化」の3行でまとめ、社内で共有します。'],
['社名を知らない見込み客も、困りごとから御社のサイトにたどり着けますか？','サービス名以外の検索語や、新しいお客様から聞いた認知経路を手がかりにしてください。','新規のお客様に、相談先を探したときの言葉を聞きます。その言葉を見出しにして、よくある質問への回答を1本作ります。'],
['初めてサイトを訪れた人が、自社に近い事例から相談に進めますか？','同じ業界や課題の事例と、その内容に合った相談窓口が見つかるかを確認してください。','主力顧客に近い事例を1件選び、事例の末尾に「同じ課題を相談する」と明記した窓口を置きます。'],
['相見積もりのとき、価格以外で比較できる根拠を示せますか？','納期遅延を防ぐ工程や、導入後の負担が軽くなる理由などを資料で示せるかどうかです。','直近の相見積もりを1件取り上げ、初期費用のほかに、導入の手間や運用負担を比較できる資料を作ります。'],
['商談相手が上司に「なぜ御社に頼むのか」を説明できる資料を渡していますか？','御社の営業担当者が出席しない、取引先の社内会議を思い浮かべてください。','提案書の冒頭に「現状の課題・御社を選ぶ根拠・導入後の効果」を1枚にまとめ、稟議に使えるか担当者に聞いてみます。'],
['納品後、お客様と成果を振り返る機会を設けていますか？','次の発注や他部署への紹介につながるよう、導入後の変化を共有できているかを考えてください。','継続取引先を1社選び、導入後に楽になった作業と、まだ困っていることを聞き、次の打ち合わせで共有します。'],
['伝え方を変えた後、商談や受注への影響を確認していますか？','問い合わせの質、商談化率、値引き率、再発注率などで振り返っているかどうかです。','経営課題に関係する指標を1つ選び、変更前の数値と次に確認する日を決めます。案件規模などの違いも併せて記録します。']
];
const labels=['できている','一部できている','できていない','わからない'];
const answers=Array(qs.length).fill(null);
let current=0,editing=false,original=null;
const make=(tag,text)=>{const n=document.createElement(tag);n.textContent=text;return n};
const num=i=>String(i+1).padStart(2,'0');
const focus=n=>{n.focus({preventScroll:true});if(n.getBoundingClientRect().top<100||n.getBoundingClientRect().top>innerHeight*.55)n.scrollIntoView({block:'center'})};
function mode(result){
 ['quiz','intro','note'].forEach(id=>el(id).hidden=result);
 el('result').hidden=!result;
}
function show(first=false){
 mode(false);
 const group=Math.floor(current/2);
 el('count').textContent='Q'+num(current)+' / 10';
 el('topic').textContent=themes[group];
 el('list').replaceChildren(...themes.map((name,i)=>{
  const li=make('li',name);
  li.prepend(make('span',num(i)));
  if(i===group)li.setAttribute('aria-current','step');
  else if(answers.slice(i*2,i*2+2).every(a=>a!==null))li.append('　✓');
  return li;
 }));
 el('progress').replaceChildren(...answers.map((a,i)=>{const n=make('i','');n.className=i===current?'now':a!==null?'done':'';return n}));
 el('question').textContent=qs[current][0];
 el('hint').textContent=qs[current][1];
 el('choices').replaceChildren(...labels.map((label,i)=>{
  const l=make('label',label),radio=document.createElement('input');
  radio.type='radio';radio.name='self-check';radio.value=i;radio.checked=answers[current]===i;
  radio.onchange=()=>{answers[current]=i;el('next').disabled=false};
  l.prepend(radio);return l;
 }));
 el('next').disabled=answers[current]===null;
 el('next').textContent=editing||current===9?'診断結果を見る　→':'次の質問へ　→';
 el('back').disabled=!current&&!editing;
 el('back').textContent=editing?'←　変更を取り消す':'←　前の質問';
 if(!first)focus(el('question'));
}
function result(){
 if(answers.includes(null))return;
 mode(true);editing=false;
 const rows=themes.map((name,i)=>{
  const pair=answers.slice(i*2,i*2+2);
  return {i,name,score:pair.includes(3)?null:4-pair[0]-pair[1]};
 });
 const ranked=rows.filter(x=>x.score!==null).sort((a,b)=>a.score-b.score);
 const gaps=ranked.filter(x=>x.score<4),unknown=rows.filter(x=>x.score===null);
 const weak=ranked.filter(x=>x.score<=2);
 const first=gaps[0];
 const title=weak.length?'ブランディングの見直しを優先しましょう':unknown.length?'必要度を判断する前に、社内で確認しましょう':first?'部分的な見直しがおすすめです':'今の取り組みを継続しましょう';
 el('verdict').textContent=title;
 let summary=first?'まずは「'+first.name+'」から。'+(gaps[1]?.score===first.score?'同点の項目のうち、取り組みの土台になる順にご提案します。':''):'';
 if(unknown.length)summary+='「わからない」がある'+unknown.length+'項目は、担当者と一緒に確認しましょう。';
 el('summary').textContent=summary||'5項目すべてで取り組みができています。お客様から見た評価と一致しているかを確かめてみましょう。';
 el('scores').replaceChildren(...rows.map(({name,score})=>{
  const row=make('div',''),bar=make('span',''),fill=make('i','');
  fill.style.width=(score??0)*25+'%';bar.append(fill);
  row.append(make('b',name),bar,make('strong',score===null?'要確認':score+' / 4'));
  return row;
 }));
 el('plan-title').textContent='今週、取り組むこと';
 const actions=gaps.slice(0,2).map(({i,name})=>{
  const q=2*i+Number(answers[2*i+1]>answers[2*i]);
  return [name,qs[q][2]];
 });
 if(unknown.length){
  const n=answers.indexOf(3);
  actions.push(['確認したいこと', '「'+qs[n][0]+'」を社内の担当者に聞き、直近の具体例があるか確認してください。']);
 }
 if(!actions.length)actions.push(['お客様の声で確かめる','最近の受注先と失注先を1社ずつ選び、それぞれの決め手を比較しましょう。次の提案で残す説明と変える説明を1つずつ決めます。']);
 el('plan').replaceChildren(...actions.map(([title,body])=>{const d=make('article','');d.append(make('h4',title),make('p',body));return d}));
 el('review').querySelector('div').replaceChildren(...qs.map(([q],i)=>{
   const btn=make('button','Q'+num(i)+'　'+q);
   btn.append(make('span',labels[answers[i]]+'　変更 →'));btn.onclick=()=>{current=i;original=answers[i];editing=true;show()};return btn;
 }));
 focus(el('verdict'));
}
el('next').onclick=()=>{if(answers[current]===null)return;if(editing||current===9)return result();current++;show()};
el('back').onclick=()=>{if(editing){answers[current]=original;return result()}if(current>0){current--;show()}};
el('reset').onclick=()=>{answers.fill(null);el('review').open=false;current=0;show()};
el('print').onclick=()=>window.print();
show(true);
})();
