# Daily Planner API

A small task tracker built with FastAPI, SQLAlchemy 2 and SQLite. Create a task, update its completion status and inspect the resulting JSON in Swagger UI.

[![Checks](https://github.com/Scaifoll/daily-planner/actions/workflows/check.yml/badge.svg)](https://github.com/Scaifoll/daily-planner/actions/workflows/check.yml) · [MIT](LICENSE)

## Try a round trip

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python -m uvicorn app.main:app --reload
```

Open [the interactive API](http://127.0.0.1:8000/docs) and use the ID returned by the first request.

| Request | Body or result |
| --- | --- |
| `POST /tasks/` | `{"title":"Deploy"}` |
| `GET /tasks/` | All saved tasks |
| `PUT /tasks/1` | `{"title":"Deploy","is_done":true}` |
| `GET /tasks/1` | Updated task or 404 |
| `DELETE /tasks/1` | Confirmation or 404 |

[Routes](app/routes.py) handle HTTP errors, [schemas](app/schemas.py) validate input and [CRUD functions](app/crud.py) own database writes. The app creates a local `test.db` on import. [Tests](test_tasks.py) override the session with in-memory SQLite. This single-user demo has no authentication.
