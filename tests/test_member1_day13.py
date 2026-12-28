from pipeline.day13_timing import timed
def test_timing(): r,ms=timed(lambda:42); assert r==42 and ms>=0
