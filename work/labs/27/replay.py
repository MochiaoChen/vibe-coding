"""Two simulated defects, four counterfactual runs and six regression cases."""

def replay(value, initial, event, numeric_fix, queue_fix, threshold=70):
    # value is either an integer or a plain string containing an integer.
    if type(value) is int:
        score = value
    elif numeric_fix and isinstance(value, str) and value.isascii() and value.isdecimal():
        score = int(value)
    else:
        score = 0
    keep = 1 if queue_fix else 0
    seen = set()
    for prior in initial:
        seen.add(prior[:1+keep])
    if score < threshold:
        return score, '普通'
    if event[:1+keep] in seen:
        return score, '重复'
    return score, '新提醒'


if __name__ == '__main__':
    prior = [('O7', 'M90')]
    event = ('O7', 'M93')
    print('读取修复 队列修复 分数 结果')
    for parser, queue in [(False,False),(True,False),(False,True),(True,True)]:
        print(parser, queue, *replay('90', prior, event, parser, queue))
    print('回归题')
    cases = [
        ('90', prior, event, '新提醒'),
        (90, prior, event, '新提醒'),
        ('90', [], event, '新提醒'),
        ('90', [event], event, '重复'),
        (69, prior, event, '普通'),
        ('70', prior, event, '新提醒'),
    ]
    for n,(value, previous, current, expected) in enumerate(cases, start=1):
        score, result = replay(value, previous, current, True, True)
        if result != expected:
            raise ValueError(f'第 {n} 题预期{expected}，得到{result}')
        print(n, repr(value), previous, current, score, result, '通过')
