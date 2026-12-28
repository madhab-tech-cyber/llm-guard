from pipeline.day22_streaming import guard_chunks
def test_stream(): assert list(guard_chunks(['hi','my secret']))==['hi','[blocked]']
