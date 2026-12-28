"""FLAG/REDACT semantics (Member1 decision)."""
def apply_semantics(stage):
    if stage.verdict=='FLAG': return ('forward',stage.text)
    if stage.verdict=='REDACT': return ('forward_masked',stage.text)
    if stage.verdict=='BLOCK': return ('stop','')
    return ('forward',stage.text)
