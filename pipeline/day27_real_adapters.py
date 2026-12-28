"""optional real guard adapters."""
def try_import(path):
    try:
        __import__(path); return True
    except Exception: return False
def available(): return {'input_guard':try_import('scanners'),'policy':try_import('policy_engine'),'output_guard':try_import('scanners.output_guard')}
