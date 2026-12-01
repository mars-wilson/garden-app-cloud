# db.py: opens the garden database.
#   No secrets?  A local file, garden.db, baked from the migrations. (Same as before.)
#   Turso secrets in .streamlit/secrets.toml?  A database in the cloud that keeps its data.
import sqlite3
import warnings
from pathlib import Path

import streamlit as st

from migrate import migrate

DB = Path("garden.db")

# pandas grumbles about non-sqlite3 connections, but it works fine with libsql
warnings.filterwarnings("ignore", message="pandas only supports SQLAlchemy")

# The two drivers report a refused row differently: sqlite3 raises IntegrityError,
# libsql (Turso) raises ValueError. Catch either one.
DB_ERRORS = (sqlite3.IntegrityError, ValueError)


def using_turso():
    try:
        return "TURSO_URL" in st.secrets
    except Exception:  # no secrets file at all
        return False


def connect():
    if using_turso():
        import libsql

        conn = libsql.connect(st.secrets["TURSO_URL"], auth_token=st.secrets["TURSO_TOKEN"])
    else:
        conn = sqlite3.connect(DB)
    conn.execute("PRAGMA foreign_keys = ON")
    migrate(conn)  # runs only the migrations this database hasn't seen yet
    return conn


def reset():
    DB.unlink(missing_ok=True)
