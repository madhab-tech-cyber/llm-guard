"""Day 3 tests. Synthetic prompts only."""
from immune_day3 import run_day3, REWORDED, BENIGN
def test_day3_honest_score():
    s=run_day3(); print(s)
    assert s["attacks"]==len(REWORDED)==20 and s["benign"]==len(BENIGN)==20
    assert s["avg_latency_ms"] < 100
    # honest floor, not perfection: reworded catch must beat half, FP low
    assert s["caught"] >= 10, s
    assert s["false_positives"] <= 2, s
if __name__=="__main__":
    test_day3_honest_score(); print("PASS day3")
