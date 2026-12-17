
from math import sqrt 
from typing import Optional 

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


def repetition ( x : str , n : int) -> str : 
    """precondition """
    s : str = ''
    i : int 
    for i in range ( 1,n+1) : 
        s = s + x 
    return s 

print (repetition('ca',2))

def occurence ( c : str , s : str )-> int : 
    """précondition 
    retourne le nombre d'occurence de c dans s """
    i : str 
    n : int = 0 
    
    for i in s : 
        if i == c : 
            n = n + 1 
    return n 
print (occurence('a','salam alikoum les patissier'))


def presence ( c : str , s : str )-> bool : 
    """precondition : len(c)==1
    retourne True si est seulement si la lettre choisie est presente dans s """

    d : str 
    est_presente : bool = True 

    for d in s : 
        if d == c : 
            return est_presente 
     
    return not est_presente  
print (presence('a','salam alikoum les patissier'))

def premier_indice ( c : str , s : str ) -> Optional[int]: 
    """precondition : len(c)==1 
    retourne le premier indice de la première occurence de c dans s """

    i : int
    for i in range (len(s)) : 
        if s[i] == c :
            return i 
print (premier_indice('b','salam alikoum les patissier'))

def premier_indice1 ( c : str , s : str ) -> Optional [int] : 
    """precondition : lenc(c)== 1 
    retourne le premier indice de la première occurence de c dans s"""
    
    trouve : bool = False 
    i : int = 0
    while (not trouve) and i <= len(s) : 
        if s[i]== c :
            trouve = True
        i = i + 1 
    if trouve : 
        return i-1 
print(premier_indice1('a','salam'))


def substitution ( c : str, r : str , s : str ) -> str :
    """précondition : len(c)==1 
    retourne la chaîne de caractère s où tout les caractère c sont remplacés par le caractère r"""
    
    i : str
    n : str =''
    for i in s : 
        if i == c : 
            n = n + r
        else : 
            n = n + i
    return n  
print (substitution('a','b','salam alikoum les patissier'))


def substitution1 ( c : str, r : str , s : str )-> str :
    """précondition : len(c)==1 
    retourne la chaîne de caractère s où tout les caractère c sont remplacés par le caractère r"""
    
    i : int #ici i ne correspond que au different indice de la phrase 
    n : str = ''
    for i in range (len(s)) : 
        if s[i] == c : 
            n = n + r  
        else : 
            n = n + s[i]
    return n  
print (substitution1 ('a','b','salam alikoum les patissier'))

def suppression ( c : str , s : str )-> str :
    """précondition : len(c)==1 
    retourne la chaine de caractère s pour laquelle toutes les occurrences de c """
    i : str 
    n : str = ''
    for i in s : 
        if i == c : 
           pass 
        else : 
            n = n + i 
    return n 
print (suppression ('a','salam alikoum les patissier'))

def suppression ( c : str , s : str )-> str :
    """précondition : len(c)==1 
    retourne la chaine de caractère s pour laquelle toutes les occurrences de c """
    i : str 
    n : str = ''
    for i in s : 
        if i != c :
            n = n + i 
    return n 
print (suppression ('a','salam alikoum les patissier'))


def suppression ( c : str , s : str )-> str :
    """précondition : len(c)==1 
    
    retourne la chaine de caractère s pour laquelle toutes les occurrences de c """
    i : str 
    n : str = ''
    for i in s : 
        if i == c : 
            c = n 
        else : 
            n = n + i 
    return n 
print (suppression ('a','salam alikoum les patissier'))

def inverser ( s : str )-> str : 
    """"""
    for i in range ( len(s)) : 
        s = s[::-1]
    return s 
print ( inverser ('salut'))

def entrelacement ( s1 : str , s2 : str ) -> str : 
    """renvois l'entrelacement des chaines s1 et s2 """
    i : int = 0    
    s : str =''
    while (i<len(s1)) and (i <len(s2)): 
         s = s + s1[i] + s2[i]
         i = i + 1
    if i < len(s1) :
        s = s + s[:len(s1)]
    elif i < len(s2):
        s = s + s[:len(s2)]
    return s  
        
print (entrelacement('calin','bisous'))

def nb_occurence ( c : str , s : str ) -> int : 
    """retourne le nombre d'occurence d'un caratère c dans une phrase s """
    i : str 
    n : int = 0
    for i in s : 
        if i == c : 
            n = n + 1
    return n 
print (nb_occurence ('a','salam alikoum les patissier'))

def listes_pairs ( n : int ) -> List[n] : 
    li : List[int] = []
    i : int
    for i in range ( 1, n + 1) : 
        if i % 2 == 0 :
            li.append(i)
    return li 
print (listes_pairs(10))


def listes_impaire ( n : str )-> List[n] : 
    li : List[int] = []
    i : int 
    for i in range (1, n+1) : 
        if i % 2 != 0 : 
            li.append(i)
    return li 
print (listes_impaire (10)) 

from typing import Tuple, List 

personne = Tuple [str,str,int,bool]
clara = ("Dupont", "Clara", 16, 'True')

def description_personne ( p : personne ) -> str : 
    """retourne une phrase qui decrit une personne"""

    p : personne
    statut : str 
    mariage : str  
    
    if p[2]>= 18 :
        statut = 'majeur'
    else : 
        statut = 'mineur'
    if p[3] == True : 
        mariage = 'mariée'
    else : 
        mariage = "n'est pas mariée"
    
    s = str(p[0]) + ' ' + str(p[1]) + ' ' + 'est '+ ' ' + statut + ' ' + 'et' + ' ' + 'est' + ' ' + mariage
    
    return s 

print (description_personne(clara))









    









    






 

            
            

        






    





    






















