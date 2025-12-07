import socket
from common_ports import ports_and_services


def get_open_ports(target, port_range, verbose=False):
    open_ports = []

    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        if is_valid_ip(target):
            return "Error: Invalid IP address"
        return "Error: Invalid hostname"

    for port in range(port_range[0], port_range[1] + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        if sock.connect_ex((ip, port)) == 0:
            open_ports.append(port)
        sock.close()

    if not verbose:
        return open_ports

    try:
        hostname = socket.gethostbyaddr(ip)[0]
    except:
        hostname = target

    output = []
    output.append(f"Open ports for {hostname} ({ip})")
    output.append("PORT     SERVICE")

    for port in open_ports:
        service = ports_and_services.get(port, "unknown")
        output.append(f"{port:<9}{service}")

    return "\n".join(output)


def is_valid_ip(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not p.isdigit():
            return False
        if not 0 <= int(p) <= 255:
            return False
    return True
