# IMINT / Satelliitti- ja konenäköanalyysi (`imint/`)

Aluekohtainen (AOI) satelliittikuva- ja konenäköanalyysi poikkeamahavaintojen (esim. Sentinel-2 SWIR / Google Earth Engine) tuottamiseen ja tallentamiseen.

## Moduulit

- `database.py` — Paikallinen SQLite-tietokanta (`imint.db`) analyysiajoille ja georeferoiduille havainnoille.
- `vision.py` *(tulossa)* — Google Earth Engine (Sentinel-2 SWIR B12) tai ML-mallin kutsu ja tulosten parsiminen.
- `app.py` *(tulossa)* — Käyttöliittymä AOI-alueen valintaan, analyysin ajamiseen ja havaintojen tarkasteluun / GeoJSON-vientiin.

## Arkkitehtuurihahmotelma

```mermaid
graph LR
    subgraph Pilvilaskenta [Pilvi: Google Earth Engine API]
        F[Sentinel-2 Kuva-arkisto] -->|SWIR-kaista B12| G[GEE Cloud Processing]
        G -->|Kevyt JSON-vastaus| H[Koordinaattien purkaminen]
    end

    subgraph Paikallinen_IMINT [IMINT: Tallennus ja UI]
        H -->|Poikkeamien Lat/Lon| E[(SQLite: imint.db)]
        E -.->|Havainnot & GeoJSON-vienti| D[UI / Kartta]
    end
```

## Tietokantarakenne

```mermaid
erDiagram
    KONENAKO_ANALYYSI {
        INTEGER id PK "Pääavain"
        TEXT satelliitti_lahde "Esim. Sentinel-2"
        TEXT tekoaly_malli "Esim. GEE SWIR-algoritmi"
        TEXT pvm_aika "Analyysin suoritusaika"
    }

    HAVAINTO {
        INTEGER id PK "Pääavain"
        INTEGER analyysi_id FK "Viittaus Konenäkö-analyysiin"
        REAL lat "Leveysaste"
        REAL lon "Pituusaste"
        TEXT luokka "Kohteen luokka"
        REAL luotettavuus "0.0 - 1.0"
    }

    KONENAKO_ANALYYSI ||--o{ HAVAINTO : "tuottaa"
```
