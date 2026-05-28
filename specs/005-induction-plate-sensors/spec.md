# Feature Specification: Induction Plate Sensors

**Feature Branch**: `005-induction-plate-sensors`

**Created**: 2026-05-24

**Status**: Draft

**Input**: User description: "The system has three sensors with the current intensisty of the three induction plates (\"Placa pequenya\", \"Placa Mediana\" and \"Placa Grande\"). There are two ways to get the current value of each induction plate. First one in to subcribe to the BLE characteristic 0000b003-0000-1000-8000-00805f9b34fb. \"Placa pequenya\" can be read with this code: \" uint8_t placa1 = (x[0] >> 4) & 0x0F\". \"Placa Mediana\" can be read with this code: \"uint8_t placa2 = (x[1] >> 4) & 0x0F\". \"Placa Grande\" can be rdad with this code: \"uint8_t placa3 = (x[2] >> 4) & 0x0F\". Second way to read the current value of each induction plate is to pool, every 10 seconds (to be configurable in a global variable) the BLE chararacteristic 0000b001-0000-1000-8000-00805f9b34fb. Logic to extrac the intensity value is the same as for first method."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Real-time Intensity Monitoring (Priority: P1)

As a user, I want to see the real-time intensity of my three induction plates in Home Assistant so that I can monitor my energy usage and cooking progress.

**Why this priority**: Core monitoring capability of the application.

**Independent Test**: Turn on an induction plate and verify that the corresponding sensor in Home Assistant ("Placa pequenya", "Placa Mediana", or "Placa Grande") updates its value based on the BLE notifications received.

**Acceptance Scenarios**:

1. **Given** a connected BLE client, **When** the device receives a notification from characteristic `0000b003-0000-1000-8000-00805f9b34fb`, **Then** it MUST extract the intensity values for all three plates using the specified bitwise logic and update the corresponding sensors.
2. **Given** the extraction logic, **When** data byte `x[n]` is processed, **Then** the result MUST be `(x[n] >> 4) & 0x0F`.

---

### User Story 2 - Periodic Status Polling (Priority: P2)

As a user, I want the device to periodically poll the induction plate status so that I have a fallback monitoring method in case notifications are missed or not supported by the current state.

**Why this priority**: Provides robustness and ensures data consistency even without frequent notifications.

**Independent Test**: Disable notifications or wait for the polling interval (default 10s) and verify that the sensors update after a read from characteristic `0000b001-0000-1000-8000-00805f9b34fb`.

**Acceptance Scenarios**:

1. **Given** a connected BLE client, **When** the polling interval (default 10s) elapses, **Then** the device MUST read characteristic `0000b001-0000-1000-8000-00805f9b34fb` and update all three sensors.

---

### User Story 3 - Configurable Polling Interval (Priority: P3)

As a user, I want to be able to change how often the device polls the induction plates so that I can balance data freshness with network/battery efficiency.

**Why this priority**: Enhances flexibility for different user needs.

**Independent Test**: Change the polling interval variable (e.g., to 30s) and verify that the device polls at the new rate.

**Acceptance Scenarios**:

1. **Given** a new polling interval in the configuration, **When** the device is running, **Then** it MUST poll the BLE characteristic at the specified frequency.

---

### Edge Cases

- **Invalid Data Length**: What happens if the BLE packet is shorter than 3 bytes? (The system must log a warning and ignore the update).
- **Communication Timeout**: How to handle a failed poll? (Log the error and retry on the next interval).
- **Redundant Updates**: If both notification and polling provide the same value, ensure only significant changes or periodic heartbeats are sent to Home Assistant to reduce traffic.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST expose three sensors: "Placa pequenya", "Placa Mediana", and "Placa Grande".
- **FR-002**: System MUST subscribe to BLE notifications for characteristic `0000b003-0000-1000-8000-00805f9b34fb`.
- **FR-003**: System MUST poll BLE characteristic `0000b001-0000-1000-8000-00805f9b34fb` at a configurable interval (default: 10 seconds).
- **FR-004**: System MUST extract intensity values using the bitwise operation `(byte >> 4) & 0x0F` for each plate index (0 for small, 1 for medium, 2 for large).
- **FR-005**: System MUST update sensor states in Home Assistant whenever a new valid value is received via either method.

### Key Entities *(include if feature involves data)*

- **Induction Plate Sensor**: A numerical sensor representing the current intensity level (0-15) of a specific plate.
- **Poll Timer**: A global or device-specific configuration for the periodic reading interval.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Sensors update within 1 second of a BLE notification being received.
- **SC-002**: Periodic polling occurs within +/- 1 second of the configured interval.
- **SC-003**: Extraction logic correctly handles values from 0 to 15.

## Assumptions

- **Data Alignment**: The 3 bytes `x[0]`, `x[1]`, and `x[2]` in the BLE response directly correspond to the three plates in the specified order.
- **ESPHome Sensor Type**: The intensities are represented as dimensionless integer sensors in Home Assistant.
