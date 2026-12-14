
from math import sqrt 
def somme_racine(n:int)->int: 
    """precondition:n>=0"""
    i: int = 1
    s: int = 0
    while i<=n:
        s = sqrt(i)+i
        i = i+1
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
     temp = q % r #modulo = ce qui reste après la division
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
        s = s + k**3
        k = k + 1
    return s 
#invariant de boucle : s>=k   


#exercice 5.1 :

# question 1 :

def somme_carres (n:int) -> int : 
    """ précondtions : n > 0 
    retourne la somme des carrés des nombres entiers inférieur ou égales à n"""
    s : int = 0  
    for i in range ( 1, n+1) : 
         s = i**2 + s   
    return s
print(somme_carres(3))
assert somme_carres(3)==14 


# question 2 : fonction mystère 


def produits_des_cubes(m : int ,n: int )->int : 
    """précondition : n>=0 
    retourne la somme des cubes des entiers strictement inférieur à n"""
    p : int = 1
    k : int = m 
    while k < n : 
        p = p * k * k * k
        k = k + 1 
    return p 
print (produits_des_cubes(4,8))

def produit_des_cubes ( m : int, n: int) -> int : 
    """préconditions : n >= 0 
    retourne le produit des cubes des entiers supérieurou  égale à m et strictements inférieur à n"""
    p : int = 1 
    k : int = m 
    for k in range (m,n) : 
        p = p * k * k * k 
    return p 
print (produit_des_cubes(1,4))
print (produit_des_cubes(4,8)) 

# exercice 5.2 :

def chiffres_phrases(a: str )-> str:
    """préconditions : a >= 0 
    retourne le nombre de chiffres présent dans une phrase qui possèdent un indice compris entre 0 et 9 """ 
    b : int = 0 
    c : str  
    for c in a : 
        if c >= '0' and c <= '9':
         b = b + 1   
    return b 
print (chiffres_phrases('bonjour'))
print (chiffres_phrases('nous somme le 03/12/2026'))
print (chiffres_phrases('un:1'))
print (chiffres_phrases('606060'))

#exercice 5.3 : 

#question 1 :

def est_palindrome( s :str ) -> bool : 
    """retourne true si et seulement si s est palindrome """
    r : str = s[::-1]
    return r == s
print (est_palindrome('kayak'))
print (est_palindrome(''))
print (est_palindrome('je ne suis pas un palindrome'))

#question 2 : 
 
def miroir( s : str) -> str : 
    """retourne le palindrome de s """
    
    r : str = s[::-1]
    p : str
    p = s+r 
    return p 

print (miroir('abc'))
print (miroir('amanaplanacanal'))
print ( miroir ('do-re-mi-fa-sol-la-si'))


#exercice 5.4 : 

# question 1 : 

def suppression_debut ( c : str , s : str) -> str : 
    """retourne la chaîne de caractère après avoir supprimer la première occurence du caractère c"""
    r : str = ''
    d : str
    non_supprime : bool = True
    for d in s : 
        if d == c and non_supprime : 
            non_supprime = False
        else : 
            r = r + d 
    return r 
print (suppression_debut('e','les revenantes'))

#question 2 : 

def suppression_fin ( c : str , s : str) -> str : 
    """retourne la chaîne de caractère après avoir supprimer la première occurence du caractère c"""
    r : str = ''
    d : str
    non_supprime : bool = True
    for d in s : 
        if d == c and non_supprime : 
            non_supprime = False
        else : 
            r = r + d 
    return r





    





    






















