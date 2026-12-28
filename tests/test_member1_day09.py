from pipeline.day09_routing import route
def test_route(): assert route('BLOCK')=='stop' and route('FLAG')=='forward'
