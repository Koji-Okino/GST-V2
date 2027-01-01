"""Homogeneous integer evaluation of (y+2)! B^(y+3) S(M/B)."""
def reduced(j,x,M,B=1):
    assert B>0 and M>j*B
    y=j-x;prev,current=0,1;keep=[]
    for ell in range(y+2):
        if ell>=y:keep.append(current)
        prev,current=current,(4*M+B*(4-3*x-4*ell))*current+ell*B*(6*M+B*(9-3*x-3*ell))*prev
    keep.append(current);u,v,w=keep
    return x*(x-1)*((M+B)*w+3*(y+2)*B*(M+B*(x-1))*v+9*(x-2)*(y+2)*(y+1)*B**3*u)-4*(y+2)*(y+1)*(M+B)*(M+B*(3-x))*(M+B*(2-x))*u
def sign(v):return (v>0)-(v<0)
