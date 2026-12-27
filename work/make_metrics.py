import json,runpy

def metrics(w):
 source,gold,scores=runpy.run_path(str(w/'labs/27/check.py'))['load_tables']()
 rows=[dict(r,gold=int(gold[k]['gold']),reason=gold[k]['reason'],s=[int(scores[k]['run_'+str(i)]) for i in (1,2,3)]) for k,r in source.items()]
 return (w/'metrics.tmpl').read_text().replace('__ROWS__',json.dumps(rows,ensure_ascii=False).replace('<','\\u003c'))
