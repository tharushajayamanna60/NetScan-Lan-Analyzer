STYLE = """
/* === MAIN WINDOW === */
QMainWindow {
    background-color: #0a0f1c;
}

/* === GLOBAL TEXT === */
QLabel {
    color: #00f5ff;
    font-size: 14px;
    font-weight: 500;
}

/* === TITLE LABEL === */
QLabel#titleLabel {
    font-size: 22px;
    font-weight: bold;
    color: #00ffff;
    letter-spacing: 2px;
}

/* === DEVICE WIDGET === */
DeviceWidget {
    background-color: #0f172a;
    border: 1px solid #00ffff;
    border-radius: 6px;
    padding: 6px;
}

DeviceWidget QLabel {
    color: #00ffff;
    font-weight: bold;
}

DeviceWidget:hover {
    background-color: #00ffff;
}

DeviceWidget:hover QLabel {
    color: #000000;
}

/* === SCROLL AREA === */
QScrollArea {
    background-color: #0a0f1c;
    border: none;
}

QScrollBar:vertical {
    background: #0a0f1c;
    width: 10px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background-color: #00ffff;
    border-radius: 4px;
}

QScrollBar::handle:vertical:hover {
    background-color: #00c3cc;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

/* === BUTTONS (if you use any) === */
QPushButton {
    background-color: #0f172a;
    color: #00ffff;
    border: 1px solid #00ffff;
    border-radius: 8px;
    padding: 8px 14px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #00ffff;
    color: #000000;
}

QPushButton:pressed {
    background-color: #00c3cc;
    color: #000000;
}

/* === PROGRESS BARS === */
QProgressBar {
    background-color: #111827;
    border: 1px solid #00ffff;
    border-radius: 6px;
    height: 16px;
}

QProgressBar::chunk {
    background-color: #00ffff;
    border-radius: 6px;
}
"""