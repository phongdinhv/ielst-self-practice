# IELTS Academic Self-Practice

A local practice app for IELTS Academic Listening, Reading, and Writing. Take timed tests, resume saved sessions, and track your progress over time. Practice bands and AI Writing assessments are unofficial estimates.

## What you can practise

| Skill | Practice and review |
| --- | --- |
| Listening | Select a video or choose a random test from The IELTS Listening Test playlist. The 30-minute session puts the official YouTube player next to 40 answer fields on desktop. Compare your work with the video's answer key, mark each answer correct or incorrect, and get a raw score and estimated band. |
| Reading | Choose a topic and source, or let the app choose. Generate a 60-minute mock with three original passages and 40 questions. After submitting, review the score, estimated band, accepted answers, and supporting evidence. |
| Writing | Practise Task 1 or Task 2 individually, or take both in a 60-minute test. After submitting, review the four criterion estimates, a sample response for each task, and corrections with suggested rewrites from your submission. Learning mode offers vocabulary hints. You can save and compare up to three retries. |

The three-skill simulation runs Listening, Reading, and Writing in sequence. History groups in-progress and completed sessions by skill. The dashboard and progress charts show recent scores and trends.

## Run locally

You need Docker with Docker Compose. From the repository root, copy the example configuration.

```powershell
Copy-Item .env.example .env
```

To enable AI features, edit `.env` and set `LLM_BASE_URL=https://api.openai.com/v1` and `LLM_API_KEY` to your OpenAI API key. The example selects `gpt-6.2-sol` with `medium` reasoning through the Responses API. For Wikipedia requests, set `WIKIPEDIA_USER_AGENT` to an app name and contact email or project URL. Keep your API key in `.env`, which Git ignores. AI generation, vocabulary hints, and Writing assessment use the configured provider. Writing assessment sends the submitted text to that provider.

```sh
docker compose up --build -d
```

Open [the app](http://localhost:5173). Compose runs the frontend, FastAPI, background worker, PostgreSQL, and Alembic migrations. Session data persists in the PostgreSQL volume. The app uses a seeded learner and is configured for local use.

Check [API health](http://localhost:5173/api/v1/health) or follow the worker logs if generation or feedback is pending.

```sh
docker compose logs -f worker
```

## Development checks

The frontend uses React, TypeScript, Vite, Material UI, TanStack Query, and Chart.js. The backend uses FastAPI, SQLAlchemy, Alembic, and PostgreSQL. The worker handles Reading generation, Writing prompt generation, and Writing assessment.

With Python 3.13+, `uv`, and Node.js 24 installed, run these commands from the repository root.

```sh
uv run python -m pytest -q
npm ci --prefix frontend
npm run build --prefix frontend
```

See [PROJECT.md](PROJECT.md) for architecture and milestones and [requirements.md](requirements.md) for the product requirements.
