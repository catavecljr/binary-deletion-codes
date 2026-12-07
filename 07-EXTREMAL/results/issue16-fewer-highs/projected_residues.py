"""Take the strongest additive residue bound over every reuse of each high letter."""
from functools import lru_cache
from itertools import product

def w(x):
    r=x%12
    return min(r,2*(12-r))

@lru_cache(None)
def column_options(c,mod):
    a,b=(4,5) if mod==4 else (8,26)
    out={}
    for mask in range(16):
        faces=[j for j in range(4) if mask>>j&1]
        gain=sum(sum(c)-c[j]-8 for j in faces)
        rho=tuple((1-len(faces)+int(i in faces))*x%mod for i,x in enumerate(c))
        cost=a*len(faces)-b*gain
        out[rho]=min(out.get(rho,cost),cost)
    return tuple(out.items())

def allowance(high,s,delta,mod):
    a,b=(4,5) if mod==4 else (8,26)
    return a*(-3-len(high)-s)+b*(4+sum(sum(c)-8 for c in high)-delta)

def price_states(high,conditions,mod):
    ceiling=12 if mod==4 else 32
    largest=max(ceiling-allowance(high,s,d,mod) for s,d in conditions)
    options=[column_options(c,mod) for c in high]
    future=sum(min(v for _,v in group) for group in options)
    states={(0,0,0,0):0}
    for group in options:
        future-=min(v for _,v in group)
        next_states={}
        for r,spent in states.items():
            for x,cost in group:
                val=spent+cost
                if val+future>=largest:continue
                key=tuple((i+j)%mod for i,j in zip(r,x))
                if val<next_states.get(key,10**8):next_states[key]=val
        states=next_states
    return tuple(states.items())

def permitted(sparse_rows,base,states,mod):
    for r,cost in states:
        if mod==4:
            demand=sum((x+y-65)%4 for x,y in zip(sparse_rows,r))
        else:
            demand=sum(w(65-x-y) for x,y in zip(sparse_rows,r))
        if demand>base+cost:return False
    return True

SATURATED_8={(16,32,32),(19,29,32),(17,31,32),(20,28,32),(20,29,31),(18,30,32),(20,30,30),(23,28,29)}

@lru_cache(maxsize=80000)
def allowed_face(e,ordered_lengths):
    a=ordered_lengths
    ell=16+8*e-sum(a)
    if ell<max(0,7-e):return False
    if sum((-x)%4 for x in a)>4*(e-7)+5*ell:return False
    if sum(w(x-4) for x in a)>8*(e-7)+26*ell:return False
    if ell==0:
        if e==7:return a==(16,28,28)
        if e==8:return a in SATURATED_8
    return True
