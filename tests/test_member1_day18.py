from pipeline.day18_rate_limit import RateLimiter
def test_rate():
    r=RateLimiter(2,60); assert r.allow('u',0) and r.allow('u',1) and not r.allow('u',2)
