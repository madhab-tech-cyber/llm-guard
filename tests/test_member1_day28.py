from pipeline.day28_redact_logs import redact
def test_redact(): assert 'sk-abc' not in redact('key sk-abc123')
