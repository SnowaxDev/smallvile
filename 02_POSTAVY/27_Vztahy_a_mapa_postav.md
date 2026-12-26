# Vztahy a mapa postav

Kdo ke komu patří, kdo s kým bojuje a jak se to během deseti sezon mění. Nejdřív tři mapy podle období, potom dvanáct vztahových oblouků po fázích, osm kratších vazeb a nakonec srovnávací tabulka. Podrobnosti k jednotlivým lidem jsou v jejich vlastních souborech.

**Jak číst mapy:** plná čára bez šipky je příbuzenství nebo manželství, plná šipka spojenectví, přátelství či láska, čárkovaná šipka nepřátelství, zrada nebo manipulace. Kód u čáry označuje epizodu, kde se vztah ustaví nebo zlomí.

## Mapa 1: sezony 1–3 (Smallville)

Svět je malý: dvě rodiny, jedna střední škola a tajemství, o kterém kromě rodičů dlouho ví jen Pete (S02E03).

```mermaid
graph LR
  subgraph kentovi["Kentovi"]
    jonathan["Jonathan Kent"]
    martha["Martha Kent"]
    clark["Clark Kent"]
  end
  subgraph luthorovi["Luthorovi"]
    lionel["Lionel Luthor"]
    lillian["Lillian Luthor"]
    lex["Lex Luthor"]
    lucas["Lucas Luthor"]
    julian["Julian Luthor"]
  end
  subgraph langovi["Rodina Lany Lang"]
    lana["Lana Lang"]
    nell["Nell Potter"]
    henry["Henry Small"]
  end
  subgraph skola["Smallville High"]
    chloe["Chloe Sullivan"]
    pete["Pete Ross"]
    whitney["Whitney Fordman"]
  end
  jorel["Jor-El"]
  helen["Helen Bryce"]
  edge["Morgan Edge"]
  adam["Adam Knight"]

  jonathan ---|"manželé"| martha
  martha ---|"adoptivní syn"| clark
  jorel ---|"biologický otec"| clark
  lionel ---|"manželé"| lillian
  lillian ---|"syn"| lex
  lillian ---|"syn, S03E19"| julian
  lionel ---|"nemanželský syn, S02E15"| lucas
  nell ---|"teta"| lana
  henry ---|"biologický otec, S02E10"| lana

  clark -->|"přátelství od S01E01, roztržka S03E22"| lex
  clark -->|"pár, S02E22"| lana
  whitney -->|"přítel, S01E01"| lana
  pete -->|"zná tajemství, S02E03"| clark
  chloe -->|"neopětovaná láska"| clark
  lana -->|"spolubydlící, S02E08"| chloe
  lex -->|"obchod, S01E13"| lana
  lex -->|"manželství, S02E23"| helen

  lionel -.->|"dohoda proti Clarkovi, S02E23"| chloe
  helen -.->|"zrada, S03E02"| lex
  lionel -.->|"výmaz paměti, S03E09"| lex
  lex -.->|"podíl na zatčení, S03E21"| lionel
  lionel -->|"zaměstná ji, S02E05"| martha
  lionel -.->|"složky a kryptonit, S02E12"| clark
  jorel -.->|"síla za syna, S03E01 a S03E22"| jonathan
  edge -.->|"únos kvůli krvi, S03E02"| clark
  lionel -.->|"nasazený špeh, S03E14"| adam
  adam -.->|"podvod, S03E16"| lana
```

## Mapa 2: sezony 4–7 (rozpad starých vazeb)

Přibývají Lois, Teagueovi a Oliver. Přátelství Clarka a Lexe se mění v nepřátelství a Lana stojí postupně na obou stranách.

```mermaid
graph LR
  subgraph kentovi2["Kentovi a krev z Kryptonu"]
    jonathan2["Jonathan Kent"]
    martha2["Martha Kent"]
    clark2["Clark Kent"]
    kara2["Kara"]
  end
  subgraph luthorovi2["Luthorovi"]
    lionel2["Lionel Luthor"]
    lex2["Lex Luthor"]
    grant2["Grant Gabriel, klon Juliana"]
  end
  subgraph laneovi2["Sullivanovi a Laneovi"]
    chloe2["Chloe Sullivan"]
    lois2["Lois Lane"]
    sam2["Sam Lane"]
    lucy2["Lucy Lane"]
  end
  subgraph teagueovi2["Teagueovi"]
    genevieve2["Genevieve Teague"]
    jason2["Jason Teague"]
  end
  lana2["Lana Lang"]
  jimmy2["Jimmy Olsen"]
  oliver2["Oliver Queen"]
  fine2["Brainiac, Milton Fine"]
  zod2["Zod"]
  bizarro2["Bizarro"]

  jonathan2 ---|"manželé, do S05E12"| martha2
  martha2 ---|"adoptivní syn"| clark2
  clark2 ---|"bratranec a sestřenice, S07E02"| kara2
  lionel2 ---|"otec a syn"| lex2
  lex2 ---|"klon bratra, S07E10"| grant2
  chloe2 ---|"sestřenice, S04E01"| lois2
  sam2 ---|"dcera"| lois2
  sam2 ---|"dcera, S04E16"| lucy2
  genevieve2 ---|"syn"| jason2

  jason2 -->|"přítel, S04E01"| lana2
  clark2 -->|"pár, S05E01 a S07E03"| lana2
  lana2 -->|"sňatek pod výhrůžkou, S06E16"| lex2
  chloe2 -.->|"roztržka, S07E07"| lana2
  chloe2 -->|"spojenec, S05E01"| clark2
  jimmy2 -->|"pár, S06E01"| chloe2
  oliver2 -->|"pár, S06E03 až S06E11"| lois2
  oliver2 -->|"spojenec, S06E11"| clark2
  lionel2 -->|"náklonnost, S06E07"| martha2

  lex2 -.->|"konec přátelství, S05E02"| clark2
  lex2 -.->|"předstíraná gravidita, S06E18"| lana2
  lex2 -.->|"vražda, S07E16"| lionel2
  lionel2 -->|"zná tajemství, S05E19"| clark2
  lionel2 -.->|"vydírání, S06E16"| lana2
  lionel2 -.->|"otrava jako nátlak, S04E20"| genevieve2
  oliver2 -.->|"boj proti projektu 33.1, S06E11"| lex2
  fine2 -.->|"lest, S05E08"| clark2
  fine2 -->|"připravuje tělo, S05E22"| zod2
  zod2 -.->|"posedne ho, S05E22"| lex2
  bizarro2 -.->|"dvojník, S06E22"| clark2
```

