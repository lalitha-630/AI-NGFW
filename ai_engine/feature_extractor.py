import pandas as pd
from scapy.layers.inet import IP, TCP, UDP


def extract_features(packet):

    features = {}

    features["packet_size"] = len(packet)

    if packet.haslayer(TCP):
        features["protocol"] = 1
        features["src_port"] = packet[TCP].sport
        features["dst_port"] = packet[TCP].dport

    elif packet.haslayer(UDP):
        features["protocol"] = 2
        features["src_port"] = packet[UDP].sport
        features["dst_port"] = packet[UDP].dport

    else:
        features["protocol"] = 0
        features["src_port"] = 0
        features["dst_port"] = 0

    if packet.haslayer(IP):
        features["ttl"] = packet[IP].ttl
    else:
        features["ttl"] = 0

    return pd.DataFrame([features])