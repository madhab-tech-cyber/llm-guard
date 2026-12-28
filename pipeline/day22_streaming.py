"""chunked output guarding."""
def guard_chunks(chunks,blocked=('secret',)):
    for c in chunks:
        yield '[blocked]' if any(b in c.lower() for b in blocked) else c
