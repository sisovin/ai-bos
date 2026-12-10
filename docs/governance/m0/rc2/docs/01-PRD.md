# 01 — Product Requirements Document (PRD)

**Project:** AI Business Operating System (AI-BOS) v1.0  
**Version:** 0.0.1 | **Status:** Draft for Review  
**Date:** ៤ ធ្នូ ២០២៦

## 1. សេចក្តីសង្ខេបផលិតផល

AI-BOS ជាវេទិកាដែលអនុញ្ញាតឱ្យម្ចាស់អាជីវកម្មបង្កើត និងគ្រប់គ្រងអង្គភាពការងារដែលមាន AI agents ច្រើនតួនាទី។ មនុស្សផ្តល់គោលដៅ និងសេចក្តីណែនាំ; ប្រព័ន្ធបង្កើតសំណើរចនាសម្ព័ន្ធ/ភ្នាក់ងារ; ម្ចាស់អាជីវកម្មពិនិត្យ និងអនុម័ត; បន្ទាប់មក orchestrator ចែកចាយការងារទៅ agents តាមសិទ្ធិ។

ផលិតផលត្រូវជា Khmer-first ហើយអាចបន្ថែមភាសាផ្សេងនៅពេលក្រោយ។ វាត្រូវគាំទ្រអាជីវកម្មច្រើនក្នុង tenant និង tenant ច្រើនក្នុង platform ដោយមិនអនុញ្ញាតឱ្យទិន្នន័យឆ្លងកាត់ព្រំដែនសិទ្ធិ។

## 2. បញ្ហាដែលត្រូវដោះស្រាយ

- ការងាររដ្ឋបាល និងរបាយការណ៍ច្រើនត្រូវធ្វើដោយដៃ និងបែកខ្ញែកតាមឯកសារ។
- អាជីវកម្មត្រូវការជំនួយ AI តាមតួនាទី មិនមែន chatbot ទូទៅតែមួយ។
- ការចែកចាយការងាររវាង AI agents ត្រូវមានសិទ្ធិ ការត្រួតពិនិត្យ និង audit trail។
- ទិន្នន័យប្រតិបត្តិការត្រូវមានប្រភព និងការផ្ទៀងផ្ទាត់ មុនបង្កើតសេចក្តីសន្និដ្ឋាន។
- អ្នកប្រើប្រាស់គោលដៅត្រូវការផ្ទាំងប្រើប្រាស់ និងលទ្ធផលជាភាសាខ្មែរ។

## 3. អ្នកប្រើប្រាស់ និងតួនាទី

| Persona | តម្រូវការសំខាន់ |
|---|---|
| ម្ចាស់អាជីវកម្ម / CEO | បង្កើត business workspace, អនុម័ត agent/workflow, មើល dashboard |
| Business Administrator | គ្រប់គ្រងសមាជិក តួនាទី និងការកំណត់ business |
| Program / Operations Manager | បញ្ជាការងារ តាមដាន workflow និងពិនិត្យលទ្ធផល |
| Data / M&E Officer | នាំចូលទិន្នន័យ ពិនិត្យគុណភាព និង KPI |
| Report Reviewer | ពិនិត្យប្រភព តួលេខ និងអនុម័តរបាយការណ៍ |
| Platform Operator | គ្រប់គ្រង platform តាមសិទ្ធិមានកំណត់; មិនមានសិទ្ធិអាន business data ដោយស្វ័យប្រវត្តិ |
| AI Agent | អនុវត្ត task តាម identity, role, tool scope និង policy ដែលបានកំណត់ |

## 4. គោលដៅផលិតផល

1. អ្នកប្រើប្រាស់អាចបង្កើត business workspace ដោយសុវត្ថិភាព។
2. ម្ចាស់អាជីវកម្មអាចពិពណ៌នាអាជីវកម្មជាភាសាខ្មែរ ហើយទទួលបាន proposed organization/agent configuration។
3. អ្នកគ្រប់គ្រងអាចកែសម្រួល និងអនុម័ត agents មុន activation។
4. Lead Orchestrator អាចបែងចែក task ទៅ specialized agents តាម policy។
5. Agents អាចប្រើតែ data, knowledge និង tools ដែលបានអនុញ្ញាត។
6. Monthly reporting workflow អាចបង្កើត draft report មាន source references និងបង្ហាញ missing data។
7. Human reviewer អាច approve, reject ឬ request revision។
8. Dashboard បង្ហាញ workflow state, agent status, approval queue និង report artifacts។
9. សកម្មភាពសំខាន់ៗអាចតាមដានតាម audit trail។

