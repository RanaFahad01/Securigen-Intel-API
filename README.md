# Securigen-Intel-API

Threat intelligence API serving real attack traffic captured by a self-hosted
SecuriGen honeypot: 19,557 requests analyzed in-memory, no database required.

## Endpoints

All routes are mounted under `/api/v1`:

- `GET /summary` - aggregate stats (total attacks, unique IPs, coverage ratio, top country)
- `GET /attacks` - paginated, sortable, filterable attack log
- `GET /geo` - attack counts by country
- `GET /timeline` - attack volume over time (hourly or daily, auto-granularity)
- `GET /paths` - most targeted request paths
- `GET /scanners` - breakdown by scanner signature
- `GET /heatmap` - attack volume by hour × day of week
- `GET /health` - liveness + dataset load status

Most endpoints accept `country`, `method`, `status_code`, `scanner`, `from_date`,
and `to_date` query params for filtering.

## Local development

Requires [uv](https://docs.astral.sh/uv/) and Python 3.14.

```bash
uv sync
cp .env.example .env
uv run uvicorn app.main:app --reload
```

API is served at `http://localhost:8000`, docs at `http://localhost:8000/docs`.

### Tests

```bash
uv run pytest
```

### Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `FRONTEND_URL` | `http://localhost:5173` | Allowed CORS origin |
| `ATTACK_DATA_PATH` | `attack_data/attacks.json` | Path to the attack dataset |

## Docker

```bash
docker build -t securigen-intel-api .
docker run -p 8000:8000 -e FRONTEND_URL=https://intel.securigen.dev securigen-intel-api
```

## Deploying to Azure Container Apps

Set `FRONTEND_URL` to the deployed frontend origin. Configure the ingress health
probe to `GET /api/v1/health` (expects `200` with `"status": "healthy"`). The
container is stateless and loads its dataset at startup, so it scales to zero
safely between requests.
