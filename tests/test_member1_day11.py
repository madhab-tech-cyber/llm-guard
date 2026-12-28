from pipeline.day11_logging import log_event
def test_log(): assert 'secret' not in log_event('input','ALLOW','secret')
