###Projet : création de jeu de rôle RPG thème : Horreur
# le joueur fait ses propres choix et décide lui même
# il existe 6 fin différentes
# point important à noter : les fonctions definies comme  typages "None" sont des fonctions qui ne renvoient pas de réponse 
# J'ai essayer de mettre des listes afin de varier le code et de ne pas mettre que de l'affichage
# Chaque fonctions sert à quelque chose
#

# Enjoy



print ( "                       ================================")
print ( "                              Do Not Disturb...        ")
print ( "                       ================================")

print()
print()


print ( "                       Bienvenue dans Do Not disturb..")
print ()
print()

prenom = input ("  les registres de notre hôtel doivent être remplis.. quel est votre nom ?")
print()
print()

sexe = input ( "  Etes-vous une femme ou un homme ?")
print()
print()
print()


def demander_sexe(sexe: str ) -> str :
    while sexe.strip().lower() not in ("une femme","un homme"):
        print ("veuillez entrez une réponse valide")
        print()
        print()
        sexe = input("Etes-vous une femme ou un homme ? ")
    return sexe.strip().lower()

sexe = demander_sexe(sexe)

print ()
print ()

# cette fonction permet d'adapter l'accueil de la personne :

def accueil( prenom : str , sexe : str ) -> str :
    """la fonction accueil va afficher en fonction du sexe un accueil différent"""
    if sexe == "une femme" :
        return "    Nous vous attendions ma chère" + prenom + "..."
    elif sexe == "un homme" :
       return "     Nous vous attendions mon chère  " + prenom + "..."

message = accueil(prenom,sexe)
print(message)


print()
print ("            Il est 00h, nous sommes en plein hiver et une nuit glaciale s'annonce")
print("                                         ...         ")
print()
print()

# Cette fonction permet au joueur de choisir le rôle qu'il souhaite et les rôles sont adaptés en fonction du sexe du joueur :

def choisir_perso (sexe : str) -> str :

    """la fonction demande au joueur de choisir un personnage selon le sexe qui a été entré"""

    rôle : str

    if sexe == "une femme" :

        roles_valides = ("1","2")

        print(""" Choisissez votre rôle :

                            1 - British Tourist

                            2 - une Femme de Chambre""")

        rôle = input ("Votre choix :  ")

    elif sexe =="un homme" :

        roles_valides = ("1","2")

        print(""" Choisissez votre rôle :


                        1 - British Tourist

                        2 - un Vallet de chambre""")

        rôle = input (" Votre choix :  ")

    while rôle.strip().lower() not in roles_valides :

        print()
        print("Veuillez choisir entre les rôles proposés")
        print()
        print()

        rôle = input ("Choisissez à nouveau votre rôle : ")

    return rôle.strip()
#Appel de la fonction pour qu'elle puisse être effectuée par la console
rôle = choisir_perso(sexe)

# Je demande au joueur de faire avancer lui même l'intrigue pour que cela soit plus immersif :

print()
print()
print(" Pour faire avancer l'intrigue, il faudra appuyer sur la touche Entrée, à vous de jouer : ")
input()

# Selon le rôle que le joueur va choisir il aura sa propre histoire :
# les deux fonctions suivantes sont dédiée au choix du rôle =  1 ( british tourist) :

def couloir_touriste( chambre : int ) -> None :
    """Décrit l'arrivée du touriste à son étage
    et renvoie la décision du joueur."""

    print("     Comment souhaitez-vous rejoindre votre chambre ?")
    print()
    print("     1 - Prendre l'ascenseur")
    print()
    print("     2 - Prendre les escaliers")
    print()

    choix = input("Votre choix :  ").strip()

    while choix not in ("1", "2"):
        choix = input("Veuillez choisir 1 ou 2 : ").strip()

    if choix == "2":
        print("Vous vous dirigez vers les escaliers.")
        input()
        print("Une pancarte indique : ESCALIERS CONDAMNÉS.")
        input()
        print("Vous êtes contraint de prendre l'ascenseur.")
        input()


    print("         Vous appuyez sur le bouton du cinquième étage.")
    input()

    print("     L'ascenseur monte lentement en émettant des grincements.")
    input()

    print("                                                 DING...")
    input()

    print("        Les portes s'ouvrent.")
    input()

    print("        Le couloir est plongé dans l'obscurité totale.")
    input()

    print("     Vous tâtonnez le long du mur à la recherche d'un interrupteur.")
    input()

    print("     Après quelques secondes, vous parvenez à allumer la lumière.")
    input()

    print("                     Les néons clignotent au-dessus de votre tête.")
    input()

    print("         Vous regardez le numéro inscrit sur votre clé :",chambre)
    input()

    print("         Votre chambre se trouve tout au bout du couloir.")
    input()

    print("         Vous ressentez soudain une étrange sensation de malaise...")
    input()

    print("    Que souhaitez-vous faire ? : ")
    print()
    print("         1 - Avancer vers votre chambre")
    print()
    print("         2 - Redescendre à la réception")
    print()
    print()

    choix = input("Votre choix :  ").strip()

    while choix not in ("1", "2"):

        choix = input("Veuillez choisir 1 ou 2 : ").strip()

    if choix == "2":

        print("         Vous décidez de retourner à la réception.")
        input()

        print("         Vous vous retournez vers l'ascenseur.")
        input()
        print()

        print("             Les portes se sont refermées...")
        input()
        print()

        print("             Vous appuyez plusieurs fois sur le bouton.")
        input()
        print()

        print("                                 Aucune réaction.")
        input()
        print()

        print("Vous : Sérieusement ?! Comme par hasard...")
        input()
        print()

        print("Vous n'avez plus d'autre choix que d'avancer.")
        input()

    print("Vous avancez lentement dans le couloir.")
    input()

    print("Vous arrivez devant la chambre", chambre)
    input()

