from pathlib import Path
import re, base64, markdown, json,zipfile, shutil,os
from bs4 import BeautifulSoup
from data import *
w=Path('work');out=Path('outputs');site=out/'wiki';site.mkdir(parents=True,exist_ok=True)
def pack(target,root,files):
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
  for f in files:
   if f.is_file() and not any(i.startswith('.') or i=='__pycache__' for i in f.relative_to(root).parts):z.write(f,f.relative_to(root))
from make_metrics import metrics
(w/'metrics.html').write_text(metrics(w))
sources=['first','second','skills','third','cases','end','dialogues','prompts','evaluation','product','xqc','pstack','spec','frontend','version','release','desk','workbuddy','codex','modelschool','transfer']
parts=[(w/(f+'.md')).read_text().strip() for f in sources]
parts[0]=(w/'computer.md').read_text().strip().replace('### 0.2',(w/'browser.md').read_text().strip()+'\n\n### 0.2')+'\n\n'+parts[0]
parts[5],appendix=parts[5].split('## 附录')
parts.append('## 附录'+appendix)
last=len(chapters)-1
text='\n\n'.join(parts)+'\n'
toc='\n\n'+' · '.join(['**'+g+'**（第 '+str(a)+('—'+str(b) if a!=b else '')+' 章）' for g,a,b in groups])
md=text.replace('指南\n\n## 导读','指南'+toc+'\n\n## 导读',1)
md=md.replace('## 导读','[互动版](index.html) · [按键速查](keys.html) · [浏览器练习](browserlab.html) · [原通知](notice.txt) · [通知核对](files.html) · [每周空表](blank.xlsx) · [一周训练表](week.xlsx) · [入门练习](start.zip) · [三张试表与工具](trials.zip) · [全书练习包](practice.zip)\n\n## 导读',1)
md=re.sub(r'\]\(#([B0-9.]+)\)',r'](index.html#\1)',md)
md=md.replace('### B.1','### 浏览器使用 101\n\n### B.1',1).replace('### B.5','[打开找回通知练习](browserlab.html)\n\n### B.5',1).replace('### B.7','[打开交作业页](files.html)\n\n### B.7',1)
(site/'guide.md').write_text(md)
manual='# WorkBuddy 与 Codex 上手手册\n\n节选自《零基础 Vibe Coding 指南》第 45—47 章，章节编号沿用全书。先读第 45 章，再选一款工具练习。对话为教学模拟，软件操作依据文中所链官方文档。\n\n随书文件位于 wiki 目录。解压 [start.zip](wiki/start.zip) 取得两个输入文件。解压 [trials.zip](wiki/trials.zip) 取得三张测试表与离线参考成品。打开[互动指南](wiki/index.html#45)，搜索节号或标题可以看插图、复制提示、做判断题。用手机做第一份表格请打开 [week.xlsx](wiki/week.xlsx)，对照全书第 4.2 节。\n\n'
(out/'WorkBuddy与Codex上手手册.md').write_text(manual+'\n\n'.join(parts[sources.index(x)] for x in ('desk','workbuddy','codex'))+'\n')
print('Chinese',len(re.findall('[一-鿿]',text)))
notice='data:text/plain;charset=utf-8;base64,'+base64.b64encode((w/'labs/00/原通知.txt').read_bytes()).decode()
fig={'B.1':10,'0.3':8,'0.4':9,'1.3':1,'3.3':2,'7.1':3,'11.3':4,'46.2':5,'47.1':6,'47.5':7}
pages=[]
ls={l[3]:i for i,l in enumerate(labs)}
for n,ch in enumerate(text.split('\n## ')[1:]):
 head,content=ch.split('\n',1)
 title=head.split('　',1)[1].replace('：','，')
 sections=[]
 for i,segment in enumerate(content.split('\n### ')):
  if i:
   titleline,body=segment.split('\n',1)
   num,subtitle=titleline.split('　',1)
   sid=num.replace('A',str(last))
   assert (n==0 and sid.startswith('B.')) or int(sid.split('.')[0])==n
  else:
   body=segment;sid=num=subtitle=''
   if not body.strip():continue
  html=markdown.markdown(body.strip(),extensions=['tables','fenced_code','sane_lists'])
  soup=BeautifulSoup(html,'html.parser')
  for t in soup.select('table'):
   if n==last and sid==str(last)+'.1':
    for td in t.select('td:last-child'):
     td.string.wrap(soup.new_tag('a',href='#'+td.text))
   t.wrap(soup.new_tag('div',attrs={'class':'table index17' if sid=='39.8' else 'table','tabindex':'0'}))
  if sid=='0.9':
   for td in soup.select('td:nth-child(2)'):
    matches=list(re.finditer(r'(?:B|\d+)\.\d+',td.text))
    lookup=td.text;td.clear()
    for j,m in enumerate(matches):
     a=soup.new_tag('a',href='#'+m[0])
     a.string=lookup[m.start():matches[j+1].start() if j+1<len(matches) else None].removesuffix('与 ').rstrip()
     if j:td.append(' 与 ')
     td.append(a)
  for p in soup.select('p,td'):
   for node in list(p.find_all(string=True, recursive=False)):
    pieces=[];left=0
    for match in re.finditer(r'第\s*(\d{1,2}(?:\.\d+)?)\s*([章节])',node):
     number,unit=match.groups()
     if not 0<=int(number.split('.')[0])<last or ('.' in number)!=(unit=='节'):continue
     a=soup.new_tag('a',href='#'+number);a.string=match.group()
     pieces.extend([node[left:match.start()],a]);left=match.end()
    if left:node.replace_with(*pieces,node[left:])
  for a in soup.select('a[href^=http]'):
   a['target']='_blank';a['rel']='noopener noreferrer'
  if sid=='39.8':
   for row in soup.select('tbody tr'):
    td=row.select('td')[1]
    start=re.match(r'长片 (\d+):(\d+)',td.text)
    if start:
     stamp=int(start.group(1))*60+int(start.group(2))
     td.string.wrap(soup.new_tag('a',href=f'https://www.youtube.com/watch?v=C3nuKQN_JUE&t={stamp}s',target='_blank',rel='noopener noreferrer'))
  if sid=='40.8':
   link=soup.new_tag("a",href="practice.zip",download="")
   link.string="下载这组复习题（练习包第 40 号目录）↓"
   soup.append(link)
  if sid=="17.1":
   link=soup.new_tag("a",href="practice.zip",download="")
   link.string="下载电脑练习包（ZIP）↓"
   soup.select("p")[1].insert_after(link)
  html=str(soup)
  if sid in fig:
   graphic='<figure>'+(w/f'figure{fig[sid]}.svg').read_text()+'</figure>'
   if sid in ('0.3','0.4'):
    html=html.replace('<p><strong>第四步','<p class="caption">这是示意图，点图只能放大。请在自己的'+('文件资源管理器' if sid=='0.3' else '访达')+'窗口里操作。刚复制进去的文件也叫「原通知.txt」，下一步才改名。</p>'+graphic+'<p><strong>第四步',1)
   elif sid=='B.1':html=html.replace('下图可以点开看大图。</p>','下图可以点开看大图。</p>'+graphic,1)
   elif sid=='7.1':html=html.replace('</p>','</p>'+graphic,1)
   else:html+=graphic
  if sid in ['4.3','13.1','15.2','18.1','19.1','20.1','21.1','22.3','23.3','24.3','25.6','26.1','27.1','28.1','29.1','30.4','31.3','39.7','41.4','42.6','43.1','44.5']:html='<p><a href="practice.zip" download>下载练习材料与核对用答案（ZIP）↓</a></p>'+html
  if sid in ('45.2','46.2','47.1'):
   html='<p class="take"><a href="start.zip" download>下载入门练习 · 两份原件 ↓</a></p>'+html
  if sid in ('4.2','5.2'):
   html='<div class="take"><a download href="week.xlsx">下载两张教学表 ↓</a>　<a href="average.html" target="_blank" rel="noopener">不下载，直接试 ↗</a><br>每周记成绩用第二张「检查后再算」。'+('<a href="#4.2">查看手机保存与重开步骤 →</a>' if sid=='5.2' else '<a href="#5.5">只要一张每周空表 →</a>')+'</div>'+html
  if sid=='5.5':
   html='<p class="take"><a download href="blank.xlsx">下载每周空表 · 只有一张工作表 ↓</a></p>'+html
  if n==0 and not sid:
   html+='<div class="osnav"><a href="#0.0">从开机学起</a><a href="#0.1">练习打字</a><a href="#B.1">浏览器使用 101</a><a href="#0.3">Windows</a><a href="#0.4">Mac</a><a href="#0.9">选学习路线</a></div>'
  if sid in ('0.1','B.1'):
   keys='<p class="take"><a href="keys.html" target="_blank" rel="noopener">按哪几个键？看键盘图解 ↗</a>　可切换 Windows 和 Mac，也能打印。</p>'
   if sid=='B.1':html=html.replace('</figure>','</figure>'+keys,1)
   else:html=html.replace('</p>','</p>'+keys,1)
  if sid=='0.1': 
   paste='<section class="trybox" aria-label="复制和打字练习"><div class="minititle"><label for="pasteHere">练习框</label><button id="clearPaste">清空重来</button></div><div class="practiceLine">周六下午两点，在一楼大厅集合。</div><input id="pasteHere" type="text" placeholder="点这里，再粘贴" maxlength="32" spellcheck="false" autocomplete="off"><div class="feedback" id="pasteResult" role="status">先贴出「下午两点」，再把「两」改成「三」。</div><div class="wordButtons"><button data-practice="下午两点">复制四个字</button><button data-practice="三">复制三</button></div></section>'
   html=html.replace('<p><strong>现在只改一个字',paste+'<p><strong>现在只改一个字')
  if sid=='B.6':
   check='<section class="trybox" aria-label="跨标签页查找练习"><a href="files.html" target="_blank" rel="noopener">打开交作业页 ↗</a><form id="kbAnswer"><label for="limitKB">每个文件最多多大？</label><div><input id="limitKB" inputmode="numeric" maxlength="8" autocomplete="off" aria-label="每个文件最多多少 KB"> KB <button>核对数字</button></div></form><div class="feedback" id="kbResult" role="status">从作业页查到数字，再回来填。</div></section>'
   html=html.replace('</ol>','</ol>'+check,1)
  if sid=='B.8':
   html+='<details class="answerFold"><summary>看答案，哪一份能留住旧时间？</summary><p>先开原通知.txt，读到下午两点才算核实。书签会重新取网页，网页内容可能已经更新。</p></details>'
  if sid in ('0.2','0.3','0.4'):
   html='<p class="take"><a href="'+notice+'" download="原通知.txt">下载原通知.txt ↓</a>　'+('<a href="#0.3">Windows →</a>　<a href="#0.4">Mac →</a>' if sid=="0.2" else '<a href="#0.5">已改好，去核对 →</a>')+'</p>'+html
  if sid in ('0.3','0.4'):
   html=html.replace('</p>','</p><p>目标是留下下午两点的原件，另外交一份改成三点的通知。已经下载过就不用再下。</p>',1)
   tools='<div class="copyset">不会输入中文？点一次复制一个词。<div>'+''.join('<button type="button" data-word="'+v+'">'+v+' <span>复制</span></button>' for v in ('通知练习','周六通知','三'))+'</div></div>'
   html=html.replace('<p><strong>第三步',tools+'<p><strong>第三步')
  if sid=='0.8':
   html+='<details class="answerFold"><summary>换地点前，怎么保留三点版？</summary><p>先把三点版再复制一次，给新副本起名「二楼通知.txt」，只改这份的地点。最后应当找得到三份。两点一楼，三点一楼，三点二楼。</p></details>'
  if sid=='22.3':
   html='<p class="take"><a href="interval.html#make" target="_blank" rel="noopener">换成我的练法 · 在这里生成离线计时器 ↗</a></p>'+html
  if sid=='27.1':
   html='<p class="take"><a href="judge.zip" download>只领店规和试卷 · 不含答案 ↓</a></p>'+html
  if sid=='31.3':
   marker='<div class="table" tabindex="0">'
   at=html.index(marker,html.index('门槛这十步之间'))
   end=html.index('<p>第一轮和第三轮',at)
   html=html[:at]+'<details class="answerFold"><summary>已核完三轮，展开对照题号与决定</summary>'+html[at:end]+'</details>'+html[end:]
  if sid=='47.5':
   html='<p class="take"><a href="trials.zip" download>下载三张试表和离线工具 ↓</a>　<a href="score.html" target="_blank" rel="noopener">打开参考成品 ↗</a></p>'+html
   html=html.replace('<figure>','<p class="caption">本书参考工具实测 · 连续选择三张表，截取到核对结果处。点图可放大。</p><figure>')
  if sid in ('48.8','49.1'):html='<p><a href="practice.zip" download>下载全书练习包 · 打开 '+sid[:2]+' 号目录 ↓</a></p>'+html
  if sid in ('49.2','49.3','49.5'):
   label={'49.2':'需要时再看提示','49.3':'我已做好第一版，核对名单','49.5':'已处理临时变更，核对结果'}[sid]
   html='<details class="answerFold"><summary>'+label+'</summary>'+html+'</details>'
  if sid=='23.3':html='<p><a href="prompt.html#fewshot" target="_blank" rel="noopener">打开旧书店实验，比较两版提示词 ↗</a></p>'+html
  if sid=='23.7':html+='<p><a href="prompt.html#rejudge" target="_blank" rel="noopener">换一种判法，两版分数会怎么变？试试给第四题改判 ↗</a></p>'
  if sid=='22.7':html+='<p><a href="interval.html#clock" target="_blank" rel="noopener">跑一遍这条验收测试，看看取整会损失什么 ↗</a></p>'
  if sid=='16.5':html+='<p><a href="local-lab.zip" download>下载本机实验包（含启动脚本与使用说明）↓</a></p>'
  sec=dict(title=subtitle.replace('：','，'),id=sid,num=num,html=html,text=soup.get_text(' ',strip=True))
  if sid in ls:sec['lab']=ls[sid]
  if sid=='26.2':sec['lab']=4
  if sid=='39.4':sec['lab']=2
  if sid in ('39.1','40.1','41.1'):
   jump={'39.1':('39.8','查 xQc 原始笔记的 17 条建议'),'40.1':('40.8','用 24 道现场题练一次判断'),'41.1':('41.4','查看一份填好的 Spec')}[sid]
   sec['html']='<p><a href="#'+jump[0]+'">'+jump[1]+' →</a></p>'+html
  sections.append(sec)
 pages.append(dict(title=title,sections=sections,len=len(re.findall('[一-鿿]',content))))
