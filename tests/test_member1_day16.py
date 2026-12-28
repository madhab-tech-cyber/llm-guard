from pipeline.day01_contracts import StageResult
from pipeline.day16_flag_redact import apply_semantics
def test_semantics(): assert apply_semantics(StageResult('REDACT',text='[x]'))[0]=='forward_masked'
