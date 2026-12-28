"""simple rate limit hook."""
import time
class RateLimiter:
    def __init__(self,limit=60,window=60): self.limit=limit; self.window=window; self.hits={}
    def allow(self,user,now=None):
        now=now or time.time(); xs=[t for t in self.hits.get(user,[]) if now-t<self.window]
        if len(xs)>=self.limit: self.hits[user]=xs; return False
        xs.append(now); self.hits[user]=xs; return True
