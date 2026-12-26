# MOST: výtvarná bible

> **Předem.** Bible navrhuje svět z `02_BODOVY_SCENAR.md`: Jílový Brod, Vojta, Agáta, Kryštof. Je to původní film s vlastními jmény, podobou i barvami. Složka `SCENAR` má stejné číslování scén 1–60, ale mluví v ní postavy ze seriálu a jsou v ní jejich rekvizity. Pro ty tu modelové listy nejsou, protože jde o cizí postavy a tenhle dokument je předloha k obrazu. Než se začne vyrábět, je potřeba scénář sladit s bodovým scénářem. Čísla scén níž odkazují na bodový scénář.

## Jak s biblí pracovat

1. Nejdřív vygenerovat modelové listy (oddíl 3) a z každého vybrat jeden. Ten je od té chvíle referenční obrázek.
2. Každý prompt na záběr skládat ve stejném pořadí: **záběr a děj → fráze identity → místo → světlo → blok stylu**. Frázi identity opisovat doslova, nic v ní nezkracovat ani nepřikrášlovat.
3. Text v obraze (jména na obálkách, VRAH, LISTOPAD 2003, titulky, čísla na časovači) nikdy negenerovat. Dělá se v postprodukci.
4. Bílou ztrátu paměti taky negenerovat. Je to maska ve střihu (oddíl 1.4).

---

# 1. Výtvarný směr

## 1.1 Styl v jedné větě

Film vypadá jako kvaš namalovaný na hrubém papíře někým, kdo u toho byl a některé věci si nepamatuje.

## 1.2 Linka, plocha, textura

| | Minulost (1989–2005) | Noc 2011 | Ústav (33–39) |
|---|---|---|---|
| **Linka** | tenká, nerovná, tmavě hnědá, jen po vnějším obrysu a místy přerušená | ostrá, tmavě modrá, souvislá, silnější na straně od lampy | tenká šedá, rovná, jako podle pravítka |
| **Plocha** | dvě až tři vrstvy kvaše, spodní barva prosvítá | velké klidné plochy, málo odstínů | ploché, skoro bez vrstev |
| **Hrany** | měkké, ve světle se ztrácejí | tvrdé, stín má jasný konec | tvrdé, ale stíny téměř nejsou |
| **Štětec** | suchý, viditelný, sleduje tvar | viditelný jen v obloze a ve vodě | skoro neviditelný |
| **Papír** | hrubé zrno, teplý | jemné zrno, studený | hladký |

**Obličeje.** Malé tmavé oči, žádné velké lesklé panenky. Nos je tvar, ne dvě dírky. Ústa jedna čára, zuby jen při smíchu. Výraz nesou hlavně obočí a sklon hlavy. Stín na obličeji je vždycky jedna plocha.

**Ruce.** Jsou o osminu větší než ve skutečnosti a mají vždycky pět oddělených prstů. Film je o tom, kdo se koho drží; ruka v detailu dostane stejnou péči jako obličej.

**Dav.** Dvě až tři barevné siluety bez rysů. Obličej dostane jen ten, kdo mluví.

## 1.3 Dvě pravidla barvy

**Červená patří jen kontrolkám.** Diktafon, nápis VYSÍLÁME, tečka na časovači, vysílačky, reportérský mikrofon. Červená znamená: *tohle se nahrává, tohle už nevezmeš zpátky.* Nic jiného ve filmu červené není, ani hasičský vůz (je okrový), ani maturitní stužky (jsou modré), ani krev (je hnědá). Odstín: `#D8332B`.

**Bílý papír patří jen zapomnění.** Bílé věci (košile, rukavice nosičů, ústavní zeď) mají vždycky stín a odstín. Holý papír stín nemá.

## 1.4 Bílá, která bere

Obraz z minulosti má po obvodu úzký okraj nezamalovaného papíru, asi půldruhého procenta šířky. Divák si ho po minutě přestane všímat. Když Vojta drží a někdo vedle něj zapomíná, tenhle okraj se rozšíří dovnitř.

- **Barva papíru:** `#EFE6D2`, viditelné zrno, žádný stín.
- **Hrana:** suchý štětec, ne rozmazání. Vypadá, jako by malíř přestal malovat.
- **Tempo:** na šířku dlaně dvě vteřiny, na celý obraz osm.
- **Pořadí:** nejdřív pozadí, potom oblečení, naposled oči. Vojtovi barva nezmizí nikdy.
- **Provedení:** čistý záběr plus animovaná maska z naskenovaného štětce. Okraj i jeho rozšíření se přidávají až po ořezu na 1,85, proto v promptech nejsou. Sedm masek stačí na celý film.

| Scéna | Komu mizí barva | Kolik obrazu |
|---|---|---|
| 3 | Bohumil, kolem hlavy | svatozář z holého papíru |
| 9 | Kryštof za sklem | celý obraz |
| 27 | Ludvík, z dálky | proužek u nohou |
| 38 | Kryštof na lůžku | celý obraz, oči poslední |
| 40 (vzpomínka na březen) | Kryštof na hrázi | celý obraz během deseti vteřin |
| 47 | Agáta, sotva znatelně | tenký proužek na její straně |
| 52, 53 | začne a **couvne** | třetina, pak nic |

V roce 2011 okraj není, obraz sahá až do kraje. Poprvé se tam papír ukáže v 52. Scéna 60 je jediný obraz z minulosti bez okraje: je domalovaný celý.

## 1.5 Formát

- **Kontejner:** 3840 × 2160, 24 snímků.
- **Minulost, Praha, Skotsko, 2018:** 1,85 : 1 (3840 × 2076).
- **Noc na mostě:** 2,39 : 1 (3840 × 1606). Most je dlouhý a mezi lidmi má být vidět prázdno.
- **Změna:** v 53 pod vodou se pruhy nahoře a dole během deseti vteřin otevřou na 1,85 a do konce filmu zůstanou otevřené. Nikdo na to neupozorňuje.
- **Generování:** vždy 16 : 9. U noci držet hlavy a ruce ve středních třech čtvrtinách výšky, ořez se dělá až ve střihu.

## 1.6 Světlo

- **Jeden zdroj na scénu**, a je v obraze nebo těsně za krajem: okno, žárovka, baterka, promítačka, neon, lampa na mostě.
- **Minulost** svítí ze strany a nízko. V pruhu světla je vždycky prach, piliny, mouka, pára nebo déšť.
- **Noc 2011** svítí shora. Lampa má kužel široký osm kroků. Kryštof sedí v něm, Vojta stojí na jeho kraji, Agátu osvětluje jen malá lucerna u kolíku. Kdo chce něco zatajit, udělá půl kroku ze světla.
- **Ústav** svítí odevšad stejně. Nikdo nemá stín, proto je tam nepříjemně.
- **Svítání** se na mostě počítá po scénách: 41 tenká čára nad polem, 49 obrysy, 54 šedá bez stínů, 57 první slunce na vodě, 58 plné ráno.

## 1.7 Kamera a objektivy

| | Minulost | Noc 2011 |
|---|---|---|
| **Objektiv** | 35 a 50 mm, výška očí patnáctiletého | 28 mm na celky, 85 a 100 mm na tváře |
| **Pohyb** | pomalý nájezd, drobné dýchání z ruky | stativ; kamera se hne, jen když se hne pravda |
| **Hloubka** | víc lidí ostře v jednom obraze | jeden ostrý, ostatní jen světla ve tmě |
| **Dotek** | vidíme ho celý | vidíme jen ruku, která se zastavila |

**Osa mostu je svatá.** Vojta vlevo a dívá se doprava, Agáta vpravo a dívá se doleva, Kryštof uprostřed čelem k nám nebo zády. Přes osu se nejde nikdy. Díky tomu divák i v detailu ví, kdo je kde.

**Celek se všemi třemi** přijde jen v 7, 32, 41 a 49 a je to pokaždé tentýž záběr ze stejného místa. Mění se jen voda, nebe a vzdálenosti.

**Zázrak se nikdy neukazuje jako efekt.** Žádná záře, žádná vlna. Vidíme ruce, předmět, který by měl spadnout a nespadne, a boty, které se nesmeknou.

## 1.8 Blok stylu pro prompty na záběry

**Minulost**

```
Hand-painted gouache animation still, layered flat shapes, visible dry-brush texture, thin broken dark-brown contour, soft lost edges, warm low side light with dust in the air, matte rough paper grain, 35mm lens at a teenager's eye level, 16:9, no text, no logos.
```

**Noc 2011**

```
Hand-painted gouache animation still, large calm flat shapes, crisp hard edges, continuous dark-blue contour, deep blue-grey night, one overhead lamp as the only light source, wet surfaces, fine cold paper grain, 85mm lens, full bleed, 16:9 composed for a 2.39:1 crop, no text, no logos.
```

**Ústav**

```
Hand-painted gouache animation still, very flat pale shapes, ruler-straight thin grey contour, shadowless cold overhead light, off-white with grey-green undertone, smooth paper, static frontal composition, 50mm lens, 16:9, no text, no logos.
```

**Do pole pro negativní prompt**

