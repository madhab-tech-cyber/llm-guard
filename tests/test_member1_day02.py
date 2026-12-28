from pipeline.day02_config import Config
def test_config(): assert Config().validate().fail_closed is True
