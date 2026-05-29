# ESPHome Induction Cooktop Controller (placasinduccion)

[![ESPHome](https://img.shields.io/badge/ESPHome-v2024.x%2B-orange?logo=esphome&logoColor=white)](https://esphome.io/)
[![Platform](https://img.shields.io/badge/Platform-ESP32-blue?logo=espressif&logoColor=white)](https://www.espressif.com/en/products/socs/esp32)
[![Framework](https://img.shields.io/badge/Framework-ESP--IDF-green)](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive ESPHome configuration for the **ESP32** (using the ESP-IDF framework) that integrates, controls, and monitors a **3-burner induction cooktop** over Bluetooth Low Energy (BLE). This project also exposes a local Web Dashboard and functions as an active **Bluetooth Proxy** for Home Assistant.

---

## 📖 Table of Contents
1. [Key Features](#-key-features)
2. [System Architecture](#%EF%B8%8F-system-architecture)
3. [Project Structure](#%EF%B8%8F-project-structure)
4. [Hardware Requirements](#-hardware-requirements)
5. [Configuration & Installation](#%EF%B8%8F-configuration--installation)
    - [Prerequisites](#1-prerequisites)
    - [Secrets Configuration](#2-secrets-configuration)
    - [Compilation & Deployment](#3-compilation--deployment)
6. [BLE Protocol & Payload Contracts](#-ble-protocol--payload-contracts)
7. [Development & Specifications Lifecycle](#-development--specifications-lifecycle)
8. [License](#-license)

---

## ✨ Key Features

*   **📶 Automatic Network & Time Sync:** Seamless connection to home Wi-Fi networks and accurate local time sync using the SNTP protocol. Includes self-healing auto-reconnection logic.
*   **🔒 Secure BLE Handshake:** Automatically negotiates a 2-step authentication handshake with the induction plate upon BLE connection:
    1. Writes a customizable secure PIN to a dedicated characteristic.
    2. Activates the control service by writing activation payloads.
*   **🍳 Multi-Burner Monitoring:** Polls and listens to BLE notifications to track active power levels in real-time for all three independent induction plates:
    - **Placa Pequenya** (Small Plate)
    - **Placa Mediana** (Medium Plate)
    - **Placa Grande** (Large Plate)
*   **🎛️ Complete Interactive Controls:**
    - Exposes numeric state sliders (Intensity level 0 to 9) for each burner.
    - Exposes interactive template buttons for **Increase**, **Decrease**, and **Stop (0)** actions on each plate.
*   **🛡️ Safety Auto-Lock System:**
    - A general **Plates Lock** switch (`lock_switch`) prevents accidental intensity increases when locked.
    - **Auto-Lock Timeout:** If all burner intensities are idle (at `0`), a `30-second` countdown begins. If no action is taken, the plates automatically lock to prevent unsupervised start-ups.
*   **🖥️ Local Web Server Dashboard:** A light, responsive, built-in browser dashboard served directly from Port 80 of the ESP32. Perfect for local control without requiring external smart home controllers.
*   **🔌 Active Bluetooth Proxy:** Serves as an active BLE tracker and Bluetooth Proxy, forwarding local BLE packets to Home Assistant to expand your smart home's BLE range.
*   **⏳ Daily Scheduled Maintenance:** Automatically triggers a soft system reboot at `03:00` daily to ensure continuous connection stability and RAM cleanup.

---

## ⚙️ System Architecture

The ESP32 acts as an intelligent gateway translating user inputs and automation rules into specific BLE binary commands:

```
                  ┌──────────────────────┐
                  │   Local Web Server   │ (Port 80 HTTP Dashboard)
                  └──────────┬───────────┘
                             │
 ┌─────────────────┐         ▼         ┌────────────────────────┐
 │  Home Assistant  ├─────────────────►│         ESP32          │
 │  (Native API)   │   (Wi-Fi Link)    │    (ESPHome/ESP-IDF)   │
 └─────────────────┘                   └───────────┬────────────┘
                                                   │
                                                   │ (BLE Link)
                                                   ▼
                                       ┌────────────────────────┐
                                       │   Induction Cooktop    │
                                       │   (3-burner hardware)  │
                                       └────────────────────────┘
```

---

## 📁 Project Structure

*   `main.yaml`: The unified, production-ready ESPHome configuration containing all system entities, BLE handshake hooks, safety locks, scripts, and web interfaces.
*   `GEMINI.md`: Development workspace metadata, linking to specification plans.
*   `generate_plans.py` / `update_files.py`: Project tooling and helper scripts to coordinate, test, and update specifications across the development cycle.
*   `specs/`: Comprehensive architectural specifications, checklists, BLE protocol contracts, and validation plans broken down by features (`001-placas-induccion` to `011-ble-proxy`).

---

## 🔌 Hardware Requirements

*   **Microcontroller:** ESP32 DevKitC or any ESP32 board capable of Wi-Fi + BLE.
*   **Target Device:** BLE-enabled induction cooktop matching the defined BLE contracts.
*   **Framework Requirement:** `esp-idf` (configured in `main.yaml`) is required rather than Arduino core to handle simultaneous BLE tracking, Wi-Fi, and heavy encryption components without performance bottlenecks.

---

## 🛠️ Configuration & Installation

### 1. Prerequisites

Make sure you have [ESPHome](https://esphome.io/guides/install.html) installed on your system. You can install it via Python's pip:

```bash
pip install esphome
```

### 2. Secrets Configuration

To protect sensitive keys, credentials, and hardware MACs, this project references standard ESPHome secrets. Create a `secrets.yaml` file in the root directory alongside `main.yaml`:

```yaml
# secrets.yaml
wifi_ssid: "YOUR_WIFI_SSID"
wifi_password: "YOUR_WIFI_PASSWORD"

# Induction Plate Connection
induction_plate_mac: "88:12:AC:43:C5:47" # Replace with your cooktop's actual BLE MAC
induction_plate_pin: "1234"              # Replace with your cooktop's BLE PIN

# Security Keys
api_encryption_key: "GENERATE_A_BASE64_KEY_HERE"
ota_password: "CHOOSE_AN_OTA_PASSWORD_HERE"
```

### 3. Compilation & Deployment

Verify that the ESPHome configuration matches your environment rules:

```bash
# Validate configuration and verify syntactical correctness
esphome config main.yaml
```

Once validated, compile and flash the firmware onto your ESP32 board connected via USB:

```bash
# Compile and flash locally via USB
esphome run main.yaml
```

For subsequent updates, you can use OTA (Over-The-Air) updating wirelessly as long as the device is connected to your Wi-Fi:

```bash
# Update Over-The-Air
esphome run main.yaml --device <ESP32_IP_ADDRESS_OR_HOSTNAME>
```

---

## 📝 BLE Protocol & Payload Contracts

This integration communicates with the induction plate using the following service and characteristic mapping:

*   **Service UUID:** `0000a00a-0000-1000-8000-00805f9b34fb`
*   **Authentication Characteristic (Write PIN):** `0000b004-0000-1000-8000-00805f9b34fb`
*   **Service Activation Characteristic (Activation):** `0000b002-0000-1000-8000-00805f9b34fb`
    *   *Payload:* `[0x00, 0x01]` to initialize the control session.
*   **Notification Characteristic (Read-Only State):** `0000b003-0000-1000-8000-00805f9b34fb`
    *   *Payload Decodes:* Updates the individual sensor template state for Pequenya, Mediana, and Grande by parsing the high nibbles of bytes 0, 1, and 2 respectively.
*   **Polling Characteristic (Read State):** `0000b001-0000-1000-8000-00805f9b34fb`
    *   Polled every `10s` to synchronize local states in case notifications are delayed or lost.
*   **Control Characteristic (Write Commands):** `0000b002-0000-1000-8000-00805f9b34fb`
    *   Command Payload Format: `[Intensity, Plate_ID]`
        *   `Intensity`: Hex value between `0x00` and `0x09`.
        *   `Plate_ID`:
            *   `0x01` ➔ Placa Pequenya (Small)
            *   `0x02` ➔ Placa Mediana (Medium)
            *   `0x03` ➔ Placa Grande (Large)

---

## 🚀 Development & Specifications Lifecycle

This repository follows a strict, specification-driven development paradigm (SpecKit). Major features are thoroughly researched, specified, and mapped out under individual subdirectories in `specs/` before implementation:

*   `spec.md`: High-level requirements, user stories, edge cases, and success metrics.
*   `plan.md`: Step-by-step implementation strategy, system configurations, and validation plans.
*   `tasks.md`: Incremental checklists tracking progress for specific implementation chunks.
*   `contracts/`: Precise definitions of BLE, API, or data model contracts.

This structure allows anyone to easily trace why specific configuration designs, script modes, or handshake intervals were selected.

---

## 📄 License

This project is open-source and licensed under the [MIT License](LICENSE). Feel free to customize, modify, and distribute for your own personal or commercial smart home integrations.