```
photorealistic, 3D render, glossy skin, big shiny anime eyes, neon rim light, lens flare, glowing hands, magic effects, superhero costume, cape, emblem, red clothing, red objects, readable text, watermark, extra fingers, duplicate person
```

---

# 2. Barevný scénář

Pět barev na blok: **stín / střed / světlo / kůže ve světle / akcent**. Akcent smí zabrat nejvýš pět procent obrazu.

| Scény | Kde a kdy | Stín | Střed | Světlo | Kůže | Akcent | Co má barva dělat |
|---|---|---|---|---|---|---|---|
| 1–2 | hráz a náměstí, noc 1989 | `#14202B` | `#2F4A55` | `#D9A441` | `#C98F63` | `#D8332B` kontrolka | lampy zhasínají jedna po druhé a s každou ubude žluté |
| 3 | korba, svítání 1989 | `#3B4348` | `#8A8F86` | `#E3D3AE` | `#D3A27C` | `#6F7F3A` deka | unavená, ještě ne smutná |
| 4 | byt v Praze, 2011 | `#2A3340` | `#6D7A7C` | `#F0C878` | `#D9A783` | `#F2E27A` lístky | jediné teplo má kuchyň |
| 5 | Skotsko, 2011 | `#26383F` | `#5F7F86` | `#C9D6D3` | `#CFA58B` | `#D9902F` Agátina bunda | studená, ale zdravá; tady je doma |
| 6–7 | most, 23:10–23:40 | `#0F1722` | `#2B3B4E` | `#C7D3D6` | `#A98F80` | `#F0B52C` časovač | lampa je bílá, nikomu nepřidá |
| 8–10 | škola, nehoda, břeh, podzim 2001 | `#5A3E2B` | `#C08A45` | `#F6D58A` | `#DFA878` | `#3F6A99` Vojtův modrák | příliš hezká, vypráví ji ten, kdo lže |
| 11–12 | dílna, hřbitov | `#33302E` | `#7A6A55` | `#E2B86B` | `#CC9870` | `#8FA7B0` studené prsty | první chlad v teplém |
| 13–14 | rozhlas, vila | `#3A2F2A` | `#94683F` | `#EBC27A` | `#D8A277` | `#D8332B` VYSÍLÁME | rozhlas je teplý chaos, vila tatáž hnědá, ale naleštěná |
| 15–16 | čerpačka, dílna | `#22282A` | `#59605A` | `#E0A24A` | `#C48E66` | `#D8332B` kontrolka | jedna lampa v rezavé tmě |
| 17 | majáles, květen 2002 | `#56432F` | `#D09A4C` | `#FBE3A2` | `#E3AF84` | `#4E8FB3` krepové vlny | nejveselejší obraz a nejhorší scéna |
| 18 | most, 1:10 | `#0F1722` | `#28394C` | `#BFCDD2` | `#A38B7D` | `#3F6A99` | po majálesu má modrá bolet |
| 19–20 | velká voda, pohřeb, srpen 2002 | `#3E3A30` | `#8C8259` | `#D8CDA0` | `#CB9B78` | `#D9A32E` okrový hasičský vůz | zlatá v dešti zešedne do blátivé |
| 21–24 | kino, bazén, taneční, Vánoce | `#4A2F26` | `#B8743A` | `#FFD58C` | `#E8B085` | `#58B8A4` neon | nejteplejší část filmu |
| 25 | most, 1:55 | `#0F1722` | `#2B3B4E` | `#D6D2BC` | `#AD9280` | `#F0B52C` | lampa je o stín teplejší, než má být |
| 26 | kino a střecha, duben 2003 | `#3B2836` | `#A9693F` | `#FFE0A0` | `#EDB78B` | `#58B8A4` celý neon | vrchol; tolik barev najednou už nikdy nebude |
| 27–28 | kopec, most, červen 2003 | `#5F6B2E` | `#D3A94E` | `#FFF0B8` | `#E6B083` | `#F1C93B` kachna | plné slunce, žádné místo, kam se schovat |
| 29 | most, 2:40 | `#0D141E` | `#25364A` | `#BCCACF` | `#A0897C` | `#F0B52C` | víc černé, voda je blíž |
| 30–31 | rozhlas, čerpačka, květen 2004 | `#3A3A34` | `#9A8A60` | `#DDD0A0` | `#C99C7C` | `#D8332B` | zlatá zředěná vodou, kartičky svítí bíle |
| 32 | most, 3:50 | `#0D141E` | `#2A3A48` | `#D9E0DF` | `#A38C80` | `#F0B52C` | houpe se lampa, světlo i stíny |
| 33–34 | strojovna, vila, říjen 2003 | `#2B3133` | `#6E7470` | `#D5D6C8` | `#B99A86` | `#D8332B` | zlatá zmizí i ze žárovek |
| 35–36, 38–39 | ústav, listopad 2003 | `#7F8A89` | `#BCC6C3` | `#E6EAE6` | `#C6AFA2` | `#9DB1A2` náramek | barvu má jen to, co přinesli zvenčí |
| 37 | dílna | `#3B332C` | `#87745C` | `#CDB891` | `#BE9678` | `#8D949A` klíče | domov, ze kterého vyprchalo teplo |
| 40–41 | most, 4:55–5:20 | `#111A24` | `#33424F` | `#C9CFCB` | `#A89286` | `#C9A24B` medaile | nejmíň barev ve filmu |
| 42 | kino, leden 2005 | `#2E3340` | `#7F6A58` | `#F0C27C` | `#D6A580` | `#58B8A4` | venku modrá, uvnitř deka |
| 43–44 | náměstí, rozhlas, květen 2005 | `#54503E` | `#B99650` | `#F5DB98` | `#DDA981` | `#E8C24A` koruna | poslední den plné zlaté, i v dešti |
| 45 | most, noc 2. června 2005 | `#1F2233` | `#6A5146` | `#F4B765` | `#D9A07A` | `#FFE9B0` reflektory | teplá noc; tatáž místa jako 2011, opačný pocit |
| 46–47 | maturita, hráz | `#262E33` | `#66716E` | `#B9BFAF` | `#B8937C` | `#4E6E5A` sukno | barvu za tři minuty smyje déšť |
| 48 | kino, druhý den | `#23252D` | `#5C5A58` | `#A9A293` | `#B08E7B` | `#58B8A4` jediné V | ráno po |
| 49–52 | most, 6:35–6:50 | `#1C2731` | `#4A5A66` | `#A9B6BA` | `#A98F82` | `#D9902F` Agátina bunda | den přichází zrovna, když se nehodí |
| 53 | pod vodou | `#0E2224` | `#2F5650` | `#9FB59A` | `#8FA08C` | `#C08A45` záblesk 2001 | dvě vody přes sebe, barvy zůstanou všechny |
| 54–56 | břeh, 7:00–7:14 | `#3A4246` | `#7E8886` | `#C6CBC6` | `#C09C88` | `#D8332B` mikrofon | bez stínů, bez výmluv |
| 57–58 | sud, zbytky mostu | `#3F4A4C` | `#9AA39A` | `#F3DDB0` | `#D7AB8C` | `#E08A35` oheň | první teplé světlo v roce 2011 |
| 59 | 2018 | `#33424A` | `#86A0A6` | `#F2EEDC` | `#D8AE90` | `#2F6F8F` voda | čistý, trochu cizí den |
| 60 | korba, 1989 | `#4A4A44` | `#A39A7E` | `#FBE6B4` | `#E2B187` | `#6F7F3A` deka | tentýž obraz jako 3, tentokrát dodělaný |

**Barva tří hlavních.** Vojta je **modrá**, Agáta **okrová a mechová**, Kryštof **skořicová**. Každý si svou barvu nese celým filmem. Kryštofova slábne po každé ztrátě paměti: 2001 `#A8623A`, 2004 `#8C6A55`, 2011 `#5E534C`. Na břehu, zabalený v dece, má na sobě poprvé barvy těch druhých dvou.

---

# 3. Postavy

## 3.1 Tvary a výšky

Každého poznáš podle stínu na zdi.

| Postava | Tvar | Výška 2001 / 2005 / 2011 | Poznáš ho podle |
|---|---|---|---|
| **Vojta** | trám: rovný, široký nahoře i dole | 172 / 181 / 183 | velké ruce, vyhrnuté rukávy |
| **Agáta** | říční kámen: malá, pevná, nízké těžiště | 157 / 162 / 163 | krátké vlasy, rozkročený postoj |
| **Kryštof** | otazník: dlouhý a ohnutý | 185 / 188 / 188 | kudrny, sehnutý krk, řemínek přes prsa |
| **Bára** | blesk: samé ostré úhly | 165 / 167 / 167 | culík na stranu, sluchátka kolem krku |
| **Ondra** | hruška | 166 / 173 / 176 | kulatá ramena, moc krátké kalhoty |
| **Marek** | štít | 182 / – / – | rovná záda, ježek |
| **Ludvík** | pařez | 174 | vousy, tužka za uchem |
| **Hana** | svíčka | 171 | dlouhý krk, hodinky na klopě |
| **Bohumil** | zapnutá aktovka | 173 | uhlazený, lokty u těla |
| **Josef** | maják | 186 | čepice hrázného, dlouhý kabát |
| **Klára** | čárka: v pohybu i vsedě | 170 | oříškový drdol propíchnutý tužkou |

