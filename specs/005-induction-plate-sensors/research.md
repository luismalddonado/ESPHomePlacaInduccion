# Phase 0: Research

## Investigation
Use `ble_client` sensor component with `characteristic_uuid: 0000b003-...` for notifications. Use an `interval` component to perform a `ble_read` on `0000b001-...` every 10s. Use lambdas to extract values: `(x[n] >> 4) & 0x0F`.

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
