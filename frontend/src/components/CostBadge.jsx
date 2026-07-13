import { useEffect, useState } from "react";
import { api, FALLBACK_USD_INR } from "../lib/api.js";

// Account balance from OpenRouter (server-side key). Refreshes on mount + every 30s. Hides on error.
export default function CostBadge() {
  const [cost, setCost] = useState(null);

  useEffect(() => {
    let alive = true;
    const load = () => api.getCost().then((d) => { if (alive && !d.unavailable) setCost(d); }).catch(() => {});
    load();
    const t = setInterval(load, 30000);
    return () => { alive = false; clearInterval(t); };
  }, []);

  if (!cost || cost.limit_remaining == null) return null;
  const rate = cost.usd_to_inr || FALLBACK_USD_INR;
  const inr = (cost.limit_remaining * rate).toLocaleString("en-IN", { maximumFractionDigits: 0 });
  return (
    <div className="cost-badge"
      title={`Used $${(cost.usage ?? 0).toFixed(2)} of $${cost.limit ?? "?"} · rate ₹${rate}/$`}>
      💳 <strong>₹{inr}</strong> left
      <span className="muted"> (≈${cost.limit_remaining.toFixed(2)})</span>
    </div>
  );
}