## 3.2 Vojta Hanák

**Silueta.** Trám. Ramena, pas a boky skoro stejně široké, dlouhé paže, velké dlaně. Stojí na celých chodidlech.
**Obličej.** Široký, klidný, s rovným čelem. Nos se ve třetině láme doleva. Husté světlé obočí, které ho prozradí: když lže, zvedne se jen pravé. Oči šedomodré `#6F8796`.
**Vlasy.** Slámové `#C9A565`, rovné, ostříhané doma. Na temeni mu trčí pramen.
**Pohyb.** Pomalu a opatrně, jako by nesl plný hrnek. Dveře zavírá za kliku. Jakmile něco padá, je rychlejší než jeho obličej: ruce už drží a výraz ještě neví.
**Lež.** Podívá se na nejbližší předmět a mluví o něm.
**Nikdy se nezmění:** velikost rukou, nos zlomený doleva, trčící pramen, vyhrnuté rukávy a modrá. Barva mu nikdy nezmizí.

#### Vojta, 3 roky (1989)

Pyžamo s modrými proužky, bosé nohy, mokré vlasy přilepené k čelu. Dlaně má i na dítě velké. Na korbě kouká na všechno, jen ne na lidi.

**Prompt na modelový list**

```
A sturdy three-year-old boy with wet straw-blond hair stuck to his forehead, one tuft sticking up at the crown, grey-blue eyes, a wide calm face, noticeably large hands, barefoot, wearing cream pyjamas with faded blue stripes, muddy to the knees. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a sturdy three-year-old boy with wet straw-blond hair, one tuft sticking up, large hands, barefoot in cream pyjamas with faded blue stripes
```

#### Vojta, 15–17 let (2001–2003)

Hlavní kostým: tátův modrák `#3F6A99`, na loktech vybledlý, rukávy vyhrnuté nad předloktí. Pod ním krémové tričko `#E4D9BF`, hnědé manšestráky `#6B4E37`, šedé plátěné tenisky. V zimě pod modrákem svetr s vysokým krkem.
*Výjimky:* 20 tmavý kabát po Ludvíkovi, 23 půjčené šedé sako a chlebíček na klopě.

**Prompt na modelový list**

```
A tall, solidly built fifteen-year-old Czech schoolboy, straight broad torso, long arms, large careful hands, wide calm face, nose bent slightly to his left, thick pale eyebrows, grey-blue eyes, home-cut straw-blond hair with one tuft sticking up at the crown, wearing a faded blue cotton work jacket with sleeves rolled above the forearms, cream T-shirt, brown corduroy trousers, grey canvas sneakers. Stands evenly on both feet, slightly apologetic. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a tall solid fifteen-year-old boy with home-cut straw-blond hair, one tuft sticking up, nose bent slightly to his left, large hands, faded blue work jacket with rolled sleeves, cream T-shirt, brown corduroys
```

#### Vojta, 18–19 let (2004–2005)

Povyrostl a modrák je mu v ramenou těsný; nechce nový. Pod ním kostkovaná flanelka, límec na jedné straně přehnutý naruby. Vlasy o prst delší, náznak strniště.
*Výjimky:* 46 bílá košile a kravata uvázaná na třetí pokus.

**Prompt na modelový list**

```
A tall broad-shouldered nineteen-year-old Czech young man, straight torso, long arms, large careful hands, wide calm face with faint stubble, nose bent slightly to his left, thick pale eyebrows, grey-blue eyes, slightly overgrown straw-blond hair with one tuft sticking up, wearing a faded blue cotton work jacket too tight at the shoulders with sleeves rolled up, a grey and cream checked flannel shirt with one collar tip folded inside out, dark brown work trousers, worn leather boots. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a broad nineteen-year-old young man with overgrown straw-blond hair, one tuft sticking up, nose bent slightly to his left, large hands, tight faded blue work jacket with rolled sleeves, checked flannel shirt with one collar tip folded inside out
```

#### Vojta, 25 let (2011)

Statik. Pletený svetr námořnické modři `#34506F`, rukávy pořád vyhrnuté, pod ním krémová košile, tmavé kalhoty, pevné boty. Z kapsy kouká Ludvíkův skládací metr. Kratší vlasy, dvoudenní strniště, kruhy pod očima. Většinu noci má ruce v kapsách.
*Výjimka:* březen 2011 (40), plátěná bunda s beránkem a modrá čepice.

**Prompt na modelový list**

```
A broad tired twenty-five-year-old man, straight solid torso, long arms, large careful hands, wide calm face with two days of light stubble, nose bent slightly to his left, thick pale eyebrows, grey-blue eyes with shadows under them, short straw-blond hair with one tuft sticking up, wearing a chunky navy-blue knitted jumper with sleeves pushed up, cream shirt collar underneath, dark trousers, sturdy brown shoes, an old yellow wooden folding ruler sticking out of his pocket. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a broad tired twenty-five-year-old man with short straw-blond hair, one tuft sticking up, nose bent slightly to his left, light stubble, large hands, chunky navy jumper with pushed-up sleeves, yellow folding ruler in his pocket
```

## 3.3 Agáta Rybová

**Silueta.** Kámen v řece. Malá, pevná, široká ramena, nízké těžiště. Stojí rozkročená, jako by podlaha mohla uplavat.
**Obličej.** Srdčitý, s výraznou bradou. Rovné černé obočí, mezi předními zuby malá mezera. Oči tmavě zelené `#4C5F45`. Usmívá se křivě, nejdřív levým koutkem.
**Vlasy.** Skoro černé `#2B2523`, krátké, za uchem se jí stáčejí ven.
**Pohyb.** Rovně, nejkratší cestou. Na druhého se dívá o vteřinu déle, než je příjemné. Potichu počítá na prstech. Boty zavazuje na dvojitý uzel.
**Bez řečí.** Když něco zamlčí, stáhne si rukáv přes ruku.
**Nikdy se nezmění:** délka vlasů nad ramena, mezera mezi zuby, rovné obočí, rozkročený postoj a okrová nebo mechová. Čepice po tátovi je v obraze v 2, 3, 5, 21, 59 a 60. V roce 2011 ji má na hlavě od 18; před skokem v 52 ji odloží na Kryštofův kabát.

#### Agáta, 3 roky (1989)

Žlutá noční košile, pletená vestička, holínky na bosých nohách. Čepice hrázného jí sahá až na nos.

**Prompt na modelový list**

```
A small sturdy three-year-old girl with short nearly black hair curling out behind the ears, straight dark eyebrows, dark green eyes, a strong little chin, wearing a pale yellow nightgown, a moss-green knitted vest, oversized rubber boots, and an adult's dark green uniform cap with a leather peak that slides down over her eyebrows. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a small sturdy three-year-old girl with short nearly black hair, straight dark eyebrows, pale yellow nightgown, moss-green vest, oversized rubber boots, a grown man's dark green peaked cap sliding over her eyes
```

#### Agáta, 15–17 let (2001–2003)

Hlavní kostým: mechový svetr `#66713F` s dlouhými rukávy, které si tahá přes dlaně, okrová sukně ke kolenům `#B98534`, tlusté punčocháče, šněrovací boty. Vlasy po bradu.
*Výjimky:* 19 velká okrová pláštěnka, 22 plavecký trikot s dlouhými rukávy a nohavicemi, 23 tmavě zelené šaty s rukávy, 27–28 krémová letní košile a tytéž boty.

**Prompt na modelový list**

```
A short, strongly built fifteen-year-old Czech schoolgirl, square shoulders, low centre of gravity, feet planted apart, heart-shaped face with a strong chin, straight black eyebrows, dark green eyes, small gap between her front teeth, chin-length nearly black hair curling outward behind the ears, wearing a moss-green knitted jumper with sleeves too long for her hands, an ochre knee-length skirt, thick dark tights, laced brown boots with double knots. Direct, unimpressed gaze. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a short sturdy fifteen-year-old girl with chin-length nearly black hair curling outward, straight black eyebrows, a small gap in her front teeth, moss-green jumper with overlong sleeves, ochre skirt, laced boots
```

#### Agáta, 18–19 let (2004–2005)

Provozní kina. Okrová manšestrová bunda `#C08A35`, mechové tričko, tmavé džíny, za pasem utěrka nebo svazek klíčů. Vlasy zastřižené po uši, vypadají rozhodnutě.
*Výjimky:* 42 kabát a čepice s bambulí, 46–48 jednoduché tmavě zelené šaty, ve 48 od bláta a s náplastí na čele.

**Prompt na modelový list**

```
A short, strongly built nineteen-year-old Czech young woman, square shoulders, feet planted apart, heart-shaped face with a strong chin, straight black eyebrows, dark green eyes, small gap between her front teeth, ear-length nearly black hair curling outward, wearing an ochre corduroy jacket, plain moss-green T-shirt, dark jeans, laced brown boots with double knots, a ring of old brass keys at her belt. Crooked half-smile starting on the left. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a short sturdy nineteen-year-old young woman with ear-length nearly black hair, straight black eyebrows, a small gap in her front teeth, ochre corduroy jacket, moss-green T-shirt, dark jeans, brass keys at her belt
```

