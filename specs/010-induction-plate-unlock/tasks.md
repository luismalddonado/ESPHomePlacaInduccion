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

- [x] T002 [P] Define 3 ESPHome `globals` for `pequenya_locked`, `mediana_locked`, and `grande_locked` (type: `bool`, initial_value: `true`, restore_value: `false`) in `main.yaml`
- [x] T003 [P] Define 3 template `switch` entities for "Pequenya Unlock", "Mediana Unlock", and "Grande Unlock" tracking and controlling the globals in `main.yaml`

**Checkpoint**: Security states are defined and controllable via switches in Home Assistant.

---

## Phase 3: User Story 2 - Default Locked State on Startup (Priority: P1)

**Goal**: Ensure plates are locked on boot and visible in HA.

**Independent Test**: Reboot the device and verify that all 3 Unlock switches show "OFF" (Locked) in Home Assistant.

### Implementation for User Story 2

- [x] T004 Verify that `restore_value: false` in globals ensures a locked state after reboot in `main.yaml`

**Checkpoint**: Startup safety is verified.

---

## Phase 4: User Story 1 - Unlock Plate to Enable Control (Priority: P1) 🎯 MVP

**Goal**: Unlock a plate to allow intensity increases.

**Independent Test**: Try to increase intensity while locked (switch OFF); turn switch ON and verify intensity can now be increased.

### Implementation for User Story 1

- [x] T005 [US1] Update intensity `lambda` providers to return `0` when locked in `main.yaml`
- [x] T006 [US1] Update intensity `set_action` to block ANY change if the corresponding plate is locked in `main.yaml`
- [x] T007 [US1] Update `turn_on_action` for all Unlock switches to reset intensity to 0 and trigger timeout script in `main.yaml`

**Checkpoint**: Protection logic is operational.

---

## Phase 5: User Story 3 - Change Locked State (Priority: P1)

**Goal**: Automatically turn off the induction plate when it is manually locked.

**Independent Test**: Turn on a plate, then turn OFF its "Unlock" switch. Verify that its intensity resets to 0 and a BLE command [0x00, ID] is sent.

### Implementation for User Story 3

- [X] T008 [US3] Update `turn_off_action` for all Unlock switches to reset intensity to 0 and send the BLE command in `main.yaml`

---

## Phase 6: User Story 4 & 5 - Lock Timeout (Priority: P1)

**Goal**: Automatically lock the plate after 30 seconds of being at intensity 0.

**Independent Test**: Set a plate intensity to 0 and wait 30 seconds; verify the "Unlock" switch automatically toggles to OFF.

### Implementation for User Story 4 & 5

- [X] T009 [US4] Define ESPHome `script` entities for 30s lock timeouts in `main.yaml`
- [X] T010 [US4] Trigger lock timeout script in intensity `set_action` when intensity is set to 0 in `main.yaml`
- [X] T011 [US4] Stop lock timeout script in intensity `set_action` when intensity is set to > 0 in `main.yaml`
- [X] T012 [US5] Ensure Unlock switches stop the timeout scripts in their `turn_on_action` and `turn_off_action` in `main.yaml`

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and UX improvements.

- [x] T013 [P] Add icons (e.g., `mdi:lock`, `mdi:lock-open`) to the unlock switches in `main.yaml`
- [x] T014 [P] Add logging to the intensity lambdas when an increase is blocked due to the lock in `main.yaml`
- [x] T015 Run `esphome config main.yaml` to validate the final configuration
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

### Parallel Opportunities

- T002, T003 can run in parallel.
- T012, T013 can run in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Foundation (Globals and Switches).
2. Implement US2 (Startup Lock verification).
3. Implement US1 (Protection logic).

### Incremental Delivery

1. Foundation -> Status visibility and control established via switches.
2. Protection -> Enforcement of lock on intensity increases established.
3. Automation -> Automatic shutdown on lock and automatic lock on inactivity established.
