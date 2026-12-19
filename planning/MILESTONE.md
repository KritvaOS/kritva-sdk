# Kritva SDK Milestone Plan

**Status:** local mapping; the SDK workstream is registered centrally (D-149) and its planning rows are approved (D-153). V2-M1 and V2-M2 tasks and KOS-SDK-005 are complete here and accepted by the program (approvals A904 to A907); the rest is approved plan, not started. No milestone is closed.

| Program milestone | Local SDK milestone | Outcome |
|---|---|---|
| V2-M0 | Governance baseline | Adopt repository governance and acceptance structure; not a claim of central M0 closure |
| V2-M1 | V2-M1-SDK-001 | Local planning label only: Python-first architecture and developer API reviewed. No M1 progress is claimed until the program decides SDK ownership (a V2-M2 exit condition) |
| V2-M2 | V2-M2-SDK-001 | Python package, reproducible build, configuration, contract compatibility and Sense models |
| V2-M3 | V2-M3-SDK-001 | Control Plane and capability API adapters |
| V2-M4 | V2-M4-SDK-001 | Local planning label, not registered centrally: SDK Python developer API, API examples, package documentation and clean-environment tests (D-201). The CLI is owned by kritva-studio |
| V2-M5 | V2-M5-SDK-001 | Simulation adapter and its conformance tests |
| V2-M7 | V2-M7-SDK-001 | Telemetry, events and execution results |
| V2-M8 | V2-M8-SDK-001 | Security, compatibility and release readiness |

The SDK delivers the Python developer API, API examples and documentation in V2-M4 (D-201); it delivers no CLI. V2-M6 remains HOLD; no physical SDK integration is planned. M7 software evidence cannot imply physical readiness.

> Governance note: kritva-program's V2-M2 exit includes "Sim and SDK ownership location decided", and the SDK workstream is registered to this repository (D-149). Local milestone work is planning against proposed program milestones and earns no program credit.

## V2-M1-SDK-001 — Architecture and API
Task KOS-SDK-001. Exit: Python-first scope, ownership boundaries, candidate public API, lifecycle semantics, contract dependencies and open decisions reviewed. No runtime implementation is implied.

## V2-M2-SDK-001 — Package foundation
Tasks KOS-SDK-002/003. Exit: clean install, reproducible package artifacts, version policy, client/configuration/lifecycle tests and contract compatibility checks.

## V2-M3-SDK-001 — Service and capability integration
Tasks KOS-SDK-004/005/009. Exit: approved Control Plane API/security boundary; exact upstream contract pins; typed adapters; timeout, cancellation, idempotency, retry and error tests.

## V2-M4-SDK-001 — Developer API and examples
Tasks KOS-SDK-010/011 (proposed, D-201). Exit: documented typed Python developer API with no CLI, API examples that run against fixtures or mocks, package documentation and clean-environment install tests. Local planning label only; the program row is PROPOSED-NEW-COMMUNITY-012-01 and 012-02.

## V2-M5-SDK-001 — Simulation adapter
Task KOS-SDK-006. Exit: approved simulation interface, adapter conformance tests and smoke tests; all evidence labelled simulation.

## V2-M7-SDK-001 — Telemetry and results
Task KOS-SDK-007. Exit: approved telemetry/event/result contracts, tested lifecycle/stale-data/error paths and reproducible software evidence.

## V2-M8-SDK-001 — Production readiness
Task KOS-SDK-008. Exit: security dispositions, compatibility matrix, release integrity, install/upgrade/recovery procedures, accepted residual risks and completion record.

## Schedule references
Dates are not kept here. The only schedule source is kritva-program `v2/planning/milestones.json` (D-183). Milestone targets are planning dates, not SDK commitments or capacity estimates. M6 remains HOLD without a date.
