from pipeline.day26_config_file import load_config
def test_cfg(): assert load_config('{"timeout_s":2}').timeout_s==2