## Mapa 3: sezony 8–10 (Metropolis a liga)

Rodinu z farmy nahrazuje tým. `[I]` Protivníci často nejdřív rozdělí samotné hrdiny: Davis tým rozštěpí v otázce zabíjení (S08E22), Zod se vtírá mezi Clarka a Lois (S09E15) a Darkseid ovládne Olivera (S10E21).

```mermaid
graph LR
  subgraph rodina3["Kentovi a Lois"]
    martha3["Martha Kent"]
    clark3["Clark Kent"]
    lois3["Lois Lane"]
    kara3["Kara"]
  end
  subgraph tym3["Watchtower a liga"]
    chloe3["Chloe Sullivan"]
    oliver3["Oliver Queen"]
    emil3["Emil Hamilton"]
    jones3["John Jones"]
  end
  subgraph luthorovi3["Luthorovi"]
    lionel3["Lionel z Earth-2"]
    lex3["Lex Luthor"]
    tess3["Tess Mercer"]
    conner3["Conner Kent, klon"]
  end
  subgraph temnota3["Temnota"]
    darkseid3["Darkseid"]
    granny3["Granny Goodness"]
    desaad3["Desaad"]
    godfrey3["Gordon Godfrey"]
  end
  jimmy3["Jimmy Olsen"]
  davis3["Davis Bloome, Doomsday"]
  zod3["Major Zod"]
  lana3["Lana Lang"]
  waller3["Amanda Waller"]
  slade3["Slade Wilson"]

  martha3 ---|"adoptivní syn"| clark3
  chloe3 ---|"sestřenice"| lois3
  lex3 ---|"nevlastní sourozenci, S10E08"| tess3
  lex3 ---|"část DNA, S10E16"| conner3
  clark3 ---|"část DNA, S10E16"| conner3
  clark3 ---|"bratranec a sestřenice, S08E08"| kara3

  clark3 -->|"pár S09E09, zásnuby S10E11"| lois3
  jimmy3 -->|"svatba, S08E10"| chloe3
  oliver3 -->|"pár S09E15, sňatek S10E15"| chloe3
  clark3 -->|"spojenci, S09E05"| oliver3
  jones3 -->|"rádce, S09E16"| clark3
  emil3 -->|"lékař a technik týmu, S09E01"| chloe3
  tess3 -->|"řídí Watchtower, S10E05"| clark3
  
  lex3 -.->|"kryptonitová bomba, S08E14"| lana3
  oliver3 -.->|"odpálí ho, S08E14"| lex3
  davis3 -.->|"vražda, S08E22"| jimmy3
  davis3 -.->|"Doomsday, S08E22"| clark3
  tess3 -.->|"nedůvěra S09E13, poměr S09E15"| zod3
  zod3 -.->|"falešný Blur, S09E15"| lois3
  waller3 -.->|"únos, S09E16"| chloe3
  slade3 -.->|"registrace vigilantů, S10E09"| oliver3
  granny3 -->|"služba"| darkseid3
  desaad3 -->|"služba"| darkseid3
  godfrey3 -->|"služba"| darkseid3
  darkseid3 -.->|"znamení Omega, S10E14"| oliver3
  lionel3 -.->|"chce její srdce, S10E22"| tess3
  lex3 -.->|"smrtelné bodnutí, S10E22"| tess3
```

---

## Milostné oblouky

### Clark a Lana: láska, kterou drží při životě mlčení

