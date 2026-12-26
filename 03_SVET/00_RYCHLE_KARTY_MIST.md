# Rychlé karty míst

Třicet dějišť na jeden pohled. Karta slouží k rychlému ověření, než někdo začne psát scénu: jak místo vypadá, jakou má náladu, kdo na něm má co dělat, co se tam obvykle hraje a jak skončilo. Podrobnosti, rozpory a prameny jsou v souborech, na které karty odkazují.

**Jak karty číst.** Epizody v kartě jsou výběr, ne úplný seznam. Zkratka (wiki) znamená, že údaj stojí jen na fanouškovské wiki. Řádek Atmosféra je výklad `[I]`, pokud u něj není kód epizody nebo zmínka o zdroji. Značky `[N]`, `[R]` a `[I]` vysvětluje [redakční standard](../00_META/STANDARD.md).

## Přehled

| Č. | Místo | Oblast | Funkce v příběhu | Poprvé | Stav na konci |
|---|---|---|---|---|---|
| 1 | [Kent Farm](#1-kent-farm) | Smallville | domov a svědomí | S01E01 | stojí |
| 2 | [Loft](#2-loft-ve-stodole) | Smallville | Clarkovo soukromí | S01E01 | stojí se stodolou |
| 3 | [Luthor Mansion](#3-luthor-mansion) | Smallville | moc a tajnosti | S01E01 | ruina |
| 4 | [Talon](#4-talon) | Smallville | společný obývák | S01E12 | zničen |
| 5 | [Smallville High](#5-smallville-high-school) | Smallville | dospívání | S01E01 | funguje |
| 6 | [Redakce Torch](#6-redakce-torch) | Smallville | pátrání | S01E01 | prázdná místnost |
| 7 | [Kawatche Caves](#7-kawatche-caves) | Smallville | proroctví a brána | S02E10 | zničení nedoloženo |
| 8 | [Main Street](#8-main-street) | Smallville | veřejný prostor | S01E01 | z děje zmizí |
| 9 | [Smallville Medical Center](#9-smallville-medical-center) | Smallville | pravda u lůžka | S01E06 | stojí |
| 10 | [Smallville Cemetery](#10-smallville-cemetery) | Smallville | rozhovor s mrtvými | S01E01 | trvá |
| 11 | [Loeb Bridge](#11-loeb-bridge) | Smallville | začátek přátelství | S01E01 | zánik nedoložen |
| 12 | [Riley Field](#12-riley-field) | Smallville | ponížení a znak S | S01E01 | po požáru neukázáno |
| 13 | [Miller's Field](#13-millers-field) | Smallville | příchod z hvězd | S01E01 | po výbuchu neukázáno |
| 14 | [Chandler's Field](#14-chandlers-field) | Smallville | výška a odvaha | S01E15 | mlýn stojí, `[R]` |
| 15 | [Továrna č. 3](#15-továrna-č-3-a-level-three) | Smallville | Lexovo vyhnanství | S01E01 | neukázán |
| 16 | [Reeves Dam](#16-reeves-dam) | Kansas | výroba vojáků | S06E19 | protržena |
| 17 | [Belle Reve](#17-belle-reve) | Smallville (wiki) | odkladiště lidí | S02E22 | neukázán |
| 18 | [Daily Planet](#18-daily-planet) | Metropolis | práce a pravda | S02E12 | stojí |
| 19 | [LuthorCorp Plaza](#19-luthorcorp-plaza-a-level-331) | Metropolis | vláda firmy | S01E08 | stojí jako LXCORP |
| 20 | [Watchtower](#20-watchtower) | Metropolis | velín hrdinů | S08E22 | stojí |
| 21 | [Queen Tower](#21-queen-tower) | Metropolis | první základna | S06E02 | stojí, z děje zmizí |
| 22 | [Isis Foundation](#22-isis-foundation) | Metropolis | pomoc i odposlech | S07E04 | neznámý |
| 23 | [Ace of Clubs](#23-ace-of-clubs) | Metropolis | večírky a léčky | S07E17 | v provozu |
| 24 | [Metropolis General](#24-metropolis-general-hospital) | Metropolis | tajemství personálu | S03E09 | v provozu |
| 25 | [Metropolis University](#25-metropolis-university) | Metropolis | cena samostatnosti | S02E04 (wiki) | zotavuje se |
| 26 | [Suicide Slums](#26-suicide-slums) | Metropolis | rub města | S04E05 | trvá |
| 27 | [Byt Clarka a Lois](#27-byt-clarka-a-lois) | Metropolis | společný domov | S10E17 | zařízený |
| 28 | [Fortress of Solitude](#28-fortress-of-solitude) | Arktida | škola a soud | S05E01 | funguje |
| 29 | [Phantom Zone](#29-phantom-zone) | mimo prostor | vězení | S05E01 | brána zničena |
| 30 | [Krypton a Earth-2](#30-krypton-a-earth-2) | jiné světy | ztracený a převrácený domov | S07E06 (na obraze); S10E10 | zničen; trvá |

## Jak místa souvisejí

Plná čára znamená polohu, cestu nebo přímé spojení, přerušovaná příběhovou souvislost. Diagram není mapa: vzdálenosti a světové strany neukazuje. Ace of Clubs a Suicide Slums nemají čáru, protože je s ostatními místy pojí jen poloha v Metropolis.

```mermaid
flowchart LR
    subgraph SM["Smallville a okolí"]
        KF["Kent Farm"]
        LO["Loft"]
        LM["Luthor Mansion"]
        MS["Main Street"]
        TA["Talon"]
        SH["Smallville High"]
        TO["Redakce Torch"]
        KC["Kawatche Caves"]
        MC["Smallville Medical Center"]
        CE["Smallville Cemetery"]
        LB["Loeb Bridge"]
        RF["Riley Field"]
        MF["Miller's Field"]
        CF["Chandler's Field"]
        FA["Továrna č. 3"]
        RD["Reeves Dam"]
        BR["Belle Reve"]
    end
    subgraph ME["Metropolis"]
        DP["Daily Planet"]
        LP["LuthorCorp Plaza a 33.1"]
        WT["Watchtower"]
        QT["Queen Tower"]
        IS["Isis Foundation"]
        AC["Ace of Clubs"]
        MG["Metropolis General"]
        MU["Metropolis University"]
        SL["Suicide Slums"]
        AP["Byt Clarka a Lois"]
    end
    subgraph MI["Mimo"]
        FS["Fortress of Solitude"]
        PZ["Phantom Zone"]
        KR["Krypton"]
        E2["Earth-2"]
    end
    KF --- LO
    KF ---|"sousedí, wiki"| CE
    MS --- TA
    MS --- LB
    LB --- FA
    FA --- RF
    SH --- TO
    SH -.->|"rituál Strašáka, S01E01"| RF
    KR -->|"Clarkova loď, S01E20"| MF
    KC -->|"osmihranný klíč, S05E08"| FS
    FS -->|"černý krystal, S05E08"| PZ
    CF -.->|"výhled na město, S01E15"| ME
    TO -.->|"Chloe jde k listu, S05E05"| DP
    SH -.->|"Chloe a Lana odcházejí na kolej, S05E05"| MU
    MC -.->|"od 8. sezony ji nahrazuje"| MG
    BR -.->|"pacienti pro 33.1, S06E11"| LP
    LM -.->|"rodina Luthorových"| LP
    RD -.->|"projekt firmy, S06E21"| LP
    DP ---|"sousedé, wiki"| LP
    QT -.->|"šíp do glóbu, S06E02"| DP
    QT -.->|"velínem se stává Isis, S08E17"| IS
    IS -.->|"velín se stěhuje, S09E01"| WT
    KF -.->|"dalekohled a nový domov, S10E17"| AP
    LM -.->|"domov Clarka Luthora, S10E10"| E2
```

## Smallville a okolí

### 1. Kent Farm

- **Podoba:** Žlutý patrový dům obložený prkny, s verandou (wiki). Asi třicet metrů od něj stojí stodola, kolem dvůr, silo, větrný mlýn a pole. Bouřkový sklep, někdejší úkryt lodi, se v S02E23 změní v kráter.
- **Atmosféra:** Teplo a otevřené dveře, kterými projde přítel i nepřítel. Barvy bývají jasnější než jinde (wiki k S10E12).
- **Patří sem:** Clark, Jonathan, Martha, pes Shelby (od S04E14); na čas Lois, Kara a Lana.
- **Typické scény:** rodinná porada v kuchyni, práce na plotě místo řečí, přepadení ve stodole.
- **Klíčové epizody:** S01E01 (Clark uvidí loď), S03E02 (Lex farmu koupí a listinu vrátí), S05E12 (Jonathan umírá na dvoře), S08E10 (Doomsday na svatbě), S10E22 (Clark vzlétne).
- **Osud:** Stojí. Clark a Lois se rozhodnou prodat (S10E17), dům je sbalený (S10E21); že z prodeje sešlo, tvrdí jen wiki `[N]`.
- **Celý soubor:** [Kent Farm](MISTA/01_Kent_Farm.md)

### 2. Loft ve stodole

- **Podoba:** Zvýšené patro s dřevěným schodištěm, zábradlím a velkým oknem. Patří k němu pohovka, stůl, houpací síť, knihovny (wiki) a dalekohled zděděný po Jonathanově otci (S01E01).
- **Atmosféra:** Pozorovatelna a zpovědnice. Jonathan loft pojmenoval „Fortress of Solitude“ dávno před arktickou stavbou (S01E02).
- **Patří sem:** Clark; ostatní vcházejí bez klepání.
- **Typické scény:** vyznání mezi dvěma lidmi, přistižení u dalekohledu, míček házený o zeď jako tichý smutek (S04E12, S06E03).
- **Klíčové epizody:** S01E02 (místo dostane jméno), S02E22 (Lanin půlnoční dort), S05E16 (Lana najde Clarka se Simone), S10E21 (Jonathan promluví).
- **Osud:** Zůstává součástí stodoly. Dalekohled Clark rozebere (S05E20), Lois mu koupí nový (S09E18).
- **Celý soubor:** [Kent Farm, oddíl Loft](MISTA/01_Kent_Farm.md#loft)

### 3. Luthor Mansion

- **Podoba:** Skotský hrad převezený kámen po kameni (S01E01), pískovec s břečťanem a věží. Srdcem je pracovna s vitrážemi, skleněným stolem, krbem, barem a ochozem (wiki).
- **Atmosféra:** Honosný chlad. Dům předstírá průhlednost, a přitom ukrývá trezory, kamery a chodby.
- **Patří sem:** Lex, Lionel, v 6. sezoně Lana, od S08E01 Tess, krátce Alexander (S10E01–S10E06).
- **Typické scény:** Clark ve dveřích, nejdřív s prosbou, později s obviněním; otec a syn nad sklenkou; kulečník, který zakrývá vinu.
- **Klíčové epizody:** S03E22 (místnost posedlosti ukončí přátelství), S05E11 (obležení), S07E19 (Orb v římse krbu), S10E13 (požár), S10E22 (poslední rozhovor Clarka s Lexem).
- **Osud:** Alexander dům zapálí (S10E13). Tess plánuje obnovu (S10E21), její výsledek seriál neukáže.
- **Celý soubor:** [Luthor Mansion](MISTA/02_Luthor_Mansion.md)

### 4. Talon

- **Podoba:** Staré kino s neonovým nápisem. V bývalém foyeru je kavárna se sfingami, hieroglyfy a barem, zachoval se malý sál, nahoře je tyrkysový byt, dole sklep (výzdoba podle wiki).
- **Atmosféra:** Filmový palác pro všední den. Dole se žije na očích, nahoře v soukromí, ve sklepě s vinou.
- **Patří sem:** Lana jako zakladatelka, Martha jako vedoucí (od S04E03); v bytě postupně Lana, Lois a Chloe.
- **Typické scény:** zpověď u stolku, zmařené rande, vykradená pokladna, oslava, která se zvrhne.
- **Klíčové epizody:** S01E14 (otevření), S03E20 (Lex budovu prodává), S05E14 (kostra ve zdi koupelny), S08E20 (Davis tu vězní Olivera a Jimmyho), S10E07 (zánik).
- **Osud:** Zničí ho raketa Suicide Squad (S10E07).
- **Celý soubor:** [The Talon](MISTA/03_Talon.md)

### 5. Smallville High School

- **Podoba:** Vchod se schodištěm, chodby se skříňkami, tělocvična, bazén, dílny a stadion. Školní barvy jsou karmínová a zlatá. Materiál a výšku budovy zdroje nepopisují `[N]`.
- **Atmosféra:** Malé město pod jednou střechou. Kdo je v šatně nebo na plese vidět, ten je i zranitelný.
- **Patří sem:** Clark, Lana, Chloe, Pete (do S03E21), Whitney; ředitelé Kwan (do S01E19) a Reynolds (od S02E06).
- **Typické scény:** rozhovor u skříněk, šikana s následky, ples, z něhož se musí odejít.
- **Klíčové epizody:** S01E01 (Clark potají zachrání ples), S02E06 (nastupuje Reynolds), S04E07 (státní titul), S04E18 (maturitní ples), S10E04 (sraz po pěti letech).
- **Osud:** Funguje dál (S10E04).
- **Celý soubor:** [Smallville High a Torch](MISTA/04_Smallville_High_a_Torch.md)

### 6. Redakce Torch

- **Podoba:** Samostatná místnost u školní chodby se stoly, počítači a tiskárnou. Hlavním prvkem je Wall of Weird, stěna výstřižků o podivnostech po roji z roku 1989 (S01E01).
- **Atmosféra:** Zvědavost bez zábran. Tady se ptají druzí na to, o čem Clark v loftu mlčí.
- **Patří sem:** Chloe jako šéfredaktorka, Clark, Pete, krátce Lana (S01E09) a Lois (S04E03–S04E04).
- **Typické scény:** porada nad nálezem, Clarkova výmluva a odběhnutí, dospělý s nabídkou, která něco stojí.
- **Klíčové epizody:** S01E03 (trenér Arnold redakci zapálí), S02E20 (místnost je zničena), S03E18 (článek zničí učitelku), S04E12 (Alicia odtud Chloe přenese za důkazem Clarkova tajemství), S04E21 (konec novin).
- **Osud:** Chloe zavře redakci poslední školní den (S04E21). V roce 2010 je prázdná a nástěnka žije na internetu (S10E04).
- **Celý soubor:** [oddíl Redakce Torch](MISTA/04_Smallville_High_a_Torch.md#redakce-torch)

### 7. Kawatche Caves

- **Podoba:** Skalní síň s malbami, stěna s osmihranným otvorem a za ní komora s kamenným oltářem, poprvé otevřená v S04E01. Podobu vchodu ani barvy maleb zdroje neuvádějí `[N]`.
- **Atmosféra:** Osud napsaný předem, zároveň útěcha i hrozba. Při aktivaci klíče se znaky rozzáří červeně, žlutě a modře (S02E17).
- **Patří sem:** kmen Kawatche, Clark, hlas Jor-Ela; z vetřelců Lex, Lionel a dr. Walden.
- **Typické scény:** výklad maleb, dotek zařízení, který něco dá a něco vezme, spor o klíč nebo kámen.
- **Klíčové epizody:** S02E10 (objev a legenda), S02E17 (Clark se naučí kryptonsky), S03E22 (Jor-El si vynutí poslušnost), S04E22 (spojení kamenů), S05E08 (průchod do Pevnosti).
- **Osud:** Zničení nic nedokládá, brána slouží ještě v S10E08.
- **Celý soubor:** [Kawatche Caves](MISTA/05_Kawatche_Caves.md)

### 8. Main Street

- **Podoba:** Chodníky, výlohy, Talon, květinářství, banka a obchod Fordmanových, v 1. sezoně i kavárna Beanery. Barvy fasád zdroje nepopisují `[N]`.
- **Atmosféra:** Spořádané maloměsto, které epizoda rozbije první cizí rukou.
- **Patří sem:** všichni: Kentovi s pochůzkami, studenti, obchodníci, policie.
- **Typické scény:** průvod, loupež, veřejný projev síly nebo nákazy.
- **Klíčové epizody:** S01E01 (meteorit zabije Laniny rodiče), S01E04 (Tina vyloupí banku v Lexově podobě), S01E15 (omámený Jonathan střelí Clarka), S02E14 (Pete na motorce mezi chodci), S03E06 (schránka spustí vizi z roku 1961).
- **Osud:** Naposledy výrazně v S07E03. Zánik doložen není.
- **Celý soubor:** [Menší místa, oddíl Main Street](MISTA/10_Mesto_Smallville_mensi_mista.md#main-street)

### 9. Smallville Medical Center

- **Podoba:** Recepce se sochou (S04E01), pohotovost, pokoje ve více patrech, laboratoř, márnice, opuštěné staré křídlo (S06E14) a noční parkoviště. Celkový plán neexistuje.
- **Atmosféra:** Místo přiznání i lží. Clarka tu ohrožuje každá zkumavka s jeho krví.
- **Patří sem:** Helen Bryce (2. sezona), dr. Scanlan (S03E15); z pacientů Lana, Chloe, Lex a Lionel.
- **Typické scény:** omluva u lůžka, falešná diagnóza, útočník uvnitř nemocnice.
- **Klíčové epizody:** S02E16 (záblesk lodi uzdraví Marthu i Clarka), S03E15 (muž s kryptonitovou bombou), S05E03 (Clark zemře na postřelení), S06E17 (Lex oznámí smyšlený potrat), S07E01 (Chloe vstane z mrtvých).
- **Osud:** Stojí. Od 8. sezony roli přebírá Metropolis General.
- **Celý soubor:** [oddíl Smallville Medical Center](MISTA/10_Mesto_Smallville_mensi_mista.md#smallville-medical-center)

### 10. Smallville Cemetery

- **Podoba:** Náhrobky, kamenné krypty (S01E04), křoví a les na dosah. Opakuje se kamenný anděl, který bývá v záběru při Clarkových návštěvách (wiki).
- **Atmosféra:** Mrtví tu poslouchají lépe než živí. Déšť provází pohřeb George Fordmana (S01E19).
- **Patří sem:** Lana u hrobu rodičů, Clark, Kentovi; leží tu Jonathan, Alicia i Whitneyho otec.
- **Typické scény:** monolog k náhrobku, pohřeb, hrob, který lže.
- **Klíčové epizody:** S01E01 (první skutečný rozhovor Clarka s Lanou), S04E02 (Lois vykope prázdnou rakev), S05E12 (Jonathanův pohřeb), S10E04 (Clark odloží vinu), S10E21 (Clark otce neslyší).
- **Osud:** Trvá.
- **Celý soubor:** [oddíl Smallville Cemetery](MISTA/10_Mesto_Smallville_mensi_mista.md#smallville-cemetery)

### 11. Loeb Bridge

- **Podoba:** Silniční most přes Elbow River mezi Main Street a továrnou (wiki). Má zábradlí, které Lexovo Porsche prorazí (S01E01). Barvu a konstrukci zdroje nepopisují `[N]`.
- **Atmosféra:** Dluh, který se nedá splatit. Pro Clarka začátek přátelství, pro Lexe záhada.
- **Patří sem:** Clark a Lex.
- **Typické scény:** nehoda a záchrana z vody; později už jen vzpomínka nebo výčitka.
- **Klíčové epizody:** S01E01 (Clark Lexe vytáhne a oživí), S01E12 (Nixon potvrdí, že auto Clarka zasáhlo), S03E04 (minulá nehoda Conroyových), S10E01 (LX-13 záchranu Clarkovi vyčte).
- **Osud:** Zánik nic nedokládá.
- **Celý soubor:** [oddíl Loeb Bridge](MISTA/10_Mesto_Smallville_mensi_mista.md#loeb-bridge)

### 12. Riley Field

- **Podoba:** Vysoká kukuřice a uprostřed dřevěný kříž. Pole leží u továrny č. 3 (wiki). Zdroje ho střídavě nazývají i Lawson's Field `[R]`.
- **Atmosféra:** Krutý žert s rudým S na hrudi, který nechtěně předpovídá Supermana.
- **Patří sem:** Jeremy Creek a Clark jako oběti Strašáka, Whitney jako ten, kdo Clarka přiváže (S01E01), Lex jako svědek i zachránce.
- **Typické scény:** přivázaný člověk volá o pomoc; někdo projde kolem a někdo ho odváže.
- **Klíčové epizody:** S01E01 (Lex v roce 1989 najde Jeremyho a přijde o vlasy; v roce 2001 osvobodí Clarka), S10E01 (LX-13 přiváže Lois a pole zapálí).
- **Osud:** Clark požár uhasí rychlostí (S10E01), další stav pole neznáme.
- **Celý soubor:** [oddíl Riley Field a Lawson's Field](MISTA/10_Mesto_Smallville_mensi_mista.md#riley-field-a-lawsons-field)

### 13. Miller's Field

- **Podoba:** V S04E01 kukuřice, v S08E18 blátivá pláň.
- **Atmosféra:** Kolébka, z níž se stane hromadný hrob.
- **Patří sem:** Clark a Davis Bloome, dva chlapci od téže lodi (S08E18); Lois jako nálezkyně.
- **Typické scény:** nález v poli, vykopávka, odhalení toho, co leží pod zemí.
- **Klíčové epizody:** S01E20 (Hamilton tu vykope osmihranný disk), S04E01 (Lois najde Clarka bez paměti), S08E18 (vzpomínka na malého Davise a desítky těl jeho obětí).
- **Osud:** Tess tu odpálí Davisovo auto, on výbuch přežije (S08E18). Pilot spojuje dopad lodi s jiným jménem pole `[R]`.
- **Celý soubor:** [oddíl Miller's Field](MISTA/10_Mesto_Smallville_mensi_mista.md#millers-field)

### 14. Chandler's Field

- **Podoba:** Pole s větrným mlýnem, z jehož vrcholu je vidět Metropolis (S01E15). Nejde o mlýn na farmě Kentových.
- **Atmosféra:** Touha dostat se výš, než Smallville dovolí.
- **Patří sem:** Clark s Lanou, později Clark s Karou.
- **Typické scény:** výstup nahoru, pád a zachycení, pokus o let.
- **Klíčové epizody:** S01E15 (Clark chytí padající Lanu a pak ji vyvede nahoru), S01E20 (Chloe pohřbená zaživa pod mlýnem), S04E20 (smrt Evana), S10E03 (Kara učí Clarka létat).
- **Osud:** Výboj mlýn zničí (S04E20), v S10E03 přesto bez vysvětlení stojí `[R]`.
- **Celý soubor:** [oddíl Chandler's Field](MISTA/10_Mesto_Smallville_mensi_mista.md#chandlers-field)

### 15. Továrna č. 3 a Level Three

- **Podoba:** Závod na hnojiva s velínem a heliportem (S01E21). Za falešnou zdí je výtah se skrytým třetím tlačítkem; dole vede lávka asi devět metrů nad betonem (S01E08).
- **Atmosféra:** Obyčejná práce nahoře, popřený pokus dole. Podzemní kukuřici kropila zelená mlha (S01E08).
- **Patří sem:** Lex, Gabe Sullivan, bývalý údržbář Earl Jenkins; Lionel jako skutečný pán.
- **Typické scény:** rukojmí, únik plynu nebo toxinu, vloupání na cizí kartu.
- **Klíčové epizody:** S01E08 (Lex zjistí, že mu otec lhal), S01E21 (zavření a odkup zaměstnanci), S03E18 (Chloe vdechne plyn Levitas), S04E10 (unikne toxin strachu).
- **Osud:** Naposledy v S07E04, konec seriál neukáže.
- **Celý soubor:** [LuthorCorp a laboratoře](MISTA/09_LuthorCorp_a_laboratore.md)

### 16. Reeves Dam

- **Podoba:** Hráz se silnicí po koruně (S06E22). Pod ní laboratoř dělená těžkými dveřmi (S06E21), k níž vedou tunely s kryptonitem ve stěnách, na plánech vydávané za úpravnu vody (S06E19).
- **Atmosféra:** Bunkr pod tlakem vody, kde se z lidí dělají zbraně.
- **Patří sem:** Lex a jeho lékaři; pokusný voják Wes Keenan.
- **Typické scény:** proniknutí dovnitř, útěk chodbou, souboj pod zemí.
- **Klíčové epizody:** S06E19 (Clark s Lexem uvěznění v tunelech), S06E21 (Lex tu zkouší Wese jako zbraň), S06E22 (Bizarro; Chloe oživí Lois), S07E01 (hráz povolí).
- **Osud:** Protržena. Voda smete auto s Lexem (S07E01) a odkryje Kařinu loď (S07E02).
- **Celý soubor:** [oddíl Reeves Dam](MISTA/09_LuthorCorp_a_laboratore.md#reeves-dam)

### 17. Belle Reve

- **Podoba:** Psychiatrický ústav připomínající věznici (S03E08): ostnatý drát, stráže s tasery (S03E09), polstrované cely a sál s elektrodami.
- **Atmosféra:** Ponurá stísněnost. Léčba slouží jako záminka k umlčení.
- **Patří sem:** dr. Foster (S03E09), ředitel Maddox (S06E17); z pacientů Walden, Lex, Lionel, Alicia a Ian Randall.
- **Typické scény:** návštěva u zavřeného, stěny popsané kryptonskými znaky, útěk.
- **Klíčové epizody:** S02E22 (Walden uprchne), S03E09 (elektrošok vezme Lexovi sedm týdnů vzpomínek), S05E02 (Tommy Lee uteče s dvojčaty), S06E17 (pacienti míří do arény), S09E09 (Tess tu dá číst Loisinu paměť).
- **Osud:** Neukázán. V S10E14 padne jen zmínka, že pod ústavem skončil Desaad.
- **Celý soubor:** [oddíl Belle Reve](MISTA/09_LuthorCorp_a_laboratore.md#belle-reve)

## Metropolis

### 18. Daily Planet

- **Podoba:** Starší mrakodrap s otáčivým glóbem na vrcholu. Dole suterén s volně stojícími stoly, nahoře kanceláře a střecha; spojují je výtah a točité schodiště (S06E20).
- **Atmosféra:** Patro je hodnost. V suterénu se nic neutají, na střeše se rozhoduje.
- **Patří sem:** Chloe (S05E05–S07E16), Lois (od S07E02), Clark (od S08E01), Jimmy; majitelé Lex a Tess.
- **Typické scény:** hádka přes stůl, výtah jako past, schůzka na střeše, výmluva a rychlý odchod.
- **Klíčové epizody:** S05E22 (nepokoje zpustoší suterén), S07E09 (Lex list koupí), S08E02 (Clarkův první den), S10E01 (Clark chytí padající glóbus), S10E22 (Clark vyběhne na střechu jako Superman).
- **Osud:** V epilogu roku 2018 stojí a vychází (S10E22).
- **Celý soubor:** [Daily Planet](MISTA/07_Daily_Planet.md)

### 19. LuthorCorp Plaza a Level 33.1

- **Podoba:** Vysoká věž s heliportem a logem v podlaze vestibulu. Kanceláře Lionela a Lexe jsou kovově modré, Oliverova zelená (wiki). Mezi 33. a 34. patrem leží utajená úroveň 33.1 (wiki).
- **Atmosféra:** Chladná moc se svislým řádem: kdo vládne, sedí nahoře, co skrývá, je mezi patry.
- **Patří sem:** Lionel, Lex, po výbuchu Oliver (S08E14), v závěru Tess a znovu Lex.
- **Typické scény:** otec a syn přes stůl, vloupání, člověk u okna.
- **Klíčové epizody:** S02E12 (přepadení a Clarkův první velký skok), S04E07 (Mikhail míří na 33.1), S06E08 (Lana najde patro prázdné), S07E16 (Lex vystrčí Lionela z okna), S10E22 (Lex zabije Tess a ztratí paměť).
- **Osud:** Stojí, z nápisu zbude LXCORP (S10E22).
- **Celý soubor:** [LuthorCorp a laboratoře](MISTA/09_LuthorCorp_a_laboratore.md)

### 20. Watchtower

- **Podoba:** Prostor ve vrcholu nárožní věže, podobný hvězdárně (wiki). Výtah a půlkruhové dveře vedou do sálu s obrazovkami a barevnou vitráží; schody stoupají na ochoz a k ošetřovně.
- **Atmosféra:** Katedrála zkřížená s velínem. Jimmyho smrt tu zůstává přítomná.
- **Patří sem:** Chloe, od S10E05 Tess; Emil, Clark, Oliver, od S10E09 Lois.
- **Typické scény:** navádění hrdinů na dálku, omluva u okna, porada týmu, vpád.
- **Klíčové epizody:** S08E22 (Jimmy a Davis tu zemřou), S09E11 (Hawkman prohodí Olivera oknem; oba týmy se tu utkají s Iciclem), S09E19 (Chloe a Tess uvězněny vlastní ochranou), S10E05 (Tess přebírá vedení), S10E13 (tým se vrací).
- **Osud:** Stojí až do finále (S10E22). Před S08E22 je Watchtower jen Chloeino krycí jméno (S06E11).
- **Celý soubor:** [Watchtower a území hrdinů](MISTA/08_Watchtower_a_uzemi_hrdinu.md)

### 21. Queen Tower

- **Podoba:** Loft přístupný výtahem, se skleněným stolkem, balkonem a velkými prosklenými hodinami. Za nimi je zbrojnice Green Arrowa (S06E04). Fasádu zdroje nepopisují `[N]`.
- **Atmosféra:** Bohatství jako maska. Sklo láká oči, zbraně leží hned za ním a místo se opakovaně tříští.
- **Patří sem:** Oliver, Lois jako jeho partnerka, hosté z týmu (S06E11).
- **Typické scény:** odhalení identity, večer, který se zvrtne, úkryt, který neochrání.
- **Klíčové epizody:** S06E04 (Clark najde zbrojnici), S06E11 (Chloe poprvé navádí tým), S07E05 (Lana shozena z věže), S07E11 (Lois pozná Green Arrowa).
- **Osud:** Z děje zmizí po S07E11, v S09E05 ho Clark jen zmíní.
- **Celý soubor:** [oddíl Queen Tower](MISTA/08_Watchtower_a_uzemi_hrdinu.md#queen-tower)

### 22. Isis Foundation

- **Podoba:** Vpředu poradna, za zadní stěnou skrytá místnost s monitory (S07E07), za radiátorem trezor (S08E13). Nábytek ani barvy zdroje nepopisují `[N]`.
- **Atmosféra:** Dvojí dno: skutečná pomoc nakaženým a za zdí odposlech.
- **Patří sem:** zakladatelka Lana, od S07E16 Chloe; klienti, Davis Bloome.
- **Typické scény:** skupinové sezení, pátrání u obrazovek, spor o soukromí, provizorní ošetřovna.
- **Klíčové epizody:** S07E07 (Clark objeví sledovací sál), S07E15 (Brainiac uvrhne Lanu do katatonie), S08E06 (hádka kvůli jménům klientů), S08E17 (Chloe se stane Watchtower naplno).
- **Osud:** Poslední scéna je v S08E21, konec nadace neznáme.
- **Celý soubor:** [oddíl Isis Foundation](MISTA/08_Watchtower_a_uzemi_hrdinu.md#isis-foundation)

### 23. Ace of Clubs

- **Podoba:** Klub v nejvyšším patře výškové budovy. Fialová a stříbrná výzdoba, bar, parket a balkon (wiki). V zadní místnosti bývala tiskárna falešných bankovek (S08E19).
- **Atmosféra:** Studená elegance, opak Talonu. Uvnitř se hrají role, pravda čeká na balkoně.
- **Patří sem:** Oliver, Tess, Lois, Clark, za barem Jimmy (S08E19).
- **Typické scény:** slavnost jako krytí, rozhovor u zábradlí, převlek a cizí jméno.
- **Klíčové epizody:** S07E17 (vloupání během zahájení), S08E06 (vrah klub zpustoší), S08E19 (Lois jako Stiletto), S09E04 (Toyman vydírá Olivera), S10E14 (večeře pod cizím jménem).
- **Osud:** Po zpustošení se bez vysvětlení obnoví (S08E07), naposledy je v S10E18.
- **Celý soubor:** [oddíl Ace of Clubs](MISTA/11_Metropolis_mensi_mista.md#ace-of-clubs)

### 24. Metropolis General Hospital

- **Podoba:** Souvislý popis chybí `[N]`. Děj dokládá rampu se sanitkami (S08E09), sklad léků (S08E15), suterén s mrtvými (S08E06) a psychiatrii (S09E11).
- **Atmosféra:** Nejistota, kdo je pod pláštěm: záchranář je vrah (S08E16), koroner Desaad (S10E14).
- **Patří sem:** Davis Bloome, Emil Hamilton; častou návštěvou Chloe a Clark.
- **Typické scény:** lež personálu, tajné ošetření hrdiny, protivník s květinami.
- **Klíčové epizody:** S08E06 (Davis se bojí, že vraždí), S08E12 (Emil kryje původ Johna Jonese), S09E03 (karanténa), S09E10 (Zod u Loisina lůžka), S09E21 (za popálenou Tess přijde zahalená žena).
- **Osud:** V provozu, naposledy v S10E14.
- **Celý soubor:** [oddíl Metropolis General Hospital](MISTA/11_Metropolis_mensi_mista.md#metropolis-general-hospital)

### 25. Metropolis University

- **Podoba:** Kampus, krytý stadion Bulldogs a kolejní pokoj Chloe a Lany s malou obdobou Wall of Weird (S05E05). Zbytek areálu zdroje téměř nepopisují `[N]`.
- **Atmosféra:** Lesk na povrchu, zkaženost za dveřmi. Upřímně se mluví jen na koleji.
- **Patří sem:** Lana, Chloe, krátce Lois (vyloučena v S04E13).
- **Typické scény:** lákavá nabídka s háčkem, odcizení Clarka a Lany, nebezpečný večírek.
- **Klíčové epizody:** S04E13 (Clark odmítne stipendium), S05E05 (upíří sesterstvo), S05E10 (Clark se Laně vzdaluje), S05E17 (droga, která na chvíli zabíjí).
- **Osud:** Po Dark Thursday se zotavuje (S06E02) a z děje se vytratí.
- **Celý soubor:** [oddíl Metropolis University](MISTA/11_Metropolis_mensi_mista.md#metropolis-university)

### 26. Suicide Slums

- **Podoba:** Doložené jsou jen jednotlivosti: ulice překupníka (S04E05), útulek (S05E13), shromaždiště bezdomovců (S07E10) a opuštěný dům (S10E13).
- **Atmosféra:** Rub prosklených věží, čtvrť, jejíž oběti zůstávají číslem ve zprávách.
- **Patří sem:** překupník Hanison, lupiči, lidé bez domova; podle wiki tu vyrostli Lionel Luthor i Morgan Edge.
- **Typické scény:** přepadení, zásah maskovaného mstitele, hledání úkrytu.
- **Klíčové epizody:** S04E05 (Bart okrade překupníka), S05E13 (Martha přijde o Jonathanovy hodinky), S07E10 (Brainiac vysává oběti), S10E13 (Lionel z Earth-2 najde Alexandera).
- **Osud:** Čtvrť trvá beze změny.
- **Celý soubor:** [oddíl Suicide Slums](MISTA/11_Metropolis_mensi_mista.md#suicide-slums)

### 27. Byt Clarka a Lois

- **Podoba:** Studio č. 207 s odkrytými červenými cihlami, bočním oknem a dalekohledem; zařízené v červené, žluté a modré (wiki).
- **Atmosféra:** Malý domov plný věcí s příběhem; na rozdíl od farmy ho Clark nezdědil po rodičích.
- **Patří sem:** Clark a Lois.
- **Typické scény:** vybalování, spor o důvěru, slib před svatbou.
- **Klíčové epizody:** S10E17 (Lois prokoukne Clarka Luthora), S10E19 (Clarkovi uplynou hodiny, Lois tři týdny), S10E21 (Lois mu podá svůj svatební slib).
- **Osud:** Naposledy v S10E21 jako společný domov.
- **Celý soubor:** [oddíl Byt Clarka a Lois](MISTA/11_Metropolis_mensi_mista.md#byt-clarka-a-lois)

## Mimo

### 28. Fortress of Solitude

- **Podoba:** Křížící se krystalové věže v arktické pustině. Uvnitř jeden rozlehlý bílý sál s konzolí uprostřed, do níž se vkládají krystaly; nábytek doložen není.
- **Atmosféra:** Otec, který nehřeje. Světlo prozrazuje, kdo vládne: bílá a modrá značí běžný stav, rudá nákazu (S05E22), černá Brainiaca (S08E09).
- **Patří sem:** hlas Jor-Ela, Clark; z lidí nejčastěji Chloe. Lidé tu mrznou (S05E01).
- **Typické scény:** prosba a její cena, mlčení, výcvik, lest u konzole.
- **Klíčové epizody:** S05E01 (vznik), S05E12 (Clark řekne Laně pravdu, den se pak vrátí), S07E20 (Lex stavbu zboří), S08E09 (obnova a nákaza), S10E22 (Clark dostane oblek).
- **Osud:** Stojí a funguje, výcvik je dokončen (S10E22).
- **Celý soubor:** [Fortress of Solitude](MISTA/06_Fortress_of_Solitude.md)

### 29. Phantom Zone

- **Podoba:** Zvenčí plochý krystalový disk letící vesmírem (S05E22). Uvnitř kamenná pustina s jeskyněmi (S06E01), později také Zodův trůn, klece a aréna (S10E19).
- **Atmosféra:** Trest bez konce; podle wiki tu svítí modré slunce, které nezapadá. Clark je zde bez schopností (S06E01).
- **Patří sem:** kryptonští vězni a fantomové, Raya (S06E01), Kara (do S08E08), Zod (S10E19).
- **Typické scény:** chůze pustinou, souboj zranitelného Clarka, brána, kterou může projít i někdo další.
- **Klíčové epizody:** S05E22 (Zod sem Clarka uvrhne), S06E01 (Clark uteče a s ním další vězni), S08E08 (Clark a Lois najdou Karu, unikne Faora), S10E19 (Clark s Oliverem proti Zodovi).
- **Osud:** Brána je zničena, Zod zůstává uvnitř (S10E19).
- **Celý soubor:** [Mimozemská a jiná místa](MISTA/12_Mimozemska_a_jina_mista.md#phantom-zone)

### 30. Krypton a Earth-2

- **Podoba:** Krypton je ledová krajina pod rudou oblohou (wiki). Earth-2 má tytéž ulice a pokoje, ale obraz je šedý (wiki) a budovy nesou jméno LuthorCorp (S10E10).
- **Atmosféra:** První je domov, který Clark ztratil. Druhá ukazuje týž život bez lásky.
- **Patří sem:** na Krypton Jor-El, Lara, Zor-El, Kara a Zod; na Earth-2 Clark Luthor, tamní Lionel, Tess, Jonathan a Martha.
- **Typické scény:** vzpomínka jako obžaloba; Clark čte svou pověst z reakcí lidí, kteří se ho bojí.
- **Klíčové epizody:** S07E06 (Kařiny vzpomínky na válku), S07E18 (Clark uloží své dětské já do lodi), S09E07 (pád Kandoru), S10E10 (výměna s Clarkem Luthorem), S10E17 (Jonathan, který Clarka nevychoval).
- **Osud:** Krypton zanikl. Rok kolísá mezi 1986 (S07E06) a 1989 (S07E17) `[R]`. Earth-2 v seriálu trvá.
- **Celý soubor:** [Mimozemská a jiná místa](MISTA/12_Mimozemska_a_jina_mista.md)

## Co v kartách není

- **Menší adresy ve městě Smallville:** Beanery, Fordman's, šerifova stanice, Crater Lake, dům Nell Potter, Granville a Wild Coyote má soubor [menších míst Smallville](MISTA/10_Mesto_Smallville_mensi_mista.md).
- **Menší adresy v Metropolis:** muzeum, Metro Coffee Stop, Stryker's Island a telefonní budku, spolu s Excelsior Academy, jejíž poloha je neznámá, najdete v souboru [menších míst Metropolis](MISTA/11_Metropolis_mensi_mista.md); budku podrobněji rozebírá [Daily Planet](MISTA/07_Daily_Planet.md#telefonní-budka).
- **Další laboratoře:** Cadmus Labs, Summerholt Institute a pobočku 33.1 v Black Creeku popisuje [LuthorCorp a laboratoře](MISTA/09_LuthorCorp_a_laboratore.md).
- **Další adresy hrdinů a protivníků:** JSA Brownstone (S09E11) je v souboru [území hrdinů](MISTA/08_Watchtower_a_uzemi_hrdinu.md#jsa-brownstone), Club Desaad (S10E03, S10E14) mezi [menšími místy Metropolis](MISTA/11_Metropolis_mensi_mista.md).
- **Další daleká místa:** Paříž, Šanghaj, Egypt, Honduras, Star City, Apokolips a budoucí Metropolis jsou v souboru [vzdálených míst](MISTA/12_Mimozemska_a_jina_mista.md).

## Zdroje

- Ověřené soubory složky `03_SVET/MISTA`, odkázané v každé kartě. Karty z nich vybírají a nepřidávají nové údaje.
- Přehledové soubory: [Smallville: město a jeho místa](01_Smallville_mesto.md), [Metropolis a svět za ní](02_Metropolis_a_svet.md).
- Původní prameny (soubory epizod, Smallville Wiki, Wikipedie) uvádějí oddíly Zdroje jednotlivých souborů.
