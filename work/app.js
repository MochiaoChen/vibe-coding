const $=s=>document.querySelector(s), all=s=>Array.from(document.querySelectorAll(s)), {pages,labs,quiz,chapters,groups,rel}=data,main=$('#main'),pad=n=>String(n).padStart(2,'0')
const arr='<svg width="19" height="19" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h16m-6-6 6 6-6 6"/></svg>',out=arr.replace('<svg','<svg style="transform:rotate(-45deg)"')
const store=(k,v)=>{try{if(v===undefined)return JSON.parse(localStorage.getItem('vibe.'+k));localStorage.setItem('vibe.'+k,JSON.stringify(v))}catch(e){return null}}
let done=new Set(store('done')||[]),last=store('last'),opts=store('opts')||{size:18,serif:false,focus:false},read=null,sections=[],chapter=-1
const end=pages.length-1
const label=n=>n===0?'导读':n===end?'附录':'第 '+pad(n)+' 章'
function prefs(){
 document.body.classList.toggle('serif',opts.serif);document.body.classList.toggle('focus',opts.focus)
 document.documentElement.style.setProperty('--font',opts.size+'px')
 $('#size').textContent=opts.size;$('#serif').textContent=opts.serif?'宋体':'黑体';$('#focusBtn').textContent=opts.focus?'已开启':'已关闭';store('opts',opts)
}
$('#reader').onclick=()=>$('#prefs').showModal()
$('#minus').onclick=()=>{opts.size=Math.max(16,opts.size-1);prefs()}
$('#plus').onclick=()=>{opts.size=Math.min(23,opts.size+1);prefs()}
$('#serif').onclick=()=>{opts.serif=!opts.serif;prefs()}
$('#focusBtn').onclick=()=>{opts.focus=!opts.focus;prefs()}
$('#reset').onclick=()=>{if(confirm('清除当前浏览器中保存的阅读进度？')){done.clear();store('done',[]);store('last',null);last=null;$('#prefs').close();location.hash='home';render()}}
prefs()
const posters=['#e2f4ed','#ebeffe','#062544','#f6eadb','#e9e5fb','#f7ede6','#deeeee','#e2f0e5','#e6edfc','#f4eaea','#f6eedc','#e6edf9','#fcf0dc','#edeafb','#e1f2ec','#edf3fc','#e1f1ec']
function poster(i){
 let p='', rep=(n,f)=>Array.from({length:n},(_,k)=>f(k)).join('')
 if(i===0)p=rep(6,j=>'<g transform="translate('+(26+j*13)+' '+(61-j*7)+') skewY(12)"><rect width="110" height="54" rx="7" stroke="#027761" fill="'+(j===5?'#095f50':'#e8fff2')+'"/><path d="M14 17H87 M14 27H60 M14 37H74" stroke="#62cca8" stroke-width="3"/></g>')
 if(i===1)p='<path d="M30 107H190M30 73H190M30 39H190" stroke="#c0cbee" stroke-dasharray="3 3"/>'+rep(6,j=>'<rect x="'+(38+25*j)+'" y="'+[59,41,71,97,32,48][j]+'" width="16" height="'+[48,66,36,10,75,59][j]+'" rx="5" fill="'+(j==3?'#e08b50':'#557ada')+'"/>')+'<path d="M26 56H193" stroke="#1d306c" stroke-width="2.5"/>'
 if(i===2)p='<circle cx="145" cy="47" r="24" fill="#ffe3ac"/><path fill="#18516d" d="M0 72 40 48 76 70 118 56 177 74 220 46V150H0Z"/><path d="M0 75H220V150H0" fill="#0b3753"/>'+rep(9,j=>'<path d="M'+(118+8*Math.cos(j*3))+' '+(79+j*5)+'h'+(50-j*4)+'" stroke="#f4c779" stroke-width="1.5"/>')+'<path d="M45 83h46l-9 10H55Z" fill="#e9fffc"/><path d="M56 83V70H75V83M63 70V58" stroke="#fff" stroke-width="2" fill="#53bcba"/><circle cx="63" cy="58" r="3" fill="#ffe393"/>'
 if(i===3)p=rep(3,j=>'<path d="M61 '+(37+j*35)+'C113 '+(37+j*35)+' 103 '+(37+[1,0,2][j]*35)+' 155 '+(37+[1,0,2][j]*35)+'" stroke="'+['#b46331','#286350','#8d6430'][j]+'" fill="none" stroke-width="2.3"/><circle cx="55" cy="'+(37+j*35)+'" r="12" fill="'+['#c7733d','#286350','#d3a852'][j]+'"/><rect x="146" y="'+(25+[1,0,2][j]*35)+'" width="32" height="24" rx="7" fill="#fff" stroke="#805734"/>')
 if(i===4)p=rep(22,j=>'<path d="M23 '+(48+2.5*j)+'C90 '+(-55+7*j)+' 116 '+(215-9*j)+' 197 '+(64+j*1.4)+'" stroke="hsl('+(235+j*2)+' 65% 55%)" fill="none" stroke-width="1.5"/>')
 if(i===5)p='<rect x="53" y="26" width="114" height="98" rx="12" fill="#fff"/><path d="M53 52V38Q53 26 65 26H155Q167 26 167 38V52Z" fill="#b74d38"/><path d="M78 20V36M142 20V36" stroke="#432825" stroke-linecap="round" stroke-width="6"/>'+rep(15,j=>'<circle cx="'+(74+j%5*18)+'" cy="'+(67+Math.floor(j/5)*21)+'" r="'+([2,7,10,14].includes(j)?7:2.8)+'" fill="'+([2,7,10,14].includes(j)?'#df7251':'#c4aaa0')+'"/>')
 if(i===6)p='<g fill="none" stroke-width="7" stroke-linecap="round"><circle cx="110" cy="73" r="46" stroke="#fff"/><path d="M110 27A46 46 0 1 1 65 83" stroke="#087568"/><path d="M110 44V73L134 83" stroke="#18443f"/><circle cx="110" cy="73" r="4" fill="#183a34" stroke="#183a34"/></g>'
 if(i===7)p=rep(24,j=>'<circle cx="'+(48+j%6*25)+'" cy="'+(37+Math.floor(j/6)*24)+'" r="9" fill="'+(j<6?'#137360':j<8?'#d67030':j<12?'#dea064':'#fff')+'"/>')
 if(i===8)p='<path d="M30 73H62Q78 73 78 57V49Q78 34 96 34H125Q142 34 142 49V95Q142 112 125 112H97Q78 112 78 95V89Q78 73 94 73H190" fill="none" stroke="#5477c7" stroke-width="4"/>'+rep(4,j=>'<circle cx="'+[34,110,110,186][j]+'" cy="'+[73,34,112,73][j]+'" r="10" fill="'+(j===2?'#cf633f':'#21468a')+'" stroke="white" stroke-width="3"/>')
 if(i===9)p='<path d="M25 72H195" stroke="#b3a7a7" stroke-dasharray="3 3"/><path d="M30 72V27L185 113V72Z" fill="#e6a6a0"/><path d="M30 72V27L111 72Z" fill="#68aa95"/><path d="M30 27L185 113" stroke="#412626" stroke-width="2"/><circle cx="111" cy="72" r="6" fill="#fff" stroke="#412626" stroke-width="2"/>'
 if(i===10)p='<g fill="#fff" stroke="#b38b46" stroke-width="1.4"><rect x="34" y="22" width="87" height="90" rx="9"/><rect x="88" y="35" width="96" height="90" rx="9"/></g><path stroke="#e5c481" stroke-width="3" stroke-linecap="round" d="M50 39h23 M50 54h23 M50 69h23 M50 84h23 M106 56h59 M106 71h31 M106 86h59 M106 101h31"/><circle cx="166" cy="101" r="22" fill="#1b785e"/><path d="m156 101 7 7 13-15" fill="none" stroke="white" stroke-width="3"/>'
 if(i===11)p='<rect x="29" y="23" width="126" height="96" rx="8" fill="white" stroke="#819bd0"/><rect x="43" y="39" width="64" height="12" rx="3" fill="#2852ad"/><path d="M43 65h96 M43 78h64 M43 91h81" stroke="#a6c3ed" stroke-width="5"/><rect x="130" y="36" width="61" height="94" rx="10" fill="#214b98"/><path d="M142 56h37 M142 66h23 M142 77h33 M142 89h31" stroke="white" stroke-width="3"/><rect x="142" y="102" width="35" height="12" rx="4" fill="#74d6be"/>'
 if(i===12)p='<rect x="35" y="22" width="150" height="102" rx="8" stroke="#bc9151" fill="white"/><path d="M36 86H184V114Q184 123 175 123H46Q36 123 36 113Z" fill="#ffcd79"/><path d="M73 23V124M127 23V124M35 46H185M35 66H185M35 86H185M35 104H185" stroke="#bc9151" fill="none"/><circle cx="101" cy="104" r="22" stroke="#894e2e" stroke-width="4" fill="none"/><path d="M118 119L135 134" stroke="#894e2e" stroke-width="6" stroke-linecap="round"/>'
 if(i===13)p=rep(48,j=>'<circle cx="'+(33+(j%12)*14)+'" cy="'+(46+Math.floor(j/12)*18)+'" r="5.5" fill="'+([3,4,17,20,24,42,45,27,35].includes(j)?'#e99153':'#6455b0')+'"/>')
 if(i===14)p='<rect x="42" y="22" width="136" height="102" rx="12" fill="white"/><path d="M60 45H118 M60 60H155" stroke="#96b7a9" stroke-width="6" stroke-linecap="round"/><path d="M59 99L88 81L109 92L149 73" stroke="#006257" stroke-width="4" fill="none"/><circle cx="158" cy="104" r="23" fill="#087963"/><path d="M146 104l8 8 17-18" stroke="white" stroke-width="4" fill="none"/>'
 if(i===16)p='<rect x="24" y="25" width="172" height="100" rx="9" fill="#fefefe"/><path d="M24 51V34Q24 25 33 25H187Q196 25 196 34V51Z" fill="#72ac9c"/><path d="M36 51V40Q36 34 42 34H97Q103 34 103 40V51" fill="white"/><path d="M116 40h10m-5-5v10" stroke="white" stroke-width="2"/><rect x="39" y="58" width="141" height="12" rx="6" fill="#e3efed"/><path d="M51 88l-7 7 7 7M45 95h18" stroke="#358774" fill="none" stroke-width="3"/><rect x="78" y="84" width="101" height="22" rx="5" fill="#126653"/><path d="M149 107V82l20 17-9 1 5 10-6 3-5-11Z" fill="#efaf62" stroke="#fff" stroke-width="1.5"/>'
 if(i===15)p='<path d="M38 41Q38 32 47 32H85L98 43H172Q181 43 181 52V105H38Z" fill="#436daa"/><rect x="65" y="27" width="90" height="90" rx="6" fill="#fff" stroke="#7295c9"/><path d="M79 43H125M79 55H141" stroke="#8ea7c9" stroke-width="4" stroke-linecap="round"/><path d="M31 65H188L181 113Q180 119 173 119H46Q39 119 38 113Z" fill="#81a5dc"/><path d="M98 91L108 101L127 82" fill="none" stroke="white" stroke-linecap="round" stroke-linejoin="round" stroke-width="5"/>'
 return '<div class="poster" style="background:'+posters[i]+'"><svg aria-hidden="true" viewBox="0 0 220 146">'+p+'</svg></div>'
}
function drawArt(){
 const c=$('canvas'),ctx=c.getContext('2d');let current=.35,target=.35,raf
 function draw(){
 if(!c.isConnected)return
 const w=c.width,h=c.height,scale=Math.min(w/600,h/450)
 ctx.setTransform(scale,0,0,scale,w/2,h/2)
 ctx.clearRect(-700,-450,1400,900)
 ctx.save();ctx.scale(1,.12);const shadow=ctx.createRadialGradient(0,1390,3,0,1390,210);shadow.addColorStop(0,'#1044371a');shadow.addColorStop(1,'#0b584700');ctx.fillStyle=shadow;ctx.fillRect(-260,1120,520,540);ctx.restore()
 ctx.lineJoin='round'
 for(let j=0;j<=100;j++){
 let t=j/100,a=(t-.5)*3.4+current, x=(t-.5)*333,y=41*Math.cos(t*5.4+current*.8),z=Math.sin(a),co=Math.cos(a)
 let corners=[[-102,-119],[102,-119],[102,119],[-102,119]].map(([p,q])=>{
 let d=co*p-z*q,H=co*q+z*p
 return [x+d*.57-H*.10, y-H*.84-d*.21]
 })
 ctx.beginPath()
 for(let i=0;i<4;i++){
 let b=corners[i],a=corners[(i+3)%4],u=corners[(i+1)%4],pos=(v)=>v.map((m,k)=>b[k]*.85+.15*m)
 ctx[i?'lineTo':'moveTo'](...pos(a));ctx.quadraticCurveTo(...b,...pos(u))
 }
 ctx.closePath()
 const g=ctx.createLinearGradient(...corners[0],...corners[2])
 const hue=210-78*t
 g.addColorStop(0,'hsla('+hue+',82%,60%,.13)');g.addColorStop(.48,'hsla('+(hue-15)+',86%,54%,.035)');g.addColorStop(1,'hsla('+(hue-12)+',75%,36%,.10)')
 ctx.fillStyle=g;ctx.fill();ctx.strokeStyle='hsla('+hue+',80%,'+(28+13*(1-t))+'%,.72)';ctx.lineWidth=1.05;ctx.stroke()
 }
 }
 function tick(){current+=(target-current)*.12;draw();raf=Math.abs(target-current)>.002?requestAnimationFrame(tick):0}
 function aim(n){target=n;if(!raf)raf=requestAnimationFrame(tick)}
 function resize(){c.width=c.offsetWidth*2;c.height=c.offsetHeight*2;draw()}
 resize();window.onresize=resize
 if(!matchMedia('(prefers-reduced-motion:reduce)').matches){
 c.onpointermove=e=>aim(.35+1.1*((e.clientX-c.getBoundingClientRect().left)/c.offsetWidth-.5))
 c.onpointerleave=()=>aim(.35)
 }
}
const labHref=i=>labs[i][0]+'.html'
function labCard(i){let l=labs[i];return '<a class="labcall" target="_blank" rel="noopener" href="'+labHref(i)+'">'+poster(i)+'<div><small>动手实验 · '+l[4]+'</small><b>'+l[1]+'</b><small>'+l[2]+'</small></div>'+out+'</a>'}
function row(n){return '<a class="row '+(done.has(n)?'done':'')+'" href="#'+n+'"><span class=num>'+(done.has(n)?'✓ ':pad(n))+'</span>'+chapters[n]+arr+'</a>'}
const paths=[
 ['第一次做','从群通知到一份能用的日历','拿到三条通知，核出四场排练，试着把时间改对。',[1,4,17,18,20,21]],
 ['已经会做','接手一个旧项目','把使用中的麻烦变成可复现的题，再给程序加功能。',[7,9,10,19,22,25,11]],
 ['想做评测','查清一次改进有没有用','比较两版提示词，重算一张成绩单，查清一条漏报。',[23,26,27,28,29,30,31,32]],
 ['在做产品','做出发布决定','从一张印错的菜单出发，算等待、成本和留存，再演练退出。',[33,34,35,36,37,38]],
 ['xQc 与 pstack','把「手感不好」说清楚','回看 17 条建议，试玩一趟《末班船》，把判断变成可验证的改动。',[39,7,8,14,9,10,11,40,12]],
 ['设计与工程','从一页规格，到一份能检查的改动','请 AI 采访你，试排一张卡片，学会看版本差异、查重复办理。',[6,41,42,18,19,43,44]],
 ['只有手机','把一周训练表留到下周','改一格，重开副本。再试着交一张临时变更过的签到表。',[1,4,5,49]],
 ['工具手册','两份材料，选一个助手','先读第 45 章。用 WorkBuddy 写一次小结，或让 Codex 做一个下周还能用的工具。',[45,46,47]],
 ['模型原理','一个「拍」字，怎样改变答案','把两份馆规交给模型，试试调整温度，最后设计一道能看出误读的题。',[2,48,24,30]]
]
function pathPanel(i){
 const [k,title,sub,ns]=paths[i]
 $('#pathTabs').innerHTML=paths.map(([x],j)=>'<button data-path="'+j+'" aria-pressed="'+(i===j)+'">'+x+'</button>').join('')
 $('#route').innerHTML='<div><h3>'+title+'</h3><p>'+sub+'</p></div><div class=steps>'+ns.map(n=>i===6&&n===4?'<a href="#4.2"><span>4.2</span>领表、另存、重开</a>':'<a href="#'+n+'"><span>'+ (done.has(n)?'✓':pad(n))+'</span>'+chapters[n]+'</a>').join('')+'</div>'
}
function home(){
 let resume=last&&last.n>0&&last.n<end&&!done.has(last.n)
 main.innerHTML='<div class=wrap><section class=hero><div><div class=eyebrow>INTERACTIVE GUIDE　/　互动学习指南</div><h1>零基础<br><span>Vibe Coding 指南</span></h1><p>用 AI 做出第一件作品，再亲手试出它的局限。<br>'+(end-1)+' 章，'+labs.length+' 个互动实验，从第一次对话到产品上线。</p><div class=cta><a class=action href="#'+(resume?last.href:1)+'">'+(resume?'续读第 '+last.n+' 章':'从第一章开始')+arr+'</a><a class=inline href="#paths">挑一条学习路线 '+out+'</a></div><div class=starter><a href="#0">电脑使用 101 '+arr+'</a><a href="#B.1">浏览器使用 101 '+arr+'</a><a href="#4.2">手机练习 '+arr+'</a></div></div><div class=heroArt><canvas aria-label="一百零一张渐变色的纸沿曲线展开"></canvas></div></section>'+
 '<section id="paths" class=shelf><div class="sectionTitle lineHead"><h2>从哪里开始</h2><div class=tabs id=pathTabs></div></div><div id=route></div></section>'+
 '<section id="labs" class="shelf"><div class=sectionTitle><h2>互动实验</h2><span>无需注册，打开就能试</span></div><div class=tiles>'+[16,15,1,6,4,12,13,14,5,10,11,2,0,3,7,8,9].map(i=>'<div class=tile><a target=_blank rel=noopener href="'+labHref(i)+'">'+poster(i)+'<h3>'+labs[i][1]+out+'</h3><p>'+labs[i][2]+'</p></a><a class=backref href="#'+labs[i][3]+'">读第 '+labs[i][3]+' 节 →</a></div>').join('')+'</div></section>'+
 '<section class=shelf id=map><div class=sectionTitle><h2>学习地图</h2><div class=maphead><span>已读 '+done.size+' / '+(end-1)+'</span><div class=bar><i style="width:'+done.size/(end-1)*100+'%"></i></div></div></div><div class=map>'+groups.map(([name,s,e],i)=>'<section class=unit><h3>'+name+'</h3>'+Array.from({length:e-s+1},(_,j)=>row(s+j)).join('')+'</section>').join('')+'<section class=unit><h3>查阅与下载</h3>'+row(0)+row(end)+'<a class=row href="practice.zip" download><span class=num>↓</span>实战练习资料包</a></section></div></section></div>'
 pathPanel(store('route')||0)
 $('#pathTabs').onclick=e=>{if(e.target.dataset.path!==undefined){let i=+e.target.dataset.path;store('route',i);pathPanel(i);$('#pathTabs button[aria-pressed=true]').focus({preventScroll:true})}}
 drawArt()
}
function decisionCards(){
 const title=document.getElementById('s40.8'),table=title?.nextElementSibling?.nextElementSibling
 if(!table?.classList.contains('table'))return
 const cards=Array.from(table.querySelectorAll('tbody tr'),tr=>Array.from(tr.cells))
 if(!cards.length)return
 const el=document.createElement('section')
 el.className='practiceCards'
 el.innerHTML='<div class="cardBar"><b class="eyebrow"></b><button type="button" id="shuffle">换个场景 ↻</button></div><div class="cardQuestion" aria-live="polite"></div><div class="cardSolution" hidden></div><div class="cardBar"><button id="previousCase">← 上一题</button><button id="reveal" aria-expanded="false">看一种答法</button><button id="nextCase">下一题 →</button></div>'
 table.before(el)
 const catalog=document.createElement('details')
 catalog.className='cardList'
 catalog.innerHTML='<summary>按问题查阅全部 '+cards.length+' 题</summary>'
 table.before(catalog);catalog.append(table)
 let i=0
 const answer=el.querySelector('.cardSolution'),flip=el.querySelector('#reveal')
 const reveal=open=>{
  flip.setAttribute('aria-expanded',open)
  flip.textContent=open?'合上答案':'看一种答法';answer.hidden=!open
 }
 function update(next){
  i=(next+cards.length)%cards.length
  el.querySelector('b').textContent='临场练习　'+pad(i+1)+' / '+cards.length
  el.querySelector('.cardQuestion').textContent=cards[i][0].textContent
  answer.innerHTML='<p>'+cards[i][1].innerHTML+'</p><small>'+cards[i][2].innerHTML+'</small>'
  reveal(false)
 }
 el.querySelector('#previousCase').onclick=()=>update(i-1)
 el.querySelector('#nextCase').onclick=()=>update(i+1)
 el.querySelector('#shuffle').onclick=()=>update(i+1+Math.floor(Math.random()*(cards.length-1)))
 flip.onclick=()=>reveal(answer.hidden)
 update(0)
}

