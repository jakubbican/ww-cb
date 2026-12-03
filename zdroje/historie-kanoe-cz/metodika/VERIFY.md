# Nezávislé ověření klíčových tvrzení

Jsi kontrolor. Jiní agenti vytěžili naskenované výsledkové listiny; tvým úkolem je **nezávisle** ověřit níže uvedená tvrzení přímo v obrázcích stran. Obrázky: `/home/claude/hist/ocr/<pdf>/<strana>.png` (nástroj Read je zobrazí). Pokud na uvedené straně tvrzení není, podívej se na sousední strany téhož PDF (seznam: `ls /home/claude/hist/ocr/<pdf>/`). OCR texty `.txt` vedle obrázků jsou jen navigace a bývají chybné.

Pro každé tvrzení rozhodni: **POTVRZENO** / **ČÁSTEČNĚ** (co přesně nesedí) / **NEPOTVRZENO** / **NELZE PŘEČÍST**. U každého uveď, co přesně v listině stojí (jméno, oddíl, pořadí, datum, pořadatel – doslovně, jak je to napsáno), a stranu, kde jsi to viděl. Nic nedomýšlej.

Výstup zapiš do `/home/claude/hist/verify_result.md` jako tabulku: č. | verdikt | co stojí v listině | strana. Na konci krátce shrň.

## Tvrzení

1. 1961, MČSSR ve sjezdu, Loučovice (pdf-1961-1-2365-1488742612, p-2): C1 – 2. místo Polesný, Dynamo České Budějovice. Listina datována v Loučovicích (ne Špindlerův Mlýn).
2. 1962, MČSSR, Lipno – Čertovy proudy (pdf-1962-1-2425-1436809579, p-02): sjezd K1 ženy (F1) – 1. Veberová, Dynamo ČB.
3. 1963, MČSSR ve slalomu, Špindlerův Mlýn (pdf-1963-1-7326-1439925030, p-1): F1 ženy – 1. Veberová, Dynamo ČB.
4. 1963, MČSSR ve sjezdu, Karlovy Vary (pdf-1963-1-7330-1439924947, p-1): F1 ženy – 1. Veberová, Dynamo ČB.
5. 1967, Jihočeský slalom České Vrbné 17. 9. 1967 (pdf-1967-1-7420-1439917909, p-1 a další): závod se jel v Českém Vrbném; C2 vyhráli Königsmark–Hrbek (RH ČB); C1 2. Krejčí (Slavoj ČB).
6. 1969, MČSSR ve slalomu, Lipno 7. 6. 1969 (pdf-1969-1-7434-1439916621, p-7): K1 ženy – 1. Polesná Ludmila, Elektrárna Lipno.
7. 1971, MČSR Krhanice (36_19710523_mcr_krhanice, p-10): hlídky 3×C2 – 1. Jižní Čechy (Kalaš–Brejcha, Jarolím–Beneš, Částa–Königsmark).
8. 1974, MČSSR ve slalomu, Morávka (82_19740831_mcssr_moravka, p-3): K1 ženy – 1. Polesná, TJ Lipno.
9. 1975, Memoriál Pavla Hrbka (pdf-1975-1-3346-1449398083, p-1 a p-5): závod se jel na Malši v Českých Budějovicích (ne na Herbertově), zároveň okresní přebor.
10. 1980, XI. ročník Memoriálu Pavla Hrbka (pdf-1980-1-3845-1462459683, p-1): jel se v Českém Krumlově, pořadatel TJ Škoda (ČB), oddíl kanoistiky.
11. 1984, MČSSR Lipno (pdf-1984-1-7194-1433182750, p-11): sjezd C2 muži – 1. J. Benhák – L. Benhák, Škoda ČB.
12. 1984, I. ročník Českobudějovických slalomů (37_19840603_vrbne, p-1): pořadatel TJ Škoda České Budějovice, oddíl kanoistiky; datum 3. 6. 1984.
13. 1985, Přebor ČSR dospělých (50_19850622_mcr_vrbne_slalom, p-1): pořadatel TJ Škoda ČB, slalom na umělé trati České Vrbné, ředitel Karel Krejčí. (Řeší rozpor, zda se v roce 1985 jelo „mistrovství“ ve Vrbném.)
14. 1985, MČSSR Lipno (pdf-1985-1-4390-1433179214, p-1 nebo první strana s hlavičkou): pořadatel „Svaz kanoistiky ÚV ČSTV – TJ Škoda České Budějovice“, ředitel Karel Krejčí.
15. 1986, Přebor ČSSR dorostu v Českém Vrbném (pdf-1986-1-4591-1433174080, p-12): hlídky 3×K1 dorostenky – 1. Škoda ČB (Hrbková, Krejčová, Hajná); hlavička: pořadatel TJ Škoda ČB, Č. Vrbné, 19.–21. 9. 1986.
16. 1987, MČSSR Lipno 12. 9. 1987 (74_19870912_lipno): C1 muži – 3. Průher (Průhor) Jakub, Škoda ČB.
17. 1988, Přebor ČSR dospělých, Troja 25. 6. 1988 (najdi PDF: `ls /home/claude/hist/ocr | grep 1988`; extrakce uvádí 1. místo C1 Jakub Průher, Škoda ČB, 185,6).
18. 1989, Jihočeský pohár České Vrbné 29. 7. 1989 (58_19890729_vrbne, p-01): název akce obsahuje „memoriál Z.M.S. Ludmily Polesné“; pořadatel TJ Škoda Č. Budějovice.
19. 1991, Mistrovství ČSFR (71_19910907_mcsfr_spindl, p-1): jelo se ve Špindlerově Mlýně, pořadatel SKP Hradec Králové (kalendář kanoe.cz přitom uvádí „Lipno (Špindl)“, Škoda ČB).
20. 1992, Lipno (pdf-1992-1-7186-1432579047, p-01 a strany s technickými výsledky SP): v hlavičce „SK Vodní slalom Škoda České Budějovice“ a „World Cup Race, Lipno, 14.–17. 6. 1992“.
21. 1993, MČR dorostu Roudnice (60_19930918_mcrd_roudnice, p-04): K1 mladší dorost – 1. Luděk Kyrian, Škoda ČB.
22. 2000, MČR žáků Hynkov (pdf-2000-1-6532-1438194185, p-17): v pořadí oddílů podle bodů je 1. Sportovní klub České Budějovice (156 b.).
23. 1996, MSJ Lipno (96_19960711_msj_slalom_lipno, p-01 až p-03): technický organizátor Karel Krejčí, organizátor závodu Miroslav Toncar, technický ředitel Miroslav Königsmark.
24. 1973, Mistrovství ČSSR / mezinárodní závod Lipno – existuje v archivu listina, která uvádí pořadatele Motor Č. Budějovice? Prohledej `ls /home/claude/hist/ocr | grep 1973` (PDF z Lipna 1973) a řekni, zda je pořadatel kdekoli uveden.
