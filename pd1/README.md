# PD1 darba vide

 Autors: **Nora Bembere**

 ## Palaišana
 py kods/sveiciens.py

 ## Ergonomika
 - Monitors acu līmenī
 - Regulāri atpūtinu acis.
 - Sēžu ar taisnu muguru.

 ## Nosaukumi
- a = str
- b = int
- c = float

## Secinājumi
- vārds "desmit" izraisa ValueError, jo int() nevar to pārvērst par skaitli.
- ievade "1,5" izraisa  ValueError, jo Python decimālskaitļos izmanto punktu.

## Kas notika "int"
- pirms bija "int", programma vienkārši 5 un 5 uztaisīja par 55
- pēc pieliek "int", programma saskaita skaitļus 5+5=10

## 2.3. uzdevums
- ValueError: invalid literal for int() with base 10: '' pēc tam, kad ievadīju tukšu vērtību
- ValueError: could not convert string to float: 'abc' pēc tam, kad ievadīju burtus
- Tā ievade ir bīstamāka, kura rada ValueError: could not convert string to float: 'abc' pēc tam, kad ievadīju burtus, jo tā var radīt problēmas, ja lietotājs ievada nepareizu datu tipu.
