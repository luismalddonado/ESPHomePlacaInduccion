# Data Model: Web Interface Access

## Entities

### Web Server
The internal component handling HTTP requests.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `port` | integer | 80 | Standard HTTP port |
| `username` | string | admin | Authentication username |
| `password` | string | [secret] | Authentication password |

### Web-Exposed Entities
All entities defined in `main.yaml` will be automatically exposed to the web interface.

- **Controls**: Increase, Decrease, and Stop buttons for all three plates.
- **State**: Intensity levels (template numbers).
- **Status**: BLE Connection Status and BLE Authenticated binary sensors.
- **Diagnostics**: Uptime, WiFi Signal Strength.

## Validation Rules
- **Authentication**: Access is blocked until valid credentials are provided.
- **Concurrency**: Recommended maximum of 2 simultaneous web sessions to prevent ESP32 memory exhaustion.