1. **Na dálku (S01–S02).** Lana nosí náhrdelník se zeleným kryptonitem, takže Clarkovi je v její blízkosti doslova zle (S01E01). K tomu ví, že její rodiče zabil meteoritický roj, s nímž přiletěl on. Ona chodí s Whitneym, a když jeho otec onemocní, Clark ji k němu sám posílá (S01E10). Po tornádu se Lana začne ptát, jak ji mohl zachránit, a on uhýbá (S02E01). Skutečným párem se stanou až v S02E22 a vydrží jim to den: v S02E23 si Clark vezme červený kryptonit a uteče.
2. **Konec bez vysvětlení (S03).** Lana ho najde v Metropolis (S03E01), po návratu domů s ní ale vztah ukončí (S03E02). V S03E08 ji poprosí, aby pohlídala Lexe, a vyplašený kůň jí rozdrtí nohu. Tentokrát si odstup vyžádá ona. Před odjezdem do Paříže ho žádá o pravdu a on jí ji slíbí, na letišti však po něm zbude jen bílá růže (S03E22).
3. **Druhý pokus (S04–S05).** Mezi ně vstoupí Jason Teague. Zlom přináší druhý meteoritický roj: Clark přijde o schopnosti a jako obyčejný člověk se s ní poprvé miluje (S05E02). Jakmile se mu síla vrátí, vrátí se i tajnosti (S05E03, S05E10). V [S05E12](../01_CHRONOLOGIE/SEZONA_05/S05E12_Reckoning.md) jí konečně řekne vše a požádá ji o ruku, Lana ještě tu noc zemře. Vrátí tedy den zpátky, znovu mlčí a ona odejde. Po Jonathanově smrti se k sobě ještě přiblíží, sežene mu například otcovy ztracené hodinky (S05E13). V S05E16 jí zalže, že ji nemiluje.
4. **Na Lexově straně (S06).** Clark mlčí i ve chvíli, kdy by ji jeho slovo mohlo zastavit (S06E10). Lana si jeho schopnosti ověří lstí, když zamkne Chloe ve vinném sklepě a sleduje, jak ji vysvobodí. Chce svatbu zrušit, jenže Lionel jí pohrozí Clarkovou smrtí (S06E16). Pravdu si řeknou až v S06E22, těsně před její předstíranou smrtí.
5. **Společná domácnost (S07).** Bydlí spolu na farmě (S07E03). Tajemství si teď pěstuje ona: z nadace Isis tajně sleduje Lexe (S07E04, S07E07), a když získá Clarkovy schopnosti, chystá se ho zabít (S07E07). Nějakou dobu nevědomky žije s Bizarrem a na jeho odchodu Clarka nejvíc bolí, že si záměny nevšimla (S07E10). Brainiac ji uvrhne do katatonie (S07E15), po uzdravení odejde a nechá vzkaz na DVD (S07E20).
6. **Definitivní konec (S08).** Vrátí se na Chloinu svatbu (S08E10), na videu, kterým se rozloučila, prý mluvila pod nátlakem (S08E13), a sblíží se znovu. V [S08E14](../01_CHRONOLOGIE/SEZONA_08/S08E14_Requiem.md) však vstřebá záření Lexovy bomby a stane se pro Clarka smrtelně nebezpečnou.

`[I]` Oblouk se uzavře do kruhu. Na začátku Clarka zahání kámen na jejím krku, na konci je tím kamenem ona sama. Seriál tím také obrací původní potíž: v prvních sezonách je dělí lež, v poslední společné scéně (S08E14) už mezi nimi žádná není a stejně spolu být nemohou.

`[N]` Heslo fan-wiki o této dvojici tvrdí, že po Jonathanově smrti zůstala Lana s Clarkem ze soucitu. Soubory epizod to výslovně nedokládají.

### Clark a Lois: od popichování k rovnocennosti

1. **Vetřelkyně (S04–S05).** Lois ho najde nahého v kukuřičném poli (S04E01), nastěhuje se k jeho rodičům a hádá se s ním o každou maličkost. Lana jako první poznamená, že takhle začínají ty nejlepší vztahy (S04E02). Když v S04E12 málem zabije člověka, zarazí ho její hlas. V S04E16 si přiznají, že jsou přátelé, a Lois to stvrdí ranou do ramene.
2. **Náznaky (S06–S07).** Políbí se, když Clark zaskakuje v převleku za Green Arrowa, a Lois jen podotkne, že Green Arrow líbá mnohem líp než Oliver. Komu patřil polibek, nezjistí (S06E10). Po Lanině odchodu je to právě ona, kdo ho obejme (S07E20).
3. **Kolegové (S08).** Clark dostane v Daily Planet stůl naproti ní (S08E01). Detektor lži prozradí, že ho Lois miluje, ona to svede na trik (S08E05). V Phantom Zone vyjdou najevo i jeho city (S08E08). Na svatbě Chloe a Jimmyho jsou krok od polibku, když vejde Lana (S08E10). V S08E15 jí Clark řekne své tajemství, následky ho vyděsí a vrátí čas.
4. **Pár s cizím mezi sebou (S09).** Vztah skutečně začne v [S09E09](../01_CHRONOLOGIE/SEZONA_09/S09E09_Pandora.md). Třetí v něm je Blur, s nímž si Lois telefonuje a před Clarkem to tají. Netuší nejdřív, že je to on sám, později že se za něj vydává Zod (S09E15). Clark podvod odhalí a jako Blur se s ní rozloučí (S09E18). Lois se s Clarkem rozejde (S09E20), v S09E21 ho pozná podle polibku.
5. **Pravda (S10).** Lois jeho tajemství zná, ale čeká, až je řekne sám. V S10E04 si při tanci ve stodole poprvé vyznají lásku, v S10E05 se jí přizná. Následují zásnuby (S10E11), společný let ve virtuálním světě (S10E12) a společná práce na převleku: brýle a nenápadnost vymyslí Clark (S10E14), nešikovnost s ním nacvičuje Lois (S10E18). Hádají se už o jiné věci než o lež: Lois mu vyčte, že o vlastní oběti rozhodl bez ní (S10E19). Když na jeden den dostane jeho schopnosti, usoudí, že světu překáží, a chce svatbu zrušit (S10E20).
6. **Nedokončený obřad.** U oltáře je přeruší ovládnutý Oliver (S10E21). V epilogu z roku 2018 jsou stále na cestě k oltáři a svatbu zase odloží, protože je potřeba zachránit svět ([S10E22](../01_CHRONOLOGIE/SEZONA_10/S10E22_Finale_Part_2.md)).

