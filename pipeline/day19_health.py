"""health check."""
def health(pipeline=None): return {'status':'ok','pipeline':pipeline is not None}