## 5. វិសាលភាព MVP

### 5.1 In Scope (P0)
- Khmer-first authentication, business workspace និង user membership.
- Tenant/business context និង RBAC/permission checks.
- Business profile និង natural-language business description.
- Agent templates និង manual/natural-language agent configuration.
- Agent registry, hierarchy និង controlled delegation.
- Provider-independent LLM adapter; integration ដំបូងយ៉ាងតិចមួយ provider ក្នុង test environment.
- Task/workflow execution state និង approval gate.
- CSV/XLSX ឬ structured data import សម្រាប់ pilot.
- Data validation និង deterministic KPI calculations.
- Monthly operational reporting draft.
- QA checks, source references, missing-data disclosure.
- Dashboard មូលដ្ឋាន និង audit trail.

### 5.2 In Scope (P1 ប្រសិនបើសមត្ថភាពអនុញ្ញាត)
- Permission-scoped RAG លើឯកសារសាកល្បង.
- Provider routing policies និង cost metering មូលដ្ឋាន.
- Scheduled workflow មួយក្នុង controlled environment.
- Export report ទៅ DOCX/PDF.

### 5.3 Out of Scope សម្រាប់ MVP ដំបូង
- Autonomous clinical decision-making, diagnosis, treatment, triage ឬការកែប្រែ patient-care records.
- Autonomous payment, bank transfer ឬការចុះកិច្ចសន្យា.
- Full ERP/CRM/accounting suite.
- Full commercial billing and payment settlement; M9 ជាដំណាក់កាលបន្ទាប់.
- Production use with identifiable patient data មុន privacy/security approval.
- Full microservices decomposition មុនមាន evidence នៃតម្រូវការពង្រីក.
- Autonomous provider fallback ដែលអាចបញ្ជូន sensitive data ទៅ provider មិនបានអនុម័ត.

## 6. User journeys

### Journey A — បង្កើតអាជីវកម្ម
1. អ្នកប្រើប្រាស់ចុះឈ្មោះ និងផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។
2. បង្កើត business workspace។
3. បញ្ចូលឈ្មោះ ប្រភេទ និងការពិពណ៌នាអាជីវកម្មជាភាសាខ្មែរ។
4. AI បង្កើតសំណើ departments/agents/workflows។
5. ម្ចាស់អាជីវកម្មពិនិត្យ កែសម្រួល និងអនុម័ត។
6. ប្រព័ន្ធបង្កើត business configuration version និង audit event។

### Journey B — បង្កើត និងប្រើ agent
1. អ្នកគ្រប់គ្រងជ្រើស template ឬពិពណ៌នា agent។
2. ប្រព័ន្ធបង្កើត draft role, instructions, input/output schema, tools, permissions និង supervisor។
3. Owner/admin ពិនិត្យ permission set និង autonomy level។
4. Agent ត្រូវបាន test ក្នុង sandbox។
5. អ្នកមានសិទ្ធិអនុម័ត activation។
6. Task execution ត្រូវពិនិត្យ authorization ម្តងទៀតនៅពេល run។

### Journey C — Monthly operational reporting
1. Program Manager បើក reporting workflow និងជ្រើស reporting period។
2. Data Collector ទាញយក/នាំចូល authorized records។
3. Validator ពិនិត្យ completeness, duplicates, types និង business rules។
4. M&E Agent គណនា KPI ដោយ deterministic code មិនមែន LLM arithmetic តែមួយ។
5. Analyst សង្ខេប trends និង gaps ដោយភ្ជាប់ source evidence។
6. Reporting Agent បង្កើត draft report ជាភាសាខ្មែរ។
7. QA Agent ពិនិត្យ source coverage, calculations, unsupported claims និង missing values។
8. Human reviewer approve/reject/request revision។
9. Approved artifact ត្រូវរក្សាទុកជាមួយ version, approver និង audit record។

## 7. Functional requirements

