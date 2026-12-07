<div align="center">

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/project-cover-static.svg">
  <img src="assets/project-cover-motion.svg" alt="DataOps — animated isometric data platform scene" width="100%">
</picture>

[View full animated cover](assets/project-cover-motion.svg?raw=true)

![Python](https://img.shields.io/badge/Python-0d9488?style=for-the-badge) ![Airflow](https://img.shields.io/badge/Airflow-0d9488?style=for-the-badge) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-0d9488?style=for-the-badge) ![dbt](https://img.shields.io/badge/dbt-0d9488?style=for-the-badge)

**Independent portfolio laboratory · Synthetic lending data · MVP**

[Infrastructure](https://github.com/Danny2501-python/enterprise-data-infrastructure) · [Data Serving](https://github.com/Danny2501-python/enterprise-data-serving) · [DataOps](https://github.com/Danny2501-python/enterprise-data-ops)

</div>

## Portfolio Edition / Resilient execution

The independent [retry example](retry_demo.py) provides bounded exponential backoff for explicitly transient errors. Permanent errors propagate immediately.

```sh
python -m unittest -v
```

Three retry test cases passed locally in the review candidate. The retry helper is standalone; integration into the Airflow DAG and production alerting are future work.

## 01 / Operational overview

An independent orchestration demo for the synthetic lending serving project. The local runner executes quality gates before building analytics and exits nonzero on failure.

| Stage | Contract |
| :--- | :--- |
| Quality gate | Serving unit tests must exit successfully |
| Build | Local pipeline generates metrics and reconciles exposure |
| Audit | Structured task status, timestamps and elapsed time |
| Failure | Stop execution when a task exits nonzero |

## 02 / Architecture

```mermaid
flowchart LR
  A[Local trigger] --> B[Unit tests]
  B -->|Pass| C[Build analytics]
  B -->|Fail| F[Stop]
  C -->|Pass| M[Metrics]
  C -->|Fail| F
  B --> L[Run log]
  C --> L
```

## 03 / Quick start

Clone the Serving repository alongside this checkout. From this directory:

```sh
python run_local.py ../enterprise-data-serving
```

Inspect `output/run_log.json` for task results.

Optional dbt execution: install Serving requirements in the same Python environment, then run:

```sh
python run_pipeline.py ../enterprise-data-serving
```

## 04 / Airflow example

The example DAG requires a separately configured Airflow 2.x environment, dbt on worker PATH and `SERVING_DIR` pointing to the Serving checkout. It schedules generation and dbt build daily without catchup. Airflow deployment has not been integration-tested.

## 05 / Repository map

| Path | Purpose |
| :--- | :--- |
| [run_local.py](run_local.py) | Local quality-gated runner |
| [run_pipeline.py](run_pipeline.py) | dbt subprocess runner |
| [dags/portfolio_pipeline.py](dags/portfolio_pipeline.py) | Airflow example |
| [.github/workflows/ci.yml](.github/workflows/ci.yml) | Python syntax check |

## 06 / Roadmap & verification

- [x] Local runner, structured logging and failure propagation
- [x] Airflow example and syntax CI definition
- [ ] Verify current CI and deploy Airflow
- [ ] Retry policies, backfill, alerting and end-to-end CI
- [ ] Monitoring and SLA dashboards

---

*Personal demonstration project. No employer source code, credentials or private data.*
