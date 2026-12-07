import subprocess, sys
from pathlib import Path

def run(serving_dir):
    for args in [[sys.executable,'generate.py'], ['dbt','build','--profiles-dir','.']]:
        subprocess.run(args,cwd=serving_dir,check=True)
if __name__ == '__main__':
    run(Path(sys.argv[1]).resolve())
