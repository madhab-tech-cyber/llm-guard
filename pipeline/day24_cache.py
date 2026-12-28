"""response cache."""
class Cache:
    def __init__(self): self.store={}
    def get_or_set(self,key,fn):
        if key not in self.store: self.store[key]=fn()
        return self.store[key]
