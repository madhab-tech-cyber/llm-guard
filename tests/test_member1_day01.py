from pipeline.day01_contracts import Request,StageResult
def test_contracts():
    assert Request("hi").user_id=="anon"
    assert StageResult("FLAG").verdict=="FLAG"
    try: StageResult("MAYBE"); assert False
    except ValueError: pass
