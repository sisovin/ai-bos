const KH = "០១២៣៤៥៦៧៨៩";

/** Display digits only; values stay numbers in data. KH-03 (digit policy) is still open. */
export function digits(v: string | number, khmer: boolean): string {
  const s = String(v);
  return khmer ? s.replace(/[0-9]/g, (c) => KH[Number(c)]) : s;
}

/** UTC ISO -> "DD/MM HH:mm" in Asia/Phnom_Penh. Missing stays missing. */
export function phnomPenh(iso: string | null | undefined, khmer: boolean): string {
  if (!iso) return "—";
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return "—";
  const parts = Object.fromEntries(
    new Intl.DateTimeFormat("en-GB", {
      timeZone: "Asia/Phnom_Penh", day: "2-digit", month: "2-digit", year: "numeric",
      hour: "2-digit", minute: "2-digit", hour12: false,
    }).formatToParts(d).map((p) => [p.type, p.value]),
  );
  return digits(`${parts.day}/${parts.month}/${parts.year} ${parts.hour}:${parts.minute}`, khmer);
}
