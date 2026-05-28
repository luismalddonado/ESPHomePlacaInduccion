# Quickstart: Induction Plate Controls

## Prerequisites
1. **Hardware**: ESP32 (esp32dev) and the induction cooktop within BLE range.
2. **Secrets**: Ensure `secrets.yaml` contains:
   - `wifi_ssid`
   - `wifi_password`
   - `api_encryption_key`
   - `induction_plate_mac` (MAC address of the cooktop)

## Setup Steps

### 1. Configuration
- Ensure `main.yaml` includes the following packages:
  ```yaml
  packages:
    esp32: !include common/esp32_base.yaml
    plates: !include plates/controls.yaml
  ```
- Configure the `esp32_base.yaml` to use the `esp-idf` framework and set the `logger` level to `INFO`.

### 2. Integration
- Flash the ESP32 using ESPHome: `esphome run main.yaml`.
- Add the device to Home Assistant via the **ESPHome Integration**.
- Enter the `api_encryption_key` when prompted.

### 3. Usage
- The dashboard will show 9 buttons grouped by plate name.
- Use the **Stop**, **+**, and **-** buttons to control the plates.
- Monitor the **BLE Connection Status** sensor to ensure the device is linked to the cooktop.

## Troubleshooting
- **No response**: Check the `BLE Connection Status` sensor. If `Disconnected`, the ESP32 will not send commands.
- **Log monitoring**: Use `esphome logs main.yaml` to view real-time state changes and BLE write outcomes.
