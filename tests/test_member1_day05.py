from pipeline.day01_contracts import StageResult
from pipeline.day05_policy_adapter import PolicyAdapter
def test_policy(): assert PolicyAdapter().decide(StageResult("FLAG")).verdict=="FLAG"