print('pages',len(pages),'sections',sum(len([s for s in p['sections'] if s['id']])for p in pages))
assert len(pages)==len(chapters)==len(quiz)+1==len(rel)+1
allsec={s["id"] for p in pages for s in p["sections"]}
for ids in rel:
 assert all(id in allsec for id in ids),ids
assert all(id in allsec for id in ls)
for p in pages:
 for section in p['sections']:
  for link in re.findall(r'href="#([B0-9.]+)"',section['html']):
   assert (link in allsec if '.' in link else 0<=int(link)<len(pages)),link
assert all(len(p['sections'])>=1 for p in pages)
data=json.dumps(dict(pages=pages,groups=groups,labs=labs,chapters=chapters,quiz=quiz,rel=rel),ensure_ascii=False).replace('</script','<\\/script')
(site/'index.html').write_text((w/'template').read_text().replace('__END__',str(last)).replace('__DATA__',data).replace('__APP__',(w/'app.js').read_text()))
for l in labs:
 name=l[0]+'.html'
 shutil.copy(w/'labs/47/训练小结.html' if l[0]=='score' else w/name,site/name)
(site/'files.html').write_text((w/'files.html').read_text().replace('href="notice.txt"','href="'+notice+'"'))
shutil.copy(w/'keys.html',site/'keys.html')
shutil.copy(w/'labs/05/一周训练.xlsx',site/'week.xlsx')
shutil.copy(w/'labs/05/每周空表.xlsx',site/'blank.xlsx')
shutil.copy(w/'labs/00/原通知.txt',site/'notice.txt')
with zipfile.ZipFile(site/'blank.xlsx') as template:
 book={n:template.read(n).decode('utf-8') for n in template.namelist()}
