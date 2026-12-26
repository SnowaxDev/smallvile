"""Vygeneruje 00_META/INDEX_EPIZOD.md a data/epizody_rozsirene.csv z hlaviček epizod. Spuštění: python3 tools/index.py"""
import csv, re, pathlib, yaml
R = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(R/'data/epizody.csv', encoding='utf-8')))
o = ['# Index epizod', '', 'Generováno skriptem `tools/index.py`. Důležitost: 5 = klíčová pro celý seriál, 1 = samostatná výplň.', '']
out, last = [], None
for r in rows:
    t = (R/r['soubor']).read_text(encoding='utf-8'); y = yaml.safe_load(t.split('---')[1])
    log = re.search(r'\*\*Logline:\*\*\s*(.+)', t); log = log[1].strip() if log else ''
    j = lambda k: '; '.join(map(str, y.get(k) or [])) if isinstance(y.get(k), list) else str(y.get(k) or '')
    out.append({**r, 'dulezitost': y['dulezitost'], 'protivnik': j('protivnik'), 'postavy': j('postavy'), 'lokace': j('lokace'), 'temata': j('temata'), 'linie': j('linie'), 'logline': log})
    if r['sezona'] != last:
        last = r['sezona']; o += ['', f"## Sezona {last}", '', f"[Přehled sezony](../01_CHRONOLOGIE/SEZONA_{int(last):02}/00_PREHLED.md)", '', '| Kód | Název | Vysíláno | Důl. | O čem je |', '|---|---|---|---|---|']
    o.append(f"| [{r['kod']}](../{r['soubor']}) | {r['nazev']} | {r['vysilano_usa']} | {y['dulezitost']} | {log.replace('|', '/')} |")
(R/'00_META/INDEX_EPIZOD.md').write_text('\n'.join(o) + '\n', encoding='utf-8')
with open(R/'data/epizody_rozsirene.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
print(len(out), 'epizod;', 'klíčových (5):', sum(int(x['dulezitost']) == 5 for x in out))
