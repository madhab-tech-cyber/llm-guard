"""metadata propagation."""
def merge_metadata(base,extra):
    out=dict(base or {}); out.update(extra or {}); return out
