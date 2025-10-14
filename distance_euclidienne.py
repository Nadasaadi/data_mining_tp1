import math

# on peut egalement programme la fonction qui calcule la racine caré et n'importe aucune fonction
# mais ca reste un probleme de précision

#voici un exemple de la fonction de la racine carré qui peut etre exploité
def racine_carre(nombre):
    # Calcul de la racine carrée par méthode de Newton-Raphson
    approximation = nombre / 2
    for _ in range(20):  # 20 itérations suffisent pour une bonne précision
        approximation = 0.5 * (approximation + nombre / approximation)
    return approximation


def distance_euclidienne(point1, point2):
    if len(point1) != len(point2):
        print("les deux points doivent avoir la meme dimension.")
        return None
    
    somme = 0
    for i in range(len(point1)):
        diff = point2[i] - point1[i]
        square = diff * diff
        somme += square

    return math.sqrt(somme)



# Saisie
print("Entrez les coordonnées X1 séparées par des espaces:")
p1 = list(map(float, input().split()))

print("Entrez les coordonnées X2 séparées par des espaces:")
p2 = list(map(float, input().split()))

distance = distance_euclidienne(p1, p2)

if distance is not None:
    print("La distance euclidienne est :", distance)