# Phase 0: Research

## Investigation
Use ESPHome `button` component with platform `restart` for manual control. Use `time` component with `on_time` automation for daily scheduled reboots (e.g., at 03:00 AM).

## ESPHome Implementation Details
All logic will be strictly defined in standard ESPHome YAML using standard components. We will use substitutions to parameterize critical values such as MAC addresses and PINs.

## Validation
Ensure that `esphome config` passes without errors on the generated package.
