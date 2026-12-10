
#"groupe = ["Alice","Bob","Charlie","David","Emma"]

groupe =[]
nb_notes = 0


def nom_stagiaire () :

    str_name = input("entrer le nom du stagiaire : ")
    groupe.append([str_name , []] )

    return groupe

def notes_eleve (str_groupe ):

    for stagiaire in str_groupe :

        print(f"\n note de l'eleve : {stagiaire[0]}" )

        note = ""


        while note != "t" or note != "T":

            note = input("saisir une note  ou T pour terminer :")

            if note != "t" :
                note_eleve = float(note)
                stagiaire[i].append(note_eleve)

    return str_groupe









nb_stagiaire = int(input("saisir nombre de stagiaire :"))

for i in range(nb_stagiaire) :

    nom_stagiaire()

notes_eleve(groupe)

print(groupe)

