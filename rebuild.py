# rebuild.py: throws away the LOCAL garden.db and bakes a fresh one from migrations/.
# Run it by hand:  python rebuild.py
# (It never touches Turso. A database that keeps its data is never thrown away.)
import sqlite3
from pathlib import Path

from migrate import migrate

if __name__ == "__main__":
    Path("garden.db").unlink(missing_ok=True)
    conn = sqlite3.connect("garden.db")
    migrate(conn)
    conn.close()
