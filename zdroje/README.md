# Interní zdroje (nepublikuje se)

Podklady k obsahu webu, které nejsou jeho součástí. `build.py` tuto složku nečte a do `dist/` se nic nekopíruje.

- `historie-kanoe-cz/` – rešerše archivu výsledků Českého svazu kanoistů (kanoe.cz, skeny 1952–2003) pro stránky Historie a Úspěchy (12/2026).
  - `reserse.md` – shrnutí nálezů, Lipno/Loučovice, akce klubu, předchůdci, výsledky, rozpory s webem, co ověřit. **Začni tady.**
  - `vysledky.csv` – plná vytěžená tabulka (4 612 záznamů: hlavičky listin, umístění, poznámky); každý řádek má míru jistoty, PDF, stranu a odkaz na kanoe.cz. UTF-8, oddělovač středník.
  - `kalendar.md` – akce v ČB, na Lipně a v okolí podle kalendáře kanoe.cz 1957–2009 s pořadateli.
  - `overeni.md` – nezávislá kontrola 24 klíčových tvrzení přímo v obrázcích listin.
  - `metodika/` – skripty a zadání pro těžení (stažení indexu, OCR, výběr stran, prompt pro čtení listin a pro ověření).

Pravidlo: fakt přebíraný do `content/pages/historie-src.md` nebo `uspechy.md` musí mít v rešerši značku [L✓] nebo [L] (s kontrolou PDF). Údaje jen z kalendáře [K] potřebují další pramen. Zdroj zapsat do sekce `## Zdroje` v `historie-src.md`.
