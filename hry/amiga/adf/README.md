# Volné hry pro Amigu na disketách (ADF) – pro děti

Stažené 29. 12. 2026. Všechny hry jsou **legálně zdarma** přímo od autorů (itch.io,
„zaplať kolik chceš“ s nulovou cenou, nebo výslovně freeware). Žádné komerční hry
ani „abandonware“.

Všechny soubory `.adf` jsem zkontroloval:

- každý má přesně **901 120 bajtů**, tedy normální DD disketu 880 kB,
- každý je **samobootovací**: má platný bootblock a nastartuje sám, bez Workbenche.
  U `oliver` je bootovací jen disk 1, disky 2 a 3 jsou datové.

## Jak hrát na NanoMig

1. Zkopíruj adresáře se hrami na SD kartu.
2. V OSD menu vlož `.adf` jako **DF0** a udělej reset.
3. Joystick patří do **portu 2**.
4. Hry s víc disketami (Oliver) budou chtít výměnu disku. Druhý disk se vkládá
   přes OSD do DF0, nebo ho dej rovnou do DF1, pokud je zapnutá druhá mechanika.

## Hry

Ve sloupci „Ovládání“ znamená **(K)**, že hra jde ovládat i z klávesnice. To se hodí,
dokud nefunguje joystick.

| Hra | Soubor (.adf) | Co to je | Ovládání | Čipset / nároky | Disket | Licence a zdroj |
|---|---|---|---|---|---|---|
| **Boxx 4** | `boxx4/Boxx4.adf` | Barevná skákačka s krabičkou Cubem. Sbírá mince, nepřátele skolí skokem na hlavu. Má lehkou obtížnost. Nejlepší první volba. | joystick | OCS, stačí A500 s 1 MB | 1 | Freeware (Retroguru, viz `Boxx4_info.txt`). Šířit se smí s odkazem na retroguru.com. https://lemming880.itch.io/boxx4 |
| **Amiga Yoomp!** | `yoomp/Yoomp_1.09.adf` | Skákající míček v barevném tunelu, žádné čtení. Je dost rychlý. | joystick (K): šipky, nahoru nebo mezerník = skok, P = pauza | OCS, jen PAL, A500 a výš | 1 | Zdarma od autora (name your price). https://zr-games.itch.io/amiga-yoomp |
| **Pooperino** | `pooperino/Pooperino.adf` | Malá skákačka na jedné obrazovce: sbírej mince a zachraň rodinu před čarodějem. Jednoduchá a vtipná. | joystick | OCS, „běží na každé Amize“ | 1 | Zdarma od autora (name your price). https://tedzogh.itch.io/pooperino |
| **Duckstroma (demo)** | `duckstroma/duckstroma_demo_V2.adf` | Kachna Aura doručuje balíky. Skáče nepřátelům na hlavu a snáší vajíčka, po kterých vyleze výš. | joystick nebo CD32 pad: nahoru = skok, fire = předmět, P = pauza | OCS, 1 MB, PAL | 1 | Demo zdarma. Plná verze stojí 2,99 USD. Autor nepovoluje další šíření, takže jen pro vlastní potřebu. https://narwhal.itch.io/duckstroma |
| **Loony Ledges (demo 0.8)** | `loonyledges/LoonyLedgesDemo0.8.adf` | Retro skákačka ve stylu Manic Miner, 10 úrovní. Sbírej předměty a uteč dveřmi. Je spíš pro starší děti. | joystick (K): šipky, levý Shift = skok, M = hudba | OCS/ECS, 1 MB | 1 | Demo zdarma, dar je dobrovolný. https://pixelplop.itch.io/loony-ledges |
| **Blue and Red – Fight the Robots** | `blueandred/blueandredfighttherobots.adf` | Dva kamarádi zachraňují pejska a dinosaura před „hloupými roboty“. Roboty omráčí paprskem a pak na ně skočí, podobně jako v Bubble Bobble. Hrát můžou 1–2 hráči. | joystick se **2 tlačítky** nebo CD32 pad: fire 1 = paprsek, fire 2 = skok. S jednotlačítkovým joystickem to půjde hůř. | ECS (PAL verze; NTSC je v archivu) | 1 (trackloader) | Plná hra zdarma ke stažení (© Kaiju Wasp). Manuál je v `manual-amiga.pdf`. https://kaijuwasp.itch.io/blue-and-red-fight-the-robots-arcade-edition |
| **The Lost Pixel** | `lostpixel/TheLostPixelv1.3.adf` | Pixel Pix se ztratil ve starých hrách a sbírá barevné tečky. Je pěkně barevná. | joystick nebo šipky, fire = skok | **AGA + 68020** (A1200) | 1 | Zdarma (name your price), port s povolením autorů originálu (Bitmagine). https://amiga-factory.itch.io/projectlp |
| **Oliver – A Cat at Home** | `oliver/Oliver_disk1.adf` (+ `disk2`, `disk3`) | Starej se o skutečnou černou kočku: krmení, mazlení, hračky, sny a výlety. Žádné násilí. Je ve vývoji, autor ji testoval jen v emulátoru. | myš, joystick i klávesnice (K): šipky, fire nebo mezerník = akce, ESC = uložit a konec | **AGA, 2 MB chip**, Kickstart 3.x | **3** (výměny disků) | Freeware, nesmí se prodávat, nezměněný archiv se smí kopírovat. Udělaná s generativní AI. https://acatoliver.itch.io/oliver-cat |
| **Shift** | `shift/Shift.adf` | Černobílá logická skákačka: překlápíš svět, černá se mění v bílou. 45 úrovní. Pro starší děti (8+). | joystick, R = restart, M = hudba | OCS | 1 | Zdarma (name your price), port s podporou autorů originálu (Armor Games). https://h4plo.itch.io/shift |
| **Ooze: The Escape** | `ooze/Ooze.adf` | Sliz otáčí gravitaci a utíká z laboratoře, sbírá klíče. Hodí se pro starší děti. | joystick, S = hudba nebo zvuky | OCS (Kickstart 1.3+) | 1 | Zdarma (name your price), vyšla i na Aminetu (game/actio). https://h4plo.itch.io/ooze |
| **LUMA** | `luma/LUMA_1.0.adf` | Klidná logická hra se 128 úrovněmi: posouváš zrcadla, aby laser trefil cíl. Má i cvičný režim bez limitu tahů. | joystick (K): šipky + levý Alt nebo fire = posun, mezerník = restart, Enter = potvrdit | Kickstart 2.0+, 1 MB chip | 1 | Zdarma (name your price). https://zooperdan.itch.io/luma-amiga |

