"""metrics counters."""
class Metrics:
    def __init__(self): self.counts={}
    def inc(self,name): self.counts[name]=self.counts.get(name,0)+1
    def snapshot(self): return dict(self.counts)
