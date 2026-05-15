from flask import Flask, jsonify, render_template
import paho.mqtt.client as mqtt
import pickle

app = Flask(__name__)

BROKER = "localhost"
TOPIC = "iot/temperature"

temperature_data = []

# Charger le modèle IA
with open("modele_temperature.pkl", "rb") as f:
    model = pickle.load(f)

alerts = []

def on_message(client, userdata, message):
    temp = float(message.payload.decode())
    temperature_data.append(temp)
    prediction = model.predict([[temp]])[0]

    if prediction == 1:
        alerts.append(f"Alerte ! Température critique détectée : {temp}°C")
        print(alerts[-1])

def on_message(client, userdata, message):
    temp = float(message.payload.decode())
    print(f"Donnée reçue : {temp}°C")
    temperature_data.append(temp)

mqtt_client = mqtt.Client(protocol=mqtt.MQTTv5)
mqtt_client.on_message = on_message
mqtt_client.connect(BROKER, 1883, 60)
mqtt_client.subscribe(TOPIC)
mqtt_client.loop_start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/temperature', methods=['GET'])
def get_temperature():
    return jsonify({"data": temperature_data})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
