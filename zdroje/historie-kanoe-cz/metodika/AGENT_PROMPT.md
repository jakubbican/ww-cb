# Úkol: vytěžit historické výsledky (skeny) pro historii klubu SK Vodní slalom České Budějovice

Pracuješ na jedné dávce naskenovaných výsledkových listin vodního slalomu a sjezdu z archivu Českého svazu kanoistů (kanoe.cz). Cílem je zachytit vše, co se týká **budějovických oddílů a pořádání závodů na Lipně / v Loučovicích / v Českém Vrbném / na Herbertově / na Malši**. Výstup bude posuzovat člověk, takže **nic nedomýšlej**: co nejde přečíst, označ jako nejisté.

## Vstup
Manifest dávky: `{MANIFEST}` (JSON seznam PDF). U každé položky:
- `view_pages` – strany, které si MUSÍŠ prohlédnout jako obrázek: `/home/claude/hist/ocr/<pdf>/<page>.png` (nástroj Read zobrazí obrázek).
- `ocr_hits` – řádky z OCR, kde se objevuje Budějovice/Lipno apod. (jen navigace; OCR je chybové – jména i čísla vždy ověř v obrázku).
- OCR text každé strany je v `/home/claude/hist/ocr/<pdf>/<page>.txt` (použij k navigaci, ne jako zdroj pravdy).
- `org_calendar` – pořadatel podle kalendáře (může být chybný nebo prázdný).

## Cílové oddíly (zaznamenávej vše, co k nim patří)
Budějovické: Dynamo Č. Budějovice, Slavoj Č. Budějovice (1965–68), Škoda Č. Budějovice (Šk./Š. Č.B.), Stadion Č.B., Motor Č.B., Rudá hvězda (RH) Č.B., Koh-i-noor / Tatran Č.B., Lokomotiva (Loko) Č.B., Sokol Č.B., SKVS / SK VS Č. Budějovice, případně jen „České Budějovice“.
Lipenské: Elektrárna (El.) Lipno, TJ Lipno, Jiskra Lipno, Tatran Loučovice, jakýkoli oddíl z Lipna/Loučovic/Vyššího Brodu.
Pokud si nejsi jistý, zda zkratka patří do Budějovic (např. „RH ČB“ vs „RH Č. Brod“), zapiš ji a dej `confidence: "low"` s poznámkou.

## Co zapsat
1. **Hlavička každého PDF** (typ `header`) – přečti v obrázku 1. strany: přesný název závodu, datum, místo/trať, **pořadatel** (jak je uveden v listině), činovníci (ředitel závodu, hlavní/vrchní rozhodčí, stavitel trati, delegát – pokud uvedeni), počet startujících / zemí, mezinárodní účast, zajímavosti (počasí, voda, přerušení, poznámky).
2. **Výsledky cílových oddílů** (typ `result`):
   - na **mistrovstvích a přeborech** (MS, mistrovství/přebor ČSR/ČSSR/ČSFR/ČR, dorost, žactvo, krajské přebory) **všechna umístění** cílových oddílů;
   - na ostatních závodech **umístění 1.–6.**, a u jasných pořadatelských akcí našich oddílů (Jihočeský slalom/pohár, Memoriál P. Hrbka, Českobudějovické slalomy, závody na Lipně pořádané ČB) navíc každé umístění cílových oddílů do 10. místa.
   - pole: kategorie (např. K1 muži, C1, C2, K1 ženy, C2 mix, hlídky 3×K1, dorost/žáci, slalom/sjezd), pořadí, jméno/jména přesně jak stojí v listině (+ tvůj přepis do normální podoby, pokud je OCR/strojopis zkomolený), oddíl jak je uveden, počet startujících v kategorii (pokud zjistitelný).
3. **Zajímavosti** (typ `note`) – cokoli užitečného pro historii klubu: známá jména (olympionici, mistři světa) na startu akcí v jižních Čechách, zahraniční účast, první výskyt nějakého oddílu, pořadatelské údaje, ručně psané poznámky.

## Výstup
Zapiš JSONL do `{OUTFILE}` (jeden JSON objekt na řádek, UTF-8). Schéma:
```
{"type":"header","pdf":"...","year":1973,"event":"...","date":"...","place":"...","organizer":"...","officials":"...","participants":"...","notes":"...","page":"p-01","confidence":"high|medium|low"}
{"type":"result","pdf":"...","year":1973,"event":"...","discipline":"slalom|sjezd","category":"C2 muži","rank":"1","names_raw":"...","names":"Částa – Königsmark","club_raw":"Šk.Č.Budějovice","club":"Škoda ČB","starters":"14","page":"p-03","confidence":"high|medium|low","note":""}
{"type":"note","pdf":"...","year":1973,"text":"...","page":"p-02","confidence":"..."}
```
`confidence`: high = v obrázku jasně čitelné; medium = čitelné, ale drobné nejistoty (písmeno ve jménu, nejisté pořadí); low = odhad. Pokud je strana nečitelná, zapiš `note` s `"text":"strana nečitelná"`.

Pravidla: čti obrázky (ne jen OCR); nic nedoplňuj z vlastní paměti; nekonsoliduj napříč závody. Na konci odpověz jen krátkým shrnutím (počet záznamů, 3–5 nejzajímavějších nálezů, problémy). Nic jiného nezapisuj a nic nemaž.