#### Agáta, 25 let (2011)

Záchranářka. Nepromokavá bunda `#D9902F` bez nápisů, tmavý rolák, mechové kalhoty s kapsami, těžké boty. Ošlehaná tvář, vrásky od slunce, na hřbetu levé ruky bledá jizva od lana. Čepice hrázného v batohu, od 18 na hlavě. Okrová bunda musí být vidět i na šedesát kroků ve tmě.
*Výjimka:* 5 šedomodrý neopren.

**Prompt na modelový list**

```
A short, powerfully built twenty-five-year-old woman, square shoulders, feet planted apart, weathered heart-shaped face with a strong chin, straight black eyebrows, dark green eyes, small gap between her front teeth, short nearly black hair tucked behind the ears, a pale rope scar across the back of her left hand, wearing a plain ochre waterproof jacket, dark roll-neck, moss-green utility trousers, heavy boots with double knots, and an old dark green uniform cap with a cracked leather peak. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a short powerful twenty-five-year-old woman with short nearly black hair, straight black eyebrows, weathered face, plain ochre waterproof jacket, moss-green trousers, heavy boots, old dark green cap with a cracked leather peak
```

#### Agáta, 32 let (2018)

Plavčice u jezera. Tmavě zelený trikot s dlouhými rukávy, šortky, píšťalka na šňůrce. Vlasy prosolené sluncem, vrásky kolem očí. Čepice leží na ručnících.

**Prompt na modelový list**

```
A short, powerfully built thirty-two-year-old woman, square shoulders, sun-weathered heart-shaped face with laugh lines, straight black eyebrows, dark green eyes, small gap between her front teeth, short dark hair, wearing a dark green long-sleeved swim shirt and knee-length shorts, a plain whistle on a cord around her neck, a pale rope scar across the back of her left hand. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a short powerful thirty-two-year-old woman with short dark hair, straight black eyebrows, laugh lines, dark green long-sleeved swim shirt, knee-length shorts, whistle on a cord
```

## 3.4 Kryštof Valenta

**Silueta.** Otazník. Vysoký, úzký, hlava předsunutá, ramena stažená dopředu. Lokty a kolena pořád někde překážejí.
**Obličej.** Dlouhý, s vpadlými tvářemi a širokými ústy. Velké uši. Nos rovný a dlouhý. Oči světle hnědé `#A57B45`, těžká víčka, vypadá unaveně, i když není.
**Vlasy.** Husté tmavohnědé kudry `#4A3226`, vždycky moc dlouhé. V levém obočí mu chybí proužek, památka na noc 1989.
**Pohyb.** Ruce mluví dřív než on. Než řekne vtip, uhne bradou. Když se bojí, narovná se a najednou je vidět, jak je vysoký.
**Rekvizita.** Malý diktafon na koženém řemínku přes prsa, červená kontrolka. Od roku 2004 ho nosí v kapse, v roce 2011 ho nemá vůbec, jen občas sáhne tam, kde býval.
**Nikdy se nezmění:** kudrny, přerušené levé obočí, předklon a dlouhé prsty.

#### Kryštof, 5 let (1989)

Skořicový svetr s oleny přes pyžamo, papuče, diktafon v obou rukách, velký jako půlka jeho hrudníku.

**Prompt na modelový list**

```
A thin long-limbed five-year-old boy with thick dark brown curls, large ears, light brown heavy-lidded eyes, a gap in his left eyebrow with a small fresh scratch, wearing a cinnamon-brown knitted jumper over pale pyjamas and felt slippers, holding a small old black cassette recorder on a leather strap with both hands. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a thin five-year-old boy with thick dark brown curls, large ears, a gap in his left eyebrow, cinnamon-brown jumper over pyjamas, holding a small black cassette recorder on a leather strap
```

#### Kryštof, 17–19 let (2001–2003)

Hlavní kostým: skořicové manšestrové sako po dědovi `#A8623A`, vytahané v loktech, krémová košile nezastrčená, úzké tmavé kalhoty, polobotky bez ponožek. Diktafon na řemínku.
*Výjimky:* 22 tmavé plavecké šortky a tričko, 24 nové kožené rukavice.

**Prompt na modelový list**

```
A very tall, thin, stooped seventeen-year-old Czech schoolboy shaped like a question mark, head pushed forward, long expressive fingers, long face with hollow cheeks, wide mouth, large ears, heavy-lidded light brown eyes, a gap in his left eyebrow, thick overgrown dark brown curls, wearing his grandfather's cinnamon-brown corduroy jacket baggy at the elbows, untucked cream shirt, narrow dark trousers, scuffed loafers, a small black cassette recorder on a leather strap across his chest. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a very tall thin stooped seventeen-year-old boy with thick dark brown curls, large ears, a gap in his left eyebrow, baggy cinnamon corduroy jacket, cream shirt, small black cassette recorder on a leather strap across his chest
```

#### Kryštof, 19 let, ústav (říjen–listopad 2003)

Ve 33–34 vytahaný šedohnědý svetr, tři dny neholený. V 35–39 světlé ústavní pyžamo a župan `#C9CFC8`, náramek z umělé hmoty, vlasy zplihlé. Bez diktafonu; ruka ho pořád hledá na prsou.

**Prompt na modelový list**

```
A very tall, thin, stooped nineteen-year-old young man, head pushed forward, long restless fingers, long tired face with hollow cheeks and light stubble, large ears, heavy-lidded light brown eyes, a gap in his left eyebrow, flattened dark brown curls, wearing plain pale grey-green hospital pyjamas and an open dressing gown, a blank plastic wristband, felt slippers, one hand resting on his chest as if looking for something that used to hang there. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a very tall thin stooped nineteen-year-old young man with flattened dark brown curls, large ears, a gap in his left eyebrow, pale grey-green hospital pyjamas and open dressing gown, blank plastic wristband
```

#### Kryštof, 20–21 let (2004–2005)

Kancelář u otce. Tmavý oblek barvy vybledlé skořice `#8C6A55`, bílá košile, úzká kravata, kudry uhlazené vodou, které do oběda vstanou. Oblek mu sedí a on v něm ne.
*Výjimka:* 43 papírová koruna, zlatá, nakřivo.

**Prompt na modelový list**

```
A very tall, thin, slightly stooped twenty-one-year-old man, head pushed forward, long expressive fingers, long face with hollow cheeks, wide mouth, large ears, heavy-lidded light brown eyes, a gap in his left eyebrow, dark brown curls combed down with water and already springing up, wearing a well-cut dusty brown suit he looks uncomfortable in, white shirt, narrow dark tie loosened, polished shoes, a black notebook under his arm. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a very tall thin stooped twenty-one-year-old man with combed-down dark brown curls springing up, large ears, a gap in his left eyebrow, dusty brown suit, white shirt, loosened narrow tie
```

#### Kryštof, 27 let (2011)

Dlouhý šedohnědý kabát `#5E534C`, pod ním bílá košile bez kravaty, tmavé kalhoty. Nové boty, ve kterých ještě nikam nešel. Kudry poprvé pořádně ostříhané. Stojí vzpřímeně jako po cizí radě a předklon se mu vrací, až když je zaujatý. Čím víc ví, tím víc je zase otazník.
*Stavy:* od 50 bez kabátu, v 54–57 mokrý a v dece.

**Prompt na modelový list**

```
A very tall, thin twenty-seven-year-old man standing unnaturally upright, long expressive fingers, long face with hollow cheeks, wide polite mouth, large ears, heavy-lidded light brown eyes full of courteous curiosity, a gap in his left eyebrow, neatly cut dark brown curls, wearing a long grey-brown wool coat, white shirt without a tie, dark trousers, brand-new black shoes, holding an enamel mug. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a very tall thin twenty-seven-year-old man with neatly cut dark brown curls, large ears, a gap in his left eyebrow, long grey-brown wool coat, white shirt without a tie
```

#### Kryštof, 34 let (2018)

Hejtman. Tmavě modrošedý oblek, dokonalý střih, žádná skořicová. Kudry zkrocené, na spáncích první šediny. Úsměv zapíná a vypíná. Předklon se ukáže jen ve dvou vteřinách nad fotkou.

**Prompt na modelový list**

```
A very tall, thin thirty-four-year-old politician standing perfectly upright, long face with hollow cheeks, large ears, heavy-lidded light brown eyes, a gap in his left eyebrow, tamed dark brown curls greying at the temples, a practised public smile, wearing an immaculate dark slate suit, white shirt, plain grey tie, holding a slim document folder. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a very tall thin upright thirty-four-year-old man with tamed dark curls greying at the temples, large ears, a gap in his left eyebrow, immaculate dark slate suit, plain grey tie
```

## 3.5 Vedlejší mluvící postavy

#### Bára Šimková, 15–19 let (2001–2005)

**Obličej a vlasy:** ostrý nos, pihy, měděné vlasy `#B4693C` v culíku na stranu. **Kostým:** pruhovaný svetr petrolej a krém, kapsáče, sluchátka kolem krku, propiska v culíku. **Pohyb:** mluví rukama, sedá si na stoly, z místnosti odchází pozpátku. **Beze změny:** culík na levou stranu, sluchátka, pihy. V roce 2005 tentýž svetr, jen rukávy krátké.

