"""在临时目录改练习表，确认漏题、重号和坏分数不会让程序交出看似正常的数字。"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import csv
import sys

root = Path(__file__).parent.resolve()
tests = {'原表': None, '乱序': None, '一表漏题': '缺少 P20', '三表漏题': '缺少 P20',
         '三表替号': '多出 P25', '重复题': '编号重复', '分组不符': '前文与分组不符',
         '分数有下划线': '风险分', '分数越界': '风险分', '空标签': '缺值', '标签越界': '标签须为'}
for test, expected in tests.items():
    with TemporaryDirectory() as d:
        tmp = Path(d)
        (tmp/'check.py').write_bytes((root/'check.py').read_bytes())
        for name in ['cases.csv','gold.csv','scores.csv']:
            with (root/name).open(encoding='utf-8-sig', newline='') as f:
                head,*rows=csv.reader(f)
            item=next(row for row in rows if row[0]=='P20')
            if test=='三表漏题' or (test=='一表漏题' and name=='scores.csv'):
                rows.remove(item)
            if test=='三表替号': item[0]='P25'
            if name=='scores.csv':
                if test=='乱序': rows.reverse()
                if test=='重复题': rows.append(item)
                if test=='分数有下划线': item[1]='4_0'
                if test=='分数越界': item[1]='101'
            if name=='cases.csv' and test=='分组不符': item[1]='单句'
            if name=='gold.csv':
                if test=='空标签': item[3]=''
                if test=='标签越界': item[3]='2'
            with (tmp/name).open('w',encoding='utf-8-sig',newline='') as f:
                csv.writer(f).writerows([head,*rows])
        result=subprocess.run([sys.executable,'-X','utf8','-B','check.py'], cwd=tmp, capture_output=True, encoding='utf-8')
        if expected:
            ok=result.returncode!=0 and expected in result.stderr and not result.stdout
        else:
            ok=result.returncode==0 and '总题数 24' in result.stdout and '节省 -4 分钟，未通过' in result.stdout
        if not ok: raise RuntimeError(f'{test} 没得到预期结果。{result.stderr}')
        print(test,'通过。',expected or '正常计分')
