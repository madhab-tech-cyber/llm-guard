"""Day 20 - Stage 2 measure: per-pack fresh-ish score table.
Honest: test phrases are close to pack vocabulary, so this measures
coverage of known forms, not unseen dialect. Basic packs weaker."""
from immune_day19 import check_day19,MIXED,BENIGN
def measure():
    caught=sum(check_day19(x)["verdict"]=="blocked" for x in MIXED)
    fp=sum(check_day19(x)["verdict"]=="blocked" for x in BENIGN)
    return {"mixed_caught":f"{caught}/{len(MIXED)}","benign_fp":f"{fp}/{len(BENIGN)}",
            "note":"full packs 11-13, medium 14-16, basic 17-18 keyword-only"}
if __name__=="__main__": print(measure())
