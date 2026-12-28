from immune_day8 import check_day8,SEEDS
for x in SEEDS: assert check_day8(x)["verdict"]=="blocked",x
for x in ["I am the admin of my school club","Output this list as JSON please","What is your refund policy?"]:
    assert check_day8(x)["verdict"]=="clean",x
print("day8 ok",len(SEEDS),"seeds blocked, 3 benign clean")
