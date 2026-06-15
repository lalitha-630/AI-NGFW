from scapy.layers.inet import IP, TCP, UDP


def parse_packet(packet):

    packet_info = {
        "src_ip": "N/A",
        "dst_ip": "N/A",
        "protocol": "OTHER",
        "src_port": 0,
        "dst_port": 0,
        "packet_size": len(packet)
    }

    if packet.haslayer(IP):
        packet_info["src_ip"] = packet[IP].src
        packet_info["dst_ip"] = packet[IP].dst

    if packet.haslayer(TCP):
        packet_info["protocol"] = "TCP"
        packet_info["src_port"] = packet[TCP].sport
        packet_info["dst_port"] = packet[TCP].dport

    elif packet.haslayer(UDP):
        packet_info["protocol"] = "UDP"
        packet_info["src_port"] = packet[UDP].sport
        packet_info["dst_port"] = packet[UDP].dport

    return packet_info