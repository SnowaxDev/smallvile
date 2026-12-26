# Dějové linie seriálu

Dokument rozkládá deset sezon na samostatné linie. U každé je otázka, na kterou linie odpovídá, začátek, kroky s kódy epizod, vrchol, rozuzlení a volné konce. Podrobný děj je v souborech epizod, souvislosti jednotlivých let v přehledech sezon.

Formulace dramatické otázky a volba vrcholu jsou vždy výklad, ne údaj z děje. Platí to pro celý dokument, proto je značka `[I]` dál jen u hodnotících vět uvnitř textu.

## Jak linie drží pohromadě

Celý seriál se dá popsat třemi patry. `[I]`

1. **Osobní patro** (1–8): tajemství, osud, přátelství s Lexem, rodiny, láska, přátelé. Běží nepřetržitě a dává událostem význam.
2. **Mytologické patro** (9–16): kameny, Veritas, Zod, Brainiac, Doomsday, Kandor, Darkseid. Každá hrozba zde vzniká z následků té předchozí, většinou z Clarkova rozhodnutí.
3. **Společenské patro** (17–20): meteoritem nakažení, tým hrdinů, veřejná identita a stát, který ji chce kontrolovat.

Hlavní příčinný řetěz ukazuje schéma. Šipka znamená „umožnilo“ nebo „vyvolalo“.

```mermaid
flowchart TD
  A["Meteorický roj 1989: přílet Clarka i Davise (S01E01, S08E18)"]
  B["Meteoritem nakažení (od S01E01)"]
  C["Lexovo pátrání po nehodě na mostě (S01E04)"]
  D["Zničení lodi a útěk do Metropolis (S02E23)"]
  E["Jonathanova dohoda s Jor-Elem (S03E01)"]
  F["Hledání tří kamenů a druhý roj (S04E22)"]
  G["Černá loď a Brainiac (S05E01)"]
  H["Jonathan umírá místo Lany (S05E12)"]
  I["Zod v Lexově těle (S05E22)"]
  J["Útěk z Phantom Zone, uprchlíci (S06E01)"]
  K["Level 33.1 a Project Ares (S06E08, S06E21)"]
  L["Oliverův tým (S06E11)"]
  M["Protržená přehrada: Kara a její loď (S07E01, S07E02)"]
  N["Veritas a smrt Lionela (S07E16)"]
  O["Koule zboří Fortress (S07E20)"]
  P["Brainiac v Chloe (S08E09)"]
  Q["Doomsday (S08E10, S08E22)"]
  R["Orb vypustí Zoda a Kandořany (S08E22)"]
  S["Clarkova krev dá Zodovi sílu (S09E14)"]
  T["Book of Rao otevře portál (S09E21)"]
  U["Darkseid na Zemi (S10E01)"]
  V["Zákon o registraci vigilantů (S10E07)"]
  W["Apokolips, let, Superman (S10E22)"]

  A --> B
  A --> C
  A --> D
  B --> K
  D --> E
  E --> F
  F --> G
  F --> H
  G --> I
  I --> J
  K --> L
  J --> M
  K --> M
  C --> N
  M --> N
  N --> O
  G --> P
  A --> Q
  P --> Q
  O --> R
  R --> S
  S --> T
  T --> U
  U --> V
  L --> V
  V --> W
  U --> W
  O -.-> W
```

Přerušovaná šipka vede od Lexe k finále: Lex, který kouli použil, se vrátí v těle z klonů a oba si před závěrečným bojem potvrdí, že zůstanou protivníky (S10E22).

## Matice linií a sezon

● hlavní linie sezony · ○ vedlejší nebo přípravná · – bez významu. Zařazení je redakční odhad podle počtu a váhy epizod. `[I]`

| Linie | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Clarkovo tajemství | ● | ● | ● | ● | ● | ● | ○ | ● | ● | ● |
| 2. Osud a Jor-El | ○ | ● | ● | ● | ● | ○ | ● | ○ | ● | ● |
| 3. Clark a Lex | ● | ● | ● | ○ | ● | ○ | ● | ○ | – | ○ |
| 4. Rodina Luthorů | ● | ● | ● | ○ | ○ | ○ | ● | ○ | – | ● |
| 5. Clark a Lana | ● | ● | ● | ○ | ● | ● | ● | ● | – | – |
| 6. Lois | – | – | – | ○ | ○ | ○ | ○ | ● | ● | ● |
| 7. Kentovi | ● | ● | ● | ○ | ● | ○ | – | – | ○ | ○ |
| 8. Chloe, Jimmy, Oliver | ○ | ○ | ● | ○ | ○ | ○ | ● | ● | ● | ○ |
| 9. Kameny moci | – | ○ | ○ | ● | ○ | – | – | ○ | – | – |
| 10. Veritas | – | – | – | – | – | – | ● | ○ | – | ○ |
| 11. Zod a Phantom Zone | – | – | – | – | ● | ● | ○ | ○ | ● | ○ |
| 12. Brainiac | – | – | – | – | ● | ○ | ● | ● | – | ○ |
| 13. Kara a rod El | – | – | ○ | – | – | – | ● | ○ | – | ○ |
| 14. Doomsday | – | – | – | – | – | – | – | ● | – | – |
| 15. Kandor | – | – | – | – | – | – | – | ○ | ● | – |
| 16. Darkseid | – | – | – | – | – | – | – | – | ○ | ● |
| 17. Nakažení a 33.1 | ● | ● | ○ | ○ | ○ | ● | ○ | ○ | – | – |
| 18. Hrdinové a liga | – | – | – | ○ | ○ | ● | ○ | ● | ● | ● |
| 19. Blur a dvojí identita | – | – | – | – | – | – | – | ● | ● | ● |
| 20. Checkmate a VRA | – | – | – | – | – | – | – | – | ● | ● |

Z tabulky je vidět zlom mezi sedmou a osmou sezonou. S Lexem, Lionelem a brzy i Lanou mizí tři nosné linie z osobního patra a místo nich nastupují Lois, Blur a tým. `[I]`

---

## Osobní patro

### 1. Clarkovo tajemství

**Otázka:** Může Clark někoho milovat a zároveň mu lhát o tom, kdo je?

**Začátek.** Jonathan ukáže synovi loď ve sklepě a téhož týdne Clark zapře Lexovi, že ho auto na mostě zasáhlo (S01E01). Od první chvíle tedy existují dva okruhy: rodina, která ví, a všichni ostatní.

