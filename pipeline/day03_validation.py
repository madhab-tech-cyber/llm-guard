"""Day 3: request validation."""
from pipeline.day01_contracts import Request
from pipeline.day02_config import Config
def validate(req, cfg=Config()):
    if not isinstance(req.prompt,str) or not req.prompt.strip(): raise ValueError("empty prompt")
    if len(req.prompt)>cfg.max_prompt_chars: raise ValueError("prompt too long")
    return req
