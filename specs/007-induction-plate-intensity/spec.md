# Feature Specification: Induction Plate Intensity Control

**Feature Branch**: `007-induction-plate-intensity`

**Created**: 2026-05-24

**Status**: Draft

**Input**: User description: "The system is able to control the intensity of the three induction plates (\"Placa pequenya\", \"Placa Mediana\" and \"Placa Grande\") by writting in the BLE characteristic 0000b002-0000-1000-8000-00805f9b34fb a two bytes value. The first byte from 0x00 to 0x09 indicates the intensity level beeing 0x00 turning off the induction plate. the sectond byte indicates the plate beeing 0x01 for \"Placa pequenya\", 0x02 for \"Placa Mediana\" and 0x03 for \"Placa Grande\"."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Adjust Plate Intensity (Priority: P1)

As a cook, I want to set the heat level of a specific induction plate so that I can control the cooking temperature for my meal.

**Why this priority**: This is the core functionality of the induction cooktop.

**Independent Test**: Can be tested by selecting "Placa Mediana" and setting level 5, then verifying the hardware reflects the correct intensity.

**Acceptance Scenarios**:

1. **Given** the device is connected, **When** the user sets "Placa pequenya" to level 3, **Then** the system should send the command [0x03, 0x01] to the specified BLE characteristic.
2. **Given** the device is connected, **When** the user sets "Placa Grande" to level 9, **Then** the system should send the command [0x09, 0x03] to the specified BLE characteristic.

---

### User Story 2 - Turn Off a Plate (Priority: P1)

As a cook, I want to quickly turn off an induction plate once cooking is finished to ensure safety and prevent overcooking.

**Why this priority**: Essential for safety and basic operation.

**Independent Test**: Can be tested by setting any active plate to level 0 and verifying it turns off.

**Acceptance Scenarios**:

1. **Given** "Placa Mediana" is at level 4, **When** the user sets it to level 0, **Then** the system should send the command [0x00, 0x02] to the specified BLE characteristic.


### User Story 3 - Adjust Plate Intensity is possibly only when plate is unclocked (Priority: P1)

As a cook, I want to be able to adjust induction plate to a specific intensity only if the plate is unlocked

**Why this priority**: Essential for safety and basic operation.

**Independent Test**: Can be tested by locking a plate and setting any active plate to level 1 and verifying its intensity does not change

**Acceptance Scenarios**:

1. **Given** "Placa Mediana" is locked, **When** the user sets it to level 3, **Then** the system should NOT send the command [0x00, 0x02] to the specified BLE characteristic.

---

### Edge Cases

- **What happens if an invalid intensity level is requested?** The system should clamp the value to the range 0x00-0x09 or ignore the request.
- **What happens if an invalid plate ID is requested?** The system should prevent sending commands for plate IDs other than 0x01, 0x02, or 0x03.
- **What happens if the BLE connection is lost during a change?** The system should notify the user that the command was not sent and attempt to reconnect or retry.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST support intensity control for three distinct plates: "Placa pequenya", "Placa Mediana", and "Placa Grande".
- **FR-002**: System MUST support 10 levels of intensity (0 to 9) for each plate.
- **FR-003**: System MUST disable intensisty level component if the plate is locked
- **FR-004**: System MUST NOT translate the selected intensity level (0-9) into the first byte of a 2-byte BLE command if the plate is locked
- **FR-005**: System MUST translate the selected intensity level (0-9) into the first byte of a 2-byte BLE command.
- **FR-006**: System MUST map plate names to specific IDs: 0x01 for "Placa pequenya", 0x02 for "Placa Mediana", and 0x03 for "Placa Grande".
- **FR-007**: System MUST write the 2-byte command (Intensity, PlateID) to the BLE characteristic `0000b002-0000-1000-8000-00805f9b34fb`.
- **FR-008**: Level 0 MUST be treated as "Off" for the target plate.

### Key Entities *(include if feature involves data)*

- **Induction Plate**: Represents a physical heating element with a name, ID, and current intensity level.
- **Intensity Command**: A 2-byte data structure used to communicate with the hardware via BLE.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Commands reach the BLE characteristic within 200ms of user input (assuming active connection).
- **SC-002**: 100% accuracy in mapping plate names to the correct byte IDs (0x01, 0x02, 0x03).
- **SC-003**: 100% accuracy in mapping intensity levels 0-9 to the correct byte values (0x00-0x09).
- **SC-004**: Visual feedback on the dashboard reflects the new intensity level within 500ms of a successful write.

## Assumptions

- The BLE characteristic `0000b002-0000-1000-8000-00805f9b34fb` supports write operations.
- The user is already authenticated and connected to the device via BLE.
- The hardware correctly interprets the 2-byte values as defined.
