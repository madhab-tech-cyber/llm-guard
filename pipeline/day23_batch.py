"""batch processing."""
from pipeline.day01_contracts import Request
from pipeline.day08_orchestrator import Pipeline
def run_batch(prompts,pipeline=None):
    p=pipeline or Pipeline(); return [p.run(Request(x)) for x in prompts]
