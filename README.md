# Garden App, cloud edition (template)

The MAT 3050 garden app (Streamlit + SQLite), ready to keep its data in a cloud database ([Turso](https://turso.tech)) and to be shared on [Streamlit Community Cloud](https://share.streamlit.io). Warren Wilson College, Databases for Data Science.

## Start your own copy

1. Click **Use this template**, then **Create a new repository**. Name it `my-garden-cloud`, keep it Public, click **Create repository**.
2. In your new repo: **Code**, **Codespaces** tab, **Create codespace on main**.
3. When the terminal finishes installing, run:

```
streamlit run app.py
```

With no secrets, the app uses a local file, `garden.db`, exactly like before.

## Keep your data in Turso

1. Make a Turso database and a token for it.
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste in your database URL and token.
3. Run the app again. The home page says where your data lives.

`secrets.toml` is in `.gitignore`. Never commit it: the token is a password.

## What's in here

```
app.py                 home page: metrics, tables, a chart, where the data lives
db.py                  connect(): Turso if secrets say so, otherwise local garden.db
migrate.py             runs each migration ONCE, and remembers it in schema_migrations
rebuild.py             python rebuild.py throws the LOCAL garden.db away and bakes a new one
queries.py             every SQL statement, one function each
migrations/            the recipe: numbered .sql files, run in order
pages/                 one file per page in the sidebar
.devcontainer/         tells GitHub how to set up your codespace
.streamlit/            Streamlit settings, and your (never committed) secrets
```

## The rules of migrations

- Numbered with three digits (001, 002...). They run in that order.
- Never edit a migration after you've pushed it. Want a change? Add the next number.
- Never commit the database, and never commit your secrets.
