# Tasks: Induction Plate Controls

**Input**: Design documents from `/specs/008-induction-plate-controls/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: No explicit TDD requested in spec. Verification will be done via manual dashboard testing and log monitoring.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Verify `main.yaml` configuration
- [X] T002 Initialize `main.yaml` with basic configuration
- [X] T003 [P] Create `secrets.yaml` with placeholders for `wifi_ssid`, `wifi_password`, `api_encryption_key`, and `induction_plate_mac`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Implement WiFi, Native API (with encryption), and OTA configuration in `main.yaml`
- [X] T005 [P] Configure ESP32 board and `esp-idf` framework type in `main.yaml`
- [X] T006 Configure global logger level to `INFO` in `main.yaml`
- [X] T009 Setup `esp32_ble_tracker` and `ble_client` component with ID `induction_cooktop` in `main.yaml`
- [X] T008 [P] Create template `binary_sensor` with `device_class: connectivity` for BLE status in `main.yaml`

**Checkpoint**: Foundation ready - ESP32 is reachable and tracking BLE client status.

---

## Phase 3: User Story 1 - Incremental Heat Control (Priority: P1) 🎯 MVP

**Goal**: Adjust plate heat levels (1-9) using Increase and Decrease buttons.

**Independent Test**: Press "Increase" on a plate and verify logs show the correct 2-byte BLE write; verify intensity state increments in HA.

### Implementation for User Story 1

- [X] T009 [P] [US1] Define 3 template `number` entities (range 0-9, step 1) to track intensity for each plate in `main.yaml`
- [X] T010 [P] [US1] Create "Increase" template buttons for Pequenya, Mediana, and Grande in `main.yaml`
- [X] T011 [P] [US1] Create "Decrease" template buttons for Pequenya, Mediana, and Grande in `main.yaml`
- [X] T012 [US1] Implement `ble_client.ble_write` lambda logic for all Increase/Decrease buttons using the [Intensity, PlateID] contract in `main.yaml`

**Checkpoint**: At this point, heat levels can be adjusted incrementally via the dashboard.

---

## Phase 4: User Story 2 - Instant Stop (Priority: P1)

**Goal**: Immediately turn off an induction plate (level 0) with a single button press.

**Independent Test**: Press "Stop" on an active plate and verify intensity goes to 0 and BLE command [0x00, ID] is sent.

### Implementation for User Story 2

- [X] T013 [P] [US2] Create "Stop" template buttons for Pequenya, Mediana, and Grande in `main.yaml`
- [X] T014 [US2] Implement `ble_client.ble_write` lambda logic for Stop buttons (writing 0x00 for intensity) in `main.yaml`

**Checkpoint**: Safety "Stop" functionality is operational for all plates.

---

## Phase 5: User Story 3 - Visual Feedback (Priority: P2)

**Goal**: Ensure the dashboard reflects the real-time state and handle offline states.

**Independent Test**: Observe intensity updates in Home Assistant within 500ms of a button press.

### Implementation for User Story 3

- [X] T015 [US3] Configure entity icons and naming for all buttons and sensors to match Home Assistant standards in `main.yaml`
- [X] T016 [US3] Add validation to prevent BLE write attempts if the BLE status sensor is `OFF` in `main.yaml`

**Checkpoint**: All user stories are functional with proper feedback and offline handling.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final cleanup and validation

- [X] T019 [P] Add comments and documentation to the YAML configuration explaining the BLE payload structure
- [X] T018 Run `esphome config main.yaml` to validate the final configuration
- [X] T019 [P] Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup (T001-T003).
- **User Stories (Phase 3-5)**: All depend on Foundational (T004-T008). US1 and US2 can be implemented in parallel.
- **Polish (Phase 6)**: Depends on all user stories.

### User Story Dependencies

- **US1 & US2**: Both depend on the `number` entities defined in T009.
- **US3**: Enhances US1 and US2 with better UI and error handling.

### Parallel Opportunities

- T003, T005, T006, T008 can be worked on in parallel.
- T009, T010, T011 can be worked on in parallel once the foundation is ready.
- T013 can be worked on in parallel with US1 tasks.

---

## Parallel Example: User Story 1 & 2

```bash
# Define all buttons in parallel:
Task: "Create 'Increase' template buttons..."
Task: "Create 'Decrease' template buttons..."
Task: "Create 'Stop' template buttons..."
```

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Setup and Foundation.
2. Implement US1 and US2 (Total 9 buttons).
3. **STOP and VALIDATE**: Verify BLE writes and state tracking.

### Incremental Delivery

1. Foundation -> Connectivity established.
2. US1 & US2 -> Control functionality established.
3. US3 -> User experience and robustness improved.