**Prompt na modelový list**

```
A wiry, angular fifteen-year-old Czech schoolgirl, sharp nose, dense freckles, bright hazel eyes, copper hair in a high ponytail tied on her left side with a pen stuck through it, large grey headphones around her neck, wearing a petrol-blue and cream striped jumper, khaki cargo trousers, worn trainers, leaning forward mid-sentence. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a wiry freckled schoolgirl with a copper side ponytail with a pen stuck through it, large grey headphones around her neck, petrol-and-cream striped jumper, cargo trousers
```

#### Bára, 25 let (2011)

Reportérka krajského rozhlasu. Culík je níž, ale pořád na levé straně. Petrolejová větrovka, sluchátka, mikrofon s šedou pěnou a červenou kontrolkou. Boty nevhodné do bláta.

**Prompt na modelový list**

```
A wiry, angular twenty-five-year-old radio reporter, sharp nose, freckles, hazel eyes, copper hair in a low ponytail on her left side, large grey headphones around her neck, wearing a petrol-blue windbreaker, dark jeans, muddy city shoes, holding a handheld microphone with plain grey foam and one tiny red indicator light. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a wiry freckled twenty-five-year-old woman with a low copper side ponytail, large grey headphones around her neck, petrol-blue windbreaker, microphone with plain grey foam
```

#### Ondra Kučera, 15–19 let (2001–2005)

**Obličej a vlasy:** kulatý, ruměný, odstálá brada, hnědé vlasy podle hrnce. **Kostým:** kostkovaná košile v zemitých barvách, kšandy, kalhoty nad kotníky. **Pohyb:** pořád něco nese a něco shodí. **Beze změny:** kšandy a neochvějná důstojnost. *Výjimky:* řepa z papíru a lepidla (17 a 43, řepa je bílá cukrovka se zeleným chrástem), 23 bratrovo sako, 45 bratrovo auto.

**Prompt na modelový list**

```
A pear-shaped, round-faced fifteen-year-old Czech schoolboy with ruddy cheeks, a bowl-cut of mid-brown hair, serious round brown eyes, wearing an earth-toned checked shirt, wide brown braces, trousers that end above his ankles, heavy shoes, carrying a coil of cable with great dignity. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a pear-shaped round-faced schoolboy with ruddy cheeks and a brown bowl-cut, earth-toned checked shirt, wide brown braces, trousers too short
```

#### Ondra, 25 let (2011)

Střelmistr. Zeleno-žlutá reflexní vesta přes tytéž kšandy, přilba, desky s papíry, baterka. Knír, který mu nikdo nepochválil.

**Prompt na modelový list**

```
A stout, round-faced twenty-five-year-old demolition foreman with ruddy cheeks, a small earnest moustache, short brown hair, serious round brown eyes, wearing a plain yellow-green high-visibility vest over a checked shirt and wide brown braces, a scuffed white hard hat, work trousers, holding a clipboard and a torch. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a stout round-faced twenty-five-year-old man with a small moustache, plain yellow-green high-visibility vest over a checked shirt and brown braces, white hard hat, clipboard
```

#### Marek Doležal, 18–19 let (2001–2002)

**Obličej a vlasy:** hranatá čelist, ježek barvy písku, unavené laskavé oči, odřený nos. **Kostým:** olivová bunda dobrovolného hasiče bez nápisů, bílé tričko. **Pohyb:** klidně, nikam nechvátá, první vleze do vody. **Beze změny:** rovná záda. V 19 lano kolem pasu a pláštěnka.

**Prompt na modelový list**

```
An athletic, straight-backed eighteen-year-old Czech young man, square jaw, scraped nose, tired kind grey eyes, sand-coloured crew cut, wearing a plain olive volunteer firefighter's jacket without markings, white T-shirt, dark work trousers, heavy boots, a coil of thick rope over his shoulder. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
an athletic straight-backed eighteen-year-old with a sand-coloured crew cut, square jaw, plain olive volunteer firefighter's jacket, coil of rope over his shoulder
```

#### Ludvík Hanák, 38–54 let (1989–2003)

**Obličej a vlasy:** krátké rezavě hnědé vousy, čím dál šedivější, vrásky od smíchu, silné brýle v kapse. **Kostým:** kožená zástěra přes modrák, z něj jednou bude Vojtův. **Pohyb:** měří okem, krátké kroky. **Beze změny:** tužka za uchem, skládací metr. 1989 bez šedin, místo zástěry vaťák.

**Prompt na modelový list**

```
A short, stump-solid fifty-year-old Czech carpenter, thick forearms, trimmed greying russet beard, deep laugh lines, warm brown eyes, thinning hair, a flat pencil behind his right ear, wearing a worn brown leather apron over a faded blue work jacket, dark trousers dusted with sawdust, holding an old yellow wooden folding ruler. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a short stump-solid fifty-year-old carpenter with a greying russet beard, flat pencil behind his ear, brown leather apron over a faded blue work jacket, yellow folding ruler
```

#### Hana Hanáková, 44–46 let (2002–2003)

**Obličej a vlasy:** úzký, dlouhý krk, světlé vlasy prokvetlé stříbrem ve volném uzlu. **Kostým:** šedozelený svetr na knoflíky, zástěra; ve službě totéž pod světlým pláštěm. **Pohyb:** tichá, objeví se ve dveřích a nikdo neví, od kdy tam je. **Beze změny:** sesterské hodinky připnuté na klopě a svazek klíčů.

**Prompt na modelový list**

```
A tall, slender forty-five-year-old Czech nurse with a long neck, narrow thoughtful face, pale blue eyes, ash-blond hair streaked with silver in a loose knot, wearing a grey-green buttoned cardigan over a plain cream dress, flat shoes, a small nurse's fob watch pinned to her chest, a bunch of steel keys in one hand. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a tall slender forty-five-year-old woman with ash-blond hair in a loose knot, long neck, grey-green cardigan, small nurse's fob watch pinned to her chest
```

#### Bohumil Valenta, 45–59 let (1989–2003)

**Obličej a vlasy:** hladce oholený, úzké rty, prošedivělé vlasy s pěšinkou jako podle pravítka, brýle s tenkou obroučkou. Synovy uši. **Kostým:** ocelově šedý oblek, svetrová vesta, propiska v kapse. **Pohyb:** lokty u těla, předměty rovná do pravého úhlu. **Beze změny:** při strachu ztuhne, nikdy nekřičí. 1989 gumový plášť přes oblek.

**Prompt na modelový list**

```
A neat, compact fifty-eight-year-old Czech dam director, elbows held close to his body, clean-shaven, thin lips, large ears, silver hair with a ruler-straight side parting, thin steel-rimmed glasses, frightened grey eyes behind a composed face, wearing a steel-grey suit, knitted grey waistcoat, plain dark tie, a pen in his breast pocket. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a neat compact fifty-eight-year-old man with a ruler-straight silver side parting, thin steel-rimmed glasses, large ears, steel-grey suit with knitted waistcoat
```

#### Josef Ryba, 34 let (1989)

**Obličej a vlasy:** Agátina brada a obočí, tmavé vlasy, vousy tři dny staré. **Kostým:** dlouhý gumový plášť, tmavě zelená čepice s koženým štítkem, baterka. **Pohyb:** velké kroky, předkloněný do větru. **Beze změny:** čepice, kterou odloží jen jednou, na hlavu dcery.

**Prompt na modelový list**

```
A tall, broad thirty-four-year-old Czech dam keeper leaning into the wind, strong chin, straight black eyebrows, dark stubble, dark green eyes, nearly black hair, wearing a long wet dark rubberised raincoat, heavy boots, a dark green uniform cap with a leather peak and no badge, holding a big old metal torch. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a tall broad thirty-four-year-old man with straight black eyebrows and dark stubble, long wet rubberised raincoat, dark green peaked cap, metal torch
```

#### Klára Součková, 27 let (2011)

**Obličej a vlasy:** kulaté tváře, olivová pleť, oříškové vlasy v drdolu, propíchnutém tužkou, výrazné obočí. **Kostým:** měkký broskvový svetr, legíny, tlusté ponožky; venku dlouhá prošívaná bunda. **Pohyb:** nikdy jen nestojí, u řeči něco dojídá. **Beze změny:** tužka v drdolu, bloček v kapse, široký smích.

**Prompt na modelový list**

```
A lively twenty-seven-year-old emergency dispatcher with round cheeks, olive skin, strong dark eyebrows, dark brown eyes, hazelnut hair in a messy bun held by a pencil, wearing a soft peach-coloured oversized jumper, dark leggings, thick grey socks, a small yellow notepad sticking out of her pocket, eating while she talks. Character model sheet, the same person in every view: full-body front, three-quarter and back views side by side, plus two head close-ups, one neutral and one mid-laugh. Hand-painted gouache animation design, bold readable silhouette, flat colour shapes with visible dry-brush texture, thin uneven dark contour, simplified face with small dark eyes and expressive eyebrows, slightly oversized five-fingered hands, matte paper grain, plain warm grey background, even soft light, 16:9. Original character, no text, no logos.
```

