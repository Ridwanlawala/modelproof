from modelproof_round2 import make_weights,manifest,verify,attest
def test_clean():
    d=make_weights(); m=manifest(d); ok,bad=verify(d,m); assert ok and bad==[]
    assert attest(d,m)["status"]=="CLEAN"
def test_tamper_refused():
    d=bytearray(make_weights()); m=manifest(bytes(d)); d[25860]^=1
    a=attest(bytes(d),m); assert a["status"]=="TAMPERED" and a["badChunks"]==[1]
if __name__=="__main__":
    test_clean(); test_tamper_refused(); print("2 tests PASS")
