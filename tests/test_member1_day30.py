from pipeline.day30_final_demo import demo
def test_final():
    a,b=demo(); assert a.verdict=='ALLOW' and b.verdict=='BLOCK'
