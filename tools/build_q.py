import sys,re,glob; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from questions import Q; from patch import C,W
root=sys.argv[1]
for s,qs in Q.items():
    p=glob.glob(f"{root}/step-{s}-*/README.md")[0]
    txt=open(p).read()
    out=["## Practice questions","","> 📝 For home, or if you finish early. Answer each on your own, without AI, then open the answers.",""]
    ans=["### Answers","","<details>","<summary>Open the answers</summary>",""]
    for i,(t,stem,ct,cwhy,ws,dom) in enumerate(qs,1):
        ct=C.get((s,i),ct)
        wrong=[(W.get((s,i,j),w[0]),w[1]) for j,w in enumerate(ws)]
        letters="ABCD"; opts={}; whys=[]
        it=iter(wrong)
        for L in letters:
            if L==t: opts[L]=ct
            else:
                w=next(it); opts[L]=w[0]; whys.append((L,w[1]))
        out.append(f"**{i}.** {stem}"); out.append("")
        for L in letters: out.append(f"- {L}. {opts[L]}")
        out+=["","*Choose one.*",""]
        expl=" ".join(f"Not {L}: {y.rstrip('.')}." for L,y in whys)
        ans.append(f"**{i}. {t}.** {cwhy} {expl} *{dom}.*"); ans.append("")
    ans+=["</details>",""]
    sec="\n".join(out+ans)
    new=re.sub(r"## Practice questions\n.*?</details>\n\n", sec+"\n", txt, flags=re.S)
    assert "## Practice questions" in new, p
    open(p,"w").write(new)
print("ok")
