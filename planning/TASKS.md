# Kritva SDK Task Register

**Classification:** PLANNING_ONLY. KOS-SDK-001 to 003 are complete in this repository and the owner decided on 2026-11-26 to accept them (interim D-047 review, not independent); kritva-program records that acceptance (approvals A904 to A906) and credits them at baseline v20; credit decisions stay with kritva-program. KOS-SDK-005 started 2026-11-27 on the owner's authorization, is implemented and merged (pull requests 17 to 20, main 3505859) and is in the frozen program baseline v17 (D-161, weight 5): kritva-program records the owner's acceptance (approval A907, D-161; the manual criteria AC-003, AC-006 and AC-014 were decided PASS by the owner) and credits it at baseline v20. KOS-SDK-004 and 006 to 009 are approved plan scope (D-153), not started, not accepted. KOS-SDK-010 and 011 are local proposals recorded by D-201 as the anchors for the program rows PROPOSED-NEW-COMMUNITY-012-01 and 012-02; they have no weight of their own, are not started and earn no credit.

| Task ID | Title | Local milestone | Status | Dependency |
|---|---|---|---|---|
| KOS-SDK-001 | Define Python-first SDK architecture and developer API | V2-M1-SDK-001 | COMPLETE, owner decision to accept 2026-11-26 (interim D-047, not independent); program acceptance recorded (approval A904), credited at baseline v20 | capability contract review |
| KOS-SDK-002 | Establish Python package foundation and reproducible build | V2-M2-SDK-001 | COMPLETE, owner decision to accept 2026-11-26 (interim D-047, not independent); program acceptance recorded (approval A905), credited at baseline v20 | SDK-001 approval |
| KOS-SDK-003 | Implement configuration, contract compatibility and Sense models | V2-M2-SDK-001 | COMPLETE, owner decision to accept 2026-11-26 (interim D-047, not independent); program acceptance recorded (approval A906), credited at baseline v20 | SDK-001/002; Sense 0.1.0 (APPROVED) |
| KOS-SDK-004 | Define and implement Control Plane client adapter | V2-M3-SDK-001 | APPROVED_PLAN, NOT_STARTED (D-153; conditional on its upstream contracts; no credit) | approved Control Plane API/security |
| KOS-SDK-005 | Implement Sense API adapter | V2-M3-SDK-001 | COMPLETE (implemented and merged, main 3505859; in program baseline v17, D-161); program acceptance recorded (approval A907; manual criteria decided PASS by the owner), credited at baseline v20 | Sense 0.1.0 (APPROVED); SDK-003 |
| KOS-SDK-006 | Add simulation adapter | V2-M5-SDK-001 | APPROVED_PLAN, NOT_STARTED (D-153; conditional on its upstream contracts; no credit) | approved simulation contract |
| KOS-SDK-007 | Add telemetry, event and result interfaces | V2-M7-SDK-001 | APPROVED_PLAN, NOT_STARTED (D-153; conditional on its upstream contracts; no credit) | approved telemetry/result contracts |
| KOS-SDK-010 | Provide the SDK Python developer API (no CLI) | V2-M4-SDK-001 | PROPOSED (D-201), anchor for PROPOSED-NEW-COMMUNITY-012-01; NOT_STARTED; no credit | SDK-001 to 005; Studio owns the CLI (KOS-STUDIO-004) |
| KOS-SDK-011 | Add SDK API examples, package documentation and clean-environment tests | V2-M4-SDK-001 | PROPOSED (D-201), anchor for PROPOSED-NEW-COMMUNITY-012-02; NOT_STARTED; no credit | KOS-SDK-010 |
| KOS-SDK-009 | Implement Motion, Mind and Skill adapters | V2-M3-SDK-001 | APPROVED_PLAN, NOT_STARTED (D-153; conditional on its upstream contracts; no credit) | approved, tagged Motion/Mind/Skill contracts (currently DRAFT/PROPOSED) |
| KOS-SDK-008 | Complete security, compatibility and release readiness | V2-M8-SDK-001 | APPROVED_PLAN, NOT_STARTED (D-153; conditional on its upstream contracts; no credit) | previous milestones |
| KOS-SDK-012 | Maintenance fixes: bug, test and CI corrections after acceptance, one pull request each | none (maintenance) | NOT_STARTED (proposed 2026-12-15 for the owner to register and start; no weight, no credit) | none |

D-201 narrows PROPOSED-NEW-COMMUNITY-012-01 to the SDK Python developer API and gives the CLI to kritva-studio (KOS-STUDIO-004). KOS-SDK-006 is the simulation adapter only; examples move to KOS-SDK-011.

IDs are stable and not reusable. Each task has a task definition and criteria. Local status does not create program credit.