**Fráze identity**

```
a lively twenty-seven-year-old woman with round cheeks, olive skin, hazelnut hair in a messy bun held by a pencil, oversized peach jumper, yellow notepad in her pocket
```

## 3.6 Hlasy, siluety a jednorázové tváře

Modelový list nepotřebují. Platí pro ně pravidlo: jeden tvar, jeden předmět, žádné rysy.

| Kdo | Scény | V obraze |
|---|---|---|
| Řidič náklaďáku s řepou | 9, 10 | loket v okýnku, čepice s kšiltem |
| Policista | 10 | baterka a deska s papíry na silnici, vždycky proti světlu |
| Doktorka | 34, 35 | ruka s perem, manžeta pláště |
| Kluk na alegorickém voze | 17 | cizí papírová čepice, papírové kolo |
| Matka s dítětem v chatce | 19 | dva tvary pod jednou dekou |
| Kněz, nosiči | 20 | bílé rukavice se stínem |
| Čtyři důchodci a pes | 42 | pět dek, dvoje uši |
| Zkušební komise | 46 | troje brýle nad zeleným suknem |
| Kolega záchranář | 5 | velké tělo v neoprenu |
| Reportéři | 56 | blesky a obrysy |
| Holčička v plavkách | 59 | trikot s dlouhými rukávy, dva copánky, zblízka jen oči |

## 3.7 Kdo je v které scéně v jakém modelu

| Model | Scény |
|---|---|
| Děti 1989 | 1 (Kryštof, Vojta), 2 (Agáta), 3, 60 |
| Vojta 2001–03 | 8–13, 16, 17, 19, 20, 23, 24, 26–28, 36–39 |
| Vojta 2004–05 | 30, 31, 42–48 |
| Vojta 2011 | 4, 7, 18, 25, 29, 32, 40, 41, 49–58 |
| Agáta 2001–03 | 8, 12, 13, 17, 19–24, 26–28, 35 |
| Agáta 2004–05 | 42–48 |
| Agáta 2011 | 5, 7, 18, 25, 29, 32, 40, 41, 49–58 |
| Agáta 2018, Kryštof 2018 | 59 |
| Kryštof 2001–03 | 8–10, 13–15, 17, 20–22, 24, 26 |
| Kryštof ústav | 33–36, 38, 39 |
| Kryštof 2004–05 | 31, 42 (jen v autě), 43, 45–47 |
| Kryštof 2011 | 6, 7, 18, 25, 29, 32, 40, 41, 49–57 |

---
# 4. Místa

Čtrnáct opakovaných lokací a čtyři malé sety. U každé nejdřív vygenerovat hlavní prázdný pohled, schválit ho a další úhly dělat z něj jako z reference. Prompty jsou schválně bez lidí.

**Mapa Jílového Brodu.** Řeka Jílovka teče zleva doprava. Proti proudu a výš stojí přehrada Hrádek, vidět je z každé otevřené lokace jako tenká světlá čára mezi kopci. Pod ní louka s kopcem, potom čerpačka na břehu, starý most, dolní město s náměstím a kinem. Škola, hřbitov a vila stojí nahoře, kam voda v roce 1989 nedošla. Hanákova dílna je na druhém břehu, a proto Vojta chodí přes most.

### 4.1 Starý most, řeka a břeh

*Scény 3, 6, 7, 9, 10, 18, 25, 28, 29, 32, 40, 41, 45, 49–58, 60*

**Rozvržení.** Železný příhradový most na dvou betonových pilířích, sto dvacet kroků dlouhý, jeden jízdní pruh. Nýtované oblouky po stranách sahají dospělému po ramena, takže se přes ně dá opřít. Vlevo cesta k dílně a parkoviště u závory, vpravo cesta do města. Uprostřed jediná lampa na šikmém rameni. Vpravo, šedesát kroků od Vojty, dřevěný kolík přivázaný k zábradlí, u něj Agátina lucerna. Pravý pilíř má od roku 2001 prasklinu od římsy k vodě a kus novějšího zábradlí. Pod ním žebřík, žlutá skříň s vypínačem a jáma po krabici. Levý břeh je pozvolný, bláto a rákos; tam všichni vylezou.

**Světlo podle času.** *Svítání 1989:* šedozlaté, řeka plná větví. *Říjen 2001:* nízké slunce zprava, lak kabiny se leskne. *Červen 2003:* zlatá hodina, dlouhé stíny zábradlí. *Červen 2005, noc:* dva reflektory z auta proti sobě se stínem, teplý vzduch, můry. *Noc 2011:* lampa shora, všechno ostatní jen obrysy; voda stoupá v každé scéně o kus výš. *6:50:* šedé světlo bez stínů. *Ráno:* slunce skrz mlhu, polovina mostu chybí.

**Rekvizity.** Skládací stolek a židle, plechová krabice s hlínou, termoska, tři smaltované hrnky (modrý, okrový, skořicový; barvy trojice), kazetový přehrávač, dva kufry, žlutý stavební časovač, svazky žlutých kabelů, tři vysílačky. Kachna z pouti (28). Cukrovka na silnici (9).

**Prompt: most v minulosti**

```
An old narrow riveted iron truss bridge on two concrete piers crossing a wide slow river between sugar beet fields, one lane wide, shoulder-high side girders with chipped grey-green paint, one lamp post on a slanted arm in the middle, reeds on the near bank, a thin pale line of a distant dam between low hills, low golden autumn sun from the right. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: noc 2011, celek ze strany**

```
Side view of a long old riveted iron truss bridge at night over high dark water, one single lamp lit exactly in the middle making a cone of cold white light on a small folding table with three enamel mugs, a small lantern glowing far on the right end, empty darkness on the left end, yellow cables wound around two concrete piers, a wide crack in the right pier, deep blue-grey sky. Hand-painted gouache animation background, large calm flat shapes, crisp hard edges, wet surfaces, fine cold paper grain, full bleed, 16:9 composed for a 2.39:1 crop, no people, no text, no logos.
```

**Prompt: noc 2011, u stolku**

```
Close view of a small folding table on a wet bridge deck at night under one overhead lamp: a muddy rusted flat tin box, a steel thermos, three enamel mugs in blue, ochre and cinnamon with handles pointing the same way, an old cassette player, an open suitcase of cassettes, a yellow construction timer with a blank display hanging on the riveted girder behind. Hand-painted gouache animation background, large calm flat shapes, crisp hard edges, wet surfaces, fine cold paper grain, full bleed, 16:9 composed for a 2.39:1 crop, no people, no text, no logos.
```

**Prompt: po pádu**

```
A broken iron bridge at grey dawn, the left half still standing on its pier and ending in mid-air, the right half collapsed into a wide river, bent girders above the surface, mist, reeds and mud on the near bank, a plank fire in an oil drum, soft shadowless light with the first warm strip on the water. Hand-painted gouache animation background, large calm flat shapes, crisp hard edges, wet surfaces, fine cold paper grain, full bleed, 16:9 composed for a 2.39:1 crop, no people, no text, no logos.
```

**Prompt: pod vodou, 53**

```
Underwater view of a murky green-grey river bed, a slab of bridge deck and one bent iron railing lying in silt, drifting black cassette tape ribbons and sheets of paper, pale daylight filtering from the surface far above, a faint patch of golden light on one side. Hand-painted gouache animation background, large calm flat shapes, crisp hard edges, wet surfaces, fine cold paper grain, full bleed, 16:9 composed for a 2.39:1 crop, no people, no text, no logos.
```

### 4.2 Hráz Hrádek a strojovna

*Scény 1, 33, 40 (vzpomínka), 47*

**Rozvržení.** Rovná betonová koruna, široká jako jedno auto, s nízkým železným zábradlím. Vlevo klidné jezero, vpravo hluboko dole město. Uprostřed hranatá strojovna: jedna místnost, dlouhý pult s budíky, okno na přeliv, železné schody. Venku u stavidla velké litinové kolo a hladká ocelová deska, na které zůstaly otisky malých dlaní. Na vzdáleném konci lávka, která se v roce 2005 utrhne.

**Světlo podle času.** *Noc 1989:* dvě stropní žárovky, za oknem tma a pěna. *Říjen 2003:* zářivka, stíny jen pod pultem. *Březen 2011:* bílé ledové ráno, sníh má modré stíny, aby se nepletl s papírem. *Červen 2005:* bouře, obrysy mizí v dešti, blesk jen jednou.

**Rekvizity.** Kniha služeb s vytrženým listem, pult s páčkami, krabice starých pásek, gumový plášť na věšáku.

**Prompt: strojovna 1989**

```
Interior of a small 1980s dam control room at night, long grey-green steel console with round dials and levers, two bare bulbs under metal shades, a wide wet window with foaming water below, a rubber raincoat on a hook, a blanket nest for a sleeping child under the console, iron stairs. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: koruna v bouři 2005**

