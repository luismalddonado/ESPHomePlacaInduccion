# Tasks: BLE Active Proxy

**Input**: Design documents from `/specs/011-ble-proxy/`

**Prerequisites**: plan.md, spec.md, data-model.md, research.md

**Tests**: Verify that Home Assistant auto-discovers the proxy and scans/forwards bluetooth data.

**Organization**: Tasks are grouped by logical phase.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: Which user story this task belongs to
- Include exact file paths in descriptions

## Phase 1: Setup & Foundational (Prerequisites)

- [x] T001 Verify `main.yaml` is valid and ready for modifications.

---

## Phase 2: Configuration & Enabling BLE Proxy

- [x] T002 Configure the shared BLE stack using the `esp32_ble` component to increase the maximum connection limit to 4 in `main.yaml`
- [x] T003 Enable the active Bluetooth Proxy component (`bluetooth_proxy: active: true`) in `main.yaml`

---

## Phase 3: Validation & Polish

- [x] T004 Validate the ESPHome configuration to ensure no syntax or module loading errors.
