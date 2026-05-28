# Tasks: Application Logging Configuration

**Input**: Design documents from `/specs/002-app-logging-info/`

**Prerequisites**: plan.md, spec.md, research.md

**Tests**: Monitor device logs during operation to verify INFO level output for lifecycle events.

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

**Purpose**: Set the global logging level.

- [X] T002 Configure global `logger` component level to `INFO` in `main.yaml`

**Checkpoint**: Global logging level is set to INFO.

---

## Phase 3: User Story 1 - Comprehensive Operational Visibility (Priority: P1) 🎯 MVP

**Goal**: Ensure all significant actions (WiFi, BLE, SNTP) are logged at INFO level.

**Independent Test**: Perform WiFi/BLE/SNTP operations and verify log prefix `[I]` or `INFO` is present for each major event.

### Implementation for User Story 1

- [X] T003 Verify WiFi connection/disconnection logs in `main.yaml` match INFO level expectations
- [X] T004 [P] Verify SNTP synchronization logs in `main.yaml` match INFO level expectations
- [X] T005 [P] Configure BLE connection logs to be explicitly visible at INFO level in `main.yaml`

**Checkpoint**: Lifecycle events are correctly logged at INFO level.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and security check.

- [X] T006 [P] Audit logs to ensure no credentials from `secrets.yaml` are printed during boot or operation
- [X] T007 Run `esphome config main.yaml` to validate the logging configuration
- [X] T008 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Depends on `001-placas-induccion` setup.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Story 1 (Phase 3)**: Depends on Foundational completion.
- **Polish (Phase 4)**: Depends on User Story 1.

### Parallel Opportunities

- T004, T005, T006 can run in parallel.
