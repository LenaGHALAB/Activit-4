# Création du fichier et ouverture en mode écriture
with open("Table_de_multiplication.txt", "w") as fichier:
    
    # Écriture des tables de multiplications de 1 à 10
    for i in range(1, 11):
        fichier.write(f"La table de multiplication de {i:02d}\n")
        
        for j in range(1, 11):
            resultat = i * j
            fichier.write(f"{i:02d} X {j:02d} = {resultat}\n")
        
        fichier.write("\n")