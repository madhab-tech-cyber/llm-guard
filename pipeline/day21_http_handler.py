"""stdlib HTTP handler logic."""
import json
from pipeline.day01_contracts import Request
from pipeline.day08_orchestrator import Pipeline
def handle(body,pipeline=None):
    data=json.loads(body or '{}'); r=(pipeline or Pipeline()).run(Request(data.get('prompt',''),data.get('user_id','anon')))
    return 200,json.dumps({'text':r.text,'verdict':r.verdict,'trace':r.trace})
