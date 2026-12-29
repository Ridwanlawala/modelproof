#!/usr/bin/env python3
"""ModelProof Round 2 demo - fresh stdlib-only implementation.
Verify weights against a signed-style manifest (hash+Merkle), refuse tampered, attest inference.
No network, no dependencies. Arweave proof is the real Round 1 tx in README, not simulated here.
"""
import hashlib, json, struct, random, sys
CHUNK=16384
def sha(b): return hashlib.sha256(b).hexdigest()
def merkle(chunks):
    level=[bytes.fromhex(c) for c in chunks]
    if not level: return sha(b"")
    while len(level)>1:
        if len(level)%2: level.append(level[-1])
        level=[hashlib.sha256(level[i]+level[i+1]).digest() for i in range(0,len(level),2)]
    return level[0].hex()
def make_weights():
    r=random.Random(42); vals=[r.uniform(-1,1) for _ in range(256*48+48*10)]
    return struct.pack(f"<{len(vals)}f",*vals)
def manifest(data):
    chunks=[sha(data[i:i+CHUNK]) for i in range(0,len(data),CHUNK)]
    return {"schema":"modelproof/manifest@1","model":"tiny-mlp-round2","size":len(data),
            "sha256":sha(data),"chunks":chunks,"merkleRoot":merkle(chunks),
            "arweaveProofTx":"8Fw3X6381ocPzuyaGtPsOhcSrGbHWudVLo5TfD82orc"}
def verify(data,m):
    chunks=[sha(data[i:i+CHUNK]) for i in range(0,len(data),CHUNK)]
    bad=[i for i,(a,b) in enumerate(zip(chunks,m["chunks"])) if a!=b]
    ok=(len(data)==m["size"] and sha(data)==m["sha256"] and merkle(chunks)==m["merkleRoot"] and not bad)
    return ok,bad
def attest(data,m):
    ok,bad=verify(data,m)
    if not ok: return {"verified":False,"status":"TAMPERED","badChunks":bad,"inference":"REFUSED"}
    inp=bytes([7]*256); out=hashlib.sha256(data[:1024]+inp).digest()
    return {"verified":True,"status":"CLEAN","merkleRoot":m["merkleRoot"],
            "inputHash":sha(inp),"outputHash":out.hex(),"predictedClass":out[0]%10,
            "arweaveProofTx":m["arweaveProofTx"]}
if __name__=="__main__":
    data=make_weights(); m=manifest(data)
    clean=attest(data,m)
    tampered=bytearray(data); tampered[25860]^=0xFF
    bad=attest(bytes(tampered),m)
    print(json.dumps({"manifest":m,"clean":clean,"tampered":bad},indent=2))
    assert clean["verified"] and clean["status"]=="CLEAN"
    assert not bad["verified"] and bad["inference"]=="REFUSED" and bad["badChunks"]==[1]
    print("PASS clean=CLEAN tampered=REFUSED chunk1")
