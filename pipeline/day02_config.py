"""Day 2: pipeline config with safe defaults."""
from dataclasses import dataclass
@dataclass
class Config:
    flag_action:str="forward"  # Member1 decision: FLAG forwards, logged
    redact_action:str="forward_masked"
    fail_closed:bool=True
    timeout_s:float=5.0
    max_prompt_chars:int=20000
    def validate(self):
        assert self.flag_action in ("forward","hold")
        assert self.timeout_s>0 and self.max_prompt_chars>0
        return self