`[I]` S Lanou Clark věří, že pravda ničí. S Lois zjistí, že ničí až její odkládání.

### Lex a Lana: ochrana, která se změní ve vlastnictví

1. **Investor a společnice (S01–S03).** Lex jí pomůže zachránit Talon (S01E13), učí ji bránit se (S02E19) a platí jí léčení zraněné nohy (S03E10). Už tady jí ale neřekne všechno, co ví o Adamu Knightovi (S03E15).
2. **Společné tajemství (S04–S05).** Zařídí, aby Jason přišel o trenérské místo (S04E07). Po druhém roji zapírá, že ví o kosmické lodi (S05E01), a pak ji Laně ukáže (S05E07). Tím nabídne přesně to, co jí Clark odpírá. Najme hypnotizérku Simone, aby Clarka s Lanou rozvedla. Definitivní rozchod pak vysloví Clark sám, už při smyslech (S05E16). Lex Lanu políbí a ona mu polibek vrátí (S05E18).
3. **Manželství (S06).** Lana s ním žije, věří, že je těhotná (S06E07), a přijme jeho nabídku k sňatku (S06E08, S06E10). Bere si ho pod Lionelovou pohrůžkou, Lex zase ve stejný den zabije lékaře, který ví pravdu o těhotenství (S06E16). Dítě nikdy neexistovalo, příznaky vyvolaly hormony (S06E18). Když ho zavalí tunel, Lana zatají, že má plány chodeb, a vydá je až kvůli Clarkovi (S06E19). Po jeho facce odejde (S06E22).
4. **Odplata (S07–S08).** Lana ho dál tajně sleduje, a když přechodně získá Clarkovy schopnosti, chystá se ho zabít elektrickým proudem (S07E07). Lex má poslední slovo v S08E14: donutí ji vybrat si mezi městem a Clarkem.

### Chloe a Jimmy: láska, kterou předběhlo tajemství

- **Letní známost (S06).** Jimmy je její dávná láska z letní stáže a po letech se potkají v Daily Planet (S06E01). Rozejdou se kvůli Clarkovi, protože Jimmy vidí, komu dává přednost (S06E13), a hned zase dají dohromady (S06E14).
- **Zkoušky (S07).** Jimmy nejprve neví, že je Chloe meteoritem nakažená, a jeho řeči o nakažených ji raní (S07E03). Její mlčení a zrušené schůzky vedou k rozchodu (S07E04). V S07E09 pravdu pozná. Kvůli ní přijme Lexovu protislužbu (S07E17), pak odmítne dál špehovat Lois a požádá Chloe o ruku. Než odpoví, zatknou ji (S07E20). Ano mu řekne po návratu z vězení (S08E01).
- **Svatba a rozpad (S08).** Vezmou se v S08E10, hostinu rozvrátí Doomsday a Jimmyho těžce zraní. V S08E16 jediný tvrdí, že Davis vraždí. Chloe mu nevěří, omráčí ho paralyzérem a on ji opustí.
- **Konec.** V [S08E22](../01_CHRONOLOGIE/SEZONA_08/S08E22_Doomsday.md) pozná Clarkovo tajemství, pochopí, proč Chloe lhala, a odpustí jí. O pár minut později ho Davis zabije a Jimmy vezme vraha s sebou.

### Chloe a Oliver: dva lidé, kteří si dali pravidla

- **Spojenci.** Chloe pro jeho tým pracuje už v S06E11. Sblíží je společná vina: Oliver zabil Lexe, ona Sebastiana Kanea (S08E07). V S08E14 už to jeden o druhém vědí a mlčí.
- **Záchrana na oplátku.** Po Jimmyho smrti Oliver padá ke dnu a Chloe ho dostane zpátky krutou hrou, kterou sama vymyslela (S09E05).
- **Bez závazků.** U terče s lukem přeskočí jiskra (S09E12). V S09E15 si tajně užívají víkend a Chloe uzavře kapitolu Clark slovy, že na něj čekala dost dlouho. Lásku si přes vysílačku vyznají až v S09E21, když se kolem Olivera bortí šachta a on čeká nejhorší.
- **Výměna.** Chloe se vydá únoscům místo něj (S10E01) a předstírá smrt (S10E02). Vrátí se v S10E12.
- **Manželé.** Pod vlivem Zatannina očarovaného nápoje se v S10E15 vezmou a nic si z toho nepamatují. Sňatek je platný a odcházejí spolu. Později se shodnou, že by se vzali i bez kouzla (S10E21). V rámcovém příběhu z roku 2018 čte synovi pohádku (S10E22). Kdo je chlapcův otec, epizoda neříká `[N]`.

---

## Přátelství a spojenectví

### Clark a Lex: přátelství, o něž bojoval jen jeden po druhém