### Doporučené pořadí

- **Pro nejmenší (5–7 let):** Boxx 4 (obtížnost „easy“, zelená), Pooperino, Duckstroma, Oliver a The Lost Pixel.
- **Pro starší (8–10 let):** Yoomp!, Blue and Red, Loony Ledges, Shift, Ooze a LUMA.
- **Zkouška bez joysticku:** Yoomp!, Loony Ledges, LUMA a Oliver jdou ovládat klávesnicí.
- **Nastavení NanoMigu:**
  - OCS/ECS hry pusť s chipsetem OCS/ECS a CPU 68000. Je to nejkompatibilnější.
  - The Lost Pixel a Oliver potřebují **AGA**. The Lost Pixel navíc chce **68020**.

### Licence obecně

„Name your own price“ na itch.io znamená, že autor hru dává zdarma a příspěvek je
dobrovolný. Výslovné povolení k dalšímu šíření ale většinou nedává. Hry jsou tedy
**pro naši vlastní potřebu**: kopie nikomu nerozdávej, pošli lidem odkaz na stránku
autora. Výjimky:

- **Boxx 4** je freeware a smí se šířit s odkazem na retroguru.com.
- **Oliver** je freeware a nezměněný archiv se smí kopírovat.
- **Ooze** je na Aminetu.

## Zajímavé hry, které jsem vynechal

| Hra | Proč ne |
|---|---|
| Tiny Bobble | Fanouškovský remake Bubble Bobble (značka Taito), licence nejasná. |
| Super Methane Bros (Amiga) | Amigová verze je pořád komerční. Pod GPL je jen port pro PC, Linux a RISC OS. |
| Jump 'n Bump (earok, GPL) | Legální, ale zajíčci se po skoku rozprsknou v krvi. A je hlavně pro víc hráčů. |
| Porty arkád od fanoušků (Marble Madness, Bomb Jack, Wonderboy, Rygar, Pac-Man/Pucman, Tetris1200, Penguin Adventure, Ghosts'n Goblins, OutRun…) | Neoficiální převody komerčních her, autorská práva nejasná. |
| Frog, Ruff, Sucker Kid (Almost There Games) | Remaky Superfrog, Ruff'n'Tumble a Soccer Kid, ale jen pro Windows a Linux, ne ADF. Licence nejasná. |
| Duckstroma (plná verze), Dodgy Rocks (Amiga), Cube | Placené. |
| Tiny Pixel Adventure, Double Baboon Ninja, Sky Shapers | Jen LHA, HDF nebo WHDLoad pro pevný disk, žádné ADF. |
| Santa's Christmas Panic | Na Amigu jen jako CD32 ISO (37 MB). |
| Santatron 2024, Echodrome, Project Horizon | Zdarma, ale jsou to střílečky. |
| Dr. Dangerous (free verze ADF) | Zdarma, ale je o střílení do příšer. Kdyby děti chtěly víc skákaček, jde stáhnout. https://hoogames2017.itch.io/dr-dangerous |
| YEET, Pjusk (zooperdan) | Zdarma ADF, ale logické hry spíš pro dospělé. Pjusk je navíc o soubojích v kobce. https://zooperdan.itch.io/yeet , https://zooperdan.itch.io/pjusk |
| Wizonk: Magic Arena | Jen pro 2–4 hráče a potřebuje adaptér na paralelní port. |
| Sparkpaw | Alfa verze na 3 disketách, AGA, vyrobená hlavně AI. |
| Klasické PD hry z Aminetu (MegaBall apod.) | Většina potřebuje Workbench, který nemáme, protože je komerční. |
