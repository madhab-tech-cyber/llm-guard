"""audit hook."""
class Audit:
    def __init__(self): self.events=[]
    def record(self,event): self.events.append(event); return event
