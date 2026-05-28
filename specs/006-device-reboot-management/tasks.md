# Tasks: Device Reboot Management

**Input**: Design documents from `/specs/006-device-reboot-management/`

**Prerequisites**: plan.md, spec.md, research.md, 001-placas-induccion (for SNTP time)

**Tests**: Manually trigger the reboot button and verify device restart. Test scheduled reboot by setting time to 1 minute ahead.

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

**Purpose**: Define the reboot schedule variables.

- [X] T002 Define a substitution variable `daily_reboot_time` with value `03:00:00` in `main.yaml`

**Checkpoint**: Reboot schedule variables are defined.

---

## Phase 3: User Story 1 - Manual Reboot via Dashboard (Priority: P1) 🎯 MVP

**Goal**: Provide a manual reboot button in Home Assistant.

**Independent Test**: Press the "Reboot" button in Home Assistant and verify the device reboots and reconnects.

### Implementation for User Story 1

- [X] T003 Implement a `button` entity using the `restart` platform in `main.yaml`
- [X] T004 [P] Configure the button name as "Reboot Device" and set a relevant icon (e.g., `mdi:restart`)

**Checkpoint**: Manual reboot functionality is operational.

---

## Phase 4: User Story 2 - Scheduled Daily Reboot (Priority: P2)

**Goal**: Automatically reboot the device once every day.

**Independent Test**: Set the `daily_reboot_time` to 1 minute in the future, wait, and verify the device reboots automatically.

### Implementation for User Story 2

- [X] T005 Implement an `on_time` trigger in `main.yaml` that executes at `${daily_reboot_time}`
- [X] T006 [P] Ensure the `time` component is correctly referenced to trigger the restart action
- [X] T007 Add a condition to only reboot if the uptime is greater than a certain threshold (optional, for safety)

**Checkpoint**: Scheduled daily reboot is operational.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and monitoring.

- [X] T008 [P] Add an `uptime` sensor in `main.yaml` to monitor device stability and confirm reboots
- [X] T009 Add INFO level logs for both manual and scheduled reboot triggers in `main.yaml`
- [X] T010 Run `esphome config main.yaml` to validate the maintenance configuration
- [X] T011 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Depends on `001-placas-induccion`.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Story 1 (Phase 3)**: Depends on Foundational.
- **User Story 2 (Phase 4)**: Depends on User Story 1 and SNTP time sync from `001-placas-induccion`.
- **Polish (Phase 5)**: Depends on all user stories.

### Parallel Opportunities

- T004, T006, T008 can run in parallel.
