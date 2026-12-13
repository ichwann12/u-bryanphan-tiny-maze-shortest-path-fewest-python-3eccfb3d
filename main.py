import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
t=open(i+'/'+f).read().split()
p=1;a=''
while t[p:]:
 r,c=map(int,t[p:p+2]);w=c+1;h='#'*w;g=h+'#'.join(t[p+2:(p:=p+r+2)])+h
 q=[g.find('S')];d={q[0]:0}
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=[y]
 a+=f"{d.get(g.find('E'),-1)}\n"
open(o+'/'+f[:-2]+'out','w').write(a)
