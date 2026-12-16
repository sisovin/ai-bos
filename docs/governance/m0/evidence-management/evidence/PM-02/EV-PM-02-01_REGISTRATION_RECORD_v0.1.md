# EV-PM-02-01 — Registration Record v0.1

**Evidence ID:** `EV-PM-02-01` — named reviewer roster and formal authority
**Status:** `HUMAN_ACCEPTED` (EV-PM-02-01 only) / hash binding PASSED / one owner field still PENDING (section 4)
**Registered:** 2026-12-14 (ICT) by the AI registrar. This record transcribes and verifies owner posts. It is not a human decision.
**Boundary:** PM-02 OPEN / M0 NO-GO / M1 NOT AUTHORIZED.

## 1. Attested artifact

| Artifact | Commit | SHA-256 (Git blob) | Bytes |
|---|---|---|---|
| `docs/governance/m0/m0-2/pm-02/PM-02_AUTHORITY_REGISTER_v0.2.md` | `b00f17613aa2e1429b2e701f540064afb9be4da6` | `4daf2b677bc97cdcb1c598244dc7f32b1d65f4be2de0910ec02f4cc0423a24cf` | 9,963 |
| `docs/governance/m0/m0-2/pm-02/PM-02_PERMISSION_AND_SOD_MATRIX_v0.2.md` | same | `020b1942e3840f7442e74d4e3ae143f2c8282f7be4fee6e8c7d9540b406f4f0a` | 6,747 |
| `docs/governance/m0/m0-2/pm-02/PM-02_EV03_SCOPE_DECISION_v0.1.md` | same | `eb0664aef219c24a6978eea96d0862c65001016f2474c9e0154f89dcb4fc71e3` | 3,596 |

## 2. Owner posts on PR #12 (all by `sisovin`, `author_association: OWNER`)

Captured on 2026-12-14 through the GitHub REST API. Each snapshot file holds the exact UTF-8 body bytes. A `.gitattributes` `-text` rule keeps their CRLF/LF bytes unchanged in Git.

