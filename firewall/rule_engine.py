from firewall.block_ip import block_ip


def enforce_policy(risk_score, ip_address):

    if risk_score >= 80:

        print(
            f"[ALERT] High Risk Traffic "
            f"Detected from {ip_address}"
        )

        block_ip(ip_address)

    else:

        print(
            f"[ALLOW] Traffic Allowed "
            f"from {ip_address}"
        )