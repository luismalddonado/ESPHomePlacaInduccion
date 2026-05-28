# Data Model: Induction Plate Controls

## Entities

### Induction Plate State
Represents the current intensity of a specific heating element.

| Field | Type | Range | Description |
|-------|------|-------|-------------|
| `intensity` | integer | 0 - 9 | Current heat level (0 = Off) |
| `plate_id` | byte | 0x01, 0x02, 0x03 | Hardware identifier for the plate |

**Instances**:
- `plate_pequenya`: ID `0x01`
- `plate_mediana`: ID `0x02`
- `plate_grande`: ID `0x03`

### Control Interface
The set of interactions exposed to Home Assistant for each plate.

| Entity Type | Action | Effect |
|-------------|--------|--------|
| `button` | Stop | Sets `intensity` to 0 and sends BLE command. |
| `button` | Increase | Increments `intensity` by 1 (max 9) and sends BLE command. |
| `button` | Decrease | Decrements `intensity` by 1 (min 0) and sends BLE command. |
| `binary_sensor` | Status | Reflects `ON` if BLE client is connected, `OFF` otherwise. |

## Validation Rules
- **Intensity Clamping**: Values must never exceed 9 or drop below 0.
- **Connection Gate**: Commands should only be sent if the BLE connection status is `Connected`. (Requirement: Handle offline state gracefully).
- **Command Frequency**: Rapid clicks should result in sequential commands (Rate limiting may be applied if hardware requires).
