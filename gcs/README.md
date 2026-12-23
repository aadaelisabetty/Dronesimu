# UAS Ground Control Station (`gcs/`)

Maa-aseman reittisuunnittelu, lentolokit ja tuleva reaaliaikainen droonitelemetria (Pymavlink / SITL).

## Moduulit

- `app.py` — Streamlit- ja Folium-käyttöliittymä reittien suunnitteluun ja lentojen tarkasteluun.
- `database.py` — Paikallinen SQLite-tietokanta (`gcs.db`) lennoille ja reittipisteille.
- `telemetry.py` *(tulossa)* — Pymavlink / SITL -telemetrian vastaanotto ja kevyt simulaattoritila.

## Käynnistys

```bash
streamlit run gcs/app.py
```

## Tietokantarakenne

```mermaid
erDiagram
    LENTO {
        INTEGER id PK "Pääavain"
        TEXT pvm_aika "Lennon luontiaika"
        TEXT tehtava_tyyppi "Kategoria"
    }

    REITTIPISTE {
        INTEGER id PK "Pääavain"
        INTEGER lento_id FK "Viittaus Lento-tauluun"
        REAL lat "Leveysaste"
        REAL lon "Pituusaste"
        INTEGER jarjestysnumero "Pisteen järjestys"
    }

    LENTO ||--o{ REITTIPISTE : "koostuu"
```
