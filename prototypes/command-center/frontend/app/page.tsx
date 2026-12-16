"use client";
// PROTOTYPE Command center (M0-CGO-001). Renders the backend-authoritative summary:
// a section the user may not see, or that failed, is shown as such, never as zero.
import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import { fetchSummary, type ApiResult, type Section, type Summary } from "../lib/api";
import { DEMO_BUSINESSES, DEMO_PRINCIPALS } from "../lib/demo";
import { digits, phnomPenh } from "../lib/format";
import { km } from "../i18n/km";

const REFRESH_MS = 60_000;

export default function CommandCenter() {
  const [businessId, setBusinessId] = useState<string>(DEMO_BUSINESSES[0].id);
  const [token, setToken] = useState<string>(DEMO_PRINCIPALS[0].token);
  const [khmer, setKhmer] = useState(true);
  const [result, setResult] = useState<ApiResult | null>(null);
  const [loading, setLoading] = useState(false);
  const inflight = useRef<AbortController | null>(null);
  const lastAsOf = useRef<string>("");

  // Prototype convenience: ?biz=<id>&as=<demo token> preselects a synthetic business/role.
  useEffect(() => {
    const q = new URLSearchParams(window.location.search);
    const biz = q.get("biz"), as = q.get("as");
    if (biz && DEMO_BUSINESSES.some((b) => b.id === biz)) setBusinessId(biz);
    if (as && DEMO_PRINCIPALS.some((p) => p.token === as)) setToken(as);
  }, []);

  const load = useCallback(async () => {
    inflight.current?.abort();
    const ctrl = new AbortController();
    inflight.current = ctrl;
    setLoading(true);
    try {
      const r = await fetchSummary(businessId, token, ctrl.signal);
      // Discard an out-of-order response older than the one shown.
      if (r.ok && lastAsOf.current && r.body.as_of < lastAsOf.current) return;
      if (r.ok) lastAsOf.current = r.body.as_of;
      setResult(r);
    } catch {
      /* aborted: a newer request replaced it */
    } finally {
      if (inflight.current === ctrl) setLoading(false);
    }
  }, [businessId, token]);

  useEffect(() => {
    lastAsOf.current = "";
    setResult(null);
    load();
    const onFocus = () => load();
    window.addEventListener("focus", onFocus);
    const t = window.setInterval(load, REFRESH_MS);
    return () => { window.removeEventListener("focus", onFocus); window.clearInterval(t); inflight.current?.abort(); };
  }, [load]);

  const d = (v: string | number) => digits(v, khmer);

  return (
    <>
      <div className="banner" role="note"><strong>{km.bannerTitle}</strong><span>{km.bannerBody}</span></div>
      <header className="top">
        <div className="brand">AI-BOS</div>
        <label className="field">{km.workspace}
          <select value={businessId} onChange={(e) => setBusinessId(e.target.value)}>
            {DEMO_BUSINESSES.map((b) => <option key={b.id} value={b.id}>{b.label}</option>)}
          </select>
        </label>
        <label className="field">{km.viewAs}
          <select value={token} onChange={(e) => setToken(e.target.value)}>
            {DEMO_PRINCIPALS.map((p) => <option key={p.token} value={p.token}>{p.label}</option>)}
          </select>
        </label>
        <div style={{ flex: 1 }} />
        <label className="check"><input type="checkbox" checked={khmer} onChange={(e) => setKhmer(e.target.checked)} />{km.digits} (KH-03)</label>
      </header>
      <div className="shell">
        <nav className="side" aria-label="ម៉ឺនុយមេ">
          {km.nav.map(([k, e], i) => (
            <a key={e} href="#" aria-current={i === 0 ? "page" : undefined}><span>{k}</span><small>{e}</small></a>
          ))}
        </nav>
        <main aria-busy={loading}>
          <div className="head">
            <div>
              <h1>{km.title}</h1>
              <p className="sub" aria-live="polite">
                {result?.ok ? `${km.updated} ${phnomPenh(result.body.as_of, khmer)} ${km.tz} · ` : loading ? `${km.loading} · ` : ""}
                {km.scopeNote}
              </p>
            </div>
            <button className="btn ghost" onClick={load} disabled={loading}>{km.refresh}</button>
          </div>
          {result && !result.ok && <ErrorPanel code={result.code} correlationId={result.correlationId} onRetry={load} />}
          {result?.ok && <Body s={result.body} d={d} khmer={khmer} />}
        </main>
      </div>
    </>
  );
}

