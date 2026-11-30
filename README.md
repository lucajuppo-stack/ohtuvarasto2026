# ohtuvarasto2026

[![gha workflow badge](https://github.com/lucajuppo-stack/ohtuvarasto2026/actions/workflows/main.yml/badge.svg)](https://github.com/lucajuppo-stack/ohtuvarasto2026/actions/workflows/main.yml)

[![codecov](https://codecov.io/github/lucajuppo-stack/ohtuvarasto2026/branch/main/graph/badge.svg?token=Y5FFHBTARV)](https://codecov.io/github/lucajuppo-stack/ohtuvarasto2026)

## Verkkokäyttöliittymä

Varastojen hallintaan on Flaskilla toteutettu yksinkertainen web-käyttöliittymä.
Sovelluksella voi luoda varastoja, listata ne saldoineen sekä lisätä ja ottaa
tavaraa. Varastot säilytetään muistissa, joten sovellus käynnistyy aina tyhjänä.

Käynnistys:

```
cd src
uv run python app.py
```

Sovellus vastaa osoitteessa <http://127.0.0.1:5000>.

Testit ja laadunvarmistus ajetaan repositorion juuresta:

```
uv run pytest
uv run coverage run --branch -m pytest
uv run pylint src
```
