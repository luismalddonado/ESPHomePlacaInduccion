# Feature Specification: BLE Service ID Definition

**Feature Branch**: `003-ble-service-id`

**Created**: 2026-05-24

**Status**: Draft

**Input**: User description: "THE BLE service ID is 0000a00a-0000-1000-8000-00805f9b34fb"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Targeted Service Discovery (Priority: P1)

As a user, I want my device to specifically target the induction plate's BLE service so that it only interacts with the correct service and ignores others that might be exposed by the same device or nearby devices.

**Why this priority**: Fundamental for establishing the correct communication channel with the induction plate hardware.

**Independent Test**: Verify the device logs show successful discovery and binding to the service UUID `0000a00a-0000-1000-8000-00805f9b34fb`.

**Acceptance Scenarios**:

1. **Given** the BLE client is connected to the target MAC address, **When** the device scans for services, **Then** it MUST identify and bind to the service with UUID `0000a00a-0000-1000-8000-00805f9b34fb`.

---

### Edge Cases

- **Service Not Found**: How does the device handle if the MAC is correct but the service ID is not found? (It should log an error and retry/disconnect).
- **Multiple Services**: If the device exposes multiple services, ensure only the specified UUID is used for induction plate operations.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST use the BLE service UUID `0000a00a-0000-1000-8000-00805f9b34fb` for all induction plate interactions.
- **FR-002**: System MUST validate that the connected BLE client exposes this specific service ID before attempting data exchange.
- **FR-003**: System SHOULD allow this service ID to be configurable via configuration global variables (similar to the MAC address).

### Key Entities *(include if feature involves data)*

- **BLE Service**: The specific logical grouping of characteristics on the remote BLE device, identified by its UUID.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Device successfully binds to the specified service UUID within 5 seconds of establishing a BLE connection.
- **SC-002**: All subsequent characteristic reads/writes are performed within the context of this service ID.

## Assumptions

- **Service Persistence**: The service UUID `0000a00a-0000-1000-8000-00805f9b34fb` is static and defined by the induction plate's firmware.
- **ESPHome BLE Client**: The native ESPHome `ble_client` and associated components support 128-bit UUIDs.