# le choix de l'objet pour le role : 1 , va décider de la fin possible :

def choisir_objet_touriste() -> str:

    """Propose les objets présents dans les poches
    du touriste et renvoie l'objet choisi."""

    print("     Vous remarquez que la porte de votre chambre est entrouverte...")
    input()
    print()

    print("     Vous êtes pourtant censé être le seul à posséder la clé.")
    input()
    print()

    print("     Par précaution, vous fouillez dans vos poches et vous prenez : ")
    input()
    print ()

    poche = ["Clés", "Canif", "Briquet"]

    print("  1 -", poche[0])
    print()
    print("  2 -", poche[1])
    print()
    print(   "3 -", poche[2])
    print()

    choix = input("Votre choix : ").strip()
    print()

    while choix not in ("1", "2", "3"):
        choix = input("Veuillez choisir un objet valide : ").strip()

    objet_choisi = poche[int(choix) - 1]

    print("Vous prenez :", objet_choisi)
    input()

    print("Vous poussez lentement la porte de votre chambre...")
    print()
    input()

    return objet_choisi

#fin possible :
def fin_touriste(objet: str) -> None:
    """Détermine la fin du touriste selon l'objet choisi."""

    print("        La porte se referme brusquement derrière vous.")
    print()
    input()

    print(".       Vous apercevez une silhouette dans l'obscurité.")
    input()

    if objet == "Clés":
        print()
        print("  les clés reussiront-elles a blesser ou bien a tuer quelqu'un ? ")
        input()

        print("   La silhouette se rapproche de vous...")
        input()

        print("    Il est déjà trop tard.")
        print()
        print()
        input()
        print("             GAME OVER - VOUS ÊTES MORT")

    elif objet == "Briquet":

        print("         Vous allumez votre briquet.")
        input()

        print("     Un visage terrifiant apparaît juste devant vous.")
        input()

        print("         La flamme s'éteint brusquement.")
        input()

        print("                             Vous poussez un dernier cri...")
        input()
        print()
        print()
        print("                GAME OVER - VOUS ÊTES MORT")

    elif objet == "Canif":

        print("       La silhouette se précipite vers vous.")
        input()

        print("         Pris de panique, vous sortez votre canif.")
        input()

        print("     Vous parvenez à blesser votre agresseur et à vous dégager.")
        input()

        print("     Vous ouvrez la porte et courez dans le couloir.")
        input()

        print("     Vous apercevez une sortie de secours.")
        input()

        print("         Vous quittez l'hôtel sans jamais vous retourner.")
        input()

        print("     Au loin, l'hôtel disparaît dans le brouillard...")
        input()

        print()
        print("         ================================")
        print("                 VOUS AVEZ SURVÉCU")
        print("                  GOOD ENDING")
        print("         ================================")


#Les deux fonctions suivantes sont dédidé aux choix du rôle = 2 (vallet de chambre ou femme de chambre)


#Le joueur va devoir choisir :

def visiter_chambres() -> None:

    """ retourne les chambre parcourus par le joueur les chambres à nettoyer et décrit
    les événements rencontrés dans chacune"""

    chambres = [565, 566, 567]

    for chambre in chambres:

        print("Vous arrivez devant la chambre", chambre)
        input()

        if chambre != 567:
            print("     Voulez-vous essayer d'ouvrir la porte ?")
            print()
            print("     1 - Oui")
            print()
            print("     2 - Non")

            choix = input("Votre choix : ").strip()

            while choix not in ("1", "2"):
                choix = input("Veuillez choisir 1 ou 2 : ").strip()

            if choix == "2":
                print("Vous passez à la chambre suivante.")
                input()

        if chambre == 565:
                print("         Vous passez votre badge devant le lecteur.")
                input()
                print()
                print("         La porte refuse de s'ouvrir...")
                print()
                print("                 Vous décidez de passer à la suivante.")
                input()

        elif chambre == 566:
                print("         Votre badge ne fonctionne toujours pas.")
                input()
                print()

                print("         Pourtant, vous entendez de l'eau couler à l'intérieur...")
                input()
                print()

                print("         Vous commencez à trouver cela inquiétant.")
                input()

        elif chambre == 567:
                print ()

                print("         Vous remarquez que la porte est entrouverte...")
                input()

                print("         Un étrange silence règne dans la chambre.")
                input()
                print("                Votre curiosité l'emporte...")
                input()
                print("                     Vous vous apprêter à d'entrer dans la chambre 567...")
                input()

