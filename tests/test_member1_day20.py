from pipeline.day20_cli import main
def test_cli(capsys): assert main(['hi'])==0 and 'Echo: hi' in capsys.readouterr().out
