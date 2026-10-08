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
#question : invariant de boucle 

def multiple (n: int ,m :int)->int:
    """préconditons : n>=0  et m>=0 
    retourne le multiple de n*m"""
    a=n
    b=0
    c=0
    while a>0:#boucle extérieur 
        while a>0: #boucle intérieur
            a = a-1
            b = b+1
        a = b-1
        b = 0
        c = c+m
    return c 
#fin de la simulation car a=n soit la contrainte a<=n est atteinte calcul

def pgcd(a: int,b: int)->int :
    """Préconditions : b > 0 et a>=b 
    Retourne le plus grand commun diviseur de a et b"""
    q : int = a
    r : int = b 
    temp : int = 0 #variable temporaire gardé sans être écrasée
    while r != 0 : 
    	temp = q % r #modulo = ce qui reste après la divsion
        q = r
        r = temp
    return q 
# tant que r est strictement diff de 0 alors temp = le reste de ( quotient diviser par le reste) le quotient sera donc egale au reste et le reste à temp et le boucle recommence jusqua ce que r = 0
#pour l'invariant = une condition qui ne change pas malgrès les nombreux tour de boucles ( par ex : une données reste supéreieur a une autre ) 
#pour le variant c'est un conditions qui diminue et qui est generalement borné par 0 inférieurement + qui limites le porgramme 
def somme_cube ( n : int)->int :
    """Préconditions: n>= 0
    Retourne la somme des cubes des entiers de k>=n"""
    s : int = 0 
    k : int = 1
    while k<=n :
        while k<=n:
            s = s + k
            k = k^3
        k = k + 1
    return s 
    

