from sklearn.linear_model import LogisticRegression
import numpy as np
import pickle

# Données d'exemple (températures)
X = np.array([[20], [22], [25], [28], [30], [32], [34], [36], [38], [40]])
y = np.array([0, 0, 0, 0, 0, 0, 0, 1, 1, 1])  # 0 = normal, 1 = alerte

# Entraînement du modèle
model = LogisticRegression()
model.fit(X, y)

# Sauvegarde du modèle
with open("modele_temperature.pkl", "wb") as f:
    pickle.dump(model, f)

print("Modèle IA entraîné et sauvegardé.")