js=(w/'sheets.js').read_text().replace('__BOOK__',json.dumps(book,ensure_ascii=False).replace('<',r'\u003c'))
(site/'average.html').write_text((w/'average.html').read_text().replace('__WEEK_LIB__',js))
pack(site/'judge.zip',w/'labs/27',[w/'labs/27/独立试判'/x for x in ['店规.txt','空白答卷.csv','新订单.csv']])
pack(site/'start.zip',w/'labs/45',sorted((w/'labs/45/入门练习').rglob('*')))
pack(site/'trials.zip',w/'labs',sorted((w/'labs/47').rglob('*')))
pack(site/'practice.zip',w/'labs',sorted((w/'labs').rglob('*')))
local=w/'local';local.mkdir(exist_ok=True)
for file in ['prompt.html','lab_server.py','本机实验说明.md']:shutil.copy(w/file,local)
(local/'prompt.html').write_text((local/'prompt.html').read_text().replace('<a class="primary" id="download" href="local-lab.zip" download>下载本机实验包 ↓</a>','<b>已在实验包内</b>').replace('想在这里直接调用模型？在电脑上解压，双击对应系统的启动脚本。','请双击同目录的启动脚本，再从新打开的网页进入实验。'))
(local/'启动实验.command').write_text('''#!/bin/bash
cd "$(dirname "$0")" || exit 1
export PATH="/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$PATH"
if ! python3 -c 'import sys;sys.exit(sys.version_info < (3,10))' 2>/dev/null; then
 echo "请先安装 Python 3.10 或更新版本，详见本机实验说明。"
 read -r -p "按回车退出"
 exit 1
fi
exec python3 -B lab_server.py
''')
(local/'启动实验.command').chmod(0o755)
(local/'启动实验.bat').write_bytes('''@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
 python -B lab_server.py
) else (
 py -3 -B lab_server.py
)
if errorlevel 1 pause
'''.replace('\n','\r\n').encode())
pack(site/'local-lab.zip',local,local.iterdir())
(site/'README.txt').write_text('''零基础 Vibe Coding 指南

本地阅读：双击 index.html。请把所有文件放在一起。网站不依赖外部脚本、字体或联网服务。
公开发布：把本目录中的文件原样放到静态站点根目录或同一子目录。保持文件名大小写，无需构建。
打开 index.html 选择「电脑使用 101」或「浏览器使用 101」。按键速查卡可直接打开 keys.html，浏览器练习可直接打开 browserlab.html。电脑使用 101 的练习原件是 notice.txt，核对页是 files.html。单页训练表为 blank.xlsx，第 27 章的无答案练习是 judge.zip。
配套材料：week.xlsx 是手机练习表。start.zip 是第 45–47 章两份输入。trials.zip 有第 47 章离线工具和三份试表。practice.zip 是全书练习包。
编辑：guide.md 是可编辑原稿。要同步修改网站，可用另附的源码包重建，直接改 Markdown 不会自动改正文。
阅读进度、字体和排班实验状态保存在当前浏览器可用的本机存储中。文件预览模式下，部分浏览器可能不保留进度。
离线版不调用 API。真实模型实验使用 local-lab.zip 中的本机程序；先阅读说明，勿将该本机服务当成公网服务部署。
''')
pack(out/'Vibe-Coding-Wiki.zip',site,sorted(site.iterdir()))
