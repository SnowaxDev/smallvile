# Redakční standard

Závazná pravidla pro všechny dokumenty v této složce.

## Jazyk a styl
- Česky s diakritikou. Názvy epizod v originále, jména postav nepřekládat ani nepřechylovat (Lana Lang, ne Langová).
- Přítomný čas pro děj. Konkrétně: kdo, co udělal, proč, s jakým následkem. Žádná vata.
- Vlastními slovy. Nepřekládat větu po větě ani nekopírovat text zdrojů. Přímá citace jen výjimečně, do 15 slov, s mluvčím.
- Zájmena podle postavy v seriálu.

## Kód epizody
`SxxEyy` podle `data/epizody.csv`. Každé tvrzení o ději mimo soubor dané epizody nese kód epizody.
S09E11 (Absolute Justice) je dvojdíl vedený jako jedna epizoda.

## Jistota údajů
- Bez značky = doloženo otevřeným zdrojem.
- `[N]` = neověřeno. `[R]` = zdroje si odporují (rozpor popsat). `[I]` = interpretace, ne fakt z děje.
- Nejistý detail označit nebo vynechat, nikdy nedomýšlet.

## Šablona souboru epizody
```
---
kod: S01E01
nazev: "Pilot"
sezona: 1
dil: 1
vysilano: 2001-10-16
scenar: "…"
rezie: "…"
postavy: [Clark Kent, Lex Luthor]
lokace: [Kent Farm]
temata: [identita]
linie: [Clarkovo tajemství]
protivnik: "Jeremy Creek"
dulezitost: 5
---
# S01E01 – Pilot
**Logline:** jedna věta.
## Výchozí situace
## Děj
## Vyvrcholení
## Vedlejší linie
## Vývoj postav a vztahů
## Prostředí
## Mytologie, schopnosti, předměty
## Důsledky a návaznosti
## Problémy a nelogičnosti
## Zdroje
```
- `dulezitost`: 1 = samostatná výplň, 3 = posouvá vedlejší linie, 5 = klíčová pro celý seriál.
- `Děj` je nejdelší část: všechny scény se skutečným dopadem, chronologicky, od úvodu po poslední scénu, v očíslovaných krocích.
- `Problémy a nelogičnosti`: díry v ději a rozpory; vlastní postřeh značit `[I]`. Když žádný není, napsat to.
- Prázdná sekce: „Bez významného obsahu."

## Závazná terminologie
| Používat | Nepoužívat |
|---|---|
| Fortress of Solitude (zkráceně Pevnost, kvůli skloňování) | Pevnost samoty |
| Crystal of Knowledge | Krystal vědění |
| Phantom Zone | Zóna přízraků, Fantomová zóna |
| Earth-2 | Země-2 |
| osmihranný klíč / disk | osmiboký, osmiúhelníkový |
| Kawatche Caves (jeskyně Kawatche) | Kawačské jeskyně |
| kryptonit; zelený, červený, modrý, černý, stříbrný, zlatý kryptonit | anglické názvy variant |
| meteorit, meteorický roj (1989, 2005) | meteor rock |
| meteoritem nakažení | freak, mutant (mimo citace) |
| supersluch, superrychlost, supersíla, tepelný zrak, rentgenový zrak | superslušání, laserový zrak |
| registrace vigilantů (VRA) | registrace mstitelů / hrdinů |
| Kentovi, farma Kentových (Kent Farm) | – |
