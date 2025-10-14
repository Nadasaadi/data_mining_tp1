def distance_binaire(vecteur1, vecteur2):
    if len(vecteur1) != len(vecteur2):
        print("Les deux vecteurs doivent avoir la même longueur.")
        return None

    # Initialisation
    a = b = c = d = 0

    # Parcours des positions
    for i in range(len(vecteur1)):
        if vecteur1[i] == 1 and vecteur2[i] == 1:
            a += 1
        elif vecteur1[i] == 1 and vecteur2[i] == 0:
            b += 1
        elif vecteur1[i] == 0 and vecteur2[i] == 1:
            c += 1
        else:  # vecteur1[i] == 0 and vecteur2[i] == 0
            d += 1

    print(f"Matrice de contingence 2x2 :\n[[{a}, {b}],\n [{c}, {d}]]")

    # Jaccard similarity
    if a + b + c == 0:
        jaccard = 0
    else:
        jaccard = a / (a + b + c)
    print(f"Jaccard similarity = {jaccard:.3f}")

    # Simple Matching Coefficient (SMC)
    smc = (a + d) / (a + 2*(b + c ) + d)
    print(f"Simple Matching Coefficient = {smc:.3f}")

    return jaccard, smc


# Saisie
print("Entrez les coordonnées séparées par des espaces :")
p1 = list(map(int, input().split()))

print("Entrez les coordonnées séparées par des espaces :")
p2 = list(map(int, input().split()))

distance = distance_binaire(p1, p2)

if distance is not None:
    print("Résultat (Jaccard, SMC) :", distance)
