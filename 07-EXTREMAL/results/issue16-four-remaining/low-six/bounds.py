"""Verified numerical bounds on a single letter and a three-row face."""


CAPACITY=(0,4,7,10,12,14,15,16)


def rank(p):
    a,b,c=sorted(p)
    if not a:return 0
    return a*b if a+b+c>8 else max(b+2*a-2,(a*b*c+3)//4)


def projections(v):
    return tuple(tuple(x for j,x in enumerate(v) if j!=i) for i in range(4))


def price(v):
    return sum(rank(p) for p in projections(v))-4*(sum(v)-8)


def face_minimum(e,projected):
    # The positive-part layer capacity on the face also contains the known
    # four-support letters and at least max(0,16-loss-j*e) from its private letters.
    lower=max(16-CAPACITY[min(7,e)],(sum(map(rank,projected))+3)//4)
    for j in range(5):
        fixed_charge=sum(max(0,sum(p)-8-j) for p in projected)
        cap=(4-j)**2
        if fixed_charge>cap:return 100
        lower=max(lower,16-j*e+fixed_charge-cap)
    # Any k further projected letters may be adjoined to the private face.
    gains=sorted((sum(p)-8 for p in projected),reverse=True)
    total=0
    for k,g in enumerate(gains,1):
        total+=g
        lower=max(lower,16+total-CAPACITY[min(7,e+k)])
    return lower