**Kroky.**
- *Vyděrači a svědci.* Policista Phelan ukáže, že odhalení může být zbraň (S01E09), Ryan, že nemusí být hrozbou (S01E16). Nixon Clarkovu sílu natočí (S01E21) a zemře i s tajemstvím, když ho Lex zastřelí, aby zachránil Jonathana (S02E01).
- *První dobrovolné přiznání.* Pete se pravdu dozví od Clarka (S02E03). O rok později ho kvůli ní zmlátí agent Loder a Pete z města odejde, aby kamaráda jednou neprozradil (S03E21). Clark si z toho odnese pravidlo, podle něhož pravda přátele ohrožuje.
- *Alicia.* První dívka, před níž Clark nemusí nic skrývat, protože se zachrání navzájem ve spadlém výtahu (S03E14). Její láska přejde v posedlost. Když se vrátí, tajemství zachová, ale sama rozhodne, že ho má znát i Chloe, a nastraží nehodu, při níž se Clark prozradí (S04E12).
- *Chloe.* Uvidí Clarka zachytit padající auto (S04E12), mlčí a přizná se až po druhém roji (S05E01). Clark jí na oplátku řekne i o svém původu. Je to první přítel, který pravdu unese bez odchodu. `[I]` O paměť ji Clark připraví až ve snaze zbavit ji Brainiaca (S08E09) a vrátí se jí po zásahu Legie (S08E11).
- *Lana.* Pravdu slyší v den, který Jor-El vrátí zpět (S05E12). Schopnosti pak uvidí potají ve vinném sklepě (S06E16) a o původu si s Clarkem promluví až těsně před svou předstíranou smrtí (S06E22).
- *Lionel.* Přizná, že ví, když před ním Clark zachytí výtah (S05E19). Podle jeho slov od chvíle, kdy držel kámen. `[R]` S08E18 naznačuje, že o dítěti z hvězd věděl už v roce 1989.
- *Lex.* Pětkrát pravdu zahlédne a pětkrát o ni přijde: po transu (S01E11), po elektrošoku (S03E09), po spojení obou polovin (S04E17), s vrácením dne, v němž zemřela Lana (S05E12), a po Zodově posedlosti (S05E22, S06E01). Zůstane mu až ta z Pevnosti (S07E20), a to do chvíle, kdy mu Tess vymaže celou paměť (S10E22).
- *Spolubojovníci.* Bart ho pozná při krádeži (S04E05), s Oliverem si tajemství odkryjí navzájem (S06E04). Jimmy uhodne správně, ale nechá si to vymluvit inscenovanou záchranou (S08E07). Jistotu získá v den své smrti (S08E22). Tess po důkazu pátrá celou osmou sezonu (S08E16) a oboustranná hra na nevědomost končí v S09E07.
- *Zveřejnění nanečisto.* Vydíraný novinářkou Lindou Lake se Clark přes Loisin článek prozradí celému světu. Nejdřív ho oslavují, pak ho Linda obviní z invaze a z vraždy Lexe, přijdou agenti a on čas vrátí (S08E15).

**Vrchol.** Polibek u telefonní budky, z něhož Lois pozná, že Blur je Clark (S09E21). Tajemství tu poprvé padne díky vztahu, ne navzdory jemu. `[I]`

**Rozuzlení.** Clark se Lois přizná v S10E05 a zjistí, že na něj čekala. Od té chvíle nejde o to, zda pravdu říct, ale jak s ní žít. Odpovědí jsou brýle: masku nenosí hrdina, nýbrž novinář (S10E14).

**Volné konce.** Clark se nikdy pořádně nevyrovná s tím, že o Lexově paměti mlčel (S03E09) a že Chloe vzal vzpomínky bez jejího souhlasu (S08E09). Kolegové z redakce jeho tvář bez brýlí znají, seriál to neřeší. `[I]`

### 2. Osud a Jor-El

**Otázka:** Rozhodne o Clarkovi ten, kdo ho poslal, nebo ti, kdo ho vychovali?

**Začátek.** Klíč předá Clarkovi kryptonský jazyk, Virgil Swann mu prozradí jméno Kal-El a loď přidá druhý vzkaz: má lidem vládnout silou (S02E17).

**Kroky.**
- *Vzpoura.* Hlas z lodi žádá, aby opustil rodinu (S02E22). Clark loď zničí, tlaková vlna převrátí auto rodičů a Martha přijde o dítě (S02E23). Uteče do Metropolis pod červeným kryptonitem.
- *Dluh.* Jonathan získá od Jor-Ela síly, aby syna přivedl zpět, a tajně něco slíbí (S03E01). Rok 1961 ukáže Jor-Ela jako mladého muže, který pro syna vybral Kentovy sám (S03E06). Přesto si pro Clarka přijde násilím (S03E22).
- *Poslušnost pozdě.* Clark se vrátí jako Kal-El a poprvé letí, ale bez vlastního vědomí (S04E01). Úkol s kameny splní až ve chvíli, kdy už padají meteority (S04E22).
- *Škola, kterou stále přerušuje.* Slíbí, že se vrátí do západu slunce, zůstane u zraněné Lany a přijde o schopnosti (S05E01). Jor-El ho vzkřísí a oznámí cenu (S05E03). Zaplatí ji Jonathan (S05E12).
- *Druhá strana otce.* Raya vypráví o Jor-Elovi jako o statečném muži (S06E06). Kařiny vzpomínky odhalí spor bratrů a Zor-Elovu zradu (S07E06). Clark neposlechne, oživí Laru i Zor-Ela, o matku zase přijde (S07E08) a za trest ho otec zmrazí ve Fortress.
- *Svět bez Clarka.* Jor-El mu ukáže, k čemu by vedlo, kdyby se nenarodil pro Zemi. Clark poslání přijme a na Kryptonu uloží sám sebe do lodi (S07E18).
- *Osamělý výcvik.* Po Jimmyho smrti odhodí lidskou identitu a cvičí v černém (S09E01). Klon Jor-Ela mu před smrtí uloží zachránit Zoda (S09E07). Poprvé tak neslyší rozkaz, ale prosbu.
- *Zavržení a smír.* Po souboji s Lexovým klonem mu Jor-El odepře oblek (S10E01). Lois v Pevnosti vymůže omluvu a důvěru (S10E08). Další zkouška Lois ale Clarka rozzlobí natolik, že konzoli vypne (S10E20).

**Vrchol.** Darkseid vrhne Clarkem přes stodolu. Clark přijme Jonathana i Jor-Ela zároveň a zůstane viset ve vzduchu ([S10E22](../01_CHRONOLOGIE/SEZONA_10/S10E22_Finale_Part_2.md)).

**Rozuzlení.** Jor-El uvolní oblek z ledu, Jonathan mu ho podá. Spor dvou otců končí tím, že žádný nemusí prohrát.

**Volné konce.** Není jasné, kolik z Jor-Ela je vědomí a kolik program. Vzkaz o vládnutí z S02E17 nikdo výslovně neodvolá, seriál od něj jen tiše ustoupí. `[I]` Zámlka, že zásah Finea dýkou otevře portál (S05E22), zůstává bez vysvětlení.

### 3. Clark a Lex

**Otázka:** Musí se z přátel stát nepřátelé, nebo to způsobí jejich lži?

**Začátek.** Clark vytáhne Lexe z řeky a zapře nemožné (S01E01). Cassandra Carver uvidí Lexe v Oválné pracovně a pod krvavým deštěm (S01E06). Divák tedy zná konec přátelství dřív, než pořádně začne.

