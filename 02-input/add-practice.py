from pathlib import Path
import json
p = Path(__file__).resolve().parent
d = json.loads((p/'courses.json').read_text(encoding='utf-8'))
ex=json.loads((p/'practice-input.json').read_text(encoding='utf-8'))
for c in d:
    for l, (zh,en) in zip(c['lessons'],ex[c['id']]):
        l['practice']={'zh':zh,'en':en}
out=json.dumps(d,ensure_ascii=False,indent=2)
(p/'courses.json').write_text(out+'\n',encoding='utf-8')
(p.parent/'03-reference'/'data.js').write_text('window.COURSES = '+out+';\n',encoding='utf-8')