function ErrorPanel({ code, correlationId, onRetry }: { code: string; correlationId?: string; onRetry: () => void }) {
  return (
    <div className="alert" role="alert">
      <strong>✕ {km.errors[code] ?? km.errors.UNKNOWN}</strong>
      {correlationId && <div className="ref">{km.reference}: <span className="mono">{correlationId}</span></div>}
      {(code === "SERVICE_UNAVAILABLE" || code === "NETWORK") && (
        <div style={{ marginTop: 8 }}><button className="btn" onClick={onRetry}>{km.retry}</button></div>
      )}
    </div>
  );
}

/** Renders ok data, or the section's non-ok state with icon + words (never colour alone, never zero). */
function SectionState<T>({ sec, children }: { sec: Section<T> | undefined; children: (data: T) => ReactNode }) {
  if (!sec) return null;
  if (sec.status === "ok") return <>{children(sec.data)}</>;
  const icon = sec.status === "not_permitted" ? "🔒︎" : sec.status === "unavailable" ? "⚠︎" : "○";
  return <div className="state" role="status"><span aria-hidden="true">{icon}</span>{km.state[sec.status]}</div>;
}

function Tile<T>({ title, sec, tone, render }: { title: string; sec: Section<T> | undefined; tone: string; render: (data: T) => [string, string] }) {
  return (
    <section className="card tile">
      <h2>{title}</h2>
      <SectionState sec={sec}>
        {(data) => { const [v, note] = render(data); return (<><div className="big">{v}</div><div className={`note tone-${tone}`}>{note}</div></>); }}
      </SectionState>
    </section>
  );
}

const RISK: Record<string, [string, string]> = { low: ["off", "●"], medium: ["wait", "◆"], high: ["fail", "▲"], critical: ["fail", "▲"] };
const AGENT: Record<string, [string, string]> = { active: ["ok", "✓"], draft: ["off", "○"], pending_approval: ["wait", "◷"], suspended: ["fail", "✕"], retired: ["off", "○"] };
const OUTCOME: Record<string, [string, string]> = { success: ["ok", "✓"], denied: ["wait", "◆"], failed: ["fail", "✕"] };

function Pill({ map, k, label }: { map: Record<string, [string, string]>; k: string; label: string }) {
  const [cls, icon] = map[k] ?? ["off", "○"];
  return <span className={`pill ${cls}`}><span aria-hidden="true">{icon}</span>{label}</span>;
}

function More({ show }: { show: boolean }) {
  return show ? <div style={{ fontSize: 13, marginTop: 6 }}><a href="#">{km.more}</a></div> : null;
}

