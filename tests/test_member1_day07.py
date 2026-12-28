from pipeline.day07_output_adapter import OutputGuardAdapter
def test_output(): assert OutputGuardAdapter().check("ok").text=="ok"
