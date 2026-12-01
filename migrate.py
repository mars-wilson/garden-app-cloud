# migrate.py: runs every migration this database hasn't seen yet.
# The database keeps a list of the migrations it has already run (schema_migrations),
# so each one runs exactly once, even on a database that keeps its data (Turso).
from pathlib import Path

MIGRATIONS = Path("migrations")


def migrate(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS schema_migrations ("
        "  name   TEXT PRIMARY KEY,"
        "  ran_at TEXT DEFAULT CURRENT_TIMESTAMP)"
    )
    done = {row[0] for row in conn.execute("SELECT name FROM schema_migrations").fetchall()}

    for sql_file in sorted(MIGRATIONS.glob("*.sql")):
        if sql_file.name in done:
            continue  # already ran on this database: skip it
        conn.executescript(sql_file.read_text())
        conn.execute("INSERT INTO schema_migrations (name) VALUES (?)", (sql_file.name,))
        conn.commit()
        print("ran", sql_file.name)
