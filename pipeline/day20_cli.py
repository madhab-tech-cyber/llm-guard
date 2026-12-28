"""CLI entry."""
import sys
from pipeline.day01_contracts import Request
from pipeline.day08_orchestrator import Pipeline
def main(argv=None):
    prompt=' '.join(argv if argv is not None else sys.argv[1:]) or 'hello'
    r=Pipeline().run(Request(prompt)); print(r.verdict,r.text); return 0
if __name__=='__main__': raise SystemExit(main())
