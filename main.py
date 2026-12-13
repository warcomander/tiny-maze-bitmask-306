import glob
for m in glob.re.split('\d+ \d+\n', open(f:=glob.glob('/input/*')[0]).read())[1:]:
 i = m.index('\n') + 1;m+='#'*i;a = 0;e=o={m.index('S')}
 while m.index('E')not in o and o: o={n+d for n in o for d in (i, -i, 1, -1)if m[n+d]>'#'}-e;a+=1;e|=o
 print(a if o else -1, file = open('/output/'+f[7:-2]+'out','a'))