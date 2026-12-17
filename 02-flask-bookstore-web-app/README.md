# 02 · Flask Bookstore Web App

A small server-rendered web application built with **Flask + Jinja2**, covering the web fundamentals a data engineer needs when exposing data through an application: routing, sessions, authentication, cookies, file upload and containerization.

## Features

- **Login / logout with sessions**, plus a reusable `@loginrequired` decorator protecting private routes.
- **Book catalog** rendered from Python data with Jinja templates and Bootstrap navigation.
- **Add books** and **upload cover images** (multipart form upload saved to `static/`).
- **Shopping cart with cookies:** `/buybook?bookId=…` keeps the cart in a `booksToPurchase` cookie across requests and renders the purchased list.
- **Dockerfile** to run the app in a container.

## Stack

Python · Flask · Jinja2 · Bootstrap · HTTP sessions & cookies · Docker

## Run it

```bash
pip install -r requirements.txt
python app.py                      # http://localhost:5000  (user: testuser / testuser)

# or with Docker
docker build -t flask-bookstore .
docker run -p 5000:5000 -e FLASK_SECRET_KEY=change-me flask-bookstore
```

## Notes

- In-memory data and a demo user keep the focus on web mechanics; a database-backed version of the same pattern appears in [04 · MBTA real-time CDC pipeline](../04-mbta-realtime-cdc-pipeline).
- 2026 clean-up for publication: secret key moved to an environment variable, template/redirect paths fixed for case-sensitive file systems, cart links generated with `url_for`.
