"""fail-closed error handling."""
def safe_run(fn,fail_closed=True):
    try: return fn()
    except Exception as e:
        if fail_closed: return ('BLOCK',str(e))
        raise
