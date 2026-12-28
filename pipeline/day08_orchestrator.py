"""Day 8: core orchestrator Input->Policy->LLM->Output."""
from pipeline.day01_contracts import Request,Response
from pipeline.day02_config import Config
from pipeline.day03_validation import validate
from pipeline.day04_input_adapter import InputGuardAdapter
from pipeline.day05_policy_adapter import PolicyAdapter
from pipeline.day06_llm_client import MockLLM
from pipeline.day07_output_adapter import OutputGuardAdapter
class Pipeline:
    def __init__(self,input_guard=None,policy=None,llm=None,output_guard=None,config=None):
        self.input_guard=input_guard or InputGuardAdapter(); self.policy=policy or PolicyAdapter()
        self.llm=llm or MockLLM(); self.output_guard=output_guard or OutputGuardAdapter()
        self.config=(config or Config()).validate()
    def run(self,req):
        validate(req,self.config); trace=[]
        stage=self.input_guard.check(req.prompt,req.metadata); trace.append(("input",stage.verdict))
        stage=self.policy.decide(stage,req.metadata); trace.append(("policy",stage.verdict))
        if stage.verdict=="BLOCK":
            return Response("Blocked by policy.",stage.verdict,stage.reasons,trace)
        prompt=stage.text or req.prompt
        out=self.llm.complete(prompt); trace.append(("llm","OK"))
        final=self.output_guard.check(out,req.metadata); trace.append(("output",final.verdict))
        if final.verdict=="BLOCK":
            return Response("Blocked by output guard.",final.verdict,final.reasons,trace)
        return Response(final.text or out,final.verdict,stage.reasons+final.reasons,trace)
