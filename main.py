p=open;from os import*
I,O=[environ.get(f'MAKEFUN_{x}PUT_DIR',f'/{x}put'.lower())for x in('IN','OUT')];f=listdir(I)[0];t=p(f'{I}/{f}','rb').read().split();o='';i=1
while i<len(t):
 r,c=map(int,t[i:i+2]);i+=2;w=c+1;g=b'#'*w+b'#'.join(t[i:i+r])+b'#'*w;i+=r;e=g.index(b'E');q={g.index(b'S')};v=set(q);d=0
 while q and e not in q:q={n for x in q for n in(x-1,x+1,x-w,x+w)if g[n]^35 and n not in v};v|=q;d+=1
 o+=f"{d if e in q else-1}\n"
makedirs(O,exist_ok=1);p(f'{O}/{f[:-2]}out','w').write(o)