| Role | Post | Created (UTC) | Edited (UTC) | Body bytes | Body SHA-256 | Snapshot |
|---|---|---|---|---|---|---|
| **Canonical attestation** | [comment 7691846103](https://github.com/sisovin/ai-bos/pull/12#issuecomment-7691846103) | 2026-12-14T08:07:24Z | not edited | 1,541 | `ec94258d07f6d19eb5790ee3cd0a774d3cb6d521e0a0214670a0fb062b332c07` | [snapshot](EV-PM-02-01_OWNER_ATTESTATION_SNAPSHOT_v0.1.md) |
| **Completion + Option A** | [comment 7691953858](https://github.com/sisovin/ai-bos/pull/12#issuecomment-7691953858) | 2026-12-14T08:12:05Z | 2026-12-14T08:20:28Z | 687 | `34fe625cdfd51cfecdb3fa81b6904f681517a8c11250ea6ebade0291d9883278` | [snapshot](EV-PM-02-01_COMPLETION_AND_OPTION_A_SNAPSHOT_v0.1.md) |
| Superseded | [review 6326469139](https://github.com/sisovin/ai-bos/pull/12#pullrequestreview-6326469139) (COMMENTED, commit `b00f176`) | 2026-12-14T07:48:43Z | — | 1,431 | `a709e579951892f183e91659fef83f2933898472c9758004b0d53720a46743fe` | [snapshot](EV-PM-02-01_SUPERSEDED_REVIEW_6326469139_SNAPSHOT_v0.1.md) |
| Superseded | [review 6326523599](https://github.com/sisovin/ai-bos/pull/12#pullrequestreview-6326523599) (COMMENTED, commit `b00f176`) | 2026-12-14T07:53:51Z | — | 1,599 | `948eb51baf940598a99f957b138dd3ad3592c1208b013a47a9fe73da99e385f8` | [snapshot](EV-PM-02-01_SUPERSEDED_REVIEW_6326523599_SNAPSHOT_v0.1.md) |

The owner designated comment 7691846103 as canonical and declared that it supersedes both reviews (comment 7691953858, section A).

## 3. Verification

| Check | Result | Evidence |
|---|---|---|
| Author is the Project Owner's account | **Passed** | `sisovin`, `author_association: OWNER` on all four posts |
| Reviewed commit is the PR head | **Passed** | Posts name `b00f176…`; PR #12 head at capture = `b00f17613aa2…` |
| Owner-reported Register hash and bytes | **Passed** | Comment 7691846103: `4daf2b67…a24cf`, 9,963 = section 1 |
| Owner-reported Matrix hash and bytes | **Passed** | Comment 7691846103: `020b1942…f4f0a`, 6,747 = section 1 |
| Snapshot bytes = API body bytes = Git blob bytes | **Passed** | Recomputed for all four files at staging |
| Gate G1 content attested (owner, functions, no substitute, no other humans, GitHub account linkage) | **Passed** | Comment 7691846103, Items 1–3 |
| Owner's own hash-check time | **Not recorded** | `<date/time ICT>` left unfilled. The check happened before 2026-12-14T08:07:24Z. |

## 4. Transcribed owner decisions

1. **EV-PM-02-01:** "ATTEST ROSTER v0.2 AS EVIDENCE FOR EV-PM-02-01 ONLY" (comment 7691846103) → `HUMAN_ACCEPTED`.
2. **Independence for F1 and F5:** "independent qualified review is NOT REQUIRED" (comment 7691953858, Item 4). F2, F3 and F4 remain REQUIRED (comment 7691846103, Item 4).
3. **EV-PM-02-02 follow-up condition:** "I accept Permission/SoD Matrix v0.2 section 5. This closes the EV-PM-02-02 follow-up condition" (comment 7691846103, Item 5) → condition **closed**.
4. **Matrix v0.2 effective date: PENDING.** Both comments leave the choice unfilled (`[2026-12-12T17:50:24Z / other date]`). The registrar does not choose a date for the owner.
5. **Option A for EV-PM-02-03:** "CONFIRM OPTION A FOR EV-PM-02-03" (comment 7691953858), bound to commit `b00f176`, which contains the scope record → **authenticated**.

## 5. Registrar notes on Option A (no silent correction)

- The first version of comment 7691953858 (08:12:05Z, GitHub edit history) contained a section B. That section had ticked boxes for "Option A governs EV-PM-02-03" and "I understand and accept consequences 1–5", with the scope-record hash left as a placeholder.
- The owner's edit at 08:20:28Z removed section B. The final body keeps only the decision line "CONFIRM OPTION A FOR EV-PM-02-03".
- The registrar treats only the **final body** as the attestation. It does not count the removed ticks. Therefore:
  - Option A is confirmed.
  - **Explicit acceptance of consequences 1–5 is not recorded.** The consequences still follow from Option A and from the owner's own statements (F2/F3/F4 independent review required).
  - The owner did not report their own hash of the scope record. The binding rests on commit `b00f176`.

## 5A. Registrar correction — PR #12 state at the time of the posts

The registrar did not check the PR state when it first captured the posts. GitHub issue events for PR #12 show:

| Time (UTC) | Event | Actor |
|---|---|---|
| 2026-12-14T07:54:30Z | closed (not merged) | `sisovin` |
| 2026-12-14T07:55:18Z | head branch deleted | `sisovin` |
| 2026-12-14T08:33:00Z | reopened | `sisovin` account. The AI ran `gh pr reopen 12` on the owner's explicit instruction, using the owner's authenticated CLI session. |

- Review 6326469139 was posted while the PR was open. Review 6326523599 (07:53:51Z) was posted 39 seconds before the close.
- Comments 7691846103 and 7691953858 were posted **while PR #12 was closed**.
- The head branch was restored when the AI pushed commit `7b84f61` before the reopen.
- **Effect on evidence:** none on authenticity or hash binding. The posts are by `sisovin` (OWNER), and commit `b00f176` stays reachable from the restored branch and from `refs/pull/12/head` history. The record is corrected so it does not imply that the PR was open throughout.

## 6. What this does not do

It does not accept EV-PM-02-03, close PM-02, appoint an independent reviewer, approve any RC2 document, or authorize M0 GO or M1.
