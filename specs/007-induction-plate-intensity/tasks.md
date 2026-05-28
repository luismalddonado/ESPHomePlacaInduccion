# Tasks: Induction Plate Intensity Control

**Input**: Design documents from `/specs/007-induction-plate-intensity/`

**Prerequisites**: plan.md, spec.md, research.md, 001-placas-induccion (for base BLE client)

**Tests**: Adjust intensity numbers in Home Assistant and verify logs show the correct 2-byte BLE write [level, plate_id].

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure the basic configuration files are available for modification.

- [X] T001 Create `main.yaml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the control characteristic UUID.

- [X] T002 Define a substitution variable `control_char_uuid` with value `0000b002-0000-1000-8000-00805f9b34fb` in `main.yaml`

**Checkpoint**: Control characteristic variable is defined.

---

## Phase 3: User Story 1 - Adjust Plate Intensity (Priority: P1) 🎯 MVP

**Goal**: Set the heat level of a specific induction plate using number entities.

**Independent Test**: Set "Placa Mediana" to level 5 in Home Assistant and verify logs show: "Writing to BLE: [0x05, 0x02]".

### Implementation for User Story 1

- [X] T003 Define 3 template `number` entities for "Placa pequenya", "Placa Mediana", and "Placa Grande" (range 0-9, step 1) in `main.yaml`
- [X] T004 Implement `on_value` lambda for "Placa pequenya" to write `[x, 0x01]` to `control_char_uuid`
- [X] T005 Implement `on_value` lambda for "Placa Mediana" to write `[x, 0x02]` to `control_char_uuid`
- [X] T006 Implement `on_value` lambda for "Placa Grande" to write `[x, 0x03]` to `control_char_uuid`

**Checkpoint**: Intensity control for all plates is operational.

---

## Phase 4: User Story 2 - Turn Off a Plate (Priority: P1)

**Goal**: Turn off an induction plate by setting its level to 0.

**Independent Test**: Set an active plate to level 0 and verify logs show the first byte as `0x00`.

### Implementation for User Story 2

- [X] T007 Verify that the template number's `on_value` logic correctly handles the value 0 and sends `0x00` as the intensity byte

**Checkpoint**: Turn-off functionality is confirmed.

---

## Phase 5: User Story 3 - Lock Interaction (Priority: P1)

**Goal**: Prevent intensity changes when the plate is locked.

**Independent Test**: Lock a plate and try to change its intensity in Home Assistant; verify it reverts and no BLE command is sent.

### Implementation for User Story 3

- [X] T008 Update `on_value` lambdas for all plates to block ANY change (increase or decrease) if the corresponding plate is locked
- [X] T009 Ensure that blocked attempts log a warning and revert the entity state to the confirmed intensity

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and UX improvements.

- [X] T010 [P] Add icons (e.g., `mdi:stove`) and proper naming for all control entities in `main.yaml`
- [X] T011 [P] Add a check in lambdas to prevent BLE write attempts if the BLE client is not connected
- [X] T012 Run `esphome config main.yaml` to validate the control configuration
- [X] T013 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Depends on `001-placas-induccion`.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Story 1 (Phase 3)**: Depends on Foundational.
- **User Story 2 (Phase 4)**: Depends on User Story 1.
- **Polish (Phase 5)**: Depends on all user stories.

### Parallel Opportunities

- T004, T005, T006 can be implemented in parallel.
- T008, T009 can run in parallel.
