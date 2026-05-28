import os
import json

base_dir = "/home/lgarrido/proyectosmios/ESPHomePlacaInduccion"

specs = {
    "001-placas-induccion": {
        "summary": "Establish WiFi connection to 'DOMOTICACASA', sync time via SNTP, and establish a BLE client connection to 'ble_client_rak' (MAC configurable).",
        "research": "Use ESPHome `wifi`, `time` (sntp), and `ble_client` components. The MAC address will be parameterized using ESPHome `substitutions` block.",
        "data_model": "- **Substitutions**: `ble_mac_address`\n- **Entities**: WiFi connection state, BLE connection state, SNTP time.",
        "contracts": "- **BLE Client MAC**: `${ble_mac_address}`\n- **Time**: SNTP Server.",
        "quickstart": "Deploy the `001_placas_induccion.yaml` package which includes wifi, time, and ble_client configurations."
    },
    "002-app-logging-info": {
        "summary": "Configure global logging level to INFO for all actions ensuring visibility without verbose debug data.",
        "research": "Use ESPHome `logger` component configured with `level: INFO`. Care must be taken to ensure no sensitive info is logged.",
        "data_model": "N/A - Configuration only.",
        "contracts": "- **Logger**: `level: INFO`",
        "quickstart": "Include the `002_app_logging_info.yaml` package containing the logger configuration."
    },
    "003-ble-service-id": {
        "summary": "Define and connect to the specific induction plate BLE service UUID `0000a00a-0000-1000-8000-00805f9b34fb`.",
        "research": "Use ESPHome `ble_client` with `service_uuid` parameter to restrict discovery and binding.",
        "data_model": "- **BLE Service UUID**: `0000a00a-0000-1000-8000-00805f9b34fb`",
        "contracts": "- **Service UUID**: `0000a00a-0000-1000-8000-00805f9b34fb`",
        "quickstart": "Include the `003_ble_service_id.yaml` package extending the BLE client."
    },
    "004-ble-auth-sequence": {
        "summary": "Perform a 2-step BLE authentication handshake writing an access PIN followed by an activation value upon connection.",
        "research": "Use ESPHome `on_connect` automation within `ble_client`. Step 1: `ble_write` PIN to `0000b004-...`. Delay or wait for response, Step 2: `ble_write` 0x01 to `0000b002-...`.",
        "data_model": "- **Substitutions**: `access_pin` (default: '33333333')",
        "contracts": "- **Characteristic PIN**: `0000b004-0000-1000-8000-00805f9b34fb`\n- **Characteristic Activate**: `0000b002-0000-1000-8000-00805f9b34fb`",
        "quickstart": "Include the `004_ble_auth_sequence.yaml` package handling the connection trigger."
    },
    "005-induction-plate-sensors": {
        "summary": "Expose 3 intensity sensors for the induction plates by subscribing to BLE notifications and polling every 10s.",
        "research": "Use `ble_client` sensor component with `characteristic_uuid: 0000b003-...` for notifications. Use an `interval` component to perform a `ble_read` on `0000b001-...` every 10s. Use lambdas to extract values: `(x[n] >> 4) & 0x0F`.",
        "data_model": "- **Sensors**: Placa pequenya, Placa Mediana, Placa Grande (type: sensor, unit: None, accuracy_decimals: 0)",
        "contracts": "- **Characteristic Notify**: `0000b003-0000-1000-8000-00805f9b34fb`\n- **Characteristic Poll**: `0000b001-0000-1000-8000-00805f9b34fb`",
        "quickstart": "Include the `005_induction_plate_sensors.yaml` package containing the sensors and polling logic."
    },
    "006-device-reboot-management": {
        "summary": "Provide a manual reboot button via the Home Assistant dashboard and schedule a daily automatic reboot.",
        "research": "Use ESPHome `button` component with platform `restart` for manual control. Use `time` component with `on_time` automation for daily scheduled reboots (e.g., at 03:00 AM).",
        "data_model": "- **Button**: Manual Reboot\n- **Automation**: Daily reboot schedule.",
        "contracts": "- **Action**: `button.press` -> `restart`",
        "quickstart": "Include the `006_device_reboot_management.yaml` package for the reboot functionality."
    },
    "007-induction-plate-intensity": {
        "summary": "Control the intensity of the three plates via BLE writes sending a two-byte array [level, plate_id], restricted by the plate's lock state.",
        "research": "Use ESPHome `number` components (range 0-9) for each plate. In their `on_value` action, check the corresponding lock global and block ALL adjustments if locked. Otherwise, use `ble_client.ble_write` to send `[x, plate_id]` to `0000b002-...`. Plate IDs: 0x01, 0x02, 0x03.",
        "data_model": "- **Numbers**: Placa pequenya Intensity, Placa Mediana Intensity, Placa Grande Intensity (range: 0-9)\n- **Dependency**: Blocked by plate lock state.",
        "contracts": "- **Characteristic Write**: `0000b002-0000-1000-8000-00805f9b34fb`",
        "quickstart": "Include the `007_induction_plate_intensity.yaml` package for the intensity controls."
    },
    "010-induction-plate-unlock": {
        "summary": "Add a security layer where each plate is locked by default and requires an 'Unlock' switch before increasing intensity. Locking or unlocking a plate automatically resets its intensity to 0. A 30s timeout automatically locks the plate when intensity is 0.",
        "research": "Use ESPHome `globals` (bool, init: true) and template switches for Unlock status. Intercept `set_action` in `number` components. Both `turn_on_action` and `turn_off_action` on switches reset intensity to 0 and send BLE command. ESPHome scripts handle the 30s auto-lock timeout.",
        "data_model": "- **Globals**: `pequenya_locked`, `mediana_locked`, `grande_locked` (bool)\n- **Entities**: Unlock switches. Both ON and OFF transitions reset intensity to 0.\n- **Scripts**: 30s auto-lock timers.",
        "contracts": "N/A - Internal logic.",
        "quickstart": "Toggle the Unlock switches in the dashboard before increasing intensity. Toggling a switch or leaving intensity at 0 for 30s immediately stops/locks the plate."
    },
    "011-ble-proxy": {
        "summary": "Configure ESP32 BLE Stack and Enable Bluetooth Active Proxy in ESPHome to allow Home Assistant to utilize the device as an active Bluetooth antenna.",
        "research": "Configure the `esp32_ble` component with `max_connections: 4` to handle concurrent `ble_client` and `bluetooth_proxy` connections. Configure `bluetooth_proxy` with `active: true`.",
        "data_model": "N/A - Configures underlying BLE subsystem.",
        "contracts": "- **BLE Connections**: `max_connections: 4` (3 slots for proxy + 1 slot for client)\n- **BLE Proxy**: `active: true`",
        "quickstart": "No new physical entity is created in ESPHome, but the proxy service is automatically discovered by Home Assistant's Bluetooth integration."
    }
}

