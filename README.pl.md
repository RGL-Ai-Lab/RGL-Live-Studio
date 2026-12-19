![RGL Live Studio](docs/banner.svg)

# RGL Live Studio

[English](README.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Pakiet ekranów OBS Browser Source: start, przerwa, koniec. Własna oprawa CSS, bez prywatnych grafik i usług zewnętrznych.

![Workflow](docs/flow.svg)

## Uruchomienie

OBS Studio Browser Source lub nowoczesna przeglądarka; Python 3 do podglądu i testów.

    git clone https://github.com/RGL-Ai-Lab/RGL-Live-Studio.git
    cd RGL-Live-Studio
    python3 -m http.server 8000 --bind 127.0.0.1

## Ograniczenia

Otwórz scenes/start.html, break.html lub end.html w lokalnym serwerze albo wybierz plik HTML w OBS Browser Source 1920 × 1080. Edytuj markę i komunikaty w HTML. Brak sterowania transmisją, API wpłat czy przechwytywania wideo. Test bezpośrednio w OBS pozostaje do wykonania.

## Testy

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

## Zrzuty ekranu

Rzeczywisty rendering demonstracji w Chromium; dane fikcyjne.

![Start scene](docs/live-start.png)

![Break scene](docs/live-break.png)

![End scene](docs/live-end.png)
