# Feature Specification: Induction Plate Controls

**Feature Branch**: `008-induction-plate-controls`

**Created**: 2026-05-24

**Status**: Draft

**Input**: User description: "To control the intensisty of each induction plate I needs three button. One to stop the induction plate (intensity 0x00). A second one to increase the intensity by 1 (from 0x00 to 0x09). A third one to decrease the intensity by 1. In total I need nine buttons."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Incremental Heat Control (Priority: P1)

As a cook, I want to gradually increase or decrease the heat of my induction plate so that I can precisely control the cooking process.

**Why this priority**: Precise heat management is the primary way users interact with the cooktop.

**Independent Test**: Can be tested by starting at level 3, clicking "Increase" once to reach level 4, and clicking "Decrease" once to return to level 3.

**Acceptance Scenarios**:

1. **Given** "Placa Mediana" is at level 2, **When** the user clicks the "Increase" button, **Then** the plate intensity should change to level 3.
2. **Given** "Placa Mediana" is at level 2, **When** the user clicks the "Decrease" button, **Then** the plate intensity should change to level 1.
3. **Given** "Placa Mediana" is at level 9, **When** the user clicks the "Increase" button, **Then** the intensity should remain at level 9.
4. **Given** "Placa Mediana" is at level 0, **When** the user clicks the "Decrease" button, **Then** the intensity should remain at level 0.

---

### User Story 2 - Instant Stop (Priority: P1)

As a cook, I want to immediately stop the heating of a plate with a single button press so that I can prevent boiling over or handle emergencies.

**Why this priority**: Safety and convenience.

**Independent Test**: Can be tested by setting a plate to level 5 and clicking the "Stop" button, verifying it goes to level 0 immediately.

**Acceptance Scenarios**:

1. **Given** "Placa Grande" is at level 5, **When** the user clicks the "Stop" button, **Then** the plate intensity should change to level 0.

---

### User Story 3 - Visual Feedback (Priority: P2)

As a user, I want to see the current intensity level updated in real-time as I press the buttons so that I am certain the command was received and processed.

**Why this priority**: Prevents user confusion and repeated clicks.

**Independent Test**: Verify the dashboard display updates its numeric or visual indicator within 500ms of any button press.

**Acceptance Scenarios**:

1. **Given** a plate is at level 0, **When** the "Increase" button is clicked, **Then** the dashboard should visually reflect "Level 1" without needing a manual refresh.

---

### Edge Cases

- **Rapid Multiple Clicks**: If a user clicks "Increase" three times quickly, the system should process all clicks (e.g., going from 0 to 3) without skipping or hanging.
- **Boundary Clamping**: Ensure that the "Increase" button does not wrap from 9 back to 0, and "Decrease" does not wrap from 0 to 9.
- **Offline Commands**: If the dashboard is open but the device loses connection, buttons should either be disabled or show a clear "Command Failed" state.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide 9 buttons in total (3 for each induction plate).
- **FR-002**: Each plate MUST have a dedicated "Increase" button that increments the intensity by 1 (max 9).
- **FR-003**: Each plate MUST have a dedicated "Decrease" button that decrements the intensity by 1 (min 0).
- **FR-004**: Each plate MUST have a dedicated "Stop" button that sets the intensity directly to 0.
- **FR-005**: Buttons MUST be logically grouped by plate name ("Placa pequenya", "Placa Mediana", "Placa Grande").
- **FR-006**: System MUST maintain the current state of each plate's intensity to perform incremental logic correctly.

### Key Entities *(include if feature involves data)*

- **Control Group**: A logical grouping of three buttons (Stop, +, -) associated with a single induction plate.
- **Plate State**: The current intensity level (0-9) stored for each plate.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: User can reach any intensity level (0-9) from any other level in at most 9 clicks.
- **SC-002**: User can stop any plate in exactly 1 click.
- **SC-003**: 100% of button presses result in the correct mathematical increment/decrement/reset, clamped within [0, 9].
- **SC-004**: Latency between button press and visual state update is under 500ms.

## Assumptions

- The intensity control logic relies on the underlying BLE communication specified in feature 007.
- The user interface (Dashboard) has sufficient space to display 9 buttons clearly.
- Button labels or icons will be intuitive (e.g., "+", "-", "Stop").