function Body({ s, d, khmer }: { s: Summary; d: (v: string | number) => string; khmer: boolean }) {
  const sec = s.sections;
  return (
    <>
      <div className="tiles">
        <Tile title={km.tiles.active} sec={sec.workflows} tone="run"
          render={(w) => [d(w.counts.running + w.counts.queued), km.tiles.activeNote(d(w.counts.needs_review + w.counts.waiting_for_approval))]} />
        <Tile title={km.tiles.pending} sec={sec.approvals} tone="wait"
          render={(a) => [d(a.pending_total), km.tiles.pendingNote(d(a.expiring_24h))]} />
        <Tile title={km.tiles.agents} sec={sec.agents} tone="off"
          render={(g) => [`${d(g.counts.active)} / ${d(Object.values(g.counts).reduce((x, y) => x + y, 0))}`, km.tiles.agentsNote(d(g.counts.draft + g.counts.pending_approval))]} />
        <Tile title={km.tiles.failed(d(s.window_days))} sec={sec.workflows} tone="fail"
          render={(w) => [d(w.counts.failed), km.tiles.failedNote]} />
      </div>

      <div className="row">
        <section className="card wide">
          <div className="cardhead"><h2>{km.sections.approvals}</h2></div>
          <SectionState sec={sec.approvals}>
            {(a) => (
              <>
                <div className="sub">{km.awaitingMe}: {d(a.awaiting_me)}</div>
                {a.items.length === 0 ? <div className="state">{km.none}</div> : (
                  <div className="scroll"><table>
                    <thead><tr><th>{km.cols.action}</th><th>{km.cols.risk}</th><th>{km.cols.expires}</th></tr></thead>
                    <tbody>{a.items.map((it) => (
                      <tr key={it.approval_id}>
                        <td>{it.action_type}<div className="mono">{it.approval_id.slice(0, 8)}</div></td>
                        <td><Pill map={RISK} k={it.risk} label={km.risk[it.risk] ?? it.risk} /></td>
                        <td>{phnomPenh(it.expires_at, khmer)}</td>
                      </tr>))}</tbody>
                  </table></div>
                )}
                <More show={a.truncated} />
              </>
            )}
          </SectionState>
        </section>
        <section className="card">
          <div className="cardhead"><h2>{km.sections.agents}</h2></div>
          <SectionState sec={sec.agents}>
            {(g) => (<>{Object.entries(g.counts).map(([k, n]) => (
              <div className="kv" key={k}><Pill map={AGENT} k={k} label={km.agentStatus[k] ?? k} /><strong>{d(n)}</strong></div>
            ))}</>)}
          </SectionState>
        </section>
      </div>

      <div className="row">
        <section className="card">
          <div className="cardhead"><h2>{km.sections.reports}</h2></div>
          <SectionState sec={sec.reports}>
            {(r) => (<>
              <div className="kv"><span>{km.inReview}</span><strong>{d(r.in_review)}</strong></div>
              <div className="kv"><span>{km.approvedThisPeriod}</span><strong>{d(r.approved_this_period)}</strong></div>
              {r.recent.map((x) => (
                <div className="kv" key={x.report_id}><span>{x.title}</span><span className="pill off">{km.reportStatus[x.status] ?? x.status}</span></div>
              ))}
              <More show={r.truncated} />
            </>)}
          </SectionState>
        </section>
        <section className="card">
          <div className="cardhead"><h2>{km.sections.data_findings}</h2></div>
          <SectionState sec={sec.data_findings}>
            {(f) => (<>
              <div className="kv"><span>{km.missing}</span><strong>{d(f.missing_count)}</strong></div>
              <div className="kv"><span>{km.invalid}</span><strong>{d(f.invalid_count)}</strong></div>
              <div className="kv"><span>{km.importsAffected}</span><strong>{d(f.import_count_with_open_findings)}</strong></div>
            </>)}
          </SectionState>
        </section>
      </div>

      <section className="card">
        <div className="cardhead"><h2>{km.sections.workflows}</h2></div>
        <SectionState sec={sec.workflows}>
          {(w) => w.recent_failures.length === 0 ? <div className="state">{km.none}</div> : (
            <><div className="scroll"><table style={{ minWidth: 560 }}>
              <thead><tr><th>{km.cols.workflow}</th><th>{km.cols.failedAt}</th><th>{km.cols.error}</th></tr></thead>
              <tbody>{w.recent_failures.map((f) => (
                <tr key={f.run_id}><td>{f.workflow_name}<div className="mono">{f.run_id.slice(0, 8)}</div></td>
                  <td>{phnomPenh(f.failed_at, khmer)}</td><td><span className="pill fail"><span aria-hidden="true">✕</span>{f.error_code ?? "—"}</span></td></tr>
              ))}</tbody>
            </table></div><More show={w.truncated} /></>
          )}
        </SectionState>
      </section>

      <section className="card">
        <div className="cardhead"><h2>{km.sections.audit}</h2></div>
        <SectionState sec={sec.audit}>
          {(a) => (<><div className="scroll"><table style={{ minWidth: 560 }}>
            <thead><tr><th>{km.cols.when}</th><th>{km.cols.actor}</th><th>{km.cols.action}</th><th>{km.cols.outcome}</th></tr></thead>
            <tbody>{a.events.map((e) => (
              <tr key={e.event_id}><td>{phnomPenh(e.occurred_at, khmer)}</td><td className="mono">{e.actor_ref}</td><td>{e.action}</td>
                <td><Pill map={OUTCOME} k={e.outcome} label={km.outcome[e.outcome] ?? e.outcome} /></td></tr>
            ))}</tbody>
          </table></div><More show={a.truncated} /></>)}
        </SectionState>
      </section>
      <p className="ref">{km.reference}: <span className="mono">{s.correlation_id}</span></p>
    </>
  );
}
