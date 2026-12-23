# Dronesimu

Projekti on jaettu kahteen itsenäiseen kokonaisuuteen, jotta reaaliaikainen maa-asemaohjelmisto ja raskaampi satelliitti-/konenäköanalyysi pysyvät erillään kehityksen aikana.

## Kansiorakenne

- [`gcs/`](gcs/README.md) — **UAS Ground Control Station**: reittisuunnittelu, lentolokit ja droonitelemetria (Streamlit, Folium, SQLite, Pymavlink/SITL).
- [`imint/`](imint/README.md) — **Geospatial / IMINT**: aluekohtainen satelliitti- ja konenäköanalyysi (Google Earth Engine / Sentinel-2 SWIR) sekä georeferoitujen havaintojen tallennus.

## Yhdistäminen myöhemmin

Kokonaisuudet pidetään toistaiseksi ilman yhteistä tietokantaa tai suoria riippuvuuksia. Myöhemmin ne voidaan kytkeä yhteen kevyellä **GeoJSON**-rajapinnalla:

- `imint/` vie havaitut kohteet GeoJSON-muodossa (`FeatureCollection`).
- `gcs/` tuo GeoJSON-kohteet kartalle ja muodostaa niiden perusteella lentoreittejä.