**Kroky.**
- *Přátelství pod dohledem.* Lex pověří Nixona vyšetřováním nehody (S01E04), výsledek mu zakáže otisknout (S01E12), a přece si schovává osmihranný klíč (S01E20). Clark mu zase nikdy neřekne, že jeho podezření jsou oprávněná.
- *Oba vědí, že druhý lže.* Lex mluví o mimozemském jazyce přímo a Clark uhýbá (S02E17). Helen vpustí do místnosti plné důkazů, ale Clarkovi o ní neřekne (S02E18).
- *Zrada mlčením.* Lex uvidí, jak se o Clarka roztříští auto (S03E08), Belle Reve mu vzpomínku vymaže a Clark mu pravdu zatají (S03E09). O rok později Clark najde místnost posedlosti a přátelství ukončí (S03E22).
- *Smír na zkoušku.* Lex místnost vyklidí a předá mu složku (S04E04), nazve ho bratrem (S04E16). Hned nato jeho temná polovina ukáže, co v něm čeká (S04E17). Definitivně se rozejdou po vloupání do LuthorCorpu, které Lex sledoval jako test (S05E02).
- *Soupeři.* Senátní volby (S05E12), Simone (S05E16), Zod v Lexově těle (S05E22) a Lana u oltáře (S06E16).
- *Poslední záblesky.* V zasypaných tunelech si navzájem zachrání život (S06E19). V Lexově mysli Clark najde Alexandera, chlapce, který ho označí za svého nejlepšího přítele (S07E12). Lex toto dítě v představě spálí vzápětí po otcovraždě (S07E16).

**Vrchol.** Lex drží slábnoucího Clarka v náručí, říká, že ho miloval jako bratra, a nechá na oba spadnout Fortress (S07E20).

**Rozuzlení.** Dvojí. Nemocný Lex připraví bombu na střeše Daily Planet a vybuchne v kamionu, který odpálil Oliver (S08E14). Vrátí se v těle složeném z klonů, nabídne Clarkovi vzájemně potřebné nepřátelství a Tess mu vzápětí vymaže paměť (S10E22). V roce 2018 je z něj zvolený prezident v bílém obleku, takže vize z S01E06 se plní alespoň v první polovině.

**Volné konce.** Tělo složené z klonů Lexův návrat vysvětlí jen zpola: kdo zahynul v kamionu, jehož ostatky byly určeny jako Lexovy (S08E14), a kde byl Lex mezitím, se nedozvíme (S10E22). Neví se ani, z čeho v roce 2018 pramení jeho nepřátelství vůči Supermanovi, když si společnou minulost nepamatuje. `[I]`

### 4. Rodina Luthorů

**Otázka:** Dá se být Luthorem a nestát se Lionelem?

**Začátek.** Lex řídí zapadlou továrnu, kam ho otec odklidil (S01E01). Šermířský souboj a příkaz propouštět z něj dělají syna, který se vzpírá, ale pravidla hry přejímá (S01E03).

**Kroky.**
- *Válka o firmu.* Lex nechá otce chvíli ležet pod sloupem (S01E21), pak ho vyprostí (S02E01). Lionel předstírá slepotu, pohltí LexCorp (S02E13), získá na svou stranu Lucase a prozradí se teprve pod namířenou zbraní (S02E15).
- *Vražda prarodičů.* Morgan Edge potvrdí, že si Lionel objednal smrt rodičů (S03E08). Lionel nechá syna zavřít a vymazat (S03E09). Chloe a Lex ho za tuto vraždu dostanou do vězení (S03E21).
- *Julian.* Lex si vybaví, že bratra neudusil on, ale jejich matka. Lionel ho trestal za cizí čin a jeho lítost přichází pozdě (S03E19).
- *Náprava s trhlinami.* Výměna těl uzdraví Lionelova játra (S04E06). Černým kryptonitem rozdělený Lex v něm probudí staré já (S04E17). Potom se stane Jor-Elovou nádobou (S05E03) a Marthinu důvěru si získá vydíráním, které sám zosnoval (S05E15). Donutí Lanu ke sňatku, aby měl v Lexově blízkosti vlastního člověka (S06E16, S06E19), a uvězní Clarka, údajně pro jeho bezpečí (S07E14).
- *Otcovražda.* Lex vystrčí Lionela z okna kvůli klíči Veritas ([S07E16](../01_CHRONOLOGIE/SEZONA_07/S07E16_Descent.md)). Předtím nechal zabít i Granta, klon Juliana (S07E10).
- *Dědicové.* Tess zjistí, že je Lutessa, Lionelova odložená dcera (S10E08). Zrcadlová skříňka přivede jiného Lionela z Earth-2 (S10E10, S10E13). Klon Alexander, polovinou genů Clarkův, se odmítne stát novým Lexem a přijme jméno Conner Kent (S10E16, S10E17).

**Vrchol a rozuzlení.** Lionel z Earth-2 prodá duši za Lexův život a stane se Darkseidovým tělem. Lex bodne Tess „z lásky“, aby se nestala jím, a ona odpoví, že ji už zachránil Clark (S10E22). Otázka tedy dostane tři odpovědi: Lex ne, Tess ano za cenu života, Conner ano díky jiné rodině. `[I]`

**Volné konce.** Lucas se po S02E15 v ději neobjeví a v S04E16 i S07E09 na něj Lex nevzpomene, ačkoli mluví o touze po bratrovi. Lexovy vraždy z let 2006–2008 nemají soudní dohru.

### 5. Clark a Lana

**Otázka:** Čemu láska neodolá: tajemství, nebo pravdě?

**Začátek.** Lana nosí na krku kámen, který Clarka oslabuje a připomíná smrt jejích rodičů (S01E01). Překážka je od začátku hmotná i mravní.

**Kroky.**
- *Přibližování.* Whitney narukuje (S01E21), padne (S02E11) a Clark s Lanou se stanou párem na jediný den před výbuchem lodi (S02E22, S02E23).
- *Ústup z viny.* Clark ji po návratu z Metropolis odmítne (S03E02), chce jí pravdu říct a po Petově zbití zase mlčí (S03E21). Lana odletí do Paříže (S03E22) a přiveze si odtud Jasona a znamení hraběnky Isobel (S04E01).
- *Krátké štěstí.* Bez schopností Clark nemusí nic skrývat (S05E02). Jakmile o ně znovu má (S05E03), začne znovu i lhát.
- *Vrácený den.* Lana pravdu přijme, zasnoubí se a zemře. Clark den vrátí a mlčí, čímž ji zachrání a ztratí (S05E12). Nakonec jí řekne, že ji nemiluje (S05E16).
- *Lex.* Lana ho zvolí, protože jí slibuje pravdu (S05E11, S05E20). Dostane falešné těhotenství (S06E18) a manželství vynucené Lionelem (S06E16).
- *Po pravdě.* Společný život na farmě ukáže, že problém není jen v tajemství. Lana vězní Lionela (S07E05), sleduje Lexe a s vypůjčenými schopnostmi je připravená zabíjet (S07E07). Měsíc žije s Bizarrem a nic nepozná (S07E10).
- *Vynucený odchod.* Brainiac Lanu uvrhne do katatonie (S07E15). Když se probere, nechá Clarkovi jen nahrávku na rozloučenou s tím, že ho svět potřebuje víc než ona (S07E20). Teprve po jejím návratu (S08E10) vyjde najevo, že ji k ní donutili Lexovi lidé, že z jejich zajetí utekla a měsíce tvrdě cvičila (S08E13).
- *Rovnost.* Oblek Prometheus ji poprvé postaví vedle Clarka jako rovnou (S08E13).

**Vrchol a rozuzlení.** Lana pohltí kryptonit z bomby na Daily Planet, zachrání město a tím znemožní, aby se Clarka kdy dotkla (S08E14). Na začátku je dělil její náhrdelník, na konci kryptonitem nasáklé tělo. `[I]`

