# Specification: BLE Active Proxy

## Metadata

**Feature ID**: 011-ble-proxy
**Feature Title**: BLE Active Proxy
**Status**: Draft

**Input**: User description: "I want the device to act as a BLE proxy"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Home Assistant Bluetooth Extension (Priority: P1)

As a home automation enthusiast, I want my ESPHome device to act as a Bluetooth proxy so that Home Assistant can track and control other BLE devices (like sensors, trackers, and smart locks) in the cooktop's vicinity.

**Why this priority**: High-value feature to extend BLE coverage using the existing ESP32 hardware.

**Independent Test**: Verify that the ESPHome device is discovered by Home Assistant and successfully forwards BLE advertisements from nearby Bluetooth devices to Home Assistant's Bluetooth integration.

**Acceptance Scenarios**:

1. **Given** the ESP32 is powered on and connected to WiFi, **When** Home Assistant connects to the device's native API, **Then** the Bluetooth Proxy integration MUST automatically discover the proxy capability.
2. **Given** a nearby BLE device is broadcasting, **When** the proxy is active, **Then** Home Assistant MUST receive these packets through the ESP32 proxy.

---

### User Story 2 - Coexistence with Induction Plate Control (Priority: P1)

As a cook, I want the BLE proxy to run in the background without affecting the responsiveness or connectivity of the induction plate control.

**Why this priority**: Core safety and usability must not be compromised by background proxy traffic.

**Independent Test**: Increase plate intensity while Home Assistant is heavily using the BLE proxy, and verify that the plate responds in < 500ms and no BLE disconnects occur.

**Acceptance Scenarios**:

1. **Given** the BLE proxy is actively forwarding packets, **When** a user adjusts the plate intensity, **Then** the BLE client command MUST be delivered to the cooktop with no noticeable delay (<500ms).

---

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST enable a BLE Active Proxy to forward BLE traffic between nearby devices and Home Assistant.
- **FR-002**: System MUST configure sufficient BLE connection slots to support both the Bluetooth Proxy and the existing BLE Client connection.
- **FR-003**: System MUST prioritize the BLE client connection to the induction plate to ensure control messages are sent immediately.

### Key Entities *(include if feature involves data)*

- **BLE Proxy Service**: The internal service exposing active Bluetooth proxying capability to Home Assistant.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of startup events successfully initialize both BLE proxy and BLE client services.
- **SC-002**: 0% of induction plate control commands are dropped or delayed by more than 500ms due to concurrent proxy traffic.
