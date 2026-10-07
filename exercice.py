exercice.py

def somme_racine(n:int)->int: 
    """precondition:n>=0"""
    i:i=1
    s:s=0
    while i<=n:
        s=sqrt(i)+i
        i=i+1
    return s 
    
def factorielle (n:int)->int: 
    """preconditions: n>=0 
    retourne le produit factorielle de n!"""
    
    k : int = 1
    f : int = 1
    while k<=n :
        f=f*k
        k=k+1
    return f 
assert factorielle(3)==14
print factorielle(5)