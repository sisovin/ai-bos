# EV-PM-02-02 — Review-Checklist Technical Evidence (Items 1, 3, 4) v0.1

**Evidence ID:** `EV-PM-02-02`
**Prepared by:** Claude (AI-assisted technical evidence registrar), **not a human reviewer**
**Prepared at:** 2026-12-12T17:32:50Z (UTC) | 13 December 2026, 00:32:50 (Cambodia Time, UTC+7)
**Repository state examined:** branch `governance/pm02-ev02-submission-20261212` at `d53af1326610c953d9cd5275511404c3a6372d76`
**Status:** TECHNICAL EVIDENCE FOR HUMAN REVIEW. This record does **not** tick any checklist item, approve evidence or close PM-02. Checklist items 1, 3 and 4 are satisfied only when the human reviewer confirms this evidence in a personally authenticated record.
**Human confirmation:** [PR #11 comment 7656844610](https://github.com/sisovin/ai-bos/pull/11#issuecomment-7656844610) by `sisovin` (OWNER), 2026-12-12T17:50:24Z, SHA-256 `5a1be092f70d67c7065a8ed26431e3c7a93466d4985cb291edb0ad871c090f7f`.

## Item 1 — Re-fetch the source comment and compare it to the capture

**Method:** GitHub REST API, unauthenticated public read: `GET https://api.github.com/repos/sisovin/ai-bos/issues/comments/7652723066` (HTTP 200). SHA-256 was computed over the UTF-8 bytes of the returned `body`, and that body was compared byte-for-byte with the committed snapshot file.

| Property | Captured value (evidence record) | Live value at re-fetch | Result |
|---|---|---|---|
| Author login / association | `sisovin` / `OWNER` | `sisovin` / `OWNER` | MATCH |
| Created | `2026-12-12T13:49:45Z` | `2026-12-12T13:49:45Z` | MATCH |
| Last edit (`updated_at`) | `2026-12-12T14:45:06Z` | `2026-12-12T14:45:06Z` | MATCH (no edit since capture) |
| Body UTF-8 bytes | 6,065 | 6,065 | MATCH |
| Body SHA-256 | `528e73a0c156eefeca4f6512e985b2833761a5a2f99998a5926e6e936fdd3f3e` | `528e73a0c156eefeca4f6512e985b2833761a5a2f99998a5926e6e936fdd3f3e` | MATCH |
| Snapshot file vs live body | — | byte-identical | MATCH |

## Item 3 — Permission matrix and authority limits: exact versions reviewed

| Document | Commit | Bytes | SHA-256 | vs recorded value |
|---|---|---:|---|---|
| `docs/governance/m0/m0-2/pm-02/PM-02_PERMISSION_AND_SOD_MATRIX_v0.1.md` | `be92d59` (PR #4 head), `117ad30` (baseline) and `d53af13` (current) | 5,644 | `6e82ac00a4b1cf4fa13b803308451d70e012a12987dc3cd34b355b60eb6b979f` | MATCH at all three commits |
| `docs/governance/m0/m0-2/pm-02/PM-02_AUTHORITY_REGISTER_v0.1.md` | `be92d59`, `117ad30` and `d53af13` | 6,147 | `9b59222f2c3ec04f0c754aff3b1085fe93fcc0dab3b1d31a98d321528b37bd12` | MATCH at all three commits |

`git log 117ad30..d53af13` shows no commits touching either file. The attestation comment's "Reviewed Commit" `be92d59f8a45e002a18056d979de848513ba88a5` is confirmed as the PR #4 head (see item 4), so the attestation is bound to the same document versions recorded in the evidence index.

**Permission/SoD content summary (for the reviewer to confirm):**
- The single human Owner is **A** (accountable) for all decisions.
- AI services are **R/C** at most.
- Merge, deploy, publish, confidential-file access, paid API use and sensitive-data transfer are **BLOCK by default** for every AI.
- Independent specialist sign-off cannot be self-certified.
- Marking a blocker closed, M0 GO or M1 authorized requires all applicable gates.
- Autonomy L2/L3 is deny-by-default.
- No delegation of final gate authority is active.

The attestation's authority limitations (section 1 of the comment) are consistent with these rules. No contradiction was found.

## Item 4 — Content examination

**Factual claims checked against primary sources:**

| Claim in attestation | Source checked | Result |
|---|---|---|
| PR #4 merged 2026-12-12 13:26:05 UTC | `GET /repos/sisovin/ai-bos/pulls/4` → `merged: true`, `merged_at: 2026-12-12T13:26:05Z` | TRUE |
| Merge commit `6054ee9…` | same → `merge_commit_sha: 6054ee9251013b26c60837dda69b7b94816657d1`, and the commit exists locally | TRUE |
| Reviewed commit `be92d59…` | same → `head.sha: be92d59f8a45e002a18056d979de848513ba88a5` | TRUE |
| Signed by the project owner's GitHub account | comment `author_association: OWNER`, login `sisovin` | TRUE (account-level; legal identity not independently certified) |

**Conflicts:** The structural self-review conflict is disclosed. No other material conflict is declared. This is consistent with matrix section 4 and register section 2.

**Independent-assurance obligations:** No independent qualified reviewer has been appointed (`independent_qualified_reviewers_verified: 0`). The attestation commits to obtaining independent assessment "wherever required" and does **not** waive it. The obligation is **unresolved but not bypassed**, and it remains a standing condition for F2, F3 and F4 decisions.

**Unauthorized disclosure:** A pattern scan of the live body found no email addresses, access tokens, private keys or credentials. The numeric matches were the comment ID and a date (false positives). The only personal datum is the owner's own name, which the owner discloses themselves. There is no health or restricted data.

**False or overreaching claims:** None found. The attestation states that it does not authorize PM-02 closure, M0 GO, M1 or deployment.

**Discrepancies observed (not false claims; flagged for the reviewer):**
1. Matrix section 5 "Human attestation fields (unfilled)" still reads PENDING, and register section 6 still lists EV-PM-02-02 as DRAFT. These are preparation-time records that the attestation now supersedes. Editing them would change the hashes bound to the attestation, so they are left unchanged. A later v0.2 revision should reference the attestation.
2. The section 3 human decision in the decision form was committed in `aeda788` under the placeholder git author `Your Name <you@example.com>`. Its "decision URL" points to the attestation comment itself, not to a separate review decision. A personally posted review-decision comment is required to bind the review outcome to an authenticated source.

## Reproduction

```bash
curl -s https://api.github.com/repos/sisovin/ai-bos/issues/comments/7652723066 > c.json
python -c "import json,hashlib;b=json.load(open('c.json',encoding='utf-8'))['body'].encode();print(len(b),hashlib.sha256(b).hexdigest())"
curl -s https://api.github.com/repos/sisovin/ai-bos/pulls/4 | python -c "import json,sys;d=json.load(sys.stdin);print(d['merged_at'],d['merge_commit_sha'],d['head']['sha'])"
git show be92d59f8a45e002a18056d979de848513ba88a5:docs/governance/m0/m0-2/pm-02/PM-02_PERMISSION_AND_SOD_MATRIX_v0.1.md | sha256sum
git show be92d59f8a45e002a18056d979de848513ba88a5:docs/governance/m0/m0-2/pm-02/PM-02_AUTHORITY_REGISTER_v0.1.md | sha256sum
```

`PM-02 OPEN / M0 NO-GO / M1 NOT AUTHORIZED`
