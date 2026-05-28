# BLE Interface Contract: Induction Plate Control

## Service & Characteristic
The system interacts with a specific GATT characteristic on the induction cooktop.

- **Service UUID**: `[TO_BE_DISCOVERED_OR_DEFINED]` (Assuming standard service for now)
- **Characteristic UUID**: `0000b002-0000-1000-8000-00805f9b34fb`
- **Permissions**: Write, Write Without Response

## Command Format
The hardware expects exactly **2 bytes** for intensity control.

| Byte Index | Name | Value Range | Description |
|------------|------|-------------|-------------|
| 0          | Intensity | `0x00` - `0x07` | 0x00 = Off, 0x07 = Maximum |
| 1          | Plate ID | `0x01` - `0x03` | 0x01: Pequenya, 0x02: Mediana, 0x03: Grande |

### Examples
- **Stop Placa Mediana**: `[0x00, 0x02]`
- **Set Placa Pequenya to Level 5**: `[0x05, 0x01]`
- **Set Placa Grande to Level 7**: `[0x07, 0x03]`

## Error Handling
- **Write Failure**: If the BLE write fails, the ESP32 should log an error at `WARNING` level.
- **Connection Loss**: Actions triggered while disconnected must not attempt to write but should log a `INFO` message stating the device is offline.
