# Tasks: BLE Authentication Sequence

**Input**: Design documents from `/specs/004-ble-auth-sequence/`

**Prerequisites**: plan.md, spec.md, research.md, 001-placas-induccion (for base BLE client)

**Tests**: Monitor logs to verify sequential PIN write and activation write upon connection.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure the basic configuration files are available for modification.

- [X] T001 Verify existence of `main.yaml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define authentication characteristics and credentials.

- [X] T002 Define substitution variables for characteristics in `main.yaml`:
    - `auth_pin_char_uuid`: `0000b004-0000-1000-8000-00805f9b34fb`
    - `auth_step2_char_uuid`: `0000b002-0000-1000-8000-00805f9b34fb`
- [X] T003 [P] Add `induction_pin` placeholder in `secrets.yaml` and reference it as a substitution in `main.yaml`

**Checkpoint**: Authentication variables and secrets are defined.

---

## Phase 3: User Story 1 - Secure BLE Handshake (Priority: P1) 🎯 MVP

**Goal**: Perform a three-step write sequence upon establishing a BLE service connection.

**Independent Test**: Connect to the induction plate and verify logs show: "Step 1: Waiting...", "Step 2: Writing PIN...", and "Step 3: Activating with [0x00, 0x01]".

### Implementation for User Story 1

- [X] T004 Implement `on_connect` trigger for the `ble_client` in `main.yaml`
- [X] T005 Implement Step 1: `delay: 5s` with INFO logging in `main.yaml`
- [X] T006 Implement Step 2: `ble_client.ble_write` PIN to `auth_pin_char_uuid` with INFO logging in `main.yaml`
- [X] T007 Implement Step 3: `ble_client.ble_write` value `[0x00, 0x01]` to `auth_step2_char_uuid` ONLY after Step 2 succeeds, with INFO logging
- [X] T008 [P] Add a `binary_sensor` for "Auth Status" in `main.yaml` that tracks the success of the handshake

**Checkpoint**: Secure BLE handshake is fully operational and logged.

---

## Phase 4: User Story 2 - Configurable Access PIN (Priority: P2)

**Goal**: Allow changing the PIN via configuration without modifying logic.

**Independent Test**: Update `induction_pin` in `secrets.yaml`, reboot, and verify the new PIN is used in Step 2.

### Implementation for User Story 2

- [X] T009 Update Step 2 implementation to use the `${induction_pin}` substitution instead of a hardcoded value

**Checkpoint**: Authentication PIN is fully configurable.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and error handling.

- [X] T010 Add timeout and retry logic to the authentication sequence in `main.yaml`
- [X] T011 [P] Ensure authentication errors are logged with clear instructions for troubleshooting
- [X] T012 Run `esphome config main.yaml` to validate the automation logic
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

- T003, T008, T011 can run in parallel.
