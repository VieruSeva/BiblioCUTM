# BiblioCUTM

Prototip educațional Python pentru gestionarea catalogului, rezervărilor și împrumuturilor unei biblioteci. Datele sunt păstrate în memorie; nu este o aplicație web completă.

## Instalare și rulare

Este necesar Python 3.10+ și acces la baza de date de fusuri orare IANA (pe sistemele fără aceasta se instalează `tzdata`).

```sh
git clone https://github.com/VieruSeva/BiblioCUTM.git
cd BiblioCUTM
python3 --version
python3 -m bibliocutm.demo
python3 -m unittest discover -s tests -v
```

## Scenariu de prezentare

Demonstrația creează un cititor și o carte, efectuează o căutare, rezervă cartea, transformă rezervarea în împrumut, exportă raportul CSV și returnează cartea. Istoricul cititorului include atât împrumuturile active, cât și pe cele returnate, în ordine cronologică.

Reguli: rezervare de 48 de ore, împrumut de 14 zile, maximum trei angajamente active; cititorii inactivi sau cu întârzieri nu pot efectua noi angajamente. Rolurile sunt verificate prin funcții locale. Funcția `active_loans_csv(library, now, overdue_only=True)` exportă numai împrumuturi active cu termen depășit. La termenul exact, împrumutul nu este încă întârziat.

Autentificarea web, interfața, baza de date persistentă și controlul concurenței nu sunt implementate în acest prototip.
