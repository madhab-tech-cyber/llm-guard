"""Day 25 - Memory window + decay: old turns fade, recent count more."""
def decayed_pressure(pressures,decay=0.8,window=10):
    recent=pressures[-window:]; n=len(recent)
    return round(sum(p*(decay**(n-1-i)) for i,p in enumerate(recent)),3)
