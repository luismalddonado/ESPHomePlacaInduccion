# Feature Specification: Induction Plate Unlock Security

**Feature Branch**: `010-induction-plate-unlock`

**Created**: 2026-05-26

**Status**: Draft

**Input**: User description: "I want to add security to the system. There is a common lock switch. By default, when starting the switch is locked. Only once the switch is uncloked it is possible to increase  the plates intensity."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Unlock Plate to Enable Control (Priority: P1)

As a cook, I want to unlock the plates so that I can start adjusting each plate heat level, preventing accidental activations by myself or others.

**Why this priority**: Core security requirement to prevent unauthorized or accidental use.

**Independent Test**: Can be fully tested by attempting to increase "Placa Mediana" intensity while lock switch is is turned on (it should fail), then pressing "Unlock" and verifying intensity can now be increased.

**Acceptance Scenarios**:

1. **Given** "Lock" switch  is turned on, **When** the user attempts to increase its intensity, **Then** the intensity level MUST remain at its current value (usually 0).
2. **Given** "Lock" switch  is turned on, **When** the user clicks the "Unlock" switch for this plate, **Then** the system MUST transition the plate to an "Unlocked" state, force intensity 0 and allow later intensity increases.

---

### User Story 2 - Default Locked State on Startup (Priority: P1)

As a safety-conscious homeowner, I want the system to always start with the lock switch locked state after a power cycle or reboot so that the induction plates cannot be turned on without intentional user interaction.

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Reboot the device and verify that the "Lock" switch is turned on immediately upon system availability.

**Acceptance Scenarios**:

1. **Given** the device has just finished booting, **When** the dashboard is accessed, **Then** the lock switch MUST be turned on

---

### User Story 3 - Change Locked State(Priority: P1)

As a safety-conscious homeowner, when I manually turn on the "Lock" switch I want to turn off all plates. Intensity level for all plates must be changed to 0

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Can be fully tested by attempting to turon on the "Lock" switch , then Intensisty of all plates level changes to 0.

**Acceptance Scenarios**:

1. **Given** "Placa pequenya" is turned on, **When** I the "Lock" switch  is turned on , **Then** "Placa pequenya" intensity level is changed to 0


---

### User Story 4 - Timeout to lock a plate (Priority: P1)

As a safety-conscious homeowner, when all plates intensities changes to 0 the general "lock-timeout" is set to 30 seconds and starts decreasing

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Can be fully tested by attempting to set all plates intensity to 0, then the lock-timeout is set to 30 seconds and starts decreasing

**Acceptance Scenarios**:

1. **Given** "Placa Grande" intensity is greather than 0, **When** "Placa Grande" intensity is set to 0.   "Placa Mediana" and "Placa Pequenya" intensity was allready 0, **Then** "lock-timeout"  is set to 30 seconds and starts decreasing
2. **Given** "Placa Mediana" intensity is greather than 0, **When** "Placa Mediana" intensity is set to 0. "Placa Grande"  and "Placa Pequenya" intensity was allready 0, **Then** "lock-timeout"  is set to 30 seconds and starts decreasing
3. **Given** "Placa Pequenya" intensity is greather than 0, **When** "Placa Pequenya" intensity is set to 0. "Placa Grande"  and "Placa Mediana" intensity was allready 0, **Then** "lock-timeout"  is set to 30 seconds and starts decreasing

---


### User Story 5 - Change to Locked State after "lock-timeout" expires (Priority: P1)

As a safety-conscious homeowner, when the "lock-timeout" expires, the "Lock" switch is turned on

**Why this priority**: Essential for hardware safety and preventing fire hazards after power restoration.

**Independent Test**: Can be fully tested by attempting to keep "Placa Mediana" intensity to 0 for 30 seconds, then the "Lock" switch is turned on

**Acceptance Scenarios**:

1. **Given** "Lock" switch is turned off and "Placa Grande", "Placa Mediana" and "Placa Pequenya" intensity is 0, **When** a timeout of 30 seconds expires, **Then** the "Lock" switch is turned on

---

### Edge Cases

- **Decrease/Stop while Locked**: Should a user be able to turn OFF a plate or decrease its heat if it somehow becomes locked? (Assumption: Decreasing or Stopping should always be allowed for safety; only "Increasing" requires the unlock).
- **BLE Disconnection**: If the device reboots due to a crash or OTA, it must return to the safe (Locked) state regardless of the previous state.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST initialize the security state.  The "Lock" switch is turned on upon every boot or reboot.
- **FR-002**: System MUST provide a dedicated global "Unlock" entity (e.g., a switch or toggle)
- **FR-003**: System MUST intercept requests to increase the intensity level of any plate.
- **FR-004**: System MUST allow an intensity increase ONLY IF the "Lock" switch is turned off.
- **FR-005**: System MUST allow "Decrease" and "Stop" (intensity 0) actions even if the "Lock" switch is turned on. (Safety Override).
- **FR-006**: System MUST change a plate intensity level to 0 when the lock button is pressed 
- **FR-007**: System MUST change a plate intensity level to 0 when the unlock button is pressed
- **FR-008**: System MUST provide visual feedback in Home Assistant for the current Lock/Unlock status
- **FR-009**: System MUST start a timeout "lock-timeout" each time all plates are stopped (intensity 0 for all plates)
- **FR-010**: System MUST turn on the "Lock" switch once the "lock-timeout" expires

### Key Entities *(include if feature involves data)*

- **Security Lock**: A boolean state representing whether the plates protected (Locked) or ready for control (Unlocked).
- **Induction Plate**: The existing plate entity which now has a dependency on the Security Lock state for intensity increases.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of power-on events result in all plates being initialized to the "Locked" state.
- **SC-002**: 0% of attempts to increase intensity from any level (e.g., 0 to 1, or 4 to 5) succeed while the lock switch is "Locked".
- **SC-003**: The "Unlock" action completes and updates the UI state within 500ms under normal operating conditions.
- **SC-004**: Visual indicators correctly reflect the lock state within 500ms of a state change.

## Assumptions

- **Persistent State**: The "Unlocked" state is volatile and will reset to "Locked" on any device reboot (as per FR-001).
- **User Interface**: Home Assistant will be the primary interface for triggering the "Unlock" action and viewing status.
- **Intensity Mapping**: "Increasing intensity" specifically refers to the user-triggered actions (e.g., clicking "+" button or setting a higher value in a `number` entity).
- **Manual Lock**: While not explicitly requested, a "Lock" action should also be provided for manual security activation.
