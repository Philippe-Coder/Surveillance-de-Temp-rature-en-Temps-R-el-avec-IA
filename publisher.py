# publisher.py
import paho.mqtt.publish as publish
publish.single("iot/temperature", payload="24.2", hostname="localhost")
