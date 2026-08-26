# Network Restriction

For local testing:
```bash
export ALLOWED_NETWORK_IPS=127.0.0.1
```
To simulate an unapproved network:
```bash
export ALLOWED_NETWORK_IPS=192.168.99.99
```
A normal browser cannot reliably provide Wi-Fi SSID. A real deployment should use an institute-controlled LAN/gateway/firewall/VLAN/VPN/network IP arrangement.
