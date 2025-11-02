import random

case = [" ", " "," ", 
        " ", " "," ",
        " ", " "," ",]

joueur = "X"
robot = "O"

joueur_actuel = joueur

#table de jeu
def printcase(case):
    print(case[0] + "  |  " + case[1] + "  |  " + case[2])
    print("-------------")
    print(case[3] + "  |  " + case[4] + "  |  " + case[5])
    print("-------------")
    print(case[6] + "  |  " + case[7] + "  |  " + case[8])

#tour du joueur
def tourjoueur(case, joueur):
    while True:
        try:
            inp = int(input(f"joueur{joueur}, saisi un nombre entre (0-8 ): "))
            if inp < 0 or inp > 8:
                print("Choisis un nombre entre 0 et 8.")
                continue
            if case[inp] != " ":
                print("Case déjà prise, choisis-en une autre.")
                continue
            case[inp] = joueur
            break
        except ValueError:
             print("Entrée invalide. Saisis un nombre entre 0 et 8.")

#tour du robot
def tourrobot(case):
    print("Au tour du robot")
    
    # combinaison gagnante
    combinaisons = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    

    # Vérifier si le robot peut GAGNER
    for ligne in combinaisons:
        compteur_O = 0
        case_vide = -1
        for c in ligne:
            if case[c] == "O":
                compteur_O += 1
            elif case[c] == " ":
                case_vide = c
        # Si 2 O et 1 case vide → gagner
        if compteur_O == 2 and case_vide != -1:
            case[case_vide] = "O"
            return
        

    # Sinon, BLOQUER le joueur s’il peut gagner
    for ligne in combinaisons:
        compteur_X = 0
        case_vide = -1
        for c in ligne:
            if case[c] == "X":
                compteur_X += 1
            elif case[c] == " ":
                case_vide = c
        # essayer de bloquer
        if compteur_X == 2 and case_vide != -1:
            case[case_vide] = "O"
            return


    # choix case vide au hasard
    vides = []
    for i in range(9):
        if case[i] == " ":
            vides.append(i)
    case[random.choice(vides)] = "O"



# Vérifier si un joueur a gagné
def verification(case):
    combinaisons = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    for a,b,c in combinaisons:
        if case[a] == case[b] == case[c] and case[a] != " ":
            return True
    return False


# Boucle principale du jeu
while True:
    printcase(case)

    # Tour du joueur ou du robot
    if joueur_actuel == joueur:
        tourjoueur(case, joueur)
    else: 
        tourrobot(case)

    # Vérifier si quelqu’un a gagné
    if verification(case):
        printcase(case)

        if joueur_actuel == joueur:
            print(" Bravo, t'as gagné !")
        
        else:
            print("Le robot a gagné...")
        break
    # Vérifier l’égalité
    if " " not in case:
        printcase(case)
        print("Egalité")
        break
    # Changer de joueur
    joueur_actuel = robot if joueur_actuel == joueur else joueur