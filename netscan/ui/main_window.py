from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QLabel, QProgressBar,
    QScrollArea, QHBoxLayout
)
from PyQt6.QtCore import QTimer, QThread, pyqtSignal, Qt
from netscan.core.scanner import scan_subnet
from netscan.core.network_info import get_local_network
from netscan.ui.styles import STYLE

import psutil
import pyqtgraph as pg
from collections import deque


# === Worker Thread for Scanning ===
class ScanThread(QThread):
    result_ready = pyqtSignal(list)

    def run(self):
        net = get_local_network()
        devices = scan_subnet(net["ip"])
        self.result_ready.emit(devices)


# === Widget for each device ===
class DeviceWidget(QWidget):
    def __init__(self, ip, last_seen):
        super().__init__()
        layout = QHBoxLayout()
        layout.setContentsMargins(10, 5, 10, 5)

        self.ip_label = QLabel(ip)
        self.last_seen_label = QLabel(str(last_seen))

        layout.addWidget(self.ip_label)
        layout.addStretch()
        layout.addWidget(self.last_seen_label)

        self.setLayout(layout)
        self.setStyleSheet("""
            background-color: #0f172a;
            border: 1px solid #00ffff;
            border-radius: 6px;
            padding: 4px;
        """)
        self.ip_label.setStyleSheet("color: #00ffff; font-weight: bold;")
        self.last_seen_label.setStyleSheet("color: #00ffcc;")


# === Main Window ===
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # === Window Setup ===
        self.setWindowTitle("NETSCAN - Cyberpunk LAN Analyzer")
        self.setGeometry(100, 100, 900, 600)
        self.setStyleSheet(STYLE)
        self.setWindowOpacity(0.97)

        layout = QVBoxLayout()
        layout.setSpacing(10)

        # Title label
        self.label = QLabel("Network Devices")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("color: #00ffff; font-size: 18px; font-weight: bold;")
        layout.addWidget(self.label)

        # === Scroll area for devices ===
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                background-color: #0a0f1c;
                border: 2px solid #00ffff;
                border-radius: 10px;
            }
        """)

        self.devices_container = QWidget()
        self.devices_layout = QVBoxLayout()
        self.devices_layout.setSpacing(5)
        self.devices_container.setLayout(self.devices_layout)
        self.devices_container.setStyleSheet("""
            background-color: #0a0f1c;
            border: 2px solid #00ffcc;
            border-radius: 10px;
        """)
        self.scroll_area.setWidget(self.devices_container)
        layout.addWidget(self.scroll_area)

        # === Scanning placeholder ===
        self.scanning_label = QLabel("Scanning network...")
        self.scanning_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scanning_label.setStyleSheet("""
            background-color: #0a0f1c;
            color: #00ffff;
            font-style: italic;
            padding: 12px;
            border-radius: 6px;
        """)
        self.devices_layout.addWidget(self.scanning_label)

        # === Network speed monitor ===
        self.download_label = QLabel("Download: 0 Mbps")
        self.upload_label = QLabel("Upload: 0 Mbps")
        self.download_label.setStyleSheet("color: #00ffff; font-weight: bold;")
        self.upload_label.setStyleSheet("color: #00ffcc; font-weight: bold;")

        self.download_bar = QProgressBar()
        self.upload_bar = QProgressBar()

        bar_style = """
            QProgressBar {
                background-color: #0a0f1c;
                border: 2px solid #00ffff;
                border-radius: 6px;
            }
            QProgressBar::chunk {
                background-color: #00ffff;
            }
        """
        self.download_bar.setStyleSheet(bar_style)
        self.upload_bar.setStyleSheet(bar_style)

        self.download_bar.setMaximum(1_000_000)
        self.upload_bar.setMaximum(1_000_000)
        self.download_bar.setTextVisible(False)
        self.upload_bar.setTextVisible(False)

        layout.addWidget(self.download_label)
        layout.addWidget(self.download_bar)
        layout.addWidget(self.upload_label)
        layout.addWidget(self.upload_bar)

        # === Real-time chart ===
        self.chart_widget = pg.PlotWidget()
        self.chart_widget.setBackground("#0a0f1c")
        self.chart_widget.showGrid(x=True, y=True, alpha=0.3)
        self.chart_widget.setLabel("left", "Mbps", color="#00ffff")
        self.chart_widget.setLabel("bottom", "Time (s)", color="#00ffff")
        self.chart_widget.addLegend()

        # Neon pink + neon blue
        self.download_curve = self.chart_widget.plot(
            pen=pg.mkPen(color="#ff00ff", width=2), name="Download"
        )
        self.upload_curve = self.chart_widget.plot(
            pen=pg.mkPen(color="#00bfff", width=2), name="Upload"
        )

        self.time_data = deque(maxlen=60)
        self.download_data = deque(maxlen=60)
        self.upload_data = deque(maxlen=60)
        self.counter = 0

        layout.addWidget(self.chart_widget)
        self.chart_widget.setFixedHeight(200)  # smaller chart

        # === Main container ===
        container = QWidget()
        container.setLayout(layout)
        container.setStyleSheet("background-color: #0a0f1c;")
        self.setCentralWidget(container)

        # === Network counters ===
        self.last_bytes = psutil.net_io_counters()

        # === Timers ===
        self.speed_timer = QTimer()
        self.speed_timer.timeout.connect(self.update_speed)
        self.speed_timer.start(1000)

        self.scan_timer = QTimer()
        self.scan_timer.timeout.connect(self.start_scan)
        self.scan_timer.start(10_000)

        self.start_scan()

    # === Start scan ===
    def start_scan(self):
        self.scanning_label.setVisible(True)
        self.scan_thread = ScanThread()
        self.scan_thread.result_ready.connect(self.update_devices)
        self.scan_thread.start()

    # === Update devices ===
    def update_devices(self, devices):
        for i in reversed(range(self.devices_layout.count())):
            widget = self.devices_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        for device in devices:
            widget = DeviceWidget(device["ip"], device["last_seen"])
            self.devices_layout.addWidget(widget)

        self.scanning_label.setVisible(False)
        self.devices_layout.addStretch()

    # === Update network speed ===
    def update_speed(self):
        new_bytes = psutil.net_io_counters()
        download_bytes = new_bytes.bytes_recv - self.last_bytes.bytes_recv
        upload_bytes = new_bytes.bytes_sent - self.last_bytes.bytes_sent

        download_mbps = (download_bytes * 8) / 1_000_000
        upload_mbps = (upload_bytes * 8) / 1_000_000

        self.download_label.setText(f"Download: {download_mbps:.2f} Mbps")
        self.upload_label.setText(f"Upload: {upload_mbps:.2f} Mbps")

        self.download_bar.setValue(download_bytes)
        self.upload_bar.setValue(upload_bytes)

        # Update chart
        self.counter += 1
        self.time_data.append(self.counter)
        self.download_data.append(download_mbps)
        self.upload_data.append(upload_mbps)

        self.download_curve.setData(list(self.time_data), list(self.download_data))
        self.upload_curve.setData(list(self.time_data), list(self.upload_data))

        self.last_bytes = new_bytes