# Feature Specification: Induction Plate Unlock Security

**Feature Branch**: `010-induction-plate-unlock`

**Created**: 2026-05-26

**Status**: Draft

**Input**: User description: "I want to add security to the system. Each plate has an unlock switch. By default, when starting each switch is locked. Only once a plate has been uncloked it is possible to increase this plate intensity."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Unlock Plate to Enable Control (Priority: P1)

As a cook, I want to unlock a specific induction plate so that I can start adjusting its heat level, preventing accidental activations by myself or others.

**Why this priority**: Core security requirement to prevent unauthorized or accidental use.

**Independent Test**: Can be fully tested by attempting to increase "Placa Mediana" intensity while locked (it should fail), then pressing "Unlock" and verifying intensity can now be increased.

**Acceptance Scenarios**:

1. **Given** "Placa pequenya" is locked, **When** the user attempts to increase its intensity, **Then** the intensity level MUST remain at its current value (usually 0).
2. **Given** "Placa pequenya" is locked, **When** the user clicks the "Unlock" switch for this plate, **Then** the system MUST transition the plate to an "Unlocked" state, force intensity 0 and allow later intensity increases.

---

### User Story 2 - Default Locked State on Startup (Priority: P1)

As a safety-conscious homeowner, I want the system to always start in a locked state after a power cycle or reboot so that the induction plates cannot be turned on without intentional user interaction.

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Reboot the device and verify that all plates ("Placa pequenya", "Placa Mediana", "Placa Grande") are in the "Locked" state immediately upon system availability.

**Acceptance Scenarios**:

1. **Given** the device has just finished booting, **When** the dashboard is accessed, **Then** all plate security status indicators MUST show "Locked".

---

### User Story 3 - Change Locked State(Priority: P1)

As a safety-conscious homeowner, when I manually lock a plate I want to turn it off. Intensity level must be changed to 0

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Can be fully tested by attempting to lock "Placa pequenya", then Intensisty level chnages to 0.

**Acceptance Scenarios**:

1. **Given** "Placa pequenya" is turned on, **When** I press "Placa pequenya" lock button , **Then** "Placa pequenya" intensity level is changed to 0


---

### User Story 4 - Timeout to lock a plate (Priority: P1)

As a safety-conscious homeowner, when a plate intensity changes to 0 the "lock-timeout" for that plate is set to 30 seconds and starts decreasing

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Can be fully tested by attempting to set "Placa Mediana" intensity to 0, then the lock-timeout is set to 30 seconds and starts decreasing

**Acceptance Scenarios**:

1. **Given** "Placa Mediana" is unlocked, **When** "Placa Mediana" intensity is set to 0, **Then** "lock-timeout" for "Placa Mediana" is set to 30 seconds and starts decreasing

---


### User Story 5 - Change to Locked State after "lock-timeout" expires (Priority: P1)

As a safety-conscious homeowner, when a plate "lock-timeout" expires, the plate is locked

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Can be fully tested by attempting to keep "Placa Mediana" intensity to 0 for 30 seconds, then it automatically locked

**Acceptance Scenarios**:

1. **Given** "Placa Mediana" is unlocked and "Placa Mediana" intensity is 0, **When** a timeout of 30 seconds expires, **Then** the plates is locked

---

### Edge Cases

- **Decrease/Stop while Locked**: Should a user be able to turn OFF a plate or decrease its heat if it somehow becomes locked? (Assumption: Decreasing or Stopping should always be allowed for safety; only "Increasing" requires the unlock).
- **Multiple Plates**: Unlocking one plate MUST NOT unlock the others.
- **BLE Disconnection**: If the device reboots due to a crash or OTA, it must return to the safe (Locked) state regardless of the previous state.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST initialize the security state of all induction plates ("Placa pequenya", "Placa Mediana", "Placa Grande") to "Locked" upon every boot or reboot.
- **FR-002**: System MUST provide a dedicated "Unlock" entity (e.g., a switch or toggle) for each of the three plates.
- **FR-003**: System MUST intercept requests to increase the intensity level of any plate.
- **FR-004**: System MUST allow an intensity increase ONLY IF the target plate is currently in the "Unlocked" state.
- **FR-005**: System MUST allow "Decrease" and "Stop" (intensity 0) actions even if the plate is in the "Locked" state (Safety Override).
- **FR-006**: System MUST change a plate intensity level to 0 when the lock button is pressed for that plate
- **FR-007**: System MUST change a plate intensity level to 0 when the unlock button is pressed for that plate
- **FR-008**: System MUST provide visual feedback in Home Assistant for the current Lock/Unlock status of each plate.
- **FR-009**: System MUST start a timeout "lock-timeout" for each plate each time it is stopped (intensity 0)
- **FR-010**: System MUST lock each plate when "lock-timeout" expires

### Key Entities *(include if feature involves data)*

- **Security Lock**: A boolean state for each plate representing whether it is protected (Locked) or ready for control (Unlocked).
- **Induction Plate**: The existing plate entity which now has a dependency on the Security Lock state for intensity increases.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of power-on events result in all plates being initialized to the "Locked" state.
- **SC-002**: 0% of attempts to increase intensity from any level (e.g., 0 to 1, or 4 to 5) succeed while the plate is "Locked".
- **SC-003**: The "Unlock" action completes and updates the UI state within 500ms under normal operating conditions.
- **SC-004**: Visual indicators correctly reflect the lock state within 500ms of a state change.

## Assumptions

- **Persistent State**: The "Unlocked" state is volatile and will reset to "Locked" on any device reboot (as per FR-001).
- **User Interface**: Home Assistant will be the primary interface for triggering the "Unlock" action and viewing status.
- **Intensity Mapping**: "Increasing intensity" specifically refers to the user-triggered actions (e.g., clicking "+" button or setting a higher value in a `number` entity).
- **Manual Lock**: While not explicitly requested, a "Lock" action should also be provided for manual security activation.