#Le joueur va devoir choisir un objet s'il a choisit comme rôle :  2 :

def choisir_objet() -> str:

    chariot = ["Lampe torche", "Trousseau de clés", "Talkie-walkie"]
    print()
    print("Avant d'entrer, vous prenez un objet dans votre chariot.")

    for i in range(len(chariot)):
        print(i + 1, "-", chariot[i])
    print()
    choix = input(" Votre choix : ").strip()
    print()

    while choix not in ("1", "2", "3"):
        print()
        choix = input("Veuillez choisir un objet valide : ").strip()

    objet_choisi = chariot[int(choix) - 1]
    print()
    print("Vous prenez :", objet_choisi)
    input()

    return objet_choisi


#déroulé du jeu en fonction du personnage choisit :

def narration_perso ( rôle : str,prenom : str  ) -> None :

    if rôle == "1" :
        print ("       Vous êtes perdu en pleine forêt et vous cherchez un endroit où vous recueuillir pour passer la nuit...")
        input()

        print()

        print ("             Vous sortez votre téléphone et votre GPS vous indique un Ibis hotel     ")
        input()

        print()

        print ("        Vous décidez de vous y rendre car votre téléphone n'a presque plus de batterie")
        input()

        print()

        print ("                Lorsque vous arrivez, une dame à la réception vous reçoit  ")

        registre = []
        print()
        print()
        print("         La vieille dame ouvre un registre poussiéreux.")
        input()

        registre.append(prenom)

        print(" Réceptionniste : Quel âge avez-vous, " + prenom + " ?")
        input()

        print(" Vous : how do you know my name ?!")
        input()

        print("                 La vieille dame sourit sans vous répondre.")
        input()

        print(" Réceptionniste : your age please")
        print()

        age = input("quel est votre âge ?   ")

        registre.append(age)

        registre.append(567)

        print("                 Elle termine de remplir le registre.")
        input()

        print("Vous : how much is it for one night ?")
        input()

        print("Réceptionniste : Votre vie.")
        input()

        print("Vous :  scuse me ?!  what do you mean when you say my life ?!")
        input()

        print("                 La vieille dame se met à sourire.")
        input()

        print("Réceptionniste : 80 euros. Breakfast is included.")
        input()

        registre.append(80)

        print("                 Elle vous tend la clé de la chambre 567.")
        input()

        print("Réceptionniste : Enjoy your night... if you can.")
        input()

        couloir_touriste(567)
        objet = choisir_objet_touriste()
        fin_touriste(objet)


    elif rôle == "2" :

        print ("         C'est votre première nuit aujourd'hui en tant qu'employé dans cet hôtel.")

        print()

        print ( " Vous vous ennuyez , il n'y a rien à faire et aucun client à l'horizon")
        input()

        print("       Vous levez le regard de votre télephone et vous regardez par la fenêtre ")
        input()
        print ()
        print("                         il fait sombre..")
        print()

        print("        Vous pensez alors voir une silhouette par la fenêtre")
        input()

        print( "            Vous vous rapprocher de la fenêtre...")

        print()
        input()

        print("                                    Rien...                 ")
        input()

        print("         C'est peut - être votre imagination qui vous joue des tours")
        input()

        print()
        print("     driiing ")
        print()

        print("         Le téléphone de la réception se met à sonner                   ")
        input()

        print("                                     Vous décrochez le téléphone...")
        input()

        print("Vous : Allô ? Bonsoir, réception de l'hôtel.")
        input()

        print("Patron : Ah, vous êtes encore là" + prenom + "Parfait.")
        input()

        print("Vous : Oui monsieur, vous avez besoin de quelque chose ?")
        input()

        print("Patron : J'aimerais que vous prépariez les chambres 567, 566 et 565.")
        input()

        print("Vous : À cette heure-ci ? Nous attendons des clients ?")
        input()

        print("Patron : Contentez-vous de faire ce que je vous demande.")
        input()

        print("         Vous récupérez votre badge et votre chariot, puis vous vous dirigez vers le cinquième étage.")

        visiter_chambres()

        objet = choisir_objet()

narration_perso(rôle,prenom)

