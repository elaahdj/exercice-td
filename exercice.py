exercice.py

def somme_racine(n:int)->int: 
    """" precondition:n>=0""""
    i:i=1
    s:s=0
    while i<=n:
        s=sqrt(i)+i
        i=i+1
    return s 