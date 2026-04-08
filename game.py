#systeme de vague
#definir le systeme de vague

def demarrer_vagues():
    #5 vagues au total
    vagues = 5

    #créer une boucle pour attaindre les 5 vagues en ajoutant une vague a celle de base
    for i in range(1, vagues + 1):
        #marquer que la vague actuel commence
        print(f"Vague {i} commence!")


#def combat pour le commencer 
def combat(joueur, monstre):
    print(f"{joueur['NOM']} affronte {monstre['NOM']} !")

    #condition poour savoir quand le combat se terminera

    if joueur["PV"] > 0 and monstre["PV"] > 0:
        
        # Attaque du joueur
        monstre["PV"] -= joueur["ATK"]
        print(f"{joueur['NOM']} attaque du joeur ! PV de {monstre['NOM']} = {monstre['PV']}")

        # Vérifier si le monstre est mort
        if monstre["PV"] <= 0:
            print(f"{monstre['NOM']} est éliminé !")

        else:
            # Attaque du monstre
            joueur["PV"] -= monstre["ATK"]
            print(f"{monstre['NOM']} attaque du monstre ! pv DE {joueur['NOM']} = {joueur['PV']}")
