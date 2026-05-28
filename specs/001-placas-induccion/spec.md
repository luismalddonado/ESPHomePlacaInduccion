# Feature Specification: Induction Plate Integration (placasinduccion)

**Feature Branch**: `001-placas-induccion`

**Created**: 2026-05-24

**Status**: Draft

**Input**: User description: "The application is called placasinduccion. It must connect to a WIFI called DOMOTICACASA. Needs to connect to a BLE client with MAC 88:12:AC:43:C5:47 (mac configurable) and with id ble_client_rak. And needs to have clock synchronized using snto protocol"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Automatic Network & Time Sync (Priority: P1)

As a user, I want my induction plate device to automatically connect to my home network and synchronize its internal clock so that it can perform time-dependent tasks accurately.

**Why this priority**: Core functionality required for any network-dependent or scheduled operations.

**Independent Test**: Power on the device and verify it connects to the "DOMOTICACASA" WiFi and the logs show successful SNTP time synchronization.

**Acceptance Scenarios**:

1. **Given** the device is powered on, **When** the "DOMOTICACASA" WiFi is available, **Then** the device MUST establish a connection within 30 seconds.
2. **Given** a stable WiFi connection, **When** the SNTP server is reachable, **Then** the device MUST synchronize its clock within 60 seconds of boot.

---

### User Story 2 - BLE Client Connection (Priority: P2)

As a user, I want the device to connect to a specific BLE device so that it can exchange data with the induction plate hardware.

**Why this priority**: Critical for the primary purpose of the application (monitoring/controlling the induction plate via BLE).

**Independent Test**: Verify the device logs show a successful connection to the BLE client with ID `ble_client_rak` and MAC `88:12:AC:43:C5:47`.

**Acceptance Scenarios**:

1. **Given** the device is powered and WiFi is connected, **When** the BLE client `88:12:AC:43:C5:47` is in range, **Then** the device MUST establish a stable BLE connection.
2. **Given** a lost BLE connection, **When** the BLE client comes back into range, **Then** the device MUST automatically attempt to reconnect.

---

### User Story 3 - Configurable BLE MAC (Priority: P3)

As a user, I want to be able to change the target BLE MAC address without modifying the core logic so that I can easily swap hardware if needed.

**Why this priority**: Enhances maintainability and flexibility.

**Independent Test**: Change the MAC address in the configuration (e.g., via a substitution) and verify the device attempts to connect to the new MAC.

**Acceptance Scenarios**:

1. **Given** a new MAC address is provided in the configuration, **When** the device is reflashed/rebooted, **Then** it MUST attempt to connect to the new MAC instead of the old one.

---

### Edge Cases

- **WiFi Disconnection**: How does the device behave when WiFi is lost? (It should retry and maintain local BLE operations if possible).
- **BLE Client Unavailable**: How does the system handle the BLE client being powered off? (It must log the error and retry periodically).
- **SNTP Failure**: What happens if the time cannot be synced? (The device should continue to function but may flag time-related data as invalid).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST connect to the WiFi SSID "DOMOTICACASA".
- **FR-002**: System MUST implement an SNTP client for time synchronization.
- **FR-003**: System MUST establish a BLE client connection with the ID "ble_client_rak".
- **FR-004**: System MUST allow the BLE MAC address `88:12:AC:43:C5:47` to be configurable (in a ESP Home Global variable).
- **FR-005**: System MUST automatically reconnect to WiFi and BLE after power loss or signal interruption.
- **FR-006**: System MUST expose connection status (WiFi, BLE, SNTP) to Home Assistant.
- **FR-006**: System MUST by named placasinduccion

### Key Entities *(include if feature involves data)*

- **BLE Client (ble_client_rak)**: Represents the remote induction plate device, identified by its MAC address.
- **Network Connection**: Represents the WiFi link to the local network.
- **Time Provider**: Represents the SNTP service providing synchronized network time.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Device establishes WiFi connection within 30 seconds of power-on in 95% of attempts.
- **SC-002**: SNTP time sync is achieved within 60 seconds of obtaining a network connection.
- **SC-003**: BLE connection to the target device is established within 20 seconds of the device becoming available.
- **SC-004**: Users can change the BLE MAC address via a single configuration ESP Home global variable.

## Assumptions

- **Target Hardware**: The device is an ESP32 using framework esp-idf capable of concurrent WiFi and BLE operations.
- **Network Environment**: The "DOMOTICACASA" network provides DHCP and access to public SNTP servers (or a local gateway SNTP).
- **BLE Compatibility**: The target BLE device at `88:12:AC:43:C5:47` follows standard BLE protocols compatible with ESPHome.
