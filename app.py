"""FocusLedger: offline-first study focus ledger (stdlib)."""
import json, hashlib
def score(sessions):
    total=sum(s["minutes"] for s in sessions); done=sum(1 for s in sessions if s["done"])
    return {"total_minutes":total,"completed":done,"rate":round(done/len(sessions),2) if sessions else 0}
def chain(sessions):
    h="0"*64
    for s in sessions: h=hashlib.sha256((h+json.dumps(s,sort_keys=True)).encode()).hexdigest()
    return h
if __name__=="__main__":
    s=[{"task":"math","minutes":50,"done":True},{"task":"code","minutes":90,"done":True},{"task":"read","minutes":30,"done":False}]
    print(score(s)); print("audit",chain(s)[:16])
