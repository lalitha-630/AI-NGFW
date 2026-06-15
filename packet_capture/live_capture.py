from scapy.all import sniff

from packet_capture.packet_parser import parse_packet

from ai_engine.feature_extractor import (
    extract_features
)

from ai_engine.inference import predict

from firewall.risk_engine import (
    calculate_risk
)

from firewall.rule_engine import (
    enforce_policy
)


def process_packet(packet):

    try:

        packet_data = parse_packet(packet)

        features = extract_features(packet)

        prediction = predict(features)

        risk_score = calculate_risk(
            prediction
        )

        print("=" * 50)
        print(packet_data)
        print(
            f"Prediction: {prediction}"
        )
        print(
            f"Risk Score: {risk_score}"
        )

        enforce_policy(
            risk_score,
            packet_data["src_ip"]
        )

    except Exception as e:

        print(
            f"[PROCESS ERROR] {e}"
        )


def start_capture():

    print(
        "[INFO] AI-Driven NGFW Started..."
    )

    sniff(
        prn=process_packet,
        store=False
    )