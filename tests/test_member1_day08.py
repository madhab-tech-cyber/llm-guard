from pipeline.day01_contracts import Request,StageResult
from pipeline.day04_input_adapter import InputGuardAdapter
from pipeline.day08_orchestrator import Pipeline
def test_pipeline_allow(): assert Pipeline().run(Request("hello")).text=="Echo: hello"
def test_pipeline_block():
    p=Pipeline(input_guard=InputGuardAdapter(lambda p,m: StageResult("BLOCK",["injection"],text=p)))
    r=p.run(Request("attack")); assert r.verdict=="BLOCK" and "Blocked" in r.text
