![RGL Live Studio](docs/banner.svg)

# RGL Live Studio

[Polski](README.pl.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

A standalone OBS Browser Source scene kit derived from RGL's start, break and end overlays. Original CSS artwork, no embedded personal branding or external services.

![Workflow](docs/flow.svg)

## Quick start

OBS Studio Browser Source or a modern web browser. Python 3 for local preview and tests.

    git clone https://github.com/RGL-Ai-Lab/RGL-Live-Studio.git
    cd RGL-Live-Studio
    python3 -m http.server 8000 --bind 127.0.0.1

## Scope and limitations

Open scenes/start.html, break.html or end.html in the local server, or select each HTML file in a 1920 × 1080 OBS Browser Source. Edit brand and message in HTML; use transparent OBS overlays separately. No stream control, donations API, video capture, or OBS plugin. Actual OBS rendering still needs a device test.

## Tests

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

## Screenshots

Actual isolated Chromium rendering with fictional demo data.

![Start scene](docs/live-start.png)

![Break scene](docs/live-break.png)

![End scene](docs/live-end.png)
