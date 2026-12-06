# News Scraper

An ETL job that scrapes posts from news sources and stores them in PostgreSQL. For each post it saves the title, category, image, date and source.

## Stack

Python · requests · lxml (XPath) · SQLAlchemy · PostgreSQL · Docker

## How it works

1. `etl/src/services/sp/` scrapes the news site's HTML pages
2. `etl/src/services/un/` reads a second source through its JSON API (currently disabled in `main.py`)
3. Dates are normalised (`utils/date_fixer.py`), and the posts, categories and sources are written with the CRUD layer in `etl/src/crud/`

## Run with Docker

```bash
docker compose up --build
```

This starts PostgreSQL (`postgres/init.sql` creates the schema) and runs the ETL container (`python -m main`). Source URLs and DB settings are in `etl/src/configs.py`.
