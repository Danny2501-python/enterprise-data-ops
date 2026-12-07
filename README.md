# Enterprise DataOps
Independent orchestration demo. Install the serving requirements in the same Python environment and run `python run_pipeline.py ../enterprise-data-serving`. Nonzero exit on build/test failure. Airflow DAG example requires an independently configured Airflow 2.x environment, dbt on worker PATH and SERVING_DIR pointing to the serving checkout. CI currently checks Python syntax only. Planned: deployment, retries, alerting and end-to-end CI.

## Local quality-gated orchestration
Run `python run_local.py ../enterprise-data-serving`. Unit tests gate the build; structured status and elapsed time are written to `output/run_log.json`.
