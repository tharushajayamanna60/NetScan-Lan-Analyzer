# NETSCAN

*NETSCAN* is a desktop network scanning and monitoring application written in Python using PyQt6. It
provides local network device discovery, active connection listing, and real-time bandwidth
visualization in a cyberpunk-styled interface.

## Features

- Scan local IPv4 subnet for live hosts
- Display first/last seen timestamps for devices
- Show active TCP/UDP connections on the machine
- Real-time upload/download speed bars and chart
- Simple SQLite database to persist discovered devices

## Requirements

- Python 3.12 (other 3.x versions may work, but the project was developed on 3.12)
- [PyQt6](https://pypi.org/project/PyQt6/) for the graphical interface
- [psutil](https://pypi.org/project/psutil/) for network and system information
- [pyqtgraph](https://pypi.org/project/pyqtgraph/) for real-time plotting

Additional dependencies such as `numpy` are pulled in transitively by `pyqtgraph`.

All required packages are listed in [`requirements.txt`](./requirements.txt).

## Installation

```bash
python -m venv venv           # create virtual environment
.
\venv\Scripts\activate      # Windows
# or on macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Run the main entry point:

```bash
python -m netscan.main
```

or simply:

```bash
python netscan/main.py
```

The application will create a `data/netscan.db` SQLite file in the top-level `data` directory
(if it does not already exist).

## License

This repository is distributed under the [MIT License](./LICENSE).

## Contributing

Feel free to open issues or submit pull requests. Ensure you work within a feature branch and keep
code style consistent.
