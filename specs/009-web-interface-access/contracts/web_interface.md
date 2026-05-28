# Web Interface Contract

## Access
- **Endpoint**: `http://[DEVICE_IP]:80/`
- **Protocol**: HTTP/1.1
- **Auth Type**: Basic Authentication

## Credentials (Defaults)
- **Username**: `admin` (Configurable via `secrets.yaml`)
- **Password**: [Defined in `secrets.yaml`]

## UI Components
The web interface will display:
1.  **Plate Control Groups**: A row for each plate containing the "Stop" button and "+" / "-" buttons.
2.  **Intensity Feedback**: A visual bar or numeric display showing the current level (0-9).
3.  **Connection Indicators**: A green/red indicator for both WiFi and BLE status.
4.  **Reboot Button**: Located in the system or diagnostics section.