function enableCopy(){
 for(const b of all('button[data-word]'))b.onclick=async()=>{const word=b.dataset.word;try{await navigator.clipboard.writeText(word);b.querySelector('span').textContent='已复制';setTimeout(()=>b.querySelector('span').textContent='复制',1600)}catch{window.prompt('选中并复制',word)}}
 for(const node of all('.content pre, .content blockquote p')){
  const pre=node.tagName==='PRE',speaker=node.querySelector('strong')?.textContent
  if(!pre&&!['我','教练','使用者','产品经理','店主','开发者'].includes(speaker))continue
  const text=pre?node.innerText:node.innerText.slice(speaker.length).trim()
  if(!text)continue
  const b=document.createElement('button');b.className='copytext';b.textContent=pre?'复制内容':'复制这句'
  b.onclick=async()=>{try{await navigator.clipboard.writeText(text);b.textContent='已复制';setTimeout(()=>b.textContent=pre?'复制内容':'复制这句',1400)}catch{window.prompt('复制内容',text)}}
  if(pre)node.after(b);else node.append(b)
 }
}
function side(n){return '<aside class=left aria-label="章节目录"><a href="#map">←　学习地图</a><a href="#0">电脑使用 101 与导读</a><a href="#B.1">浏览器使用 101</a>'+groups.map(([name,s,e])=>'<div class=sideTitle>'+name+'</div>'+Array.from({length:e-s+1},(_,j)=>'<a '+(s+j===n?'class=active aria-current=page':'')+' href="#'+(s+j)+'"><span class=digit>'+(done.has(s+j)?'✓':pad(s+j))+'</span>'+chapters[s+j]+'</a>').join('')).join('')+'<a href="#'+end+'">术语与参考资料</a></aside>'}
function readPage(n){
 const browser=n===0&&location.hash.startsWith('#B.')
 const ss=n?pages[n].sections:pages[0].sections.filter(s=>s.id.startsWith('B.')===browser)
 const p=n?pages[n]:{title:browser?'浏览器使用 101':pages[0].title,len:ss.reduce((total,s)=>total+((s.title+s.text).match(/[一-鿿]/g)||[]).length,0)}
 const q=quiz[n],toc=ss.filter(s=>s.id).map(s=>'<a href="#'+s.id+'">'+s.title+'</a>').join('')
 const [pathName,,,sequence]=paths[store('route')||0], step=sequence.indexOf(n),next=sequence[step+1]
 const follow=step<0||pathName==="工具手册"?'':'<section class="related follow"><h3>沿「'+pathName+'」路线阅读　'+(step+1)+' / '+sequence.length+'</h3>'+(next?row(next):'<a href="#paths" class="row">回到首页，选下一条路线'+arr+'</a>')+'</section>'
 const html=ss.map(s=>(s.id?'<h2 id="s'+s.id+'"><a href="#'+s.id+'"><span>'+s.num+'</span>'+s.title+'</a></h2>':'')+(['17.1','42.1'].includes(s.id)?labCard(s.lab)+s.html:s.html+(s.lab!==undefined?labCard(s.lab):''))).join('')
 const qs=q?'<div class=quiz><div class=eyebrow>随堂自测</div><h3>'+q[0]+'</h3>'+q[1].map((t,i)=>'<button class=choice><span class=num>'+'ABC'[i]+'</span>'+t+'</button>').join('')+'<p aria-live=polite></p></div>':''
 const related=(browser?[]:(rel[n]||[])).map(id=>{const s=pages[parseInt(id)].sections.find(s=>s.id===id);return '<a class=row href="#'+id+'"><span class=num>'+id+'</span>'+s.title+arr+'</a>'}).join('')
 main.innerHTML='<div class=book>'+side(n)+'<article><div class=trail><a href="#map" class=chapterNum>'+label(n)+' / '+(groups.find(([_,s,e])=>n>=s&&n<=e)?.[0]||'指南')+'</a><span>'+p.len+' 字</span></div><h1>'+p.title+'</h1>'+(toc?'<details class=drop><summary>本章目录</summary>'+toc+'</details>':'')+'<section class=content>'+html+'</section>'+qs+follow+(related?'<section class=related><h3>接着读</h3>'+related+'</section>':'')+'<div class=pager><a class=inline href="#'+(browser?'0.1':n?n-1:'home')+'">← '+(browser?'复制与打字':n?'上一章':'首页')+'</a>'+(q?'<button id=finish class=inline></button>':'')+'<a class=action href="#'+(browser?'0.2':n<end?n+1:'map')+'">'+(browser?'回到文件课':n===end?'学习地图':n===end-1?'附录':'下一章')+arr+'</a></div></article><aside class=right><h4>本章目录</h4><div class=asideLinks>'+toc+'</div><div class=tools><button id=copy>复制本节链接</button><a href="#labs">全部互动实验 ↗</a></div></aside></div>'
 enableCopy()
 if(!n){main.querySelector('article').classList.add('beginner');basicExercises()}
 if(n===40)decisionCards()
 if(q){
 const f=$('#finish'),show=()=>f.textContent=done.has(n)?'✓ 已读完':'标记为已读';show()
 f.onclick=()=>{done.has(n)?done.delete(n):done.add(n);store('done',[...done]);show();$('.active .digit').textContent=done.has(n)?'✓':pad(n)}
 all('.choice').forEach((el,i)=>el.onclick=()=>{all('.choice').forEach(t=>t.className='choice');el.classList.add('selected');if(i===q[2])el.classList.add('correct');$('.quiz p').textContent=(i===q[2]?'答对了。':'再想一想。')+q[3]})
 }
 all('figure svg').forEach(svg=>{svg.setAttribute('tabindex','0');svg.setAttribute('role','button')
 svg.onclick=()=>{const big=svg.cloneNode(true);big.removeAttribute('tabindex');big.setAttribute('role','img');$('#enlarge .graphic').replaceChildren(big);$('#enlarge').showModal();$('#enlarge .graphic').scrollLeft=0}
 svg.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();svg.onclick()}}
 })
 sections=all('.content h2')
 const active=$('.left .active');if(active)$('.left').scrollTop=Math.max(0,active.offsetTop-innerHeight*.4)
 $('#copy').onclick=async()=>{let url=location.href.split('#')[0]+'#'+(read||n);try{await navigator.clipboard.writeText(url);$('#copy').textContent='已复制 ✓'}catch{prompt('复制本节地址',url)}}
}
function progress(){
 if(chapter<0)return
 const el=sections.filter(t=>t.getBoundingClientRect().top<=137).pop()
 let id=el?el.id.slice(1):location.hash.startsWith('#B.')?'B.1':String(chapter)
 if(id!==read){read=id;all('.asideLinks a').forEach(a=>a.classList.toggle('here',a.hash==='#'+id));if(chapter>0&&chapter<end){last={n:chapter,href:id};store('last',last)}}
 $('#progress').style.width=Math.min(100,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)*100)+'%'
}
function render(){
 const hash=location.hash.slice(1),num=/^B\.[1-8]$/.test(hash)?0:Number(hash.split('.')[0]),n=hash&&Number.isInteger(num)&&pages[num]?num:-1
 all('dialog[open]').forEach(d=>d.close())
 document.title=(n<0?'':(hash.startsWith('B.')?'浏览器使用 101':chapters[n])+' · ')+'零基础 Vibe Coding 指南'
 $('#progress').style.width='0';read=null;sections=[];window.onresize=null;chapter=n
 if(n<0)home();else readPage(n)
 const dest=document.getElementById(n>=0?'s'+hash:['labs','map','paths'].includes(hash)?hash:'')
 if(dest&&hash!=='B.1')dest.scrollIntoView();else window.scrollTo(0,0)
 progress()
}
$('#enlarge').onclose=()=>$('#enlarge .graphic').replaceChildren()
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
const search=$('#search'),term=$('#term')
const searchByTask={
 '4.2':['手机','手机表格','手机训练表','WPS','微信预览','微信','训练表','跳绳','跑步','另存','跳绳记录'],
 '5.2':['训练表','跳绳','跑步','成绩','表格公式'],'5.5':['空白模板','空表','每周空表'],
 'B.1':['浏览器入门','浏览器','浏览器使用','浏览器使用 101','上网','打开浏览器','Edge','Chrome','Safari'],'B.2':['查找','网址','地址栏','搜索','页面查找','放大','缩放','Ctrl+F'],'B.3':['后退','前进','标签页','误关','恢复标签页','收藏','书签','历史记录','刷新'],'B.4':['浏览器练习','找回通知'],'B.5':['下载记录','上传','附件'],'B.7':['打不开','localhost','127.0.0.1'],'B.8':['退出登录','无痕浏览','网站权限'],'0.0':['开机','桌面','鼠标','触控板','wifi','wi-fi','连网','联网','窗口','电脑入门'],'0.1':['键盘图','键盘图解','快捷键速查','输入法','打字','键盘','复制','快捷键','粘贴'],'0.2':['找不到文件','下载文件','找下载'],'0.3':['Windows','Windows 11','Win','记事本'],'0.4':['Mac','苹果电脑','访达','Finder'],'0.5':['检查通知','改文件'],'0.7':['截图','截屏'],'0.8':['权限','验证码'],
 '22.3':['计时器','间歇计时器','训练计时','秒表','间歇训练','倒计时'],'27.1':['盲标','独立试判','评测'],'30.1':['bad case','错例归因'],'45.2':['压缩包','解压','zip'],'46.1':['WorkBuddy'],'47.1':['Codex']}
