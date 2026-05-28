# Research: Induction Plate Controls

## BLE Connection Monitoring
- **Decision**: Use a `template binary_sensor` with `device_class: connectivity`.
- **Rationale**: Provides a clear "Connected/Disconnected" status in Home Assistant.
- **Implementation**: The `ble_client` component's `on_connect` and `on_disconnect` triggers will publish state updates to the template sensor.

## Intensity State Management
- **Decision**: Use `number` components (template platform) instead of raw `globals`.
- **Rationale**: 
    - Built-in `increment` and `decrement` actions.
    - Automatic boundary clamping (0-7).
    - Native exposure to Home Assistant UI.
    - Simplified logic for 9 buttons (Stop sets to 0, Increase/Decrease use built-in actions).

## BLE Communication Logic
- **Decision**: Use `ble_client.ble_write` action with a lambda return.
- **Rationale**: The target characteristic requires a specific 2-byte format `[Intensity, PlateID]`. 
- **Mapping**:
    - Plate IDs: Pequenya (0x01), Mediana (0x02), Grande (0x03).
    - Intensity: 0x00 to 0x07.
- **Example Lambda**: `return { (uint8_t)id(plate_intensity).state, 0x01 };`

## Technical Foundation (esp-idf & Security)
- **Framework**: Configured via `esp32: framework: type: esp-idf`.
- **Logging**: Set globally via `logger: level: INFO`.
- **API Encryption**: Secured using `api: encryption: key: !secret api_encryption_key` as requested.

## Alternatives Considered
- **Raw Global Variables**: Rejected because they require more C++ boilerplate for HA exposure and boundary checking.
- **ble_presence**: Rejected because it only detects advertisements, not an active GATT connection required for control.
