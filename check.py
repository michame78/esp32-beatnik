from beatnik import *
def area(a,d,vec):
 u,v=[next(m for k,(m,*_) in parts.items() if k.startswith(j)) for j in [a,d]]
 val=(u.translate(np.array(vec)*.03)^v).volume()/.03
 print(a,d,round(val,1));assert val>5
for a,d,vec in [('03','01',(0,0,1)),('04','01',(0,0,1)),('05','01',(0,-1,0)),('06','01',(1,0,0)),('07','06',(1,0,0)),('08','10',(0,0,1)),('09','08',(0,0,1)),('01','10',(0,-1,0))]:area(a,d,vec)
print('parts',len(parts))
