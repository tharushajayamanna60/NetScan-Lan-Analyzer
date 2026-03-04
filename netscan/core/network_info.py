import psutil
import socket


def get_local_network():
    interfaces = psutil.net_if_addrs()
    stats = psutil.net_if_stats()

    for interface_name, addresses in interfaces.items():
        # Skip interfaces that are down
        if not stats.get(interface_name) or not stats[interface_name].isup:
            continue

        for addr in addresses:
            # IPv4 only
            if addr.family == socket.AF_INET:
                ip = addr.address
                netmask = addr.netmask

                # Skip localhost
                if ip.startswith("127."):
                    continue

                return {
                    "interface": interface_name,
                    "ip": ip,
                    "netmask": netmask
                }

    return None