1. **Dluh (S01).** Clark vytáhne Lexe z řeky a vzápětí mu zalže o tom, jak nehodu přežil ([S01E01](../01_CHRONOLOGIE/SEZONA_01/S01E01_Pilot.md)). Lex se s vysvětlením nesmíří a najme novináře Nixona (S01E04). Od prvního dne tak vedle sebe běží náklonnost i vyšetřování.
2. **Nejlepší přátelé (S02).** Lex zastřelí Nixona, aby zachránil Jonathana (S02E01), a prosí Clarka, aby mu šel za svědka (S02E23). Současně má v sídle tajnou místnost s vším, co o něm nashromáždil (S02E18).
3. **Promlčená vina (S03).** V S03E08 Lex uvidí, jak se o Clarka roztříští auto. Z ústavu ho prosí o záchranu, Clark nejdřív odmítne, pak přijde pozdě a elektrošok Lexovi vymaže sedm týdnů (S03E09). Co se stalo, mu Clark neřekne. Na konci sezony ho Lionel z vězení navede do Lexovy zamčené místnosti a Clark přátelství ukončí (S03E22).
4. **Příměří (S04).** Lex místnost vyklidí a slíbí, že už kolem Kentových slídit nebude (S04E04). V S04E16 mu řekne, že ho vnímá jako bratra. V S04E17 ho kryptonit rozdělí na dvě osoby a ta temná pozná Clarkovo tajemství. Po spojení si na to Lex nevzpomene.
5. **Nepřátelé (S05–S07).** Na farmu zaútočí uprchlíci z Belle Reve a Clark pochopí, že ho Lex zkouší. Srazí ho pěstí, Lex mu úder vrátí (S05E02). `[R]` Wikipedie Lexe označuje za strůjce útěku, fan-wiki to jen naznačuje. Pak už jde o Lanu, o senátorské křeslo a o projekt 33.1. V zavaleném tunelu Lex netuší, s kým mluví, a řekne, že Clark byl jeho jediný opravdový přítel (S06E19). Clark v jeho mysli zachraňuje malého Alexandera (S07E12), chlapce však nakonec Lex sám zahubí (S07E16). V [S07E20](../01_CHRONOLOGIE/SEZONA_07/S07E20_Arctic.md) pravdu zná: řekne, že ho miloval jako bratra, a vložením koule do konzole spustí zkázu Pevnosti.
6. **Osudové protějšky (S08–S10).** Lex dál útočí na dálku a podle všeho zemře (S08E14). Ve finále se vrátí. Clark se mu omluví, že ho nezachránil, Lex mluví o tom, že velké muže z nich udělá právě ten druhý. Vzápětí ho Tess připraví o paměť (S10E22).

`[I]` Vinu seriál rozděluje. Lex pátrá, protože mu Clark lže, a Clark lže, protože Lex pátrá.

### Clark a Chloe: nejspolehlivější vazba seriálu

1. **Nevyslovená láska (S01–S02).** Chloe čeká, až si jí všimne. Na plese ji Clark opustí uprostřed tance, aby zachránil Lanu (S01E21). Když ho uvidí s Lanou, přijme Lionelovu nabídku a slíbí o něm shánět informace (S02E23).
2. **Zrada a náprava (S03).** Dohoda ji stojí práci i svědomí. V S03E11 se s Clarkem usmíří a nakonec slíbí proti Lionelovi svědčit, i když jí Lionel dlouho vyhrožuje. Dům, kde ji ukrývají, vybuchne (S03E22).
3. **Strážkyně (S04–S07).** V S04E12 ho uvidí zachytit auto holýma rukama a nic neřekne. Přiznává se jí on sám až v S05E01, kdy zjistí, že to dávno ví. Políbí ho, když se zdá, že nastal konec světa (S05E22), pak to zlehčí (S06E01).
4. **Spor o prostředky (S08–S09).** Chloe s Brainiacem v hlavě zabije Sebastiana Kanea, který hrozí Clarka prozradit (S08E07). Clark jí bez jejího souhlasu dá vymazat vzpomínky na své tajemství (S08E09), paměť se jí vrátí v S08E11. Ona zase skrývá Davise (S08E18) a odjede s ním (S08E20). Po Jimmyho smrti jí Clark odmítne vrátit čas (S09E01). Za jeho zády pak hromadí kryptonitové zbraně, protože nevěří jeho úsudku (S09E14), a v S09E17 se kvůli nim střetnou, když na Clarka působí červený kryptonit.
5. **Rovnocenní (S10).** Po jejím návratu jí odpustí zmizení (S10E12) a v S10E15 se rozloučí jako lidé, kteří si už nic nedluží.

### Clark a Oliver: dvojí představa hrdinství

- **Zrcadla (S06).** Clarka popuzuje, že Oliver krade, Olivera, že se Clark skrývá (S06E04). Navzájem si však drží tajemství a společně zničí Lexovu laboratoř (S06E11).
- **Zlom (S08).** Oliver zabije Lexe (S08E14). Když to Clark zjistí, přestane mu věřit (S08E21). Tým se přikloní k Oliverovi a ten Clarka zezadu zasáhne kryptonitovou šipkou (S08E22).
- **Obnova (S09).** Clark si pozdě uvědomí, že přehlédl jeho zoufalství (S09E04), a v S09E05 začínají znovu.
- **Zkouška (S10).** Oliver zveřejní svou totožnost (S10E03) a jde Clarkovi za svědka. Od Desaada si nevědomky odnese znamení Omega (S10E14). Když se o něm dozví, Clarkovi ho zatají, protože od něj uslyší, že nakažené by bylo nutné izolovat (S10E19). V S10E21 se ukáže opak: Clark ho odmítne vzdát. Oliver pak třemi šípy zabije Darkseidovy proroky (S10E22).

### Tess a ostatní: kdo jí uvěří první

Tess Mercer vstupuje do seriálu jako Lexova dědička (S08E01) a každý vztah začíná na špatné noze.

