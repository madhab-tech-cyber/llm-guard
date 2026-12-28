"""Output Guard adapter."""

from pipeline.day01_contracts import StageResult
class OutputGuardAdapter:
    def __init__(self,fn=None): self.fn=fn or (lambda t,m: StageResult(text=t))
    def check(self,text,metadata=None):
        r=self.fn(text,metadata or {})
        return r if isinstance(r,StageResult) else StageResult(**r)
