# Test evidence — WP-PROTO-CC-001

| Field | Value |
|---|---|
| Commit tested | `916f47a0b484d56cb756fd3d3b844d7db0dc5a53` |
| Environment | Claude Code cloud container (Linux), PostgreSQL 16.15 local cluster, Python 3.13.18, Node 22.23.5, Next.js 15.5.29 |
| Date | 2026-12-14 (Asia/Phnom_Penh) |
| Executed by | Claude (AI Technical Lead). AI-executed, not independent human verification |
| Data | Synthetic seed (`backend/db/seed.py`) only |

## Results

| Check | Command | Expected | Actual | Status |
|---|---|---|---|---|
| Backend tests (T1, T3, T4, T6–T9, T11, T13–T17, T19–T23, T26, contract, RLS role) | `cd backend && pytest -q` | all pass | 39 passed, 0 failed | PASS |
| Mutation check: visible-set predicate removed | edit `sections.py`, run pytest | T4 fails | T4 failed | PASS (test can fail) |
| Mutation check: RLS removed from `workflow_run` | edit `schema.sql`, run pytest | isolation tests fail | T15, T16, T17 and the RLS role test failed | PASS (tests can fail) |
| Mutation check: `dashboard.view` check removed | edit `scope.py`, run pytest | T7 fails | T7 failed | PASS (test can fail) |
| Frontend unit tests | `cd frontend && npm test` | all pass | 3 passed, 0 failed | PASS |
| Frontend typecheck | `npx tsc --noEmit` | exit 0 | exit 0 | PASS |
| Frontend build | `npx next build` | exit 0 | exit 0 | PASS |
| UI as Owner, Approver, Member, cross-tenant, phone (Analyst) | headless Chrome screenshots | sections match role; denials localized | see `owner.png`, `approver.png`, `member.png`, `cross.png`, `phone.png` | PASS (visual, by Claude) |
| Synthetic banner on every screen (C1) | screenshots | banner visible | visible on all 5 | PASS (visual) |
| Docker Compose run | `docker compose up --build` | stack starts | no Docker daemon available | NOT RUN |
| Rate limiting, tracing, browser E2E suite | — | — | not built in prototype | NOT RUN |
| NFR-008 performance baseline | — | — | not run | NOT RUN |

## Backend test list (pytest -rA)

```
{"ts": "2026-12-14T13:39:43+0000", "level": "WARNING", "msg": "error connecting in 'pool-2': connection failed: connection to server at \"127.0.0.1\", port 1 failed: Connection refused\n\tIs the server running on that host and accepting TCP/IP connections?"}
{"ts": "2026-12-14T13:39:44+0000", "level": "WARNING", "msg": "error connecting in 'pool-2': connection failed: connection to server at \"127.0.0.1\", port 1 failed: Connection refused\n\tIs the server running on that host and accepting TCP/IP connections?"}
PASSED tests/test_command_center.py::test_T1_role_section_matrix[owner-a]
PASSED tests/test_command_center.py::test_T1_role_section_matrix[approver-a]
PASSED tests/test_command_center.py::test_T1_role_section_matrix[analyst-a]
PASSED tests/test_command_center.py::test_T1_role_section_matrix[auditor-a]
PASSED tests/test_command_center.py::test_T3_not_permitted_carries_no_data
PASSED tests/test_command_center.py::test_T4_approver_counts_only_visible_approvals
PASSED tests/test_command_center.py::test_T6_no_session
PASSED tests/test_command_center.py::test_T6_invalid_or_expired_session[Bearer nope]
PASSED tests/test_command_center.py::test_T6_invalid_or_expired_session[Bearer dev-expired]
PASSED tests/test_command_center.py::test_T6_invalid_or_expired_session[Basic abc]
PASSED tests/test_command_center.py::test_T6_invalid_or_expired_session[Bearer ]
PASSED tests/test_command_center.py::test_T7_member_without_dashboard_view
PASSED tests/test_command_center.py::test_T8_other_tenant_business_looks_nonexistent
PASSED tests/test_command_center.py::test_T9_client_supplied_tenant_is_ignored
PASSED tests/test_command_center.py::test_T11_removed_member_gets_404
PASSED tests/test_command_center.py::test_T13_T14_no_foreign_ids_in_payload
PASSED tests/test_command_center.py::test_T13_counts_match_own_business_only
PASSED tests/test_command_center.py::test_T15_rls_alone_blocks_cross_tenant_rows
PASSED tests/test_command_center.py::test_T16_no_context_means_no_rows
PASSED tests/test_command_center.py::test_T16_guard_refuses_to_render_without_context
PASSED tests/test_command_center.py::test_T17_pool_does_not_leak_context
PASSED tests/test_command_center.py::test_T19_logs_hold_no_business_content
PASSED tests/test_command_center.py::test_T20_one_section_timeout_others_ok
PASSED tests/test_command_center.py::test_T20_deadline_marks_remaining_sections
PASSED tests/test_command_center.py::test_T21_database_down_is_503
PASSED tests/test_command_center.py::test_T22_counts_consistent_within_snapshot
PASSED tests/test_command_center.py::test_T23_list_cap_and_truncated
PASSED tests/test_command_center.py::test_T26_decision_reflected_without_cache
PASSED tests/test_command_center.py::test_invalid_parameters[params0]
PASSED tests/test_command_center.py::test_invalid_parameters[params1]
PASSED tests/test_command_center.py::test_invalid_parameters[params2]
PASSED tests/test_command_center.py::test_invalid_parameters[params3]
PASSED tests/test_command_center.py::test_invalid_parameters[params4]
PASSED tests/test_command_center.py::test_invalid_business_id
PASSED tests/test_command_center.py::test_sections_filter_and_headers
PASSED tests/test_command_center.py::test_correlation_id_echoed_when_valid
PASSED tests/test_command_center.py::test_window_bounds_terminal_counts
PASSED tests/test_command_center.py::test_metrics_have_no_tenant_labels
PASSED tests/test_command_center.py::test_app_role_cannot_bypass_rls
39 passed, 1 warning in 4.79s
```
