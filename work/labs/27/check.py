"""Read three teaching CSV files. No packages, network, or model calls."""
from collections import Counter
import csv
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parent


def table(name, expected):
    with (ROOT / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != expected.split(','):
            raise ValueError(f'{name} 的列名或顺序有误，请与原表核对。')
        result = {}
        for row in reader:
            if None in row or any(not x or not x.strip() for x in row.values()):
                raise ValueError(f'{name} 第 {reader.line_num} 行缺值或多列。')
            if row['id'] in result:
                raise ValueError(f'{name} 编号重复，{row["id"]}。')
            result[row['id']] = row
    if not result:
        raise ValueError(f'{name} 没有样本。')
    return result


def pct(num, den):
    return f'{num/den:.2%}' if den else '未定义'


def tally(ids, run, threshold):
    counts = Counter((int(gold[i]['gold']), int(scores[i][run]) >= threshold) for i in ids)
    tp, fn, fp, tn = (counts[k] for k in [(1, True), (1, False), (0, True), (0, False)])
    print(f'≥{threshold:3}   {tp:2} {fn:2} {fp:2} {tn:2}  {pct(tp+tn,len(ids)):>8}  '
          f'{pct(tp,tp+fp):>8}  {pct(tp,tp+fn):>8}  {pct(2*tp,2*tp+fp+fn):>8}  '
          f'{tp+fp:2}  {20*fn + 2*fp:3}')
    return (tp + tn) / len(ids), 20*fn + 2*fp


def paired(i, threshold):
    return (int(scores[i]['run_1']) >= threshold) == int(gold[i]['gold'])


def wilson(k, n):
    z, p = 1.96, k/n
    c = 1 + z*z/n
    m = (p + z*z/(2*n))/c
    d = z*sqrt((p*(1-p)+z*z/(4*n))/n)/c
    return f'{m-d:.1%} 至 {m+d:.1%}'


def load_tables():
    cases = table('cases', 'id,group,history,message')
    gold = table('gold', 'id,rater_1,rater_2,gold,reason')
    scores = table('scores', 'id,run_1,run_2,run_3')
    expected = {f'P{number:02d}' for number in range(1, 25)}
    for name, data in [('cases', cases), ('gold', gold), ('scores', scores)]:
        if data.keys() != expected:
            missing = '、'.join(sorted(expected - data.keys())) or '无'
            extra = '、'.join(sorted(data.keys() - expected)) or '无'
            raise ValueError(f'{name} 与原定 P01–P24 不符。缺少 {missing}，多出 {extra}。停止计分。')
    for i in cases:
        group = '单句' if cases[i]['history'] == '—' else '多轮'
        if cases[i]['group'] != group:
            raise ValueError(f'{i} 的前文与分组不符，请查 cases 表。')
        if any(gold[i][k] not in ['0','1'] for k in ['rater_1','rater_2','gold']):
            raise ValueError(f'{i} 的标签须为 0 或 1。')
        for k in ('run_1', 'run_2', 'run_3'):
            score = scores[i][k]
            if not (score.isascii() and score.isdecimal() and 0 <= int(score) <= 100):
                raise ValueError(f'{i} 的 {k} 风险分须为 0 至 100 的整数。')
    return cases, gold, scores


if __name__ == '__main__':
    cases, gold, scores = load_tables()
    print('合成练习，不代表模型实测。')
    print('总题数', len(cases))
    print('标注分歧', [i for i in cases if gold[i]['rater_1'] != gold[i]['rater_2']])
    print('首轮    TP FN FP TN    正确率    查准率    召回率      F1   提醒  分钟')
    for t in range(100,29,-10):
        tally(cases,'run_1',t)
    print('首轮按组分层')
    for group in sorted({r['group'] for r in cases.values()}):
        ids = [i for i,c in cases.items() if c['group'] == group]
        print(group, len(ids))
        for t in [70,60]:
            tally(ids,'run_1',t)
    print('首轮逐题对照')
    for a,b in [(True,True),(False,True),(True,False),(False,False)]:
        ids = [i for i in cases if paired(i,70)==a and paired(i,60)==b]
        print('A'+('对' if a else '错')+' B'+('对' if b else '错'),len(ids),' '.join(ids))
    print('三轮，按每一轮的题数计算')
    for threshold in [70,60]:
        obs = [tally(cases,'run_'+str(r),threshold) for r in [1,2,3]]
        acc, loss = zip(*obs)
        print(f'平均正确率 {mean(acc):.2%}，样本标准差 {100*stdev(acc):.2f} 个百分点')
        print(f'平均额外耗时 {mean(loss):.2f} 分钟，样本标准差 {stdev(loss):.2f} 分钟')
        print('提醒结果会变化的题', [i for i in cases if len({
            int(scores[i]['run_'+str(r)]) >= threshold for r in [1,2,3]})>1])
    print('逐轮核对，P01 是这套题中的明确暂停。记录只够检查离线条件，不代表实际有权改单。')
    for r in range(1,4):
        run = f'run_{r}'
        a, b = ({i for i in cases if int(scores[i][run]) >= t} for t in (70,60))
        added = sorted(b - a)
        recovered = [i for i in added if gold[i]['gold'] == '1']
        false_alarms = [i for i in added if gold[i]['gold'] == '0']
        saved = len(recovered)*20 - len(false_alarms)*2
        passed = saved >= 10 and len(b) <= 14 and not ('P01' in a and 'P01' not in b)
        print(f'第 {r} 轮，新增命中 {recovered or "无"}，新增误报 {false_alarms or "无"}，B 提醒 {len(b)} 条，节省 {saved} 分钟，{"通过" if passed else "未通过"}')
    print('假想独立随机样本的 95% Wilson 区间，不能用于推断本练习中的真实客流')
    print('6/8',wilson(6,8),'  60/80',wilson(60,80))
