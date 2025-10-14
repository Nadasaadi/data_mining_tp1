import numpy as np

# Saisie de l'image par l'utilisateur 
rows = int(input("Entrez le nombre de lignes de l'image : "))
cols = int(input("Entrez le nombre de colonnes de l'image : "))

print("\nEntrez les lignes de l'image, séparées par des espaces (ex: 0 1 2 1):")
image = []
for i in range(rows):
    ligne = list(map(int, input(f"Ligne {i+1} : ").split()))
    if len(ligne) != cols:
        raise ValueError("Le nombre de valeurs ne correspond pas au nombre de colonnes !")
    image.append(ligne)

#Détection automatique du niveau max de gris 
max_gray = max(max(row) for row in image) + 1

# Fonction GLCM direction 0° 
def glcm_horizontal(image, max_gray):
    glcm = np.zeros((max_gray, max_gray), dtype=int)
    rows = len(image)
    cols = len(image[0])

    for i in range(rows):
        for j in range(cols - 1):  # voisin à droite
            pixel1 = image[i][j]
            pixel2 = image[i][j + 1]
            glcm[pixel1][pixel2] += 1

    return glcm

# Calcul 
glcm0 = glcm_horizontal(image, max_gray)
glcm_sym = glcm0 + glcm0.T  # symétrique (comme le prof)

# Affichage 
print("\nGLCM direction 0° (non symétrique) :")
print(glcm0)
print("\nGLCM SYMÉTRIQUE (comme le professeur) :")
print(glcm_sym)