plan_template = """# Implementation Plan: {branch}

**Branch**: `{branch}` | **Date**: 2026-05-24 | **Spec**: [link](spec.md)

**Input**: Feature specification from `specs/{branch}/spec.md`

## Summary

{summary}

## Technical Context

**Language/Version**: ESPHome YAML, ESP-IDF framework, C++ (lambdas)
**Primary Dependencies**: ESPHome Core, Home Assistant Native API
**Storage**: N/A
**Testing**: ESPHome configuration validation, real hardware test.
**Target Platform**: ESP32 (esp32dev)
**Project Type**: IoT firmware configuration
**Performance Goals**: Fast BLE connection, responsive controls (<500ms).
**Constraints**: Concurrent WiFi & BLE on ESP32, Logging level INFO.
**Scale/Scope**: Single device integration for home automation.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Principle I: ESPHome-Native & YAML-Driven
- [x] Principle II: Home Assistant Integration
- [x] Principle III: Robust Connectivity
- [x] Principle IV: Modular Configuration
- [x] Principle V: Security & Local Control

## Project Structure

### Documentation (this feature)

```text
specs/{branch}/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
packages/
└── {package_name}.yaml
```

**Structure Decision**: Using modular ESPHome packages (`packages/` directory) to separate logical concerns and maintain maintainability, aligned with Constitution Principle IV.
"""

research_template = """# Phase 0: Research

## Investigation
{research}

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
"""

data_model_template = """# Phase 1: Data Model

## Entities
{data_model}

## Home Assistant Native API
All entities defined will be automatically exposed to Home Assistant via the native API component.
"""

quickstart_template = """# Quickstart

{quickstart}

1. Include the package in your main ESPHome YAML file:
```yaml
packages:
  {package_name}: !include packages/{package_name}.yaml
```
2. Compile and run: `esphome run main.yaml`
"""

contracts_template = """# Contracts

## BLE Interface
{contracts}
"""

for branch, data in specs.items():
    spec_dir = os.path.join(base_dir, "specs", branch)
    
    # Calculate package name from branch (e.g. 001-placas-induccion -> 001_placas_induccion)
    package_name = branch.replace('-', '_')
    
    # Plan
    plan_path = os.path.join(spec_dir, "plan.md")
    plan_content = plan_template.format(branch=branch, summary=data["summary"], package_name=package_name)
    with open(plan_path, "w") as f:
        f.write(plan_content)
        
    # Research
    research_path = os.path.join(spec_dir, "research.md")
    research_content = research_template.format(research=data["research"])
    with open(research_path, "w") as f:
        f.write(research_content)
        
    # Data Model
    data_model_path = os.path.join(spec_dir, "data-model.md")
    data_model_content = data_model_template.format(data_model=data["data_model"])
    with open(data_model_path, "w") as f:
        f.write(data_model_content)
        
    # Quickstart
    quickstart_path = os.path.join(spec_dir, "quickstart.md")
    quickstart_content = quickstart_template.format(quickstart=data["quickstart"], package_name=package_name)
    with open(quickstart_path, "w") as f:
        f.write(quickstart_content)
        
    # Contracts
    contracts_dir = os.path.join(spec_dir, "contracts")
    os.makedirs(contracts_dir, exist_ok=True)
    contracts_path = os.path.join(contracts_dir, "ble_interface.md")
    contracts_content = contracts_template.format(contracts=data["contracts"])
    with open(contracts_path, "w") as f:
        f.write(contracts_content)

print("Finished generating all files.")
