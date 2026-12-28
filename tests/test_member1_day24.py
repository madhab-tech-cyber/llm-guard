from pipeline.day24_cache import Cache
def test_cache():
    c=Cache(); assert c.get_or_set('k',lambda:1)==1 and c.get_or_set('k',lambda:2)==1
