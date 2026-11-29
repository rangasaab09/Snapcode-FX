"""
SnapCode FX - Mobile Web & LAN Testing Server
Enables instant live preview on Android devices via local Wi-Fi / Hotspot.
"""

import socket
import flet as ft
from main import main

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

if __name__ == "__main__":
    local_ip = get_local_ip()
    port = 8550
    print("=" * 60)
    print("  🚀 SnapCode FX - Mobile Android Server Started")
    print(f"  📱 On your Android Phone (same Wi-Fi), open:")
    print(f"     http://{local_ip}:{port}")
    print(f"  💻 On this PC:")
    print(f"     http://localhost:{port}")
    print("=" * 60)
    
    ft.run(
        main=main,
        host="0.0.0.0",
        port=port,
        view=ft.AppView.WEB_BROWSER
    )