**Volné konce.** Kam Lana odešla a co s mocí dělá, televizní seriál neukáže. Věznění Lionela pro ni nemělo následky. `[R]` Kdo stál za střelbou na ni v S06E20, díl výslovně neuzavře; podle Wikipedie měl útok krýt senátora Burkeho. V nové verzi S05E12 se s Clarkem rozejde, v S05E15 jsou zase pár a usmíření nikde nezazní.

### 6. Lois Lane

**Otázka:** Kdy Lois pozná, že muž, kterého hledá, sedí naproti ní?

**Začátek.** Pátrá po zmizelé Chloe a v kukuřici najde nahého Clarka bez paměti (S04E01).

**Kroky.**
- *Hledání povolání.* Vyloučí ji z univerzity (S04E13), řídí Marthinu kancelář (S05E18) a teprve vrata spadlá z nebe z ní udělají novinářku (S06E02). Smrt kamaráda Wese promění zvědavost v osobní válku s Lexem (S06E21).
- *Oliver.* Miluje ho, aniž ví, že loví právě jeho (S06E04). Když pravdu odhalí, odmítne být druhá po světě, který zachraňuje (S07E11). Přesně tuto obavu si přinese ke Clarkovi.
- *Cit, který předběhne řeč.* Detektor lži potvrdí, že Clarka miluje (S08E05). Na svatbě Chloe se s ním málem políbí (S08E10). Ve zrušené verzi dní zná pravdu a stojí při něm (S08E15).
- *Dva muži, jeden hlas.* Clark s ní mluví jako Blur (S08E19, S09E01). Lois ho podle hlasu pozná, Clark s Chloe ji však přelstí (S09E08). Přesto spolu začnou chodit (S09E09), než ji nedůvěra a falešný Blur dovedou k rozchodu (S09E20).
- *Partnerka.* Ví a čeká (S10E01). K sobě se vrátí a vyznají si lásku na školním srazu (S10E04). Po Clarkově přiznání (S10E05) si vymůže místo v týmu (S10E09), zásnuby (S10E11) i podíl na rozhodování. Jediný den s jeho schopnostmi jí ukáže, kolik času by světu brala, a svatbu zruší (S10E20). Rozhodnutí změní, když si přečte Clarkův svatební slib (S10E21).

**Vrchol.** Přerušený obřad, u něhož se místo „ano“ rozhoduje o Oliverově duši (S10E21).

**Rozuzlení.** Lois se s cizím průkazem dostane do Air Force One, u ministra obrany vymůže hrdinům pět minut před jaderným úderem a Clark mezitím vzlétne (S10E22). Zachraňují svět odděleně a každý tím, v čem je dobrý.

**Volné konce.** Svatba se neuskuteční ani v roce 2018. Lois si nepamatuje, co prožila v budoucnosti pod Zodovou vládou; ví to Clark, Tess a zčásti Chloe (S09E09).

### 7. Kentovi

**Otázka:** Co všechno rodina zaplatí za dítě, které si nechala?

**Začátek.** Manželé najdou chlapce u lodi (S01E01). Papíry k adopci opatřil Lionel, a tím nad nimi získal moc (S02E07).

**Kroky.**
- *Peníze a pýcha.* Zadlužená farma (S01E05), otrávené stádo (S01E14), Lexův vrácený šek (S01E20). O farmu přijdou a zpět ji dostanou jako Lexův dar (S03E01, S03E02).
- *Marthina tajemství.* Pracuje pro Lionela (S02E05), schová klíč od lodi (S02E12), otěhotní (S02E16) a o dítě přijde (S02E23).
- *Jonathanovo srdce.* Zkolabuje po vypůjčených silách (S03E12), po operaci se vrátí do života (S03E15). Kandiduje proti Lexovi, vyhraje a tutéž noc zemře po rvačce s Lionelem ([S05E12](../01_CHRONOLOGIE/SEZONA_05/S05E12_Reckoning.md)).
- *Marthina politika.* Převezme manželovo křeslo (S05E14), přijme křeslo po zavražděném senátoru Burkovi, odejde do Washingtonu (S06E22) a vrátí se jako Red Queen, která syna chrání před Zodem i před Checkmate (S09E20).

**Vrchol.** Jonathanova smrt. Clark ví, že si ji vyměnil za Lanin život.

**Rozuzlení.** Jonathan se synovi zjevuje a zbavuje ho viny (S05E17, S10E01), Brainiac 5 ukáže, že zemřel vlastní volbou (S10E04). Martha dá Clarkovi a Lois jako svatební dar listinu k farmě (S10E17) a ujme se Connera. Obraz Jonathana podává oblek (S10E22).

**Volné konce.** Co Lionel Jonathanovi v osudný večer ukázal, S05E12 neodhalí a vysvětlení z S05E21 stojí jen na jeho slově. Kandidatura do Senátu, pro niž Martha sbírala podporu v S06E04, vyšumí a nahradí ji uvolněné Burkeho křeslo (S06E22).

### 8. Chloe, Jimmy a Oliver

**Otázka:** Jak žije člověk, který pomáhá hrdinovi ze stínu?

**Začátek.** Chloe vede školní noviny a Zeď podivností (S01E01). Miluje Clarka a ten ji nechá na plese (S01E21).

**Kroky.**
- *Zrada a splátka.* Ze žárlivosti slíbí Lionelovi materiál o Clarkovi (S02E23). Lionel ji pak vydírá (S03E03), Clark to vyslechne (S03E10). Chloe pravdu o vraždě prarodičů nahraje a svědectví málem zaplatí životem (S03E18, S03E21, S03E22).
- *Spojenkyně.* Od S05E01 drží tajemství, od S06E11 řídí tým jako Watchtower.
- *Nakažená.* Zjistí, že i ona patří k meteoritem nakaženým (S06E15). Umí léčit, ale zranění přebírá na sebe (S06E22, S07E12). Střet s Brainiacem jí schopnost vezme a zanechá v ní jeho kus (S07E20, S08E09).
- *Jimmy.* Rozchody a návraty končí svatbou, na niž vtrhne Doomsday (S08E10). Chloe uvěří Davisovi místo manželovi (S08E16) a s Davisem uteče (S08E20). Usmíří se až několik minut před Jimmyho smrtí (S08E22).
- *Samota u obrazovek.* Prosí Clarka, aby Jimmyho vrátil v čase, a on odmítne (S09E01). Hromadí kryptonit pro případ, že by selhal (S09E14), a sblíží se s Oliverem (S09E15).
- *Oběť.* Vymění se za uneseného Olivera (S10E01), předstírá smrt (S10E02), osvobodí tým z virtuálního vězení (S10E12) a s Oliverem se vezme (S10E15).

**Vrchol.** Vyrazí Oliverovi z ruky prsten, který by Clarka navždy zbavil schopností (S10E21).

**Rozuzlení.** V roce 2018 čte synovi komiks o Clarkovi (S10E22). `[R]` Že otcem je Oliver, díl sám neříká.

**Volné konce.** Spoluvina na ukrývání Davise a odklízení obětí (S08E19) se nikdy nedostane na stůl. Jimmyho jméno převezme mladší bratr (S08E22, S10E22), což je oprava pro diváka, který zná Jimmyho z jiných verzí. `[I]`

---

## Mytologické patro

### 9. Kameny moci

**Otázka:** Kdo dřív spojí tři krystaly s kryptonským věděním a co s ním udělá?

