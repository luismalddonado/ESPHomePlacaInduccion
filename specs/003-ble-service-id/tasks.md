# Tasks: BLE Service ID Definition

**Input**: Design documents from `/specs/003-ble-service-id/`

**Prerequisites**: plan.md, spec.md, research.md

**Tests**: Monitor logs to verify successful binding to the specific service UUID upon BLE connection.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure the basic configuration files are available for modification.

- [X] T001 Verify `main.yaml` foundational configuration

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Define the service UUID as a configurable variable.

- [X] T002 Define a substitution variable `induction_service_uuid` with value `0000a00a-0000-1000-8000-00805f9b34fb` in `main.yaml`

**Checkpoint**: Service UUID is defined as a substitution.

---

## Phase 3: User Story 1 - Targeted Service Discovery (Priority: P1) 🎯 MVP

**Goal**: Configure the device to target the specific induction plate BLE service.

**Independent Test**: Connect to the induction plate and verify logs show the service UUID being discovered and correctly identified.

### Implementation for User Story 1

- [X] T003 Update the `ble_client` configuration in `main.yaml` to include the `induction_service_uuid`
- [X] T004 [P] Add a `binary_sensor` template in `main.yaml` that turns ON when the specific service is successfully discovered

**Checkpoint**: Targeted service discovery is operational.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and documentation.

- [X] T005 [P] Add comments to the configuration explaining the purpose of the 128-bit service UUID
- [X] T006 Run `esphome config main.yaml` to validate the BLE client configuration
- [X] T007 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Depends on `001-placas-induccion`.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Story 1 (Phase 3)**: Depends on Foundational completion.
- **Polish (Phase 4)**: Depends on User Story 1.

### Parallel Opportunities

- T004, T005 can run in parallel.
