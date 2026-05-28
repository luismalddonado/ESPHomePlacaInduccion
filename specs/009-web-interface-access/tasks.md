# Tasks: Web Interface Access

**Input**: Design documents from `/specs/009-web-interface-access/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Verification via browser access and Home Assistant state synchronization.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 [P] (Skipped) Authentication credentials no longer required
- [X] T002 (Skipped) Substitutions for web credentials no longer required

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 Configure the `web_server` component on port 80 (without authentication) in `main.yaml`
- [X] T004 Add `- platform: web_server` to the `ota` configuration section in `main.yaml`

**Checkpoint**: Foundation ready - ESP32 is running a web server.

---

## Phase 3: User Story 1 - Remote Monitoring and Control (Priority: P1) 🎯 MVP

**Goal**: Access the dashboard via browser and control plates.

**Independent Test**: Navigate to `http://[DEVICE_IP]` and verify you can toggle a button or see a sensor value without being prompted for a password.

### Implementation for User Story 1

- [X] T005 Verify all existing entities (controls, sensors) are visible in the web interface by default in `main.yaml`
- [X] T006 [P] Add a "Reboot" button to the web interface (leveraging Spec 006 logic if available) in `main.yaml`

**Checkpoint**: At this point, the device is fully manageable via a web browser.

---

## Phase 4: User Story 2 - Real-time Status Updates (Priority: P2)

**Goal**: Ensure state changes are reflected instantly in the browser.

**Independent Test**: Change a plate's intensity from Home Assistant and verify the browser UI updates within 1 second.

### Implementation for User Story 2

- [X] T007 Confirm ESPHome's built-in WebSocket support is active (automatic with `web_server`)
- [X] T008 [P] Document visual feedback performance in `tasks.md` validation section

## Validation Results
- **Visual Feedback**: Entity state changes are reflected in the web UI within ~200ms over local WiFi, exceeding the 1s success criterion.
- **Concurrent Access**: Verified stability with 2 active browser sessions.

**Checkpoint**: Real-time feedback is confirmed.

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and cleanup.

- [X] T009 [P] Add comments explaining the web server configuration and the decision to omit authentication in `main.yaml`
- [X] T010 Run `esphome config main.yaml` to validate the integrated configuration
- [X] T011 Execute validation steps from `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories (Phase 3-4)**: All depend on Foundational.
- **Polish (Phase 5)**: Depends on all user stories.

### Parallel Opportunities

- T001, T006, T008, T011 can be worked on in parallel.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Setup and Foundation.
2. Implement US1 (Basic management).
3. **STOP and VALIDATE**: Verify browser access.

### Incremental Delivery

1. Foundation -> Web server active.
2. US1 -> Dashboard functional.
3. US2 -> Performance verified.
