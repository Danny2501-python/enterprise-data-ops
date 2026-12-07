import argparse,json,subprocess,sys,time
from pathlib import Path
from datetime import datetime,timezone

def run(serving,output):
    serving=Path(serving).resolve(); output=Path(output).resolve(); output.mkdir(parents=True,exist_ok=True)
    events=[]
    for name,args in [('quality_gate',[sys.executable,'-m','unittest','-v']),('build',[sys.executable,'local_pipeline.py','--output',str(output)])]:
        start=time.monotonic(); result=subprocess.run(args,cwd=serving,capture_output=True,text=True)
        events.append({'task':name,'status':'PASS' if result.returncode==0 else 'FAIL','seconds':round(time.monotonic()-start,3),'timestamp':datetime.now(timezone.utc).isoformat()})
        (output/'run_log.json').write_text(json.dumps(events,indent=2)); print(result.stdout,result.stderr)
        if result.returncode: raise SystemExit(result.returncode)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('serving'); p.add_argument('--output',default='output'); a=p.parse_args(); run(a.serving,a.output)
