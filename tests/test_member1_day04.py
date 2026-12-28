from pipeline.day04_input_adapter import InputGuardAdapter
def test_input(): assert InputGuardAdapter().check("hi").verdict=="ALLOW"
