# Magik przez Z

Strona z ubezpieczeniami Marcela Mazika z bezpłatną **Mapą potrzeb**: kalkulatorem, który działa w przeglądarce i tworzy podsumowanie w PDF.

## Struktura

```
index.html                 strona główna
kalkulator/index.html      Mapa potrzeb
polityka-prywatnosci.html  polityka prywatności
poradnik/index.html        landing z poradnikiem „Kiedy polisa nie wypłaci?” (warianty A/B)
assets/
  css/strona.css           wygląd strony głównej i polityki
  css/kalkulator.css       wygląd Mapy potrzeb
  css/wspolne.css          motyw jasny/ciemny (ładowany na każdej stronie jako ostatni)
  js/dane.js               ← TU WPISUJESZ telefon, e-mail i dane pośrednika
  js/theme.js              przełącznik motywu
  js/menu.js               menu mobilne
  js/needs-core.js         logika Mapy potrzeb (tematy, scenariusz budżetu)
  js/needs-ui.js           obsługa formularza
  js/needs-pdf.js          generowanie PDF
  js/poradnik.js           warianty A/B i formularze landingu (tryb testowy)
  css/poradnik.css         wygląd landingu
  pdf/                     PDF poradnika (teraz TYLKO plik testowy)
  img/                     logo i ilustracje
```

Wszystkie ścieżki są względne, więc strona działa po otwarciu `index.html` z dysku, na GitHub Pages i na własnej domenie.

## Do uzupełnienia

1. **`assets/js/dane.js`**: telefon, e-mail, status pośrednika, numer wpisu w rejestrze KNF, towarzystwa, dane firmy. Puste pola się nie wyświetlają.
2. **Zdjęcie** w sekcji „O mnie”: wrzuć plik do `assets/img/` i podmień blok opisany komentarzem w `index.html`.
3. Sprawdź wymagane informacje o pośredniku (umowa agencyjna, ustawa o dystrybucji ubezpieczeń) i treść polityki prywatności.

## Landing /poradnik (wersja testowa)

- **Wariant A**: poradnik pobiera się od razu, zapis na newsletter jest opcjonalny.
- **Wariant B**: link do poradnika przychodzi e-mailem, zgoda na cotygodniowe maile jest osobna i opcjonalna.
- Domyślnie wszyscy widzą **wariant B** (`testAB: false` w `assets/js/poradnik.js`). Po ustawieniu `testAB: true` strona losuje 50/50 i zapamiętuje wynik w przeglądarce gościa.
- Wymuszenie wariantu: `poradnik/?wariant=a` lub `poradnik/?wariant=b`.
- `testowy: true` w `assets/js/poradnik.js`: formularze niczego nie wysyłają, a u góry widać żółty pasek testowy.
- Przed startem: prawdziwy PDF zamiast `assets/pdf/poradnik-TEST-wersja-robocza.pdf`, podłączenie listy mailingowej, informacja o przetwarzaniu danych (żółte pola) i aktualizacja polityki prywatności (dziś mówi, że strona nie zbiera e-maili).

## Publikacja na GitHub Pages

Na GitHubie wejdź w Settings → Pages → Source: *Deploy from a branch* i wybierz gałąź `main` z folderem `/ (root)`. Strona pojawi się pod adresem `https://marcel72x.github.io/Marcel-www/`.
