# Enterprise DataOps

Independent quality-gated orchestration for the synthetic lending portfolio.

## Quick start
Clone enterprise-data-serving alongside this checkout.
```sh
python run_local.py ../enterprise-data-serving
```
Unit tests gate the local build. Structured task status and elapsed time are written to output/run_log.json. A nonzero exit stops the workflow.

Optional dbt execution: install serving requirements and run python run_pipeline.py ../enterprise-data-serving. Airflow DAG example requires an Airflow 2.x environment, dbt on worker PATH and SERVING_DIR pointing to the serving checkout. Airflow deployment has not been integration-tested.

Companion projects: [Infrastructure](https://github.com/Danny2501-python/enterprise-data-infrastructure) · [Serving](https://github.com/Danny2501-python/enterprise-data-serving).
