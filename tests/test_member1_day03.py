from pipeline.day01_contracts import Request
from pipeline.day03_validation import validate
def test_validation():
    assert validate(Request("hi")).prompt=="hi"
    try: validate(Request(" ")); assert False
    except ValueError: pass
