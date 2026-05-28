# Tasks: Induction Plate Sensors

**Input**: Design documents from `/specs/005-induction-plate-sensors/`

**Prerequisites**: plan.md, spec.md, research.md, 001-placas-induccion (for base BLE client)

**Tests**: Verify Home Assistant sensor updates when receiving BLE notifications or during polling intervals.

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

**Purpose**: Define sensor characteristics and global variables.

- [X] T002 Define substitution variables for sensor characteristics in `main.yaml`:
    - `notify_char_uuid`: `0000b003-0000-1000-8000-00805f9b34fb`
    - `poll_char_uuid`: `0000b001-0000-1000-8000-00805f9b34fb`
- [X] T003 [P] Define a global variable or substitution `polling_interval` with default `10s` in `main.yaml`

**Checkpoint**: Sensor variables and interval are defined.

---

## Phase 3: User Story 1 - Real-time Intensity Monitoring (Priority: P1) 🎯 MVP

**Goal**: Expose 3 intensity sensors and update them via BLE notifications.

**Independent Test**: Trigger a notification from the induction plate and verify all 3 sensors in Home Assistant update their values immediately.

### Implementation for User Story 1

- [X] T004 Define 3 template `sensor` entities for "Placa pequenya", "Placa Mediana", and "Placa Grande" in `main.yaml`
- [X] T005 Configure `ble_client.ble_subscribe` to `notify_char_uuid` in `main.yaml`
- [X] T006 Implement lambda logic for notifications to extract intensity using `(x[n] >> 4) & 0x0F` for each plate index (0, 1, 2)
- [X] T007 [P] Map extracted values to the corresponding template sensors

**Checkpoint**: Real-time intensity monitoring via notifications is functional.

---

## Phase 4: User Story 2 - Periodic Status Polling (Priority: P2)

**Goal**: Periodically poll the induction plate status as a fallback.

**Independent Test**: Wait for the polling interval and verify sensors update even if notifications are not received.

### Implementation for User Story 2

- [X] T008 Implement a periodic automation (e.g., `interval` or `script`) in `main.yaml` that triggers every `${polling_interval}`
- [X] T009 Implement `ble_client.ble_read` of `poll_char_uuid` within the periodic automation
- [X] T010 Implement lambda logic for the read response to extract and update sensor values (same bitwise logic as Story 1)

**Checkpoint**: Periodic status polling is functional.

---

## Phase 5: User Story 3 - Configurable Polling Interval (Priority: P3)

**Goal**: Allow changing the polling frequency via configuration.

**Independent Test**: Change `polling_interval` to `30s`, reboot, and verify polling frequency decreases.

### Implementation for User Story 3

- [X] T011 Ensure the periodic automation uses the `${polling_interval}` substitution for its timing configuration

**Checkpoint**: Polling interval is fully configurable.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and robustness.

- [X] T012 [P] Add data length validation to lambdas to prevent processing malformed BLE packets
- [X] T013 [P] Add unit of measurement and icons to sensors for better Home Assistant display
- [X] T014 Run `esphome config main.yaml` to validate the sensor and automation configuration
- [X] T015 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Depends on `001-placas-induccion`.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Story 1 (Phase 3)**: Depends on Foundational.
- **User Story 2 (Phase 4)**: Depends on User Story 1.
- **User Story 3 (Phase 5)**: Depends on User Story 2.
- **Polish (Phase 6)**: Depends on all user stories.

### Parallel Opportunities

- T003, T007, T012, T013 can run in parallel.