function lookup(){
 const raw=term.value.trim(),q=raw.toLowerCase(),r=$('#results')
 if(!q){r.innerHTML=chapters.map((t,n)=>'<a class=srow href="#'+n+'"><span class=num>'+label(n)+'</span>　'+t+'</a>').join('');return}
 let items=[]
 for(const [n,p] of pages.entries())for(const [i,s] of p.sections.entries()){
 let text=s.text,idx=text.toLowerCase().indexOf(q),title=s.title||p.title,rank=s.num.toLowerCase()===q?5:title.toLowerCase().includes(q)?4:!i&&p.title.toLowerCase().includes(q)?3:idx>=0?1:0
 if(searchByTask[s.id]?.some(k=>k.toLowerCase()===q))rank=6
 if(!rank)continue
 const k=Math.max(idx,0),snippet=idx<0?esc(text.slice(0,56)):esc(text.slice(Math.max(0,k-15),k))+'<mark>'+esc(text.slice(k,k+raw.length))+'</mark>'+esc(text.slice(k+raw.length,k+raw.length+32))
 items.push([rank,'<a class=srow href="#'+(s.id||n)+'"><span class=num>'+(s.num||label(n))+'</span>　'+title+'<small>'+snippet+'…</small></a>'])
 }
 r.innerHTML=items.sort((a,b)=>b[0]-a[0]).map(x=>x[1]).join('')||'<p>没搜到。试试少写几个字，或按手头的事情找。</p><a class=srow href="#0.9">按问题查章节 →</a><a class=srow href="#map">看全部目录 →</a>';r.scrollTop=0
}
function openSearch(){term.value='';lookup();search.showModal();term.focus()}
term.oninput=lookup;term.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();$('#results a')?.click()}}
$('#find').onclick=openSearch;$('#menu').onclick=()=>{openSearch();$('#results').insertAdjacentHTML('afterbegin','<a class=srow href="#0">电脑使用 101 · Windows 与 Mac</a><a class=srow href="#B.1">浏览器使用 101</a><a class=srow href="#paths">选择学习路线</a><a class=srow href="#45">工具手册 · WorkBuddy 与 Codex</a><a class=srow href="#39">xQc 与 pstack</a><a class=srow href="#map">学习地图</a><a class=srow href="#labs">互动实验</a>')}
document.addEventListener('click',e=>{let a=e.target.closest('a');if(a&&a.getAttribute('href')?.startsWith('#')&&a.hash===location.hash){e.preventDefault();render()}if(e.target.tagName==='DIALOG'){let box=e.target.getBoundingClientRect();if(e.clientX<box.left||e.clientX>box.right||e.clientY<box.top||e.clientY>box.bottom)e.target.close()}})
document.addEventListener('keydown',e=>{if(e.key==='/'&&!e.isComposing&&!e.target.closest('input,textarea,[contenteditable]')&&!$('dialog[open]')){e.preventDefault();openSearch()}})
history.scrollRestoration='manual'
window.addEventListener('hashchange',render);window.addEventListener('scroll',progress,{passive:true});render()