- **Lex:** oddanost skončí ve chvíli, kdy zjistí, že jí nechal do oka vložit kameru (S08E12). Později vyjde najevo, že je jeho nevlastní sestra (S10E08). Zabije ji, aby se nestala tím, čím je on, a ona mu v poslední chvíli neurotoxinem vymaže paměť (S10E22).
- **Oliver:** bývalí milenci (S08E03), rivalové o LuthorCorp (S08E12), agentka a její kořist (S09E16), nakonec klidní spolupracovníci (S10E07).
- **Clark:** nejprve v něm vidí spasitele a tlačí ho k zabití Davise (S08E21), on ji pod vlivem drahokamového kryptonitu málem popraví (S09E13). V S10E05 ji pustí do Watchtower a v S10E10 jí slíbí, že už nebude sama.
- **Lois a Chloe:** s Lois se popere (S08E22), Chloe jí po dohodě zastaví srdce, aby umlčela sledovací čip, a pak ji oživí (S09E19). V S10E19 na ni Lois namíří pistoli, aby nezničila bránu, kterou se má Clark vrátit z Phantom Zone.
- **Zod:** přivede ho na Zemi (S08E22), přestane mu věřit (S09E13), přesto s ním stráví noc (S09E15) a on ji smrtelně popálí (S09E21).
- **Conner:** jediný, koho vychovává. Jako Alexander se jí vysměje a přihlásí se k Lexovu jménu (S10E06). Ona se ho pokusí otrávit (S10E13), a teprve když ztratí Lexovy vzpomínky, dostane šanci na jiný život (S10E16).

---

## Rodiny a otcové

### Kentovi: domov jako protiváha osudu

Jonathan a Martha najdou chlapce po meteoritickém roji v roce 1989 (S01E01) a falešné papíry k adopci jim opatří Lionel z vděčnosti, že Jonathan dovezl zraněného Lexe do nemocnice. Vzápětí jimi Jonathana přitlačí, aby mu pomohl koupit továrnu Rossových (S02E07). `[I]` V prvních sezonách se opakuje stejné rozdělení rolí: Jonathan zakazuje, Martha prostředkuje, Clark porušuje.

- **Rozkol.** Clarkův pokus zničit loď stojí Marthu nenarozené dítě a Clark uteče (S02E23). Jonathan pro něj přijme sílu od Jor-Ela (S03E01) a slíbí, že mu syna jednou vydá. Dohodu před ženou i synem tají do S03E22.
- **Dospívání.** Otec přestane rozkazovat. Když ho Clark požádá o požehnání k zásnubám, odpoví, že o tom má rozhodnout sám (S05E12).
- **Ztráta.** Clark zachrání Lanu a ještě tu noc zemře Jonathan (S05E12). Vinu si nese pět sezon, než mu Brainiac 5 ukáže, že za otcovu smrt nemůže (S10E04).
- **Martha sama.** Převezme senátorské křeslo (S05E14) a odejde do Washingtonu (S06E22). Vrátí se jako Red Queen, která syna tajně kryje i za cenu lži (S09E20).
- **Požehnání.** Na svatbě Clark otce spatří mezi hosty (S10E21) a v Pevnosti mu právě Jonathan podá oblek (S10E22).

### Lex a Lionel: výchova k vraždě

1. **Zkoušky (S01–S02).** O tom, zda Lex propustí pětinu dělníků, nechá Lionel rozhodnout šerm (S01E03). Když ho při tornádu přimáčkne sloup, Lex chvíli váhá, zda ho zachránit (S01E21). Lionel pak předstírá slepotu a zneužije k tomu i Lucase (S02E15).
2. **Válka (S03).** Lex zjistí, že otec nechal kvůli pojistce zabít své rodiče (S03E08), a Lionel mu nechá elektrošoky smazat paměť (S03E09). V S03E19 se rozplyne lež o Julianovi: neudusil ho Lex, ale matka. Lex otce dostane za mříže (S03E21).
3. **Záměna rolí (S04–S06).** Lionel prohlašuje, že se změnil. V S04E21 kvůli Lexovi střílí, v S04E22 ho syn nechá ležet bezmocného. Lionel se pak staví za Clarka a syna od něj odrazuje (S05E19). V S06E22 se ho Lex zřekne.
4. **Otcovražda (S07).** Lionel mu poprvé řekne, že ho miluje, a Lex beze slova odejde (S07E12). O čtyři epizody později ho vystrčí z okna LuthorCorp ([S07E16](../01_CHRONOLOGIE/SEZONA_07/S07E16_Descent.md)).
5. **Dozvuk (S10).** Lionel z Earth-2 chce syna zpátky tak moc, že za jeho život nabídne Darkseidovi duši (S10E22). `[I]` Otcovská láska tu přichází vždy pozdě a vždy jako obchod.

### Martha a Lionel: důvěra, která něco stojí

- **Zaměstnankyně (S02).** Martha pro něj začne pracovat (S02E05). Lionel si jí váží, při přepadení však uvidí, že má v trezoru složky o Clarkovi, kryptonit a klíč k lodi (S02E12). Jonathan sám navrhne, ať kvůli informacím ještě zůstane, v S02E13 už tam ale nepracuje.
- **Dobrodinec (S05).** Přijme od něj peníze na manželovu kampaň (S05E10). Po Jonathanově smrti ji Lionel nechá vydírat videem s Clarkem, aby ji mohl zachránit (S05E15). V S05E19 je ochotný zastřelit se místo ní. Zbraň není nabitá a díl nechá otevřené, zda to věděl.
- **Nenaplněný cit (S06).** Pokusí se ji políbit. Martha uzná, že mezi nimi něco je, ale řešit to nechce (S06E07). Odjezd do Washingtonu to ukončí.
- **Dvojník (S10).** Lionelovi z Earth-2 pohrozí zničením, bude-li se motat kolem Clarka, a jeho pokus o polibek odmítne (S10E13).