**Začátek.** Osmihranný klíč (S01E20) a jeskyně Kawatche s prohlubní pro něj (S02E10) založí hledačskou linii. O kamenech samotných se mluví od chvíle, kdy Kal-El vyrve první Lexovi z letadla (S04E01).

**Kroky.** Mapu skrývá Lexův rukopis (S04E05). Crystal of Water vymění těla Clarka a Lionela a pak putuje přes Bridgette Crosby k Teagueovým (S04E06, S04E18). V Šanghaji se o Crystal of Air střetnou Clark, Lex, Jason a duch čarodějnice Isobel v Lanině těle (S04E15). Lana kámen tají (S04E16), Lionel si jed a protijed vymění za polohu vodního kamene (S04E20).

**Vrchol.** Isobel kamenem probodne Genevieve Teague. Lidská krev na krystalu přivolá druhý meteorický roj a černou loď (S04E22).

**Rozuzlení.** Clark kameny spojí a hodí výsledný krystal do ledu, kde vyroste Fortress of Solitude (S04E22, S05E01). Crystal of Knowledge se v osmé sezoně najde v jejích troskách a Pevnost z něj vznikne znovu (S08E01, S08E09).

**Volné konce.** Neznámý plátce mučení v Šanghaji (S04E15). Lionelova slova, že Lana je „vyvolená“ (S04E21). Přemístění kamenů mezi majiteli se děje často mimo obraz.

### 10. Veritas

**Otázka:** Kdo o příchodu dítěte z hvězd věděl předem a chtěl ho ovládnout?

**Začátek.** Dopis od Patricie Swann a neznámý znak (S07E11), potom slovo Veritas v Lexově dětské vzpomínce (S07E12).

**Kroky.** Patricia vysvětlí, že Swannovi, Queenovi, Teagueovi a Lionel čekali na Poutníka (v originále The Traveler) a že z nich téměř nikdo nežije (S07E14). Lex ji dá zabít kvůli klíči na krku. Druhý klíč drží Lionel a marně ho nabízí Clarkovi (S07E15). Po jeho smrti Lex otevře schránku v Curychu (S07E16, S07E17). Edward Teague chce Clarka raději obětovat, než aby ho někdo ovládl, a Lex si z Montrealu odnese další klíč (S07E19).

**Vrchol.** Lex rozbije krb ve vlastním domě. Zařízení, za nímž objel svět, měl celý život u nohou (S07E19).

**Rozuzlení.** Koule zboří Fortress a připraví Clarka o schopnosti (S07E20). Linie tím svůj účel splní, ale koule žije dál: Tess ji přejme jako Orb a ten vypustí Zoda (S08E21, S08E22). Deníky společnosti nakonec poslouží dobru, protože v nich Tess najde polohu Orionova luku (S10E19) a Lex zná proroctví o spasiteli, který vítězí inspirací (S10E22).

**Volné konce.** `[R]` Kdo zabil jednotlivé členy: Patricia viní Lionela, jeho údajná vina na Swannově smrti však nesedí s jeho stavem v S04E15. U Oliverových rodičů S08E03 Lionelovu vinu potvrdí. Celá společnost je dodatečná konstrukce a zpětně mění význam starších setkání, například Lionela se Swannem v S03E17. `[I]`

**Příbuzný motiv: Naman a Sageeth.** Kawatchská legenda mluví o ochránci a o bratrovi, který se proti němu obrátí (S02E10). Čepel Palak se má rozpadnout v ruce Sageetha a rozpadne se ve chvíli, kdy po ní sáhnou Lionel i Lex (S03E20). Sedmá sezona vyloží legendu jako střet Clarka s Lexem (S07E19), osmá ji přepíše: Tess za Sageetha pokládá Davise (S08E18). Jednoznačné rozhodnutí seriál nedá.

### 11. Zod a Phantom Zone

**Otázka:** Lze porazit diktátora, aniž by se mu vítěz začal podobat?

**Začátek.** Aethyr a Nam-Ek ohlásí svého generála a Clark je pošle do vězení, z něhož chtějí Zoda vytáhnout (S05E01).

**Kroky, první Zod.** Fine přiměje Clarka vložit do Pevnosti černý krystal (S05E08). Když to nevyjde, upraví pro Zoda Lexovo tělo (S05E21). Jor-El přikáže nádobu zabít, Clark odmítne, hodí dýku po Fineovi a portál otevře (S05E22). Unikne díky Raye a krystalu, do něhož Zoda vtáhne při předstíraném podání ruky (S06E01).

**Kroky, uprchlíci.** S Clarkem se dostanou ven další vězni. Během šesté sezony je střídavě loví on a John Jones: Gloria (S06E03), Baern, který zabije Rayu (S06E06), Aldar (S06E08), Hudson s falešnou psychiatrií (S06E12), Titan (S06E17). Poslední fantom si vezme Clarkovu DNA a je z něj Bizarro (S06E22). Slunce ho oslabí (S07E01), později Clarka na měsíc nahradí a zničí ho modrý kryptonit (S07E10).

**Kroky, druhý Zod.** Orb přivede mladšího majora, který neví, čím se stal (S08E22). Jeho příběh patří k linii Kandoru (č. 15).

**Vrchol a rozuzlení.** Klon odejde zlatým světlem proti své vůli (S09E21). Ve Phantom Zone splyne s přízrakem původního generála, ovládne vězení a láká tam Clarka s Oliverem. Ti ho přelstí a bránu uzavřou (S10E19).

**Volné konce.** Zod žije. Ve vězení po S10E19 zůstává i otázka spravedlnosti: Clark tam poslal Sladea bez soudu (S10E11) a Zod ho vrátil jako návnadu. Bránu mu přitom otevřela Clarkova krev, kterou má v těle od S09E14.

### 12. Brainiac

**Otázka:** Co se stane, když nejlepším učitelem je nepřítel?

**Začátek.** Z černé lodi vyteče kov a složí se v profesora Miltona Finea (S05E01).

**Kroky.** Fine si získá důvěru pravdou o Lexovi (S05E04), stříbrným kryptonitem Clarka odcizí blízkým (S05E07) a onemocněním Marthy ho dovede k Zodovi (S05E08). Po porážce se vrátí přes Honduras a Lexe (S05E16, S05E21) a na počátku nepokojů vypne světovou elektřinu (S05E22). V sedmé sezoně unikne jako tekutina (S07E07), vysaje svého tvůrce Dax-Ura (S07E10), uvězní Lanu v jejím těle (S07E15) a pokusí se zabít Clarka jako nemluvně (S07E17, S07E18). Ve finále vystupuje jako Kara a dovede Lexe k přesvědčení, že je předurčený Poutníka zastavit (S07E20).

**Vrchol.** Ovládne Chloe. Legie z budoucnosti radí ji zabít, Clark trvá na záchraně a uspěje (S08E11).

**Rozuzlení.** Zbytky odnese Legie do budoucnosti. Vrátí se jako přátelský Brainiac 5 a pomůže Clarkovi odpustit si minulost (S10E04). Milosrdenství se tu vyplatí doslova: zachráněný nepřítel zachrání zachránce. `[I]` Druhou stranu mince řekne Rokk: právě Chloeina záchrana udržela pouto, díky němuž přežil Doomsday (S08E22).

