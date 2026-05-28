# Phase 0: Research

## Investigation
Use ESPHome `ble_client` with `service_uuid` parameter to restrict discovery and binding.

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
