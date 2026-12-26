"""Kontrola projektu: existence a šablona epizod, YAML, kódy epizod, relativní odkazy. Spuštění: python3 tools/kontrola.py"""
import csv, re, sys, pathlib, yaml
R = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(R/'data/epizody.csv', encoding='utf-8')))
codes = {r['kod'] for r in rows}
SEC = ['Výchozí situace','Děj','Vyvrcholení','Vedlejší linie','Vývoj postav a vztahů','Prostředí',
       'Mytologie, schopnosti, předměty','Důsledky a návaznosti','Problémy a nelogičnosti','Zdroje']
err = []
for r in rows:
    p = R/r['soubor']
    if not p.exists(): err.append(f"{r['kod']}: chybí soubor"); continue
    t = p.read_text(encoding='utf-8')
    try:
        y = yaml.safe_load(t.split('---')[1])
        if y['kod'] != r['kod'] or str(y['vysilano']) != r['vysilano_usa'] or not 1 <= int(y['dulezitost']) <= 5:
            err.append(f"{r['kod']}: metadata nesouhlasí s CSV")
    except Exception as e: err.append(f"{r['kod']}: YAML {str(e)[:80]}")
    have = re.findall(r'(?m)^## (.+?)\s*$', t)
    if have != SEC: err.append(f"{r['kod']}: sekce {set(SEC) ^ set(have) or 'pořadí'}")
    if len(t.split()) < 600: err.append(f"{r['kod']}: krátké ({len(t.split())} slov)")
words = 0
for p in R.rglob('*.md'):
    t = p.read_text(encoding='utf-8'); words += len(t.split())
    if p.name != 'STANDARD.md':
        for c in set(re.findall(r'S\d\dE\d\d', t)) - codes: err.append(f"{p.relative_to(R)}: neexistující kód {c}")
    for l in re.findall(r'\]\(([^)#\s]+?)(?:#[^)]*)?\)', t):
        if '://' not in l and not (p.parent/l).exists(): err.append(f"{p.relative_to(R)}: mrtvý odkaz {l}")
print(f"epizod {len(rows)}, slov celkem {words}, chyb {len(err)}"); print('\n'.join(err)); sys.exit(bool(err))
