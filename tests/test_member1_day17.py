from pipeline.day17_metadata import merge_metadata
def test_meta(): assert merge_metadata({'a':1},{'b':2})=={'a':1,'b':2}