```
The long straight concrete crest of a dam in a heavy summer storm, low iron railing, a big cast-iron sluice wheel beside a smooth steel plate, a broken steel footbridge hanging at the far end, dark lake on the left, a deep misty valley with a small town on the right, slanting rain, desaturated grey-green light. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.3 Náměstí

*Scény 2, 17, 43*

**Rozvržení.** Svažité náměstí ve tvaru lichoběžníku, dole kino, nahoře radnice se zvonicí. Podloubí na levé straně, kašna, dlažba s kanálem uprostřed. Na domech ve výšce prvního patra vede tenká čára s letopočtem, kam sahala voda; letopočet doplnit v postprodukci.

**Světlo podle času.** *Noc 1989:* šest lamp, které zhasínají zdola nahoru. *Majáles 2002:* poledne, lampiony a praporky bez nápisů. *Květen 2005:* slunce a uprostřed scény liják, dlažba zlátne i mokrá.

**Rekvizity.** Alegorický vůz s papírovým kolem hráze a modrými krepovými vlnami, mikrofon na stojanu, kanystr na drobné, papírová koruna.

**Prompt: majáles 2002**

```
A sloping small-town Czech square on a sunny May day, pastel baroque and plain townhouses with an arcade on the left, a fountain, a small cinema at the lower end, a town hall with a bell tower at the top, strings of paper lanterns and blank pennants, a parade cart decorated with blue crepe-paper waves and a big paper wheel, a microphone on a stand. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: noc povodně 1989**

```
The same sloping small-town square at night seen from a rooftop, black water covering the lower half, six street lamps with only the upper two still lit and reflected in the water, a bell tower silhouette, floating crates, deep blue-black sky. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.4 Gymnázium: chodba a učebna

*Scény 8, 46*

**Rozvržení.** Dlouhá chodba v prvním patře, vysoká okna vlevo, dřevěné skříňky vpravo, na konci dvoukřídlé dveře. Podlaha z teraca. Maturitní učebna: tři stoly do U, zelené sukno, tabule, okno s výhledem k hrázi. Troje různé dveře, kterými každý vyběhne jinam.

**Světlo podle času.** *Září 2001:* ranní pruhy slunce kolmo přes chodbu, prach. *Červen 2005:* poledne, za oknem během scény potemní; zelené sukno je nejsytější barva.

**Rekvizity.** Nástěnka, houba od tabule, skříňka s kresbou stavidla křídou, tři páry brýlí komise.

**Prompt: chodba 2001**

```
A long upper-floor corridor of an old Czech grammar school, tall windows on the left throwing slanted stripes of morning sun across a speckled terrazzo floor, a row of worn wooden lockers on the right, a cork noticeboard with blank papers, double doors at the far end, dust floating in the light. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: maturitní učebna 2005**

```
An old classroom prepared for an oral exam, three tables in a U shape covered with deep green cloth, one empty chair facing them, a clean blackboard, tall windows with a view to a distant dam under a darkening storm sky, three different doors standing half open. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.5 Školní rozhlas

*Scény 13, 30, 44*

**Rozvržení.** Bývalý kabinet pod schodištěm, strop je šikmý. Pult s mixem, dva mikrofony, gauč bez nohou, skříň, na které sedává Agáta, polička s krabicemi pásek. Kruhové okénko do chodby. Nad dveřmi obdélníková kontrolka, která svítí červeně.

**Světlo podle času.** Vždycky jedna stolní lampa a pruh z okénka. *2002:* oranžová a přeplněná. *2004:* tatáž, ale řidší, polovina židlí prázdná. *2005:* holé zdi, světlé obdélníky po plakátech.

**Rekvizity.** Kazety, kabely, chléb v mastném papíru, plochá plechová krabice od filmu, tři obálky a jedna propiska.

**Prompt: rozhlas 2002**

```
A tiny school radio studio in a former store room under a staircase, sloping ceiling, a cluttered wooden desk with an old mixing board and two microphones, a legless sofa, a tall cupboard, shelves of tape boxes, tangled cables, egg-carton soundproofing, a round window to a corridor, one warm desk lamp, a small rectangular red on-air light with no lettering above the door. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.6 Tělocvična

*Scény 23*

**Rozvržení.** Parkety s barevnými čarami, žebřiny podél stěn, malé pódium s oponou. Stůl s chlebíčky přesně naproti vchodu, aby měl Vojta kam couvat.

**Světlo podle času.** *Listopad 2002:* papírové girlandy, zrcadlová koule půjčená z hospody a dva reflektory. Uprostřed parketu teplá louže světla, kraje v hnědé tmě.

**Rekvizity.** Mísy s chlebíčky, gramofon, ubrousky složené do vějířů.

**Prompt: taneční 2002**

```
A school gymnasium decorated for a ballroom dancing evening, wooden floor with faded court lines, wall bars on both sides, handmade paper garlands, a small mirror ball throwing soft amber spots, a long table with trays of open sandwiches and folded napkins at the back, a small stage with a curtain, warm light in the middle and brown shadows at the edges. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.7 Kino Vesna

*Scény 2 (střecha), 21, 26, 42, 48*

**Rozvržení.** Funkcionalistická kostka s oblým rohem na dolním konci náměstí. *Foyer:* půlkruhová pokladna s mosaznou zásuvkou, dlaždice, pět vypínačů vedle dveří. *Sál:* dvě stě deset dřevěných sklopných sedadel, plátno se záplatou v rohu, promítací kabina s okénkem. *Střecha:* plochá, nízké zábradlí, zezadu konstrukce neonu. Neon má pět písmen, barva mátová `#58B8A4`; rozsvěcí se a zhasíná po jednom, V je první i poslední. Písmena doplnit v postprodukci.

**Světlo podle času.** *Září 2002:* prach a jeden pruh ze dveří. *Duben 2003:* kužel promítačky, plný sál, potom noc na střeše v mátovém protisvětle. *Leden 2005:* modrý mráz venku, uvnitř dech u pusy. *Červen 2005, druhý den:* popelavé světlo, bláto po kotníky, svítí jediné písmeno.

**Rekvizity.** Čepice v zásuvce pokladny, účetní kniha, kýbl od popcornu, deky, pes, starý kotel a potom nový radiátor.

**Prompt: foyer**

```
The foyer of a small 1930s functionalist cinema, curved wooden ticket booth with a brass cash drawer, cream and moss-green tiles, five old light switches beside glass doors, empty blank poster frames, warm bulbs, dust in a shaft of evening light from the street. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: sál**

```
A small old cinema auditorium with rows of folding wooden seats, a projector beam full of dust crossing the dark from a little booth window, a white screen with a carefully sewn patch in one lower corner, moss-green walls, cinnamon curtain. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: střecha 2003**

```
A flat cinema rooftop on a mild April night, low railing, the back of a mint-green neon sign on a metal frame glowing along the edge, a bucket of popcorn, a rumpled brown jacket spread on the roofing felt, a quiet empty small-town square below, dark hills and a thin pale line of a dam in the distance. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.8 Hanákova dílna a dvůr

*Scény 11, 16, 24, 37*

**Rozvržení.** Stodola přestavěná na truhlárnu: hoblice uprostřed, okno nad ní, vrata do dvora. Vzadu dveře do kuchyně, takže při Vánocích stojí stůl napůl v dílně. Dvůr je dlouhý a úzký; od vrat k dřevěnému kolíku na konci je přesně šedesát kroků.

**Světlo podle času.** *Říjen 2001:* jedna žárovka nad hoblicí. *Duben 2002:* mokré jarní světlo z okna. *Vánoce 2002:* svíčky, venku modrý sníh. *Listopad 2003:* odpolední šeď, piliny neletí, leží.

**Rekvizity.** Tesařský zápisník, skládací metr, pařez se sekerou, kytara, pět židlí a jedna bedna, klíče na hoblinách.

**Prompt: dílna**

```
A carpenter's workshop in a converted Czech barn, heavy workbench under a window, curls of wood shavings, hand planes and saws on the wall, planks stacked on trestles, a bare bulb, a half-open door to a small kitchen, big barn doors open to a long narrow yard with a single wooden peg in the grass at its far end. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: Štědrý večer 2002**

```
The same workshop on Christmas Eve, a table for six squeezed between the workbench and a kitchen door, five mismatched chairs and one crate, candles, plates, a small fir tree with straw ornaments, a guitar, blue snow and a parked dark car seen through the window. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.9 Bazén

*Scény 22*

**Rozvržení.** Městské lázně z třicátých let: jeden bazén, galerie na sloupech, dřevěné kabinky, skleněný strop. Schody do vody v mělkém rohu vlevo.

**Světlo podle času.** *Říjen 2002, večer:* svítí jen světla pod hladinou, na stropě se vlní odlesky.

**Rekvizity.** Píšťalka na háčku, plavecké desky, dva ručníky, okrový a skořicový.

**Prompt: bazén**

```
A small 1930s municipal swimming bath at night, one rectangular pool lit only from under the water, a gallery on slender columns, a row of wooden changing cabins, a glass roof with ripples of light, wide tiled steps leading into the shallow corner, pale green tiles. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.10 Čerpací stanice

*Scény 15, 31*