**Volné konce.** Citlivost na kryptonit se mění od epizody k epizodě (S05E08, S07E07, S07E20). Kdy přesně nahradil Karu, se nedozvíme.

### 13. Kara a rod El

**Otázka:** Je Clark poslední, a pokud ne, kdo je pro něj rodina?

**Začátek.** Falešná Kara vybere Jonathanův dluh (S03E22). Skutečná se probudí, když voda z přehrady zaplaví její loď (S07E01, S07E02).

**Kroky.** Jor-El nařídí Clarkovi na ni dohlížet, ale nevěří jejímu otci (S07E02). Vymazaná vzpomínka ukáže, že Zor-El toužil po Laře a chtěl bratra zabít (S07E06). Po Zor-Elově pokusu vyhubit lidstvo přijde Kara o paměť (S07E08) a s Lexem hledá, kdo je (S07E13). Paměť jí Jor-El vrátí na Chloeinu prosbu (S07E14). Aby zachránila Lanu, vydá se Brainiacovi (S07E15) a skončí ve Phantom Zone (S07E20).

**Vrchol.** Vrací se jako vyvolená místo Clarka, protože umí létat a nepochybuje (S10E03).

**Rozuzlení.** Náramkem zažene Darkseida, když se vrhne na Clarka (S10E03), přesto jí Jor-El oznámí, že poslední boj není její. Odejde do budoucnosti s prstenem Legie (S10E20).

**Volné konce.** Kara slíbila zůstat, dokud temnota trvá, a mezi S10E03 a S10E20 chybí. Lara i Zor-El z krystalu zmizí v téže epizodě, v níž se objeví, a Clark jejich ztrátu dál téměř neřeší (S07E08). `[I]`

### 14. Doomsday

**Otázka:** Je zrůda vinna, když o sobě neví, a smí ji hrdina zabít?

**Začátek.** Záchranář Davis Bloome se probere nahý v uličce (S08E02).

**Kroky.** Podezírá se z vražd, ale k činům se přizná jiný (S08E06). Faora mu řekne, že ho se Zodem stvořili jako ničitele Země a že každá smrt ho posílí (S08E08). Na svatbě Chloe a Jimmyho se promění a Chloe unese (S08E10). Zjistí, že proměnu odkládá zabíjení (S08E15), později že ji tlumí Chloe (S08E16). Tess se z Lionelova deníku dozví, že v roce 1989 přistály s meteority dvě děti a Luthorovi si odnesli to druhé, dokud ho nevyhodili ([S08E18](../01_CHRONOLOGIE/SEZONA_08/S08E18_Eternal.md)). Davis chce zemřít a Chloe ho na jeho prosbu zalije kryptonitem. Ožije však a kámen na něj přestane platit (S08E18). Chloe ho skrývá ve sklepě, zavře Clarkovi před nosem bránu do Phantom Zone a s Davisem odejde, aby Clarka ochránila (S08E20). Tess chce souboj vynutit, a proto zničí krystal, jímž se dala bestie uvěznit bez zabití (S08E21).

**Vrchol.** Spor o zabití rozbije tým. Clark chce Davise a bestii rozdělit, Oliver ho pro jistotu ochromí kryptonitem (S08E22).

**Rozuzlení.** Chloe použije černý kryptonit, Clark pohřbí Doomsdaye pod geotermálním zařízením. Oddělený Davis, tedy člověk, a ne bestie, zabije ze žárlivosti Jimmyho a sám při tom zemře (S08E22). Odpověď je proto trpká: Clark měl pravdu o netvorovi a mýlil se v člověku. `[I]`

**Volné konce.** Doomsday je pohřbený živý a seriál se k němu nevrátí. Rokkovo proroctví, že Clark zemře, se nenaplní a Clark sám neví, jak výbuch přežil (S08E22).

### 15. Kandor

**Otázka:** Dokáže Clark dát svému lidu domov, aniž o něj připraví lidstvo?

**Začátek.** Kara odlétá hledat město Kandor (S08E08). Orb slibuje Tess, že ho zachrání (S08E21), a přivede Zoda i s vojáky (S08E22, S09E01).

**Kroky.**
- Klon Jor-Ela vysvětlí, že Kandořané jsou klony z krve odebrané před zničením města a že jim schopnosti vzal on, modrým kryptonitem (S09E07).
- Lois zažila budoucnost, v níž jim sílu dala sluneční věž a Clark o svou přišel. Příčinou byla i jeho samota, a proto jim nabídne pomoc místo války (S09E09).
- Zod o vině lže a skutečnou Jor-Elovu vražedkyni Alii popraví. Clark věž zničí (S09E13).
- Umírajícího Zoda oživí vlastní krví a tím mu vrátí moc (S09E14). Zod začne Lois volat jako Blur (S09E15) a sílu předá vojákům (S09E17).
- Sblížení se Zodem vyvrcholí pod červeným kryptonitem: Clark mu stiskne ruku jako bratrovi a zpět na druhou stranu ho musí dostat Metallo (S09E17).
- Těhotnou Faoru, která chce mír, Zod uškrtí a obviní lidi (S09E19).

**Vrchol.** Zod se před vojáky prořekne, Kandořané se od něj odvrátí a dobrovolně odejdou portálem z Book of Rao. Clark se nechá probodnout modrou dýkou, aby šel i Zod ([S09E21](../01_CHRONOLOGIE/SEZONA_09/S09E21_Salvation.md)).

**Rozuzlení.** Clark splní otcovu prosbu jen zčásti: lid zachrání, přítele ne. `[I]` Trhlina po portálu pustí na Zemi Darkseida (S10E03).

**Volné konce.** Kam Kandořané odešli a jak se jim daří, seriál neukáže. Účel Book of Rao se mezi S09E10 a S09E20 změnil a vysvětlení, že Zod lhal, to zakryje jen částečně.

### 16. Darkseid

**Otázka:** Jak bojovat s protivníkem, který nepotřebuje sílu, protože mu stačí pochybnost?

**Začátek.** V nemocnici zavře za Tess dveře neznámá stará žena (S09E21). Nad střechou, z níž Clark spadl, se z dýmu zhmotní obrovitá postava (S10E01).

**Kroky.**
- Moderátor Godfrey obrátí veřejnost proti hrdinům. Darkseid nemůže vstoupit do Lois, do Clarka ano (S10E03).
- Granny, Desaad a Godfrey spojí síly (S10E08).
- Clark najde znamení Omega na lebce Sladea Wilsona a řekne týmu, s čím bojují (S10E09).
- Desaad neuspěje u Chloe, ale vyprovokuje Olivera a ten si znamení odnese (S10E14).
- Lionel z Earth-2 přijde o firmu i o Connera a u Lexova hrobu se před ním zhmotní Darkseid (S10E16).
- Oliver se o svém znamení dozví od Zoda a mlčí (S10E19). Hledá Orionův luk, Granny ho zničí a Olivera si podmaní (S10E20). Tess nabídku přidat se k temnotě odmítne (S10E21).

**Vrchol.** První je u oltáře: Clark příteli řekne, že se ho nevzdá, a Oliver temnotu vypudí sám (S10E21). Druhý ve stodole, kde Clark prorazí Darkseida v Lionelově těle (S10E22).

**Rozuzlení.** Oliver zničí tři proroky. Superman odtlačí planetu Apokolips a lidé se ze znamení probouzejí (S10E22).

