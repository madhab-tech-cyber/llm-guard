"""verdict routing."""
def route(verdict,cfg_flag='forward'):
    return {'ALLOW':'llm','FLAG':cfg_flag,'REDACT':'llm_masked','BLOCK':'stop'}[verdict]
