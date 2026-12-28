from pipeline.day12_audit import Audit
def test_audit(): a=Audit(); a.record('x'); assert a.events==['x']