function basicExercises(){
 for(const table of all('.beginner .table table')){
  const heads=Array.from(table.querySelectorAll('thead th'),h=>h.textContent)
  for(const tr of table.querySelectorAll('tbody tr'))
   Array.from(tr.cells).forEach((cell,i)=>cell.dataset.column=heads[i]||'')
 }
 const box=$('#pasteHere'),msg=$('#pasteResult')
 if(box){
  box.oninput=()=>{
   const v=box.value
   msg.textContent=!v?'点一下输入框，粘贴「下午两点」。':
    v==='下午三点'?'改好了。原通知还是两点，你只改了框里这一份。':
    v==='下午两点'?'四个字正好。试着只把「两」换成「三」。':
    v==='下午点'?'删对了。在「午」和「点」之间输入「三」。':
    /san/i.test(v)?'现在是英文字母。切到中文拼音，或者用下方按钮复制「三」。':
    /下午[两三]点/.test(v)?'多了一点。只选从「下」到「点」，不要逗号。':
    v.includes('三')?'把「三」放在「午」和「点」之间。误删了整行可以试试撤销。':
    '还没对上。清空后再试，看看「下」和「点」有没有都选到。'
   box.classList.toggle('rightText',/^下午[两三]点$/.test(v))
  }
  $('#clearPaste').onclick=()=>{box.value='';box.oninput();box.focus()}
  for(const b of all('[data-practice]'))b.onclick=async()=>{
   const word=b.dataset.practice
   try{
    await navigator.clipboard.writeText(word)
    box.focus()
    if(word==='三'&&/下午两?点/.test(box.value))box.setSelectionRange(2,box.value.length-1)
    else box.select()
    msg.textContent='刚复制了「'+word+'」。现在按 Ctrl + V，Mac 按 ⌘ + V。手机长按框内选粘贴。'
   }catch{
    const area=$('.practiceLine')
    area.textContent=word
    const range=document.createRange()
    range.selectNodeContents(area)
    const selection=getSelection()
    selection.removeAllRanges()
    selection.addRange(range)
    msg.textContent='浏览器未能自动复制。上面已经选中「'+word+'」，先复制，再点框粘贴。'
   }
  }
 }
 const form=$('#kbAnswer')
 if(form){
  form.onsubmit=e=>{
   e.preventDefault()
   const v=$('#limitKB').value.normalize('NFKC').trim().replace(/\s*kb$/i,'').trim()
   $('#kbResult').textContent=v==='4'?'找到了。每份最多 4 KB。两份文件要分别检查大小。':
    v==='8'?'题目问的是每一份的上限，两个文件不用加起来。':
    v?'回到「交一次作业」，在页面底部找「每份最多」，读 KB 前面的数。':'先到交作业页里查找 KB，把它前面的数字填进来。'
  }
 }
}
