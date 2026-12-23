from contextlib import closing
from datetime import datetime
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "imint.db"


def luo_yhteys():
    """Luo yhteyden IMINT-tietokantaan."""
    conn = sqlite3.connect(DB_PATH, timeout=10.0)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def alusta_tietokanta():
    """Rakentaa IMINT-tietokannan taulut (konenako_analyysi ja havainto)."""
    with closing(luo_yhteys()) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS konenako_analyysi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                satelliitti_lahde TEXT NOT NULL,
                tekoaly_malli TEXT NOT NULL,
                pvm_aika TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS havainto (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                analyysi_id INTEGER NOT NULL,
                lat REAL NOT NULL,
                lon REAL NOT NULL,
                luokka TEXT NOT NULL,
                luotettavuus REAL NOT NULL,
                FOREIGN KEY (analyysi_id) REFERENCES konenako_analyysi(id) ON DELETE CASCADE
            )
            """
        )


def tallenna_analyysi(satelliitti_lahde, tekoaly_malli):
    """Luo uuden konenäköanalyysin tietokantaan ja palauttaa sen ID:n."""
    pvm = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with closing(luo_yhteys()) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO konenako_analyysi (satelliitti_lahde, tekoaly_malli, pvm_aika) VALUES (?, ?, ?)",
            (satelliitti_lahde, tekoaly_malli, pvm),
        )
        return cursor.lastrowid


def tallenna_havainto(analyysi_id, lat, lon, luokka, luotettavuus):
    """Tallentaa georeferoidun havainnon osaksi tiettyä analyysia."""
    with closing(luo_yhteys()) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO havainto (analyysi_id, lat, lon, luokka, luotettavuus) VALUES (?, ?, ?, ?, ?)",
            (analyysi_id, lat, lon, luokka, luotettavuus),
        )
        return cursor.lastrowid


def hae_analyysit():
    """Hakee kaikki analyysit uusimmasta vanhimpaan."""
    with closing(luo_yhteys()) as conn:
        return conn.execute(
            "SELECT id, satelliitti_lahde, tekoaly_malli, pvm_aika FROM konenako_analyysi ORDER BY id DESC"
        ).fetchall()


def hae_havainnot(analyysi_id):
    """Hakee tietyn analyysin kaikki havainnot."""
    with closing(luo_yhteys()) as conn:
        return conn.execute(
            "SELECT id, lat, lon, luokka, luotettavuus FROM havainto WHERE analyysi_id = ? ORDER BY id",
            (analyysi_id,),
        ).fetchall()


if __name__ == "__main__":
    alusta_tietokanta()
    print(f"IMINT-tietokanta alustettu: {DB_PATH}")
