# python-fawkes-path

A deliberately minimal FastAPI service. It exists to be run through the Fawkes
Internal Developer Platform's whole pipeline: CI build, lint, scan and test,
GitOps delivery, and observability. It is not a product feature.

## Endpoints

| Endpoint | Purpose |
| --- | --- |
| `GET /` | Hello-world response with the running version |
| `GET /health`, `GET /ready` | Liveness and readiness |
| `GET /info` | Service metadata |
| `GET /metrics` | Prometheus metrics |
| `GET /demo/span` | Emits a sample OpenTelemetry span |

## Delivery

Tekton in the Fawkes cluster builds, scans and tests every push to `main`.
A successful run opens a pull request against
[python-fawkes-path-gitops](https://github.com/uFawkes/python-fawkes-path-gitops)
to bump the image tag. Argo CD syncs it, and Argo Rollouts deploys it as a canary
checked by a Prometheus error-rate analysis.

## Local development

```bash
pip install -r requirements.txt -r requirements-dev.txt
uvicorn app.main:app --reload
pytest tests/unit
```
