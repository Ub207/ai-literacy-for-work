import re,glob,collections,sys
tot=collections.Counter(); longest=0; shortest=0; n=0
for p in sorted(glob.glob(sys.argv[1]+'/step-*/README.md')):
    s=open(p).read()
    if '## Practice questions' not in s: continue
    sec=s.split('## Practice questions')[1]
    qs,ans=sec.split('### Answers')
    blocks=re.split(r'\n\*\*(\d+)\.\*\* ',qs)[1:]
    keys=dict(re.findall(r'\*\*(\d+)\. ([A-D])\.\*\*',ans))
    row=[]
    for i in range(0,len(blocks),2):
        q=blocks[i]; body=blocks[i+1]
        opts=dict(re.findall(r'^- ([A-D])\. (.+)$',body,re.M))
        k=keys[q]; L={x:len(y) for x,y in opts.items()}
        isl= L[k]==max(L.values()); iss=L[k]==min(L.values())
        longest+=isl; shortest+=iss; n+=1; tot[k]+=1
        row.append(f"{q}{k}{'L' if isl else ''}{'S' if iss else ''}")
    print(p.split('/')[-2], ' '.join(row))
print(dict(tot), 'longest',longest,'/',n,'shortest',shortest)
