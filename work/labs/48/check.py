"""松塔馆练习用纸笔结果复核，可选安装 tiktoken 对照编码表。"""
from collections import Counter
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parent
papers = [(ROOT / '题纸' / f'{i:02d}.txt').read_text(encoding='utf-8').splitlines()
          for i in range(1, 9)]
rules = [paper[1] for paper in papers]
question = papers[0][2]
assert len(set(rules)) == 4 and all(Counter(line) == Counter(rules[0]) for line in rules)
assert [line.index('拍')+1 for line in rules[:2]] == [3, 10]
for p, q in zip(papers[:4], papers[4:]):
    assert p[:3] == q[:3] and p[2] == question
    assert p[3].startswith('A 表示要交，B 表示免交。')
    assert q[3].startswith('A 表示免交，B 表示要交。')


def letter(i, requires_deposit):
    return 'A' if requires_deposit == (i < 4) else 'B'


target = ''.join(letter(i, '球拍要交' in rule) for i, rule in enumerate(rules))
assert target == 'ABBA' + 'BAAB'
position_only = ''.join(letter(i, rule.startswith('借球拍')) for i, rule in enumerate(rules))
for name, answer in [('总选 A', 'A'*8), ('只看位置', position_only), ('核对答案', target)]:
    correct = [a == b for a, b in zip(answer, target)]
    pairs = sum(a and b for a, b in zip(correct[:4], correct[4:]))
    print(f'{name}　{answer[:4]} {answer[4:]}　单题 {sum(correct)}/8　配对 {pairs}/4')

for temp in [2, 1, .5, 0]:
    p_a = 1 / (1 + .25**(1/temp)) if temp else 1
    print(f'温度 {temp}　甲答对 {p_a:.1%}　乙答对 {1-p_a:.1%}')

parser = argparse.ArgumentParser()
parser.add_argument('--tokens', action='store_true', help='用 tiktoken 复算分词')
if parser.parse_args().tokens:
    import tiktoken
    for name, expected in [('o200k_base', [3, 12, 14, 14]), ('cl100k_base', [5, 19, 20, 20])]:
        tokenizer = tiktoken.get_encoding(name)
        print(name)
        for s, count in zip(['借球拍', question, *rules[:2]], expected):
            ids = tokenizer.encode(s)
            print(s, len(ids), ids)
            assert len(ids) == count
        assert all(len(tokenizer.encode(s)) == 1 for s in ('A', 'B'))
