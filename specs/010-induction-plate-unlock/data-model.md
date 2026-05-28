# Phase 1: Data Model

## Entities
- **Globals**: `pequenya_locked`, `mediana_locked`, `grande_locked` (bool)
- **Entities**: Unlock switches. Both ON and OFF transitions reset intensity to 0.
- **Scripts**: 30s auto-lock timers.

## Home Assistant Native API
All entities defined will be automatically exposed to Home Assistant via the native API component.
