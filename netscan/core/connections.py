import psutil

def get_active_connections():
    connections = []
    for conn in psutil.net_connections():
        if conn.raddr:
            connections.append({
                "local": f"{conn.laddr.ip}:{conn.laddr.port}",
                "remote": f"{conn.raddr.ip}:{conn.raddr.port}",
                "status": conn.status
            })
    return connections