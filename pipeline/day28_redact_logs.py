"""secret redaction in logs."""
import re
def redact(text):
    return re.sub(r'(sk-[A-Za-z0-9_-]+|password=\S+)','[REDACTED]',text)
