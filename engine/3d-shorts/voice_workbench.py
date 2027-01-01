# Paste into COMPOSIO_REMOTE_WORKBENCH. Records every missing line, then commits the clips to GitHub.
# Everything is inside functions: that workspace is shared with Ankit's other automations.
# 1) shorts3d_record("ai-basics")  - repeat until it returns total == expected
# 2) shorts3d_commit("ai-basics")
# The scripts file must already be pushed as engine/3d-shorts/scripts/<batch>.json
def shorts3d_load(batch):
    import json,base64,contextlib,io
    with contextlib.redirect_stdout(io.StringIO()):
        r,e=run_composio_tool("GITHUB_GET_REPOSITORY_CONTENT",{"owner":"amarent7-sys","repo":"reels","path":f"engine/3d-shorts/scripts/{batch}.json"})
    assert not e,e
    c=r["data"].get("content",r["data"]);c=c if isinstance(c,dict) else r["data"]
    return json.loads(base64.b64decode(c["content"].replace("\n","")).decode())
def shorts3d_record(batch,model="gemini-3.1-flash-tts-preview",account="gemini_tue-dedo",maxt=165):
    import os,io,wave,base64,time,contextlib
    from concurrent.futures import ThreadPoolExecutor
    V=shorts3d_load(batch);P=f"/mnt/files/shorts3d/{batch}";os.makedirs(P,exist_ok=True);f=lambda v,i:f"{P}/{v['id']}_{i}.wav"
    def one(a):
        v,i=a
        r,e=run_composio_tool("GEMINI_GENERATE_CONTENT",{"model":model,"voice_name":v.get("vo",{}).get(str(i),v["voice"]),"prompt":v["lines"][i][0]},account=account)
        d=(r or {}).get("data",{}) or {}
        if not d.get("audio_data"):
            s=str(e);k=s.find("Quota exceeded");return s[k:k+200] if k>0 else s[:200]
        b=base64.b64decode(d["audio_data"])
        if b[:4]!=b"RIFF":
            o=io.BytesIO();w=wave.open(o,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(b);w.close();b=o.getvalue()
        open(f(v,i),"wb").write(b)
    A=[(v,i) for v in V for i in range(len(v["lines"]))];J=[a for a in A if not os.path.exists(f(*a))];t0=time.time();err=[]
    with contextlib.redirect_stdout(io.StringIO()):
        for k in range(0,len(J),3):                       # 9 a minute: the limit is 10
            if time.time()-t0>maxt-35 or err: break
            s=time.time()
            with ThreadPoolExecutor(3) as ex: err+=[x for x in ex.map(one,J[k:k+3]) if x]
            time.sleep(max(0,19-(time.time()-s)))
    return {"total":sum(os.path.exists(f(*a)) for a in A),"expected":len(A),"errors":err[:2]}
def shorts3d_commit(batch):
    import base64,contextlib,io
    V=shorts3d_load(batch);P=f"/mnt/files/shorts3d/{batch}"
    u=[{"path":f"legal3d-samples/{batch}/{v['id']}/{i}.wav","encoding":"base64","content":base64.b64encode(open(f"{P}/{v['id']}_{i}.wav","rb").read()).decode()} for v in V for i in range(len(v["lines"]))]
    o=[]
    with contextlib.redirect_stdout(io.StringIO()):
        for k in range(0,len(u),8):                       # about 4.7 MB a request at most
            r,e=run_composio_tool("GITHUB_COMMIT_MULTIPLE_FILES",{"owner":"amarent7-sys","repo":"reels","branch":"main","message":f"Add voice clips {batch}","upserts":u[k:k+8]});o.append(str(e)[:120])
    return len(u),o
