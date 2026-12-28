import json
from pipeline.day21_http_handler import handle
def test_http():
    code,body=handle(json.dumps({'prompt':'hi'})); assert code==200 and 'Echo: hi' in body
