from contextlib import closing
from datetime import datetime
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "gcs.db"


def luo_yhteys():
    """Luo yhteyden GCS:n SQLite-tietokantaan."""
    conn = sqlite3.connect(DB_PATH, timeout=10.0)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def alusta_tietokanta():
    """Rakentaa GCS-tietokannan taulut (lento ja reittipiste)."""
    with closing(luo_yhteys()) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS lento (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pvm_aika TEXT NOT NULL,
                tehtava_tyyppi TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS reittipiste (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                lento_id INTEGER NOT NULL,
                lat REAL NOT NULL,
                lon REAL NOT NULL,
                jarjestysnumero INTEGER NOT NULL,
                FOREIGN KEY (lento_id) REFERENCES lento(id) ON DELETE CASCADE
            )
            """
        )


def tallenna_reitti(tehtava_tyyppi, koordinaatit):
    """Tallentaa uuden lennon ja siihen kuuluvat reittipisteet."""
    pvm = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with closing(luo_yhteys()) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO lento (pvm_aika, tehtava_tyyppi) VALUES (?, ?)",
            (pvm, tehtava_tyyppi),
        )
        lento_id = cursor.lastrowid
        conn.executemany(
            "INSERT INTO reittipiste (lento_id, lat, lon, jarjestysnumero) VALUES (?, ?, ?, ?)",
            [(lento_id, lat, lon, idx) for idx, (lat, lon) in enumerate(koordinaatit, start=1)],
        )
    return lento_id


def hae_lennot():
    """Hakee kaikki tallennetut lennot uusimmasta vanhimpaan."""
    with closing(luo_yhteys()) as conn:
        return conn.execute(
            "SELECT id, pvm_aika, tehtava_tyyppi FROM lento ORDER BY id DESC"
        ).fetchall()


if __name__ == "__main__":
    alusta_tietokanta()
    print(f"GCS-tietokanta alustettu: {DB_PATH}")

