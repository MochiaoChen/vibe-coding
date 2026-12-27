"""只做本地分词与位置核对。首次运行 tiktoken 可能下载编码表。"""
from pathlib import Path
import tiktoken, csv
root=Path(__file__).resolve().parent
enc=tiktoken.get_encoding('o200k_base')
def count(s):return len(enc.encode(s))
start='你在为市民展览核查借展记录。按单号找最后一次已签收的变更。提议、草稿不能生效。没有签收的变更就答“缺签收记录”。仅给出确定的撤展日、取件门、证据编号。\n【记录开始】\n'
end='【记录结束】\n问题：借展单 L-217 最后一次已签收的变更约定哪天撤展、从哪个门取件？'
doors=['北门','南门','东门','西门','侧门']
items=['布景','照片','屏风','木椅','地图','手稿','版画','展架','陶罐']
other=[f'档案 D{i:03}｜借展单 L-{300+i:03}｜{items[i%9]}，约定 9 月 {1+i*7%28} 日从{doors[i%5]}取件。状态：{["草稿","签收","提议"][i%3]}。\n' for i in range(300)]
key='档案 K17｜借展单 L-217｜9 月 17 日签收变更，撤展日改为 9 月 26 日，取件门改为西门。\n'
conflict='档案 J08｜借展单 L-217｜9 月 19 日提议改为 9 月 28 日，从北门取件，等待答复。\n'
extra='档案 B20｜借展单 L-271｜9 月 18 日签收变更，撤展日改为 9 月 25 日，取件门改为东门。\n'
def build(n,slot,keep=True):
 rows=other[:n];rows[5:5]=[extra];rows[-6:-6]=[conflict]
 if keep:rows[slot:slot]=[key]
 return start+''.join(rows)+end
n=0
while count(build(n+1,1))<=8192:n+=1
rows=[]
def pair(n,slot):
 seq=other[:n];seq[5:5]=[extra];seq[slot:slot]=[conflict,key]
 return start+''.join(seq)+end
for name,s in [('成对首部',pair(n,1)),('成对中段',pair(n,n//2)),('成对尾部',pair(n,n)),('短对照',start+extra+key+conflict+end),('首部',build(n,1)),('中段',build(n,n//2)),('尾部',build(n,n)),('移除证据',build(n,1,False)),('截去尾段',start+build(n,n)[len(start):].split(key)[0]+end)]:
 (root/(name+'.txt')).write_bytes(s.encode())
 pos=count(s.split(key)[0])+1 if key in s else 0
 rows.append([name,count(s),pos if pos else '无',pos+count(key)-1 if pos else '无','9 月 26 日／西门／K17' if pos else '缺签收记录'])
 print(rows[-1]);assert count(s)<=8192
 if pos:assert enc.decode(enc.encode(s)[pos-1:pos-1+count(key)])==key
with open(root/'核对用.csv','w',encoding='utf-8-sig',newline='') as file:
 w=csv.writer(file);w.writerow(['文件','全文token数','证据起点（从1开始）','证据终点','参考判断']);w.writerows(rows)
