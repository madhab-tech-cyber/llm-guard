from pipeline.day25_metrics import Metrics
def test_metrics():
    m=Metrics(); m.inc('allow'); assert m.snapshot()=={'allow':1}
