import json,os,re
W=lambda s:re.findall(r"\w+",s)
N=lambda s:[x for x in W(s)if x[0].isupper()and x!="I"]
M="yay hug nap calm vent hype visit game".split()
I,O=os.environ["MAKEFUN_INPUT_DIR"],os.environ["MAKEFUN_OUTPUT_DIR"]
for f in os.listdir(I):
 c=json.load(open(I+"/"+f,"rb"));n,d,y,g=c.values()
 m=set(W(g.lower()));r=[]
 for l in y:
  if l[0]=="u"and{x.lower()for x in W(l[6:])if len(x)>2}&m:r+=N(l)
 p=f"{n}, {M['hstaaelb'.find(d[0])+(d[2]=='g')]}! "+" ".join(sorted(r))
 h=[x[11:]for x in y if x[0]=="c"]
 if h and W(p.lower())==W(h[-1].lower()):p+=" x"
 e=[];t=""
 for x in sorted(N(g)):
  if len(t+x)>100:e.append(t[:-1]);t=""
  t+=x+" "
 if t:e.append(t[:-1])
 open(O+"/"+f[:-2]+"out","w").write(json.dumps(dict(reply=p,remember=e)))
