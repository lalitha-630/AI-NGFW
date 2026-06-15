import os


def block_ip(ip_address):

    try:

        command = (
            f'netsh advfirewall firewall add rule '
            f'name="NGFW_Block_{ip_address}" '
            f'dir=in action=block remoteip={ip_address}'
        )

        os.system(command)

        print(f"[BLOCKED] {ip_address}")

    except Exception as e:
        print(f"[ERROR] {e}")