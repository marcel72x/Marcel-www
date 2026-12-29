# Stan strony magikprzezz.pl, 29 grudnia 2026

Zapis tego, co zostało zrobione i ustalone z Marcelem. Wersja z tego dnia to commit opisany jako „Zapis wersji z 29.12.2026” na gałęzi `claude/project-thread-8e4wss`, więc zawsze można do niej wrócić.

## Dwie wersje strony

W repozytorium są dwie osobne strony. Obie zostają.

| Wersja | Gdzie w repozytorium | Do czego |
|---|---|---|
| Obecna strona | katalog główny (`index.html`, `en/`, `de/`, `analiza/`, `kalkulator/`) | Pełna strona z Mapą potrzeb i analizami przy kafelkach. PL, EN, DE. |
| Landing „Umów wizytę” | `landing/` (polski) i `landing/en/` (angielski) | Strona do przewijania z góry na dół. Jedyny cel: zebrać imię, e-mail i telefon osoby, która chce wizyty. |

Landing ma być pod domeną magikprzezz.pl na serwerze vh.pl. Wgraniem zajmuje się osobny wątek z instrukcją dla Marcela.

## Landing, czyli `landing/`

Folder jest kompletny i działa sam: ma własne `assets/`, politykę prywatności i FAQ. **Nie edytuj go ręcznie.** Buduje go skrypt:

```
python3 narzedzia/landing.py
```

Skrypt bierze `index.html` z katalogu głównego i pliki z `narzedzia/landing-zrodlo/`, wprowadza zmiany ustalone z Marcelem i na końcu buduje wersję angielską (`narzedzia/landing_en.py`). Jeśli w angielskiej wersji zostanie polskie zdanie, skrypt się zatrzyma i je wypisze. Wtedy trzeba dopisać tłumaczenie do słownika `EN` w `landing_en.py`.

### Co jest na landingu (od góry)

1. Górny pasek: logo, napis „Jasny/Ciemny” i „PL | EN”. Oba to zwykłe podkreślone napisy, nie przyciski. Poza tym nic do klikania.
2. Pierwszy ekran: „Sprawdź, co warto ubezpieczyć.” i postać Marcela. Bez przycisków. Na komputerze tekst jest trochę przesunięty w prawo.
3. Liczby: 43 tematy (tyle punktów jest razem w kafelkach, liczone automatycznie), 6 obszarów, 0 zł za pierwszą rozmowę.
4. „Co chcesz zabezpieczyć?”: 6 kafelków jeden pod drugim (także na komputerze), bez linków „Pytania o…”.
5. (między liczbami a kafelkami) „Najpierw zrozum, co obejmuje polisa. Dopiero potem ją podpisz.”: zdanie stoi w miejscu i od razu jest w pełni widoczne. Obok po lewej nieruchoma różdżka (logo), bez animacji.
6. „O mnie” jest osobną stroną `o-mnie.html` (EN `about.html`), link w stopce jako pierwszy.
7. „Porozmawiajmy o Twojej ochronie.” z trzema krokami, a pod spodem na środku formularz „Umów wizytę”.
8. Stopka: ikony social media, duży napis magikprzezz.pl i jedna linia z napisami „O mnie”, „FAQ”, „Polityka prywatności” i „Wróć na górę”. Stopka jest nieruchoma.

Usunięte na prośbę Marcela: przyciski na pierwszym ekranie, menu u góry i menu rozwijane, sekcja „Jak to działa”, FAQ na stronie głównej (jest teraz osobna strona `pytania.html`), numer i mail Marcela obok formularza, przycisk „Wróć na górę”.

### Formularz

- Pola: Imię, E-mail, Numer telefonu (wszystkie wymagane) i jedna zgoda: „Zgadzam się na przetwarzanie moich danych osobowych” z linkiem do polityki.
- Wysyłka: `kontakt.php` na serwerze wysyła maila funkcją PHP `mail()` na adres Marcela, z nadawcą `formularz@<domena>`. Ma ukryte pole na boty i limit 5 zgłoszeń na godzinę z jednego adresu IP. Po wysłaniu przenosi na `dziekuje.html` (lub `en/thanks.html`), co pozwala liczyć zgłoszenia w statystykach AWStats.
- Tryb testowy: w podglądzie, w pliku z dysku i na localhost nic nie jest wysyłane. Na prawdziwym serwerze formularz działa sam.
- Przed uruchomieniem: w cPanelu załóż skrzynkę `formularz@magikprzezz.pl`, wyślij jedno zgłoszenie próbne i sprawdź Gmaila oraz folder spam. Jeśli `mail()` nie działa na vh.pl, trzeba przejść na wysyłkę SMTP.

### Do potwierdzenia przez Marcela

- Listy tematów w kafelkach (43 punkty z APK).
- Odpowiedzi w FAQ (napisał je Claude), np. czy spotkania są też osobiście i online.
- Polityka prywatności: VH.pl i Google jako podmioty przetwarzające, przechowywanie maksymalnie 12 miesięcy.

## Obecna strona (katalog główny)

- 6 kafelków prowadzi do analiz potrzeb w `analiza/<obszar>/` (pytania z APK Marcela). Odpowiedzi zostają u klienta, a na końcu klient pobiera PDF i może go wysłać Marcelowi. Strona niczego nie wysyła.
- Mapa potrzeb (`kalkulator/`): te same 6 obszarów i pytania Tak/Nie.
- Wersje EN i DE buduje `python3 narzedzia/jezyki.py` z polskich plików.
- Przełącznik motywu pokazuje tryb, na który się przełączy (na ciemnej stronie „Jasny”).

## Gałąź

Wszystko jest na gałęzi `claude/project-thread-8e4wss`. Nic nie trafiło do `main` bez zgody Marcela.
