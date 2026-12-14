// PROTOTYPE ONLY: synthetic principals and businesses from backend/db/seed.py.
// Dev tokens are fake, local-only, and exist so roles can be compared side by side.
export const DEMO_BUSINESSES = [
  { id: "10a22810-b276-58f9-b696-b3358c60dcf2", label: "គ្លីនិកសាកល្បង A1 (synthetic)" },
  { id: "48570f04-16c1-5558-8383-d0fdebc295ac", label: "គ្លីនិកសាកល្បង A2 (synthetic)" },
  { id: "e9b7c0b0-f8cc-57d3-8cee-93568edca8b0", label: "អង្គការសាកល្បង B1 (other tenant)" },
] as const;

export const DEMO_PRINCIPALS = [
  { token: "dev-owner-a", label: "ម្ចាស់អាជីវកម្ម (Owner)" },
  { token: "dev-approver-a", label: "អ្នកអនុម័ត (Approver)" },
  { token: "dev-analyst-a", label: "អ្នកវិភាគ (Analyst)" },
  { token: "dev-auditor-a", label: "សវនករ (Auditor)" },
  { token: "dev-member-a", label: "សមាជិក (no dashboard access)" },
] as const;
