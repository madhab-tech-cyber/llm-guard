"""Day 15 checkpoint demo."""
from pipeline.day01_contracts import Request
from pipeline.day08_orchestrator import Pipeline
def demo(): return Pipeline().run(Request('checkpoint hello'))
if __name__=='__main__': print(demo())
