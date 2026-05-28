# Tasks: Induction Plate Unlock Security

**Input**: Design documents from `/specs/010-induction-plate-unlock/`

**Prerequisites**: plan.md, spec.md, data-model.md, research.md

**Tests**: Manual verification of lock behavior and timeout in Home Assistant dashboard.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure the basic configuration files are available for modification.

- [x] T001 Verify `main.yaml` exists and is valid

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the state management globals and visibility controls.

- [x] T002 Define 1 ESPHome `global` for `plates_locked` (type: `bool`, initial_value: `true`, restore_value: `false`) in `main.yaml`
- [x] T003 Define template `switch` entity for "Plates Lock" (`lock_switch`) tracking and controlling the lock state in `main.yaml`

**Checkpoint**: Security state is defined and controllable via the lock switch in Home Assistant.

---

## Phase 3: User Story 2 - Default Locked State on Startup (Priority: P1)

**Goal**: Ensure plates are locked on boot and visible in HA.

**Independent Test**: Reboot the device and verify that the global Lock switch shows "ON" (Locked) in Home Assistant.

### Implementation for User Story 2

- [x] T004 Verify that `restore_value: false` in globals and default ON for switch ensures a locked state after reboot in `main.yaml`

**Checkpoint**: Startup safety is verified.

---

## Phase 4: User Story 1 - Unlock Plate to Enable Control (Priority: P1) 🎯 MVP

**Goal**: Unlock the plates to allow intensity increases.

**Independent Test**: Try to increase any intensity while locked (switch ON); turn switch OFF (Unlock) and verify intensity can now be increased.

### Implementation for User Story 1

- [x] T005 [US1] Update intensity `lambda` providers to return `pequenya_confirmed_intensity` (or similar) in `main.yaml`
- [x] T006 [US1] Update intensity `set_action` to block any increase if plates are locked (while permitting decreases/stops as safety override) in `main.yaml`
- [x] T007 [US1] Update `turn_off_action` (Unlock) for the lock switch to reset all intensities to 0 and trigger the timeout script in `main.yaml`

**Checkpoint**: Protection logic is operational.

---

## Phase 5: User Story 3 - Change Locked State (Priority: P1)

**Goal**: Automatically turn off all induction plates when the lock switch is manually turned ON.

**Independent Test**: Turn on any plate, then turn ON the "Plates Lock" switch. Verify that all plate intensities reset to 0 and BLE commands are sent to stop all plates.

### Implementation for User Story 3

- [x] T008 [US3] Update `turn_on_action` (Lock) for the lock switch to reset all intensities to 0 and send the BLE commands in `main.yaml`

---

## Phase 6: User Story 4 & 5 - Lock Timeout (Priority: P1)

**Goal**: Automatically lock all plates after 30 seconds of all plates being at intensity 0.

**Independent Test**: Set all plate intensities to 0 and wait 30 seconds; verify the "Plates Lock" switch automatically toggles to ON.

### Implementation for User Story 4 & 5

- [x] T009 [US4] Define a single ESPHome `script` entity for the 30s lock timeout in `main.yaml`
- [x] T010 [US4] Trigger lock timeout script in intensity `set_action` when all plates are at intensity 0 in `main.yaml`
- [x] T011 [US4] Stop lock timeout script in intensity `set_action` when any plate intensity is set to > 0 in `main.yaml`
- [x] T012 [US5] Ensure the Lock switch stops the timeout script in its actions in `main.yaml`

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and UX improvements.

- [x] T013 Add icon (`mdi:lock`) to the lock switch in `main.yaml`
- [x] T014 Add logging to the intensity lambdas when an increase is blocked due to the lock in `main.yaml`
- [x] T015 Verify the syntax of the final configuration
- [x] T016 Execute validation steps from `spec.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1.
- **User Story 2 (Phase 3)**: Depends on Phase 2.
- **User Story 1 (Phase 4)**: Depends on Phase 2.
- **User Story 3 (Phase 5)**: Depends on Phase 4.
- **User Story 4 & 5 (Phase 6)**: Depends on Phase 5.
- **Polish (Phase 7)**: Depends on all user stories.