**Rozvržení.** Cihlový domek na břehu, jedna místnost se dvěma mrtvými čerpadly a zapuštěnou jímkou. Dveře, jedno zakalené okno k řece. Uvolněná cihla vedle okna, ve výšce prsou. V roce 2004 visí od dveří po zadní zeď provázky.

**Světlo podle času.** *Únor 2002:* petrolejka, rezavá tma, pára od pusy. *Květen 2004:* venku plné slunce, uvnitř pruhy skrz prkna; bílé kartičky chytají všechno světlo.

**Rekvizity.** Kazeta nad lampou, lepicí páska, v 2004 stěna kazet, volant z náklaďáku, různě jdoucí hodiny, bílé kartičky, fotka ze střechy s kroužkem, židle s ústavním náramkem.

**Prompt: útočiště 2002**

```
A small abandoned brick pumping station by a river at night, two dead cast-iron pumps with peeling green paint, a paraffin lamp on a crate with a cassette hanging above it to dry, a stool, one cloudy window, a loose brick in the wall, frost on the pipes, rust-coloured shadows. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: místnost děr 2004**

```
The same brick pumping station in daytime two years later, the back wall covered with rows of blank white index cards, strings stretched under the ceiling from the door to the far wall, shelves full of cassettes, many old clocks each showing a different time, a truck steering wheel on a hook, one empty chair with a pale plastic wristband over its back, thin bars of sunlight through wooden boards. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.11 Ústav

*Scény 35, 36, 38, 39*

**Rozvržení.** *Pokoj:* postel na středu, stolek, dveře s klikou zevnitř (na dosah nohy od postele), okno se sítí, strop z panelů. *Návštěvní místnost:* dva stoly, prosklené dveře, ve kterých se odráží, kdo odchází. *Brána:* zídka, plot, vrátnice s okénkem; okno pokoje je vidět z brány. Tentýž pokoj je v 39 nemocniční, jen s otevřenými závěsy.

**Světlo podle času.** *Den:* bez stínů. *Noc 38:* jediná lampa u postele, potom ani ta. *Ráno 39:* poprvé měkký pruh slunce, který nikomu nepatří.

**Rekvizity.** Náramek, popruhy, svazek Haniných klíčů, účetní desky, půlka chleba, dva hrnky z umělé hmoty.

**Prompt: pokoj**

```
A sparse institutional bedroom, one metal bed in the centre, a small bedside table, a plain door with a handle close to the bed, a window with fine mesh, a panelled ceiling, off-white walls with a grey-green tint and one empty nail hole, everything evenly lit. Hand-painted gouache animation background, very flat pale shapes, ruler-straight thin grey contours, almost no shadows, smooth paper, static frontal composition, 16:9, no people, no text, no logos.
```

**Prompt: brána**

```
The front gate of a plain institutional building on a flat grey November day, a low stone wall, a tall simple fence, a small gatehouse with a window, a long pale facade with one open curtain on the first floor, bare trees, half a loaf of bread wrapped in paper on the wall. Hand-painted gouache animation background, very flat pale shapes, ruler-straight thin grey contours, almost no shadows, smooth paper, static frontal composition, 16:9, no people, no text, no logos.
```

### 4.12 Hřbitov

*Scény 12, 20*

**Rozvržení.** Svah nad městem, kamenná zeď, dvě lípy. Josefův hrob je poslední v řadě a stojí trochu stranou; Markův bude ve stejné řadě o šest míst dál. Z cesty je vidět hráz.

**Světlo podle času.** *Listopad 2001:* nízké chladné slunce těsně před tmou, mlha u země. *Srpen 2002:* mokré dusno, zlatá zešedlá deštěm.

**Rekvizity.** Kbelík, kartáč, ředidlo, svíčky v okrových sklech, věnce s modrými stuhami, mikrofon s vytaženou zástrčkou. Nápis VRAH v postprodukci.

**Prompt: listopad 2001**

```
A small hillside cemetery above a Czech town at cold November dusk, a low stone wall, two bare linden trees, one plain grey gravestone set slightly apart with smeared dark paint and a bucket and brush beside it, ground mist, candle glasses glowing ochre on other graves, a distant dam on the horizon. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.13 Vila Valentových

*Scény 14, 34*

**Rozvržení.** Hranatá podniková vila z šedesátých let nad městem: velká okna, dřevěné obklady, všechno do pravého úhlu. Jídelna s dlouhým stolem, na kterém je prostřeno jen na obou koncích. Za posuvnými dveřmi pracovna.

**Světlo podle času.** *Leden 2002:* medové obklady, lampa přesně nad středem stolu, kde nikdo nesedí. *Říjen 2003:* tatáž místnost bez medu, jen dřevo a zářivka z kuchyně.

**Rekvizity.** Vysvědčení s opravami tužkou, krabice starých pásek, diktafon na ubruse, kabát přes ruku.

**Prompt: jídelna**

```
The dining room of a severe 1960s modernist villa, a very long polished table with only two places set at the opposite ends, honey-coloured wood panelling, one low pendant lamp above the empty middle of the table, a wall-wide window with the night lights of a small town below, sliding doors to a study, everything aligned at right angles. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.14 Louka s kopcem

*Scény 19, 27*

**Rozvržení.** Louka mezi řekou a kopcem. Dole dřevěná chatka za plotem, u cesty kůl na lano. Nad loukou travnatý kopec; z jeho vrcholu je všechno jako hračka. Na úpatí stojí kolík: od místa, kde Ludvík řeže dřevo, šedesát kroků.

**Světlo podle času.** *Srpen 2002:* déšť, hnědá voda, lidé jen jako tvary v pláštěnkách. *Červen 2003:* polední slunce, vysoká tráva, hmyz jako zlaté tečky.

**Rekvizity.** Lano, okrový hasičský vůz, koza na řezání, vlek s kládami, kachna z pouti.

**Prompt: velká voda 2002**

```
A flooded river meadow in steady summer rain, brown water covering fences up to their tops, a small wooden cottage standing in water up to its windows, a thick rope tied to a post in the foreground stretching towards it, an ochre fire truck on a muddy road, grey-gold light. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

**Prompt: pohled z kopce 2003**

```
A wide high view from a grassy hilltop on a hot June noon, a tiny meadow below like a toy set, a small sawhorse, a loaded timber trailer on a slope, a river and an iron bridge in the distance, tall yellow grass and a single wooden peg in the near foreground. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

### 4.15 Malé sety

Každý má jeden až dva úhly.

#### Byt v Praze

*Scéna 4.* Malá kuchyň v činžáku, okno do dvora. Lednice polepená žlutými lístky, na nich jen čárky; čitelný je jediný, prázdný. Žárovka nad stolem, zbytek modrý.

```
A small lived-in kitchen in an old Prague apartment at evening, a fridge covered with small blank yellow notes, a table for two, a warm pendant bulb, a window to a blue courtyard with other lit windows, a paper-wrapped sandwich on the counter. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

#### Skotské pobřeží a kuchyň

*Scéna 5.* Černé kameny, dlouhý příboj, záchranářská loděnice. Kuchyň s policí diářů, hřbet vedle hřbetu, bez čísel.

```
A cold rocky Scottish shore in daylight, long grey-green surf, wet black stones, a small plain lifeboat shed, low clouds, clean pale light. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

#### Korba náklaďáku

*Scéna 3, 60.* Dřevěné bočnice, mokrá plachta, jedna mechová deka. 3 je snímaná zvenku a s bílým místem kolem Bohumila, 60 zevnitř a domalovaná do kraje.

```
The wooden flatbed of an old Czechoslovak truck at misty dawn, a wet canvas cover rolled back, one moss-green wool blanket, a rope, a muddy road through beet fields and an iron bridge ahead, tired grey-gold light. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

#### Nový most a jezero, 2018

*Scéna 59.* Prostý bílošedý betonový most, modrá páska. O střih dál molo, mělčina s bójkami (okrovými) a zeď s pamětní deskou, text v postprodukci.

```
A calm reservoir beach below a concrete dam on a bright summer day, a wooden pier, ochre buoys marking a shallow swimming area, a stone wall with one blank bronze plaque, a pile of towels, a simple new pale concrete bridge in the distance. Hand-painted gouache animation background, layered flat shapes, visible dry-brush texture, soft lost edges, matte rough paper grain, 16:9, no people, no text, no logos.
```

---

# 5. Kontrola před výrobou

Každý záběr projde těmito otázkami. Stačí jedno ne a dělá se znovu.

1. Pozná se postava jen podle siluety?
2. Má Vojta nos doleva a Kryštof přerušené **levé** obočí? Video modely rády zrcadlí.
3. Je v obraze něco červeného, co není kontrolka?
4. Je tam bílá bez stínu, která nemá znamenat zapomnění?
5. Stojí v noci Vojta vlevo a Agáta vpravo?
6. Mají ruce pět prstů a drží opravdu to, co mají držet?
7. Přidal model sám od sebe text, záři nebo jizvu?
8. Sedí kostým s tabulkou v 3.7?

**Pořadí modelových listů.** Nejdřív trojice 2011 a 2001–03, protože nesou většinu filmu. Potom lampa, stolek a tři hrnky (4.1), protože se k nim vrací jedenáct scén. Teprve potom zbytek.
