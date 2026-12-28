"""Input Guard adapter protocol."""

from pipeline.day01_contracts import StageResult
class InputGuardAdapter:
    def __init__(self,fn=None): self.fn=fn or (lambda p,m: StageResult(text=p))
    def check(self,prompt,metadata=None):
        r=self.fn(prompt,metadata or {})
        return r if isinstance(r,StageResult) else StageResult(**r)
