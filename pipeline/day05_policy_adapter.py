"""Policy Engine adapter."""

from pipeline.day01_contracts import StageResult
class PolicyAdapter:
    def __init__(self,fn=None): self.fn=fn or (lambda stage,m: stage)
    def decide(self,stage,metadata=None): return self.fn(stage,metadata or {})
