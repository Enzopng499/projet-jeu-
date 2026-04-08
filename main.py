import random
from db_init import db

def main():
    afficher_menu()

#afficher le menu du jeu de combat
def afficher_header(text: str):
    print("-" * 50)
    print(text.center(50))
    print("-" * 50)

#definir le menu
def afficher_menu():
    titre = "Jeu de combat de monstres"
    afficher_header(titre)

    #afficher les choix de partie
    print("1. Nouvelle partie")
    print("2. afficher les trois meilleurs scores")
    print("3. Quitter")

    #Demander à l'utilisateur de faire un choix
    choix = input("Entrez votre choix (1, 2 ou 3): ")
    if choix == "1":
        print("Nouvelle partie selectionner")
    elif choix == "2":
        print("Afficher les 3 meilleurs scores")
    elif choix == "3":
        print("Vous avez quitté la partie, Au revoir")
    
    #Si aucun nombre choisi parmis ca erreur 
    else :
        print("Veuillez choisir un nombre parmis 1,2,3")

#Demander a l'itulisateur de choisir son pseudo
def pseudo():
    titre = "Entrez votre pseudonyme"
    afficher_header(titre)
    #entrez le pseudo grace a choix input comme avant 
    choix = input("Entrez votre pseudonyme")
    return choix

#Equipe aleatoire donné parmis les personnes dans le model
def perso_aleatoire():
    #donné quelque chose d'aleatoire parmis le model personnage 
    #Retourner un element choisi au hasrad parmis le model personnage
    personnages = db.personnages.find()
    return random.choice(list(personnages))

def creer_equipe():
    #boucle choisir 3vs3 aleatoirement parmis la liste de personnage et de monstre
    equipe = []
    for i in range(3):
        equipe.append(perso_aleatoire())
    return equipe


#Lancer ce qui se passe depuis le debut 

main()



    










        


    
        

    