"""structured logging without prompt text."""
import json,hashlib
def log_event(stage,verdict,prompt=''):
    return json.dumps({'stage':stage,'verdict':verdict,'prompt_sha':hashlib.sha256(prompt.encode()).hexdigest()[:12]})