---

## Další důležité vazby

- **Clark a Pete.** Pete se tajemství dozví jako první z přátel, protože najde loď, a nejvíc ho zraní, že mu Clark nevěřil (S02E03). Pak kryje jeho výmluvy, ale tíži nese špatně (S03E09). Když ho agent FBI kvůli tajemství zbije, raději odjede, než aby jednou zradil (S03E21). V S07E13 se vrátí zahořklý a nakonec přizná, že Clarkovi hlavně záviděl.
- **Clark a Jor-El.** Nejdřív je to hlas, který přikazuje a trestá (S02E23, S03E22, S05E03). V S07E08 Clarka za neposlušnost zmrazí v Pevnosti. Smíří se v S08E09, v S09E07 Clark krátce pozná a ztratí Jor-Elova klona. Po další roztržce (S10E01) pochopí i jeho vinu a lásku (S10E08). V S10E22 mu Jor-El řekne, že je na něj hrdý.
- **Clark a Lionel.** Lionel si o Clarkovi vede složky (S02E12), v S04E06 se s ním vymění o tělo a v S05E19 přizná, že jeho tajemství zná. Chrání ho prostředky, které Clark nesnáší: vydírá Marthu (S05E15), Lanu (S06E16) a samotného Clarka nechá zavřít do klece (S07E14). Proto ho Clark odbude, když mu chce předat medailon s klíčem (S07E15), a po jeho vraždě si to vyčítá (S07E16).
- **Clark a Kara.** Měla na Zemi chránit miminko a najde dospělého muže (S07E02). On ji učí nenápadnosti samými zákazy (S07E03), důvěra se láme na sporu o jejího otce (S07E04). V S07E15 se obětuje za Lanu, v S08E08 mu pomůže z Phantom Zone. V S10E03 je učitelkou ona a v S10E20 odejde do budoucnosti bez rozloučení.
- **Chloe a Lois.** Lois přijede do Smallville vyšetřovat sestřenčinu smrt (S04E01). Chloe ji v přehradě uzdraví a sama se probudí až v márnici (S06E22, S07E01). Přesto jí roky tají, co ví o Clarkovi. V S08E17 žije den v její podobě a zjistí, že vlastní život měnit nechce. V S10E21 jí jde za družičku.
- **Chloe a Lana.** Z rivalek jsou spolubydlící (S02E08). Vazbu narušují Chloina tajemství: v S03E18 jí Lana řekne, že jí nevěří, v S06E10 pozná, že kryje Clarka. V S07E07 Chloe odhalí její sledovací místnost a varuje ji, ať Clarka nestáhne ke dnu.
- **Lois a Oliver.** Vztah začne omylem, když ho Lois pokládá za poslíčka (S06E03). Loví Green Arrowa a netuší, že s ním chodí (S06E04). Oliver odjede bez vysvětlení (S06E11) a pravdu Lois odhalí v S07E11. V S08E03 ještě zvažuje, zda neměli zůstat spolu, v S09E15 už jeho poměr s Chloe vítá s přehnaným nadšením.
- **Lana a Jason.** V Paříži začnou chodit bez minulosti (S04E01), ve Smallville z toho je tajný poměr studentky s asistentem trenéra, který stojí Jasona místo (S04E07). Rozvrátí ho honba za kameny a Genevieve. Jason skončí jako únosce, který k Laně ještě něco cítí (S04E21).

---

## Vztah po sezonách

Pomlčka znamená, že se vztah v sezoně podstatně nevyvíjí nebo se dvojice nepotká.

