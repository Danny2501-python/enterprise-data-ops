import os
from datetime import datetime, timezone
from airflow import DAG
from airflow.operators.bash import BashOperator
with DAG('synthetic_loan_pipeline',start_date=datetime(2025,1,1,tzinfo=timezone.utc),schedule='@daily',catchup=False,max_active_runs=1) as dag:
    generate = BashOperator(task_id='generate',bash_command='cd "$SERVING_DIR" && python generate.py',env={'SERVING_DIR':os.environ.get('SERVING_DIR','/opt/serving')},append_env=True)
    build = BashOperator(task_id='build_and_test',bash_command='cd "$SERVING_DIR" && dbt build --profiles-dir .',env={'SERVING_DIR':os.environ.get('SERVING_DIR','/opt/serving')},append_env=True)
    generate >> build