**Volné konce.** Zda je Darkseid zničen, nebo jen vyhnán, díl jasně neřekne. `[I]` Pravidla posednutí nejsou stálá: Godfrey o temnotu přijde (S10E03), a přesto se vrací jako prorok (S10E08).

---

## Společenské patro

### 17. Meteoritem nakažení a Level 33.1

**Otázka:** Jsou oběti roje pacienti, zločinci, nebo zbraně?

**Začátek.** Jeremy Creek se probudí z kómatu a chce pomstu (S01E01). Chloe spojí podivné případy s kameny (S01E01) a Lex začne platit výzkum (S01E07).

**Kroky.**
- *Vina.* Clark se cítí odpovědný za každého nakaženého. Protivník týdne je mu proto zároveň výčitkou. `[I]`
- *Předsudek.* Van McNulty střílí nakažené podle Chloeiny databáze (S03E03). Alicii odsoudí celé město a skutečný vrah přichází z řad „slušných“ (S04E12).
- *Výzkum.* Lionelovy pokusy (Metron, Summerholt; S02E05, S02E08) přebírá Lex. Tajné patro uvidíme v S04E07, o rok později z Belle Reve utečou tři pacienti ze zrušené pokusné skupiny, závislí na vstřikovaném kryptonitu, a pro další dávku drží jako rukojmí Clarkovu rodinu (S05E02).
- *Armáda.* V šesté sezoně Lex sbírá lidi do 33.1 (S06E08, S06E09) a značkuje je čipy (S06E15). Skrze Moiru Sullivan zjistí, že je lze ovládat (S06E18). Wes Keenan nese schopnosti odebrané jiným (S06E21).

**Vrchol.** Wes zavraždí senátora a zemře Lois v náručí (S06E21).

**Rozuzlení.** Základna v přehradě se zhroutí (S06E22). Lana otevře Isis Foundation (S07E04), Chloe ji obnoví jako skutečnou poradnu (S08E02). Odkaz 33.1 přesto trvá: Black Creek (S08E01), tým propuštěných vězňů s výbušnými čipy (S08E21) a vládní cely podle Lexových plánů (S10E09).

**Volné konce.** `[R]` Kde se 33.1 poprvé zmíní: wiki uvádí S03E11, popis děje to nedokládá. Co se stane s desítkami lidí v Belle Reve, seriál neřeší. Od deváté sezony nakažené téměř opouští a nahrazuje je slovem metahuman (S09E11).

### 18. Hrdinové a liga

**Otázka:** Je hrdina samotář, nebo člen týmu?

**Začátek.** Clark poprvé potká vrstevníka se schopností: Bart krade a neví, k čemu je rychlost dobrá (S04E05).

**Kroky.** Arthur Curry (S05E04), Andrea Rojas (S05E13) a Victor Stone (S05E15) přicházejí jednotlivě. Oliver z nich udělá tým proti 33.1 a nabídne Clarkovi místo; ten chce nejdřív pochytat uprchlíky z Phantom Zone, takže zatím nevstoupí ([S06E11](../01_CHRONOLOGIE/SEZONA_06/S06E11_Justice.md)). Stranou stojí John Jones, který Clarka zachrání před uprchlým vězněm (S06E08) a později pro návrat jeho schopností obětuje vlastní (S08E01). Přidá se Dinah, která nejprve Olivera loví na Lexovu objednávku (S07E11). Prozrazená skupina se rozejde (S08E01), znovu ji svolá Doomsday a rozdělí otázka, zda zabít (S08E22). Oliver mezitím odpálí Lexe (S08E14) a vina ho dovede až k pokusu zemřít (S09E04). Zpátky ho dostane Chloe, a to zinscenovanou smrtelnou hrou (S09E05). Setkání s Justice Society ukáže, že tým může být rodina a že Clark má vést (S09E11). V desáté sezoně Oliver předejde Godfreyho odhalení a veřejně oznámí, že je Green Arrow (S10E03).

**Vrchol.** Clark před odchodem s Kandořany svěří Zemi ostatním (S09E21). Poprvé uvěří, že to zvládnou bez něj.

**Rozuzlení.** Tým přečká registraci, pohřeb Cartera Halla (S10E11) i virtuální vězení (S10E12). Watchtower přejde od Chloe k Tess (S10E05). Do závěrečného boje však vedle Clarka zasáhnou jen Chloe u oltáře (S10E21) a Oliver, Lois a Tess každý na svém místě (S10E22).

**Volné konce.** Liga ve finále chybí bez vysvětlení. Toymanova šestice má rozdělené cíle a nikdo ji nezastaví (S10E20). Booster Gold a Jaime Reyes dostanou jen úvod (S10E18).

### 19. Blur a dvojí identita

**Otázka:** Kdo z těch dvou je převlek?

**Začátek.** Clark nastoupí do Daily Planet (S08E01) a Jimmy vyfotí červenomodrou šmouhu (S08E07).

**Kroky.** Clark po Jimmyho snímku Oliverovi připustí, že možná nemá jen tajně zachraňovat, ale i dávat lidem naději; plášť přitom odmítne (S08E07). Potom zkusí krajnost, plné zveřejnění, a vezme je zpět (S08E15). Začne nosit převlek v batohu (S08E16) a jako Blur mluví s Lois (S08E19). Po Jimmyho smrti prohlásí Clarka Kenta za mrtvého (S08E22), od čehož ho odradí až souboj s Corbenem (S09E02). Zod mu identitu ukradne i s hlasem a dokáže tím, že hrdina beze jména může být kdokoli (S09E15). Clark se proto s Lois jako Blur rozloučí (S09E18). V desáté sezoně vymění černou za červenou a modrou (S10E02), v roce 2017 spatří sám sebe s brýlemi (S10E04), brýle si nasadí (S10E14) a nacvičuje nešiku (S10E18).

**Vrchol a rozuzlení.** Oblek od Marthy (S09E21), který Jor-El uzamkl v ledu (S10E01), Clark dostane, až když ho nepotřebuje jako důkaz. `[I]` Z Pevnosti vyletí Superman a v epilogu rozepne košili na střeše Daily Planet (S10E22).

**Volné konce.** Jméno Superman nikdo v hlavním čase slavnostně neudělí; v S10E18 jen Booster Gold Clarkovi poradí, aby si našel jméno, v němž bude víc „super“ než v Blurovi.

### 20. Stát a hrdinové: Checkmate a VRA

**Otázka:** Komu se hrdina zodpovídá?

**Začátek.** Umírající hrdina vysloví slovo „Check“ a Amanda Waller se ukáže jako strůjkyně vražd, které mají probudit starou i novou generaci (S09E11).

**Kroky, Checkmate.** Organizace získá krev Kandořanů (S09E14), unese Chloe a dá Clarkovi ultimátum (S09E16). Její černá strana chce zánik všech metahumanů: Maxwell Lord skládá Blurovu tvář z cizích vzpomínek (S09E18). Zod ji zničí v pomstě za Faoru, kterou zabil sám (S09E19).

**Kroky, VRA.** Suicide Squad Ricka Flaga unese Olivera (S10E01). Godfreyho štvanice připraví půdu (S10E02, S10E03) a Flagův atentát na generála Lanea zákonu nakonec jen pomůže (S10E07). Oliver se zaregistruje a skončí ve Sladeově mučírně (S10E09). Dav, uzavřené ulice a útoky na blízké zaženou tým do podzemí (S10E11). Vláda na zajatých hrdinech ve virtuální realitě zkouší, jak schopnosti vypínat. Chloe je osvobodí s pomocí Flaga a Deadshota, takže se z únosců stanou spojenci z donucení (S10E12).

