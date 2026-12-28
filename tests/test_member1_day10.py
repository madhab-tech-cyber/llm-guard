from pipeline.day10_errors import safe_run
def test_errors(): assert safe_run(lambda:1/0)[0]=='BLOCK'