| Vztah | S01–S02 | S03 | S04 | S05 | S06 | S07 | S08 | S09 | S10 |
|---|---|---|---|---|---|---|---|---|---|
| **Clark a Lana** | touha na dálku, den spolu (S02E22) | rozchod (S03E02) | ona s Jasonem | pár (S05E01), zásnuby ve zrušeném dni (S05E12), rozchod (S05E16) | ona s Lexem | společný domov (S07E03) | sbohem (S08E14) | – | – |
| **Clark a Lois** | – | – | hádky, přátelství (S04E01, S04E16) | přátelé | polibek v masce (S06E10) | opora (S07E20) | kolegové, city (S08E08) | pár i rozchod (S09E09, S09E20) | pravda (S10E05), zásnuby (S10E11) |
| **Clark a Lex** | přátelé (S01E01) | konec důvěry (S03E22) | příměří (S04E04) | nepřátelé (S05E02) | soupeři o Lanu | zničená Pevnost (S07E20) | bomba (S08E14) | – | poslední setkání (S10E22) |
| **Clark a Chloe** | její láska, zrada (S02E23) | usmíření (S03E11) | mlčí (S04E12) | zná tajemství (S05E01) | spojenci | její léčitelská moc (S07E01) | výmaz paměti (S08E09) | spor o metody (S09E17) | smíření (S10E12) |
| **Clark a Oliver** | – | – | – | – | rivalové, tým (S06E11) | spor o Chloe (S07E11) | roztržka (S08E21) | obnova (S09E05) | bratrství (S10E21) |
| **Lex a Lana** | společníci (S01E13) | ochránce (S03E10) | Jasonův vyhazov (S04E07) | sblížení (S05E18) | manželé (S06E16) | odplata (S07E07) | past (S08E14) | – | – |
| **Lex a Lionel** | hra o moc | výmaz a zatčení (S03E09, S03E21) | vydírání, katatonie (S04E22) | otec maří kampaň (S05E10) | zřeknutí (S06E22) | vražda (S07E16) | – | – | oběť dvojníka (S10E22) |
| **Chloe a Jimmy** | – | – | – | – | pár, krátký rozchod (S06E01, S06E13) | rozchod, nabídka (S07E04, S07E20) | svatba, smrt (S08E10, S08E22) | – | – |
| **Chloe a Oliver** | – | – | – | – | tým (S06E11) | – | spoluviníci (S08E14) | milenci (S09E15) | manželé (S10E15) |
| **Jonathan, Martha a Clark** | jeden tým, útěk (S02E23) | dohoda prozrazena (S03E22) | rodiče ustupují jeho volbě (S04E22) | Jonathanova smrt (S05E12) | Marthin odchod (S06E22) | – | – | Red Queen (S09E20) | požehnání (S10E22) |
| **Martha a Lionel** | zaměstnankyně (S02E05) | – | – | peníze a vydírání (S05E15) | nenaplněný cit (S06E07) | jeho smrt (S07E16) | – | – | odmítnutý dvojník (S10E13) |
| **Clark a Pete** | svěřené tajemství (S02E03) | odchod (S03E21) | – | – | – | smír (S07E13) | – | – | – |
| **Clark a Jor-El** | rozkaz a zničená loď (S02E23) | podrobení (S03E22) | vymývání mysli, úkol s kameny (S04E01, S04E22) | trest (S05E03) | – | zmrazení (S07E08) | smír (S08E09) | klon a jeho smrt (S09E07) | roztržka i smír (S10E01, S10E08) |
| **Clark a Lionel** | složky (S02E12) | pátrání po krvi (S03E02) | výměna těl (S04E06) | zná tajemství (S05E19) | vydírání Lany (S06E16) | klec, vražda (S07E14, S07E16) | – | – | dvojník (S10E13) |
| **Clark a Kara** | – | – | – | – | – | nalezená rodina (S07E02) | návrat (S08E08) | – | učitelka, odchod (S10E03, S10E20) |
| **Chloe a Lois** | – | – | pátrání po „mrtvé“ (S04E01) | – | uzdravení (S06E22) | – | výměna podoby (S08E17) | – | družička (S10E21) |
| **Chloe a Lana** | spolubydlící (S02E08) | nedůvěra (S03E18) | – | – | podezření (S06E10) | roztržka (S07E07) | – | – | – |
| **Lois a Oliver** | – | – | – | – | pár a rozchod (S06E03, S06E11) | odhalená maska (S07E11) | doznívání (S08E03) | přeje mu Chloe (S09E15) | přátelé (S10E15) |
| **Tess a tým** | – | – | – | – | – | – | protivnice (S08E01) | dvojí hra (S09E16) | členka (S10E05) |

## Co mapa ukazuje

`[I]` Přes všechny proměny se opakují tři vzorce.

- **Tajemství jako měřítko.** Místo každého člověka v Clarkově životě určuje, jak se pravdu dozvěděl. Pete ji unese jen do S03E21, Chloe ji zjistí a mlčí (S04E12), Lana si ji ověří lstí (S06E16), Lex se jí dobere proti Clarkově vůli (S07E20) a Lois ji pozná sama, ale počká, až ji uslyší (S09E21, S10E05).
- **Dobrý úmysl jako zbraň.** Lex předstírá Lanino těhotenství, aby ji neztratil (S06E18), Lionel vydírá, aby chránil Clarka (S06E16), a Chloe zabíjí, aby jeho tajemství přežilo (S08E07). Seriál tyto činy neomlouvá podle toho, zda vznikly z lásky.
- **Vybraná rodina.** Kentovi přijmou Clarka (S01E01), Clark Connera (S10E16) a tým Tess (S10E05). Pokrevní rodina naopak ničí Lexe (S07E16) i Jasona, kterého do pátrání po kamenech tlačí matka (S04E21).

> **Mimo seriál:** Komiksová Season 11 ve vztazích pokračuje, například Chloe v ní čeká s Oliverem dítě. Tato kapitola popisuje jen televizní seriál.

## Zdroje

- Epizodní soubory a přehledy sezon v [01_CHRONOLOGIE](../01_CHRONOLOGIE/), hlavně oddíly „Vývoj postav a vztahů"
- Postavy: [Clark Kent](01_Clark_Kent.md), [Lex Luthor](02_Lex_Luthor.md), [Lana Lang](03_Lana_Lang.md), [Chloe Sullivan](04_Chloe_Sullivan.md), [Lois Lane](05_Lois_Lane.md), [Lionel Luthor](06_Lionel_Luthor.md), [Martha Kent](08_Martha_Kent.md), [Oliver Queen](09_Oliver_Queen.md), [Tess Mercer](10_Tess_Mercer.md), [Pete Ross](11_Pete_Ross.md), [Jimmy Olsen](12_Jimmy_Olsen.md), [Kara](13_Kara.md), [Jor-El](15_Jor-El.md)
- https://smallville.fandom.com/wiki/Clark_and_Lana
- https://smallville.fandom.com/wiki/Clark_and_Lex
- https://smallville.fandom.com/wiki/Clark_and_Lois
- https://en.wikipedia.org/wiki/Smallville_season_1 až https://en.wikipedia.org/wiki/Smallville_season_10
