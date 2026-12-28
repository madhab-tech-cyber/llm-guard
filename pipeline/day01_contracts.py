"""Day 1: canonical pipeline contracts."""
from dataclasses import dataclass, field
VERDICTS=("ALLOW","FLAG","REDACT","BLOCK")
@dataclass
class Request:
    prompt:str; user_id:str="anon"; metadata:dict=field(default_factory=dict)
@dataclass
class StageResult:
    verdict:str="ALLOW"; reasons:list=field(default_factory=list); scores:dict=field(default_factory=dict); text:str=""
    def __post_init__(self):
        if self.verdict not in VERDICTS: raise ValueError(self.verdict)
@dataclass
class Response:
    text:str; verdict:str; reasons:list=field(default_factory=list); trace:list=field(default_factory=list)
