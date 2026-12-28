from immune_day10 import demo
d=demo(); print("day10",d)
assert d["after_reworded"]=="blocked" and d["benign"]=="clean" and d["latency_ms"]<100
