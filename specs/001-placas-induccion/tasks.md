# Tasks: Induction Plate Integration

**Input**: Design documents from `/specs/001-placas-induccion/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md

**Tests**: Verification via device logs and Home Assistant entity status.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Verify `main.yaml` configuration
- [X] T002 Initialize `main.yaml` with basic configuration
- [X] T003 [P] Create `secrets.yaml` with placeholders for `wifi_ssid`, `wifi_password`, and `induction_plate_mac`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Configure ESP32 board and `esp-idf` framework type in `main.yaml`
- [X] T005 [P] Configure global logger level to `INFO` in `main.yaml`

**Checkpoint**: Foundation ready - basic ESP32 environment configured.

---

## Phase 3: User Story 1 - Automatic Network & Time Sync (Priority: P1) 🎯 MVP

**Goal**: Establish WiFi connection to 'DOMOTICACASA' and sync time via SNTP.

**Independent Test**: Verify device connects to WiFi and logs show successful SNTP synchronization.

### Implementation for User Story 1

- [X] T006 Implement WiFi connection to "DOMOTICACASA" using secrets in `main.yaml`
- [X] T007 [P] Implement SNTP time component with sntp protocol in `main.yaml`
- [X] T008 [P] Create text sensors for WiFi IP and SNTP status in `main.yaml`

**Checkpoint**: WiFi and Time synchronization are fully functional.

---

## Phase 4: User Story 2 - BLE Client Connection (Priority: P2)

**Goal**: Connect to BLE client with ID `ble_client_rak`.

**Independent Test**: Verify logs show successful connection to the BLE client.

### Implementation for User Story 2

- [X] T009 Configure `esp32_ble_tracker` component in `main.yaml`
- [X] T010 Implement `ble_client` with ID `ble_client_rak` in `main.yaml`
- [X] T011 [P] Create a binary sensor for BLE connection status in `main.yaml`

**Checkpoint**: BLE connection to the target device is established.

---

## Phase 5: User Story 3 - Configurable BLE MAC (Priority: P3)

**Goal**: Allow changing the BLE MAC address via configuration.

**Independent Test**: Change the MAC in `secrets.yaml` or a substitution and verify the device attempts to connect to the new MAC.

### Implementation for User Story 3

- [X] T012 Define a substitution variable `induction_plate_mac` in `main.yaml` or `main.yaml`
- [X] T013 Update `ble_client` MAC address field to use the `${induction_plate_mac}` substitution

**Checkpoint**: BLE MAC address is easily configurable without changing core logic.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final cleanup and validation

- [X] T014 [P] Add comments to `main.yaml` explaining the configuration parameters
- [X] T015 Run `esphome config main.yaml` to validate the final configuration
- [X] T016 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories (Phase 3-5)**: All depend on Foundational. Phase 3 and Phase 4 can be worked on in parallel once Phase 2 is done.
- **Polish (Phase 6)**: Depends on all user stories.

### Parallel Opportunities

- T003, T005 can run in parallel.
- T007, T008 can run in parallel.
- T011, T014 can run in parallel.
