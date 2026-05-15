import paho.mqtt.client as mqtt
import time
import random

BROKER = "localhost"  # Remplace par l'adresse de ton broker MQTT si nécessaire
TOPIC = "iot/temperature"

def generate_temperature():
    """Génère une température aléatoire entre 20°C et 40°C."""
    return round(random.uniform(20, 40), 2)

client = mqtt.Client()

try:
    client.connect(BROKER, 1883, 60)
    print("Capteur connecté au broker MQTT")

    while True:
        temperature = generate_temperature()
        client.publish(TOPIC, temperature)
        print(f"Température envoyée: {temperature}°C")
        time.sleep(2)  # Envoi toutes les 2 secondes

except KeyboardInterrupt:
    print("Arrêt du capteur")
    client.disconnect()
