from glob import*
f,=glob('/input/*')
t,o=open(f),open('/output/'+f[7:-2]+'out','w');next(t)
for l in t:
 R,C=map(int,l.split());g=''.join(map(next,[t]*R));f=g.find;s=1<<f('S');x=1<<f('E');v=sum((c>'#')<<i for i,c in enumerate(g));n=0
 while s*(s^x>s):v^=s;n+=1;s=(s*2|s//2|s<<-~C|s>>-~C)&v
 print(s and n or-1,file=o)