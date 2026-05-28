# Feature Specification: BLE Authentication Sequence

**Feature Branch**: `004-ble-auth-sequence`

**Created**: 2026-05-24

**Status**: Draft
f
**Input**: User description: "On connect to the BLE service 3 steps needs to take place. First step is to write 5 seconds. Second step it to write to the BLE characteristic 0000b004-0000-1000-8000-00805f9b34fb the access PIN that is 333333. THis PIN needs to be configurable. Third step is to write to the BLE characteristic 0000b002-0000-1000-8000-00805f9b34fb the value [0x00, 0x01] . All this connection steps needs to cleared by logged in the log files"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Secure BLE Handshake (Priority: P1)

As a user, I want my device to perform a secure two-step authentication handshake with the induction plate so that I can gain access to its monitoring and control features.

**Why this priority**: Essential for interacting with the induction plate hardware; without authentication, no further actions can be performed.

**Independent Test**: Verify the device logs show the sequential write of the PIN and the activation value upon connection, followed by successful interaction with the service.

**Acceptance Scenarios**:

1. **Given** a successful BLE connection to the target service, **When** the connection is established, **Then** Waiting for 5 seconds
2. **Given** a successful BLE connection to the target service, **When** the connection is established, **Then** the device MUST first write the configured PIN (default: `333333`) to characteristic `0000b004-0000-1000-8000-00805f9b34fb`.
3. **Given** a successful PIN write, **When** the write is confirmed, **Then** the device MUST write the value `[0x00, 0x01] ` to characteristic `0000b002-0000-1000-8000-00805f9b34fb`.
4. **Given** each step of the handshake, **When** an action is performed or its result received, **Then** a clear INFO level log entry MUST be generated describing the step and its outcome.

---

### User Story 2 - Configurable Access PIN (Priority: P2)

As a user, I want to be able to change the access PIN without modifying the core logic so that I can support different devices or security requirements.

**Why this priority**: Enhances flexibility and security by allowing per-device or per-environment credentials.

**Independent Test**: Change the PIN in the configuration (e.g., via a substitution) and verify the logs show the new PIN being written during the handshake.

**Acceptance Scenarios**:

1. **Given** a new PIN is provided in the configuration, **When** the device performs the BLE handshake, **Then** it MUST use the new PIN for the first authentication step.

---

### Edge Cases

- **Auth Step 1 Failure**: What happens if the PIN write fails? (The system must log the error, skip step 2, and attempt to retry the connection/handshake).
- **Auth Step 2 Failure**: What happens if the activation write fails? (The system must log the error and retry).
- **Timeout**: The handshake should have a timeout to prevent hanging in an unauthenticated state.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST perform a three-step write sequence upon establishing a BLE service connection.
- **FR-002**: System MUST wait for 5 seconds
- **FR-003**: Step 1 MUST write the hex value '0x33, 0x33, 0x33, 0x33, 0x33, 0x33'  to characteristic `0000b004-0000-1000-8000-00805f9b34fb`. That is a configurable 8-digit PIN (default: `33333333`)
- **FR-004**: Step 2 MUST write the hex value `0x01` (or decimal `01`) to characteristic `0000b002-0000-1000-8000-00805f9b34fb` ONLY after Step 1 succeeds.
- **FR-005**: System MUST log the initiation, success, or failure of each authentication step at the INFO level.
- **FR-006**: The access PIN MUST be configurable via a configuration variable or substitution.

### Key Entities *(include if feature involves data)*

- **Auth Sequence**: The ordered set of operations required to unlock the BLE service.
- **Access PIN**: The credential required for the first stage of authentication.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: The full authentication sequence completes within 10 seconds of service discovery.
- **SC-002**: Every successful connection is preceded by exactly one PIN write and one activation write in the logs.
- **SC-003**: Unauthorized access attempts (simulated by incorrect PIN) are clearly identified and logged as failures.

## Assumptions

- **Write Confirmation**: The BLE characteristics support write-with-response or the system waits for the underlying stack's confirmation before proceeding to the next step.
- **PIN Format**: The PIN `33333333` is treated as a string or integer depending on how the remote device expects it (assumed string/raw bytes for now).
