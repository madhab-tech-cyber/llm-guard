"""retry with limit."""
def retry(fn,tries=3):
    last=None
    for _ in range(tries):
        try: return fn()
        except Exception as e: last=e
    raise last