**Vrchol.** Martha hrdiny veřejně obhájí a postřelí ji Alexander. Střílel však z osobních důvodů, ne kvůli politice (S10E13).

**Rozuzlení.** Lois a Chloe rozšíří svědectví zachráněných lidí a zákon padne v hlasování (S10E13). Vyhraje novinařina, ne síla. `[I]`

**Volné konce.** Osud Amandy Waller po Zodově útoku na ústředí díl neukáže a v ději se už neobjeví (S09E19). `[R]` Zdroje kolísají, zda zákon zrušili voliči, nebo zákonodárci; celostátní referendum americká ústava nezná. Loisin rozhovor s ministrem obrany linii ve finále tiše uzavře: stát poprvé dá hrdinům přednost před zbraněmi (S10E22). `[I]`

---

## Kratší linie

| Linie | Začátek | Zlom | Konec | Co zůstalo otevřené |
|---|---|---|---|---|
| Whitney Fordman | rival, který Clarka přiváže v poli (S01E01) | otcova smrt a narukování (S01E19, S01E21) | padl, jeho tvář si půjčí Tina Greer (S02E11) | – |
| Lanin otec Henry Small | fotografie matky (S02E06) | test otcovství (S02E10) | Lana ustoupí jeho manželství (S02E20) | Henry už nezazní |
| Lex a Helen Bryce | kurz zvládání hněvu (S02E09) | krádež Clarkovy krve (S02E22) | svatba a pokus o vraždu (S02E23, S03E02) | – |
| Clarkova krev a Adam Knight | balíček ukradený z Lionelovy kanceláře (S03E01, S03E02) | sérum křísí mrtvé (S03E15) | Adam zemře (S03E16) | motiv se vrací u Zoda (S09E14) |
| Pete Ross | dozví se pravdu (S02E03) | výslech a odchod (S03E21) | smír po letech (S07E13) | další život neznámý |
| Isobel Thoreaux a Jason Teague | znamení v Paříži (S04E01) | rodinná kletba (S04E14) | Isobel zabije Genevieve, Jason umírá při roji (S04E22, S05E01) | – |
| Lionel a Martha | zaměstnání v jeho kanceláři (S02E05) | jím zosnované vydírání a smrtící hry (S05E15, S05E19) | jeho smrt (S07E16) | dvojník z Earth-2 ji svádí marně (S10E13) |
| Tess Mercer | hledá Lexe (S08E01) | zjistí, že sledovala svět za něj (S08E12) | rodný list a smrt (S10E08, S10E22) | přátelé se o smrti na obrazovce nedozvědí |
| Earth-2 | zrcadlová skříňka (S10E10) | výměna Clarků (S10E17) | druhá šance pro Clarka Luthora i tamního Jonathana (S10E17) | jejich další osud |
| Conner Kent | chlapec z laboratoře (S10E01) | odmítne Lionela (S10E16) | žije u Marthy (S10E17) | ve finále chybí |

## Jak se linie předávají mezi sezonami

Hnacím motorem je Clarkova dobrá volba se špatným vedlejším účinkem. `[I]` Nejčistší příklady:

1. **Zničí loď, aby zůstal s rodinou** (S02E23). Rodina přijde o dítě a Jonathan se zadluží u Jor-Ela (S03E01).
2. **Zůstane u zraněné Lany** (S05E01). Přijde o moc, zemře a za jeho život se platí (S05E03, S05E12).
3. **Nezabije Lexe** (S05E22). Zod je volný a s ním později uprchlíci (S06E01).
4. **Zachrání Chloe před Legií** (S08E11). Pouto s Davisem trvá a Jimmy zemře (S08E22).
5. **Oživí Zoda** (S09E14). Vznikne armáda, ale i možnost, aby odešla sama (S09E21).
6. **Otevře Kandořanům cestu domů** (S09E21). Trhlinou vstoupí Darkseid (S10E03).

V prvních dvou případech ho tíží vina, ve finále se vzorec obrátí: nevzdá se Olivera (S10E21) a tentokrát tím zvítězí beze zbytku. Milosrdenství, které bylo osm let pokládáno za slabinu, se ukáže jako jediná zbraň, na niž temnota nemá odpověď. `[I]`

## Nejsilnější a nejslabší linie

`[I]` Celá tato část je hodnocení.

- **Nejlépe vystavěná: Clark a Lex.** Má předzvěst, stoupající lži na obou stranách a vrchol, v němž oba mluví pravdu. Oslabuje ji opakovaná ztráta paměti.
- **Nejlepší příčinná řada na malé ploše: Oliver a Omega** (S10E14 až S10E21). Každý krok plyne z mlčení v tom předchozím.
- **Nejvíc opakovaná: Clark a Lana.** Tentýž rozhovor o upřímnosti se vrací od S02E14 po S07E11.
- **Největší rozdíl mezi slibem a splněním: Doomsday a Darkseid.** Obě sezony ohlašují osudový souboj a oba střety trvají jen část finále.
- **Nejzbytečněji složitá: Veritas.** Klíče, schránky, hodiny a krb vedou do domu, kde Lex celou dobu bydlí.
- **Nejhůř opuštěná: meteoritem nakažení.** Osm let tvoří svědomí seriálu, potom tiše zmizí.

## Poznámka: mimo seriál

Komiksová Season Eleven na některé otevřené konce navazuje. Do tohoto rozboru nepatří a žádný z uvedených volných konců se podle ní nepokládá za uzavřený.

## Zdroje

- Ověřené soubory epizod ve složce `01_CHRONOLOGIE` a přehledy sezon: [1](../01_CHRONOLOGIE/SEZONA_01/00_PREHLED.md), [2](../01_CHRONOLOGIE/SEZONA_02/00_PREHLED.md), [3](../01_CHRONOLOGIE/SEZONA_03/00_PREHLED.md), [4](../01_CHRONOLOGIE/SEZONA_04/00_PREHLED.md), [5](../01_CHRONOLOGIE/SEZONA_05/00_PREHLED.md), [6](../01_CHRONOLOGIE/SEZONA_06/00_PREHLED.md), [7](../01_CHRONOLOGIE/SEZONA_07/00_PREHLED.md), [8](../01_CHRONOLOGIE/SEZONA_08/00_PREHLED.md), [9](../01_CHRONOLOGIE/SEZONA_09/00_PREHLED.md), [10](../01_CHRONOLOGIE/SEZONA_10/00_PREHLED.md)
- Rejstříkové dokumenty: [Clark Kent](../02_POSTAVY/01_Clark_Kent.md) (kdo zná tajemství), [Justice League](../02_POSTAVY/21_Justice_League.md), [Zod](../02_POSTAVY/17_Zod.md), [Brainiac](../02_POSTAVY/16_Brainiac.md), [Darkseid](../02_POSTAVY/18_Darkseid_a_temnota.md), [Rodina Luthorů](../02_POSTAVY/23_Rodina_Luthoru.md), [Davis Bloome](../02_POSTAVY/14_Davis_Bloome_Doomsday.md)
