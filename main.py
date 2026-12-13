import glob,re
p,=glob.glob('/input/*');q=open(f'/output/{p[7:-2]}out','w')
for s in re.split('.* .*',open(p).read())[1:]:
 w=s.find('\n',1);s+='#'*w;f=1<<s.find('S');v=int(bytes(48+(c<'.')for c in s)[::-1],2)|f;d=0
 while f>>s.find('E')&1<1<f:
  f=(f+f|f>>1|f<<w|f>>w)&~v;v|=f;d+=1
 print(d|-(f<1),file=q)