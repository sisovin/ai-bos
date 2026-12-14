// Typed client for GET /v1/businesses/{id}/command-center. Responses are untrusted:
// rendered through React text nodes only, never as HTML.
export type SectionStatus = "ok" | "not_permitted" | "unavailable" | "disabled";
export type Section<T> =
  | { status: "ok"; data: T; links?: { list: string } }
  | { status: Exclude<SectionStatus, "ok">; error_code?: string };

export type Summary = {
  business_id: string;
  as_of: string;
  correlation_id: string;
  window_days: number;
  sections: {
    workflows?: Section<{ counts: Record<string, number>; recent_failures: { run_id: string; workflow_name: string; failed_at: string | null; error_code: string | null }[]; truncated: boolean }>;
    agents?: Section<{ counts: Record<string, number> }>;
    approvals?: Section<{ pending_total: number; expiring_24h: number; awaiting_me: number; items: { approval_id: string; action_type: string; risk: string; expires_at: string }[]; truncated: boolean }>;
    reports?: Section<{ in_review: number; approved_this_period: number; recent: { report_id: string; title: string; status: string; updated_at: string }[]; truncated: boolean }>;
    data_findings?: Section<{ missing_count: number; invalid_count: number; import_count_with_open_findings: number }>;
    audit?: Section<{ events: { event_id: string; occurred_at: string; actor_ref: string; action: string; outcome: string }[]; truncated: boolean }>;
    usage?: Section<unknown>;
  };
};

export type ApiResult = { ok: true; body: Summary } | { ok: false; code: string; correlationId?: string };

const BASE = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000";

export async function fetchSummary(businessId: string, token: string, signal?: AbortSignal): Promise<ApiResult> {
  let res: Response;
  try {
    res = await fetch(`${BASE}/v1/businesses/${encodeURIComponent(businessId)}/command-center`, {
      headers: { Authorization: `Bearer ${token}` }, cache: "no-store", signal,
    });
  } catch (e) {
    if ((e as Error).name === "AbortError") throw e;
    return { ok: false, code: "NETWORK" };
  }
  const json = await res.json().catch(() => null);
  if (res.ok && json?.sections) return { ok: true, body: json as Summary };
  return { ok: false, code: typeof json?.error?.code === "string" ? json.error.code : "UNKNOWN",
           correlationId: json?.error?.correlation_id };
}
