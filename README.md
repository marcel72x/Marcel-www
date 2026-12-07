# Magik przez Z

Strona z ubezpieczeniami Marcela Mazika z bezpłatną **Mapą potrzeb**: kalkulatorem, który działa w przeglądarce i tworzy podsumowanie w PDF.

## Struktura

```
index.html                 strona główna
kalkulator/index.html      Mapa potrzeb
polityka-prywatnosci.html  polityka prywatności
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
  img/                     logo i ilustracje
```

Wszystkie ścieżki są względne, więc strona działa po otwarciu `index.html` z dysku, na GitHub Pages i na własnej domenie.

## Do uzupełnienia

1. **`assets/js/dane.js`**: telefon, e-mail, status pośrednika, numer wpisu w rejestrze KNF, towarzystwa, dane firmy. Puste pola się nie wyświetlają.
2. **Zdjęcie** w sekcji „O mnie”: wrzuć plik do `assets/img/` i podmień blok opisany komentarzem w `index.html`.
3. Sprawdź wymagane informacje o pośredniku (umowa agencyjna, ustawa o dystrybucji ubezpieczeń) i treść polityki prywatności.

## Publikacja na GitHub Pages

Na GitHubie wejdź w Settings → Pages → Source: *Deploy from a branch* i wybierz gałąź `main` z folderem `/ (root)`. Strona pojawi się pod adresem `https://marcel72x.github.io/Marcel-www/`.
