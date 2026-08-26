# Smart Institute Attendance System — V1.1

Minimal network-aware institute attendance prototype using Python, Flask and SQLite.

## Features
- Phone-number-only identification
- No OTP/password
- Duplicate attendance prevention
- SQLite database
- Basic admin dashboard
- Configurable IP/network allow-list
- Dummy database
- LinkedIn/GitHub links

## Run (Git Bash on Windows)
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python app/app.py
```
Open http://127.0.0.1:5000
Admin: http://127.0.0.1:5000/admin

## Dummy phones
9000000001, 9000000002, 9000000003, 9000000004, 9000000005

## Network test
```bash
export ALLOWED_NETWORK_IPS=127.0.0.1
```
Simulate rejection:
```bash
export ALLOWED_NETWORK_IPS=192.168.99.99
```
A browser should not be trusted to report Wi-Fi SSID. Real deployment should use an institute-controlled network property.

## Author
Soumya Dubey
