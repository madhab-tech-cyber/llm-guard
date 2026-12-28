"""mock LLM client."""

class MockLLM:
    def __init__(self,prefix="Echo: "): self.prefix=prefix; self.calls=0
    def complete(self,prompt):
        self.calls+=1; return self.prefix+prompt
