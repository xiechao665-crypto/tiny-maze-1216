import os
f=os.listdir('/input')[0];L=open('/input/'+f).read().splitlines();i=1;o=[]
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());s='#'+'#'.join(L[i+1:i+1+R])+'#';i+=R+1;C+=1
 a,b=s.find('S'),s.find('E');d={a:0};q=[a]
 for x in q:
  if x==b:break
  for y in x-1,x+1,x-C,x+C:
   if 0<=y<len(s) and s[y]!='#' and y not in d:d[y]=d[x]+1;q.append(y)
 o.append(str(d.get(b,-1)))
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
