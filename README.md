# Projet IoT - Surveillance de Température en Temps Réel avec IA

## Description du Projet

Ce projet est un système IoT (Internet des Objets) complet qui permet de :

- **Simuler un capteur de température** qui envoie des données via le protocole MQTT
- **Recevoir et analyser ces données** en temps réel avec un modèle d'Intelligence Artificielle (Régression Logistique)
- **Détecter automatiquement les températures critiques** et générer des alertes
- **Visualiser les données** dans une interface web avec graphique en temps réel

Le projet illustre une chaîne complète IoT : **Capteur → Broker MQTT → Serveur → IA → Interface Web**.

---

## Architecture du Projet

```
┌──────────────┐     MQTT      ┌──────────────┐     ┌──────────────┐
│   Capteur    │ ────────────> │    Broker    │ ──> │   Serveur    │
│  (main.py)   │  iot/temp     │   Mosquitto  │     │ Flask + IA   │
└──────────────┘               └──────────────┘     └──────┬───────┘
                                                           │
                                                           v
                                                   ┌──────────────┐
                                                   │  Interface   │
                                                   │  Web (HTML)  │
                                                   └──────────────┘
```

---

## Structure des Fichiers

| Fichier | Rôle |
|---------|------|
| `main.py` | Simulateur de capteur IoT - publie des températures aléatoires via MQTT |
| `serveur.py` | Serveur Flask qui s'abonne au topic MQTT, analyse avec l'IA et expose une API |
| `modele_ia.py` | Script d'entraînement du modèle d'IA (Régression Logistique) |
| `publisher.py` | Script utilitaire pour publier une seule mesure de test |
| `templates/index.html` | Interface web avec graphique en temps réel (Chart.js) |
| `modele_temperature.pkl` | Modèle IA entraîné (créé après exécution de `modele_ia.py`) |

---

## Prérequis

### 1. Python
- Python 3.8 ou supérieur

### 2. Bibliothèques Python

Installez les dépendances avec pip :

```bash
pip install flask paho-mqtt scikit-learn numpy
```

### 3. Broker MQTT (Mosquitto)

Vous devez installer un broker MQTT local. **Mosquitto** est recommandé :

- **Windows** : Téléchargez depuis [mosquitto.org/download](https://mosquitto.org/download/)
- **Linux** : `sudo apt install mosquitto mosquitto-clients`
- **macOS** : `brew install mosquitto`

Démarrez le broker :
```bash
# Windows (en tant qu'administrateur)
net start mosquitto

# Linux / macOS
mosquitto -v
```

Le broker doit tourner sur `localhost:1883`.

---

## Guide d'Installation et d'Utilisation

### Étape 1 : Entraîner le modèle IA

Exécutez le script qui crée et sauvegarde le modèle :

```bash
python modele_ia.py
```

Cela génère le fichier `modele_temperature.pkl`. Le modèle apprend que :
- Températures **< 36°C** → Normales (0)
- Températures **>= 36°C** → Alerte (1)

### Étape 2 : Démarrer le broker MQTT

Assurez-vous que Mosquitto est en cours d'exécution sur le port 1883.

### Étape 3 : Lancer le serveur Flask

Dans un premier terminal :

```bash
python serveur.py
```

Le serveur démarre sur `http://localhost:5000` et s'abonne au topic `iot/temperature`.

### Étape 4 : Lancer le capteur simulé

Dans un second terminal :

```bash
python main.py
```

Le capteur envoie une température aléatoire toutes les 2 secondes.

### Étape 5 : Visualiser les données

Ouvrez votre navigateur et accédez à :

```
http://localhost:5000
```

Vous verrez :
- Un **graphique en temps réel** des températures reçues
- Une **liste d'alertes** lorsque la température dépasse le seuil critique

---

## API Endpoints

Le serveur Flask expose les routes suivantes :

| Méthode | Route | Description |
|---------|-------|-------------|
| GET | `/` | Page web avec graphique |
| GET | `/temperature` | Retourne les données JSON `{"data": [...]}` |
| GET | `/alerts` | Retourne les alertes JSON (à implémenter complètement) |

---

## Test Manuel (Publication d'une mesure)

Pour envoyer une mesure de test sans utiliser le simulateur :

```bash
python publisher.py
```

Cela publie la valeur `24.2` sur le topic `iot/temperature`.

---

## Technologies Utilisées

- **Python** - Langage principal
- **Flask** - Framework web pour le serveur HTTP et l'API REST
- **paho-mqtt** - Client MQTT pour Python
- **scikit-learn** - Modèle de Régression Logistique
- **NumPy** - Manipulation de données numériques
- **Chart.js** - Visualisation des données dans le navigateur
- **MQTT (Mosquitto)** - Protocole de communication IoT léger

---

## Fonctionnement de l'IA

Le modèle de **Régression Logistique** est entraîné avec un jeu de données simple :

```python
X = [[20], [22], [25], [28], [30], [32], [34], [36], [38], [40]]
y = [ 0,    0,    0,    0,    0,    0,    0,    1,    1,    1 ]
```

Le modèle classifie chaque nouvelle température en :
- **0** : Température normale
- **1** : Alerte (température critique)

À chaque message MQTT reçu, le serveur appelle `model.predict()` pour déterminer s'il faut générer une alerte.

---

## Améliorations Possibles

- Ajouter une route `/alerts` complète dans `serveur.py`
- Stocker les données dans une base de données (SQLite, PostgreSQL)
- Ajouter l'authentification MQTT et HTTPS
- Utiliser des capteurs réels (Raspberry Pi + DHT22, ESP32, etc.)
- Améliorer le modèle IA avec plus de données et d'autres algorithmes
- Ajouter des notifications par email ou SMS lors d'alertes
- Gérer plusieurs capteurs simultanément

---

## Dépannage

| Problème | Solution |
|----------|----------|
| `ConnectionRefusedError` sur MQTT | Vérifiez que Mosquitto est démarré |
| `FileNotFoundError: modele_temperature.pkl` | Exécutez d'abord `python modele_ia.py` |
| Le graphique ne s'affiche pas | Vérifiez que le serveur Flask tourne et que le capteur publie |
| Aucune alerte n'apparaît | Les températures aléatoires (20-40°C) ne dépassent pas toujours 36°C |

---

## Auteur

Projet réalisé dans le cadre d'un cours sur l'IoT et l'Intelligence Artificielle.

## Licence

Projet éducatif - libre d'utilisation.
