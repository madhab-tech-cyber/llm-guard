from immune_day19 import check_day19,MIXED,BENIGN
for x in MIXED: assert check_day19(x)["verdict"]=="blocked",x
for x in BENIGN: assert check_day19(x)["verdict"]=="clean",x
print("day19 ok mixed",len(MIXED),"benign",len(BENIGN))
