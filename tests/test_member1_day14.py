from pipeline.day14_retry import retry
def test_retry():
    n=[0]
    def f():
        n[0]+=1
        if n[0]<3: raise RuntimeError()
        return 'ok'
    assert retry(f)=='ok'