| ID | តម្រូវការ | Priority |
|---|---|---|
| FR-001 | UI និងសារប្រព័ន្ធសំខាន់ៗត្រូវគាំទ្រភាសាខ្មែរ | P0 |
| FR-002 | អ្នកប្រើប្រាស់អាចបង្កើត account និង authenticate ដោយសុវត្ថិភាព | P0 |
| FR-003 | អ្នកប្រើប្រាស់អាចបង្កើត business workspace | P0 |
| FR-004 | ប្រព័ន្ធត្រូវ enforce tenant/business authorization នៅ server-side | P0 |
| FR-005 | អ្នកគ្រប់គ្រងអាចអញ្ជើញ/ដកសមាជិក និងកំណត់ roles | P0 |
| FR-006 | អ្នកប្រើប្រាស់អាចបញ្ចូល business description ជាភាសាខ្មែរ | P0 |
| FR-007 | ប្រព័ន្ធអាចបង្កើត proposed business/agent configuration | P0 |
| FR-008 | អ្នកគ្រប់គ្រងអាចកែសម្រួល និង version configuration | P0 |
| FR-009 | Agent មាន role, instructions, input/output schema, tools និង permissions ច្បាស់ | P0 |
| FR-010 | Agent hierarchy/delegation ត្រូវគោរព permission boundaries | P0 |
| FR-011 | LLM calls ត្រូវឆ្លងកាត់ provider-independent gateway | P0 |
| FR-012 | Provider/model selection ត្រូវគោរព allowlist, privacy និង budget policy | P0 |
| FR-013 | Task/workflow មាន persistent state និង execution history | P0 |
| FR-014 | Sensitive action ត្រូវ pause រង់ចាំ approval ដែល bind ទៅ action ជាក់លាក់ | P0 |
| FR-015 | Agent/tool execution ត្រូវពិនិត្យ authorization នៅពេល execute | P0 |
| FR-016 | Data import ត្រូវរក្សា source, import time និង validation result | P0 |
| FR-017 | Data validation ត្រូវរកឃើញ missing, duplicate, invalid និង inconsistent records | P0 |
| FR-018 | KPI calculations ត្រូវអនុវត្តដោយ deterministic, testable code | P0 |
| FR-019 | Report draft ត្រូវបង្ហាញ source references, reporting period និង missing data | P0 |
| FR-020 | Human reviewer អាច approve/reject/request revision | P0 |
| FR-021 | Dashboard បង្ហាញ workflow, agent, approval និង report status | P0 |
| FR-022 | Audit events ត្រូវកត់ត្រា actor, tenant, business, action, time និង outcome | P0 |
| FR-023 | Knowledge retrieval ត្រូវ filter តាម permission និង tenant/business scope | P1 |
| FR-024 | Usage/cost metering ត្រូវ associate ទៅ tenant/business/agent/task | P1 |
| FR-025 | Report export ជា DOCX/PDF | P1 |

## 8. Product success measures

- 100% of defined cross-tenant negative tests pass.
- 100% of high-risk action tests are blocked without valid approval.
- Pilot workflow completes from authorized input to reviewed report.
- All KPI test fixtures match independently calculated expected values.
- All missing/invalid source data are surfaced rather than silently imputed.
- All material report claims are traceable to source records or clearly labelled analysis.
- Khmer review passes for all P0 screens and user-facing workflow messages.
- Every workflow run has a traceable execution record.
- No critical/high security finding remains unresolved at MVP acceptance.

Targets are acceptance targets, not current achievements.

## 9. Assumptions and constraints

- Initial deployment is a controlled local/test environment.
- Use synthetic or properly de-identified data during development.
- One provider integration is sufficient for the first end-to-end MVP; all three providers remain architectural targets.
- Owner/approver identities and actual team capacity are not yet assigned.
- Data formats and KPI definitions for the NGO reporting pilot must be supplied and approved by the domain owner.
- Workflow engine vendor/library is an open decision pending technical evaluation.

## 10. Open product decisions

1. Exact organization and business hierarchy (tenant → business → branch → department).
2. Pilot data dictionary, reporting template and authoritative KPI formulas.
3. Initial user roles and permission matrix.
4. Authentication method and identity provider.
5. Approved AI provider(s), region, data retention and contractual terms.
6. Whether pilot imports CSV, XLSX, API, or all.
7. Khmer calendar/date display conventions and numeral display preference.
8. Hosting region, backup retention and operational owner.
9. Data classification and privacy/legal requirements for the pilot.
10. Named reviewers and formal approval authority.
