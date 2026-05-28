# Quickstart: Web Interface Access

## Setup
1.  **Add Secrets**: Open `secrets.yaml` and add:
    ```yaml
    web_username: "admin"
    web_password: "YOUR_SECURE_PASSWORD"
    ```
2.  **Flash Device**: Run `esphome run main.yaml`.
3.  **Access**:
    - Identify the ESP32's IP address from the Home Assistant dashboard or logs.
    - Open `http://[IP_ADDRESS]` in your browser.
    - Log in with your configured username and password.

## Verification
- Change an intensity level via the browser and check if it updates in Home Assistant.
- Check the `BLE Connection Status` indicator in the web UI.
