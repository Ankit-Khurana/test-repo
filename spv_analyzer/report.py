"""
Report generator for SPV financing suitability analysis.
Produces both a terminal (ANSI-colored) report and a self-contained HTML report.
"""

from __future__ import annotations
import html
from datetime import date
from typing import Sequence

from .models import SuitabilityScore, Company


# ── Terminal report ──────────────────────────────────────────────────────────

_COLORS = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "orange": "\033[33m",
    "red": "\033[91m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "grey": "\033[90m",
    "blue": "\033[94m",
}

_RATING_COLORS = {
    "HIGHLY SUITABLE": "green",
    "SUITABLE": "cyan",
    "CONDITIONALLY SUITABLE": "yellow",
    "LIMITED SUITABILITY": "orange",
    "NOT SUITABLE": "red",
}


def _c(text: str, color: str) -> str:
    return f"{_COLORS[color]}{text}{_COLORS['reset']}"


def _bar(score: float, max_score: float = 20.0, width: int = 20) -> str:
    filled = int(round(score / max_score * width))
    bar = "█" * filled + "░" * (width - filled)
    pct = score / max_score * 100
    if pct >= 75:
        color = "green"
    elif pct >= 50:
        color = "yellow"
    elif pct >= 25:
        color = "orange"
    else:
        color = "red"
    return _c(bar, color) + f" {score:.1f}/{max_score:.0f}"


def print_summary_table(scores: Sequence[SuitabilityScore]) -> None:
    """Print a ranked summary table to stdout."""
    ranked = sorted(scores, key=lambda s: s.total_score, reverse=True)

    print("\n" + _c("=" * 80, "bold"))
    print(_c("  OFF-BALANCE SHEET SPV FINANCING SUITABILITY ANALYSIS", "bold"))
    print(_c("  Structure: Capital Providers → SPV → Asset → Lessee (with Backstop Guarantee)", "grey"))
    print(_c("=" * 80, "bold"))
    print(
        f"\n  {'Rank':<5} {'Company':<28} {'Score':>6}  {'Rating':<26} {'Stars'}"
    )
    print("  " + "─" * 75)

    for rank, s in enumerate(ranked, 1):
        rating = s.rating
        color = _RATING_COLORS[rating]
        total_bar_filled = int(round(s.total_score / 100 * 20))
        bar = _c("█" * total_bar_filled + "░" * (20 - total_bar_filled), color)
        print(
            f"  {rank:<5} {s.company_name:<28} "
            f"{_c(f'{s.total_score:.1f}', color):>17}/100  "
            f"{_c(rating, color):<35} {s.rating_emoji}"
        )
    print()


def print_detailed_report(score: SuitabilityScore, company: Company) -> None:
    """Print a detailed single-company report to stdout."""
    rating = score.rating
    color = _RATING_COLORS[rating]

    print("\n" + _c("─" * 80, "grey"))
    print(_c(f"  {company.name}", "bold") + f"  {_c(score.rating_emoji, color)}")
    if company.ticker:
        print(_c(f"  {company.ticker} | {company.operations.industry}", "grey"))
    else:
        print(_c(f"  Private | {company.operations.industry}", "grey"))
    if company.description:
        print(_c(f"\n  {company.description}", "white"))
    if company.comparable_deal:
        print(_c(f"  Comparable deal: {company.comparable_deal}", "grey"))

    print(f"\n  Overall: {_c(rating, color)}  {_c(f'{score.total_score:.1f}/100', 'bold')}\n")

    dimensions = [
        ("Asset Suitability     ", score.asset_suitability, score.asset_notes),
        ("Revenue Predictability", score.revenue_predictability, score.revenue_notes),
        ("Balance Sheet Need    ", score.balance_sheet_motivation, score.balance_sheet_notes),
        ("Deal Scale            ", score.deal_scale, score.scale_notes),
        ("Creditworthiness      ", score.creditworthiness, score.credit_notes),
    ]

    for dim_name, dim_score, notes in dimensions:
        print(f"  {_c(dim_name, 'bold')}  {_bar(dim_score)}")
        # Wrap notes to 72 chars
        words = notes.split()
        line, lines = [], []
        for w in words:
            if sum(len(x) + 1 for x in line) + len(w) > 72:
                lines.append(" ".join(line))
                line = [w]
            else:
                line.append(w)
        if line:
            lines.append(" ".join(line))
        for ln in lines:
            print(f"    {_c(ln, 'grey')}")
        print()

    # Key structuring considerations
    print(_c("  SPV STRUCTURING CONSIDERATIONS", "bold"))
    _print_structuring_notes(score, company)


def _print_structuring_notes(score: SuitabilityScore, company: Company) -> None:
    ops = company.operations
    fin = company.financials

    est_deal = fin.asset_value_to_finance_usd_m
    est_senior = est_deal * 0.65
    est_mezz = est_deal * 0.15
    est_sub = est_deal * 0.10
    est_equity = est_deal * 0.10

    print(f"\n  Indicative Debt Stack (${est_deal:,.0f}M asset pool):")
    print(f"    A1/A2 Notes (Senior):     ${est_senior:,.0f}M  ({65:.0f}% LTV)  → target AAA/AA")
    print(f"    Mezzanine Notes:          ${est_mezz:,.0f}M  ({15:.0f}%)       → target BBB")
    print(f"    Subordinated Notes:       ${est_sub:,.0f}M  ({10:.0f}%)       → target BB")
    print(f"    First-Loss Equity:        ${est_equity:,.0f}M  ({10:.0f}%)")

    if ops.potential_backstop_entities:
        names = " / ".join(ops.potential_backstop_entities[:3])
        print(f"\n  Backstop Guarantee:  {_c(names, 'cyan')} (covers A1/A2 shortfall at default)")
    else:
        print(_c("\n  No backstop identified — senior tranche relies on collateral residual value.", "orange"))

    if score.total_score >= 60:
        print(_c("\n  → PROCEED TO STRUCTURING", "green"))
    elif score.total_score >= 40:
        print(_c("\n  → CONDITIONAL: Address credit concerns before launching investor roadshow.", "yellow"))
    else:
        print(_c("\n  → NOT RECOMMENDED for standalone SPV at this stage.", "red"))


# ── HTML report ──────────────────────────────────────────────────────────────

def generate_html_report(
    scores: Sequence[SuitabilityScore],
    companies: Sequence[Company],
) -> str:
    """Return a complete self-contained HTML report string."""
    today = date.today().isoformat()
    ranked = sorted(zip(scores, companies), key=lambda t: t[0].total_score, reverse=True)

    company_map = {c.name: c for c in companies}

    rating_colors = {
        "HIGHLY SUITABLE": "#22c55e",
        "SUITABLE": "#06b6d4",
        "CONDITIONALLY SUITABLE": "#eab308",
        "LIMITED SUITABILITY": "#f97316",
        "NOT SUITABLE": "#ef4444",
    }

    def score_color(pct: float) -> str:
        if pct >= 75:
            return "#22c55e"
        elif pct >= 50:
            return "#eab308"
        elif pct >= 25:
            return "#f97316"
        return "#ef4444"

    def bar_html(score: float, max_score: float = 20.0) -> str:
        pct = score / max_score * 100
        color = score_color(pct)
        return (
            f'<div style="display:flex;align-items:center;gap:8px;">'
            f'<div style="background:#1e293b;border-radius:4px;height:14px;width:160px;overflow:hidden;">'
            f'<div style="background:{color};height:100%;width:{pct:.1f}%;"></div></div>'
            f'<span style="color:{color};font-weight:600;font-size:13px;">{score:.1f}/{max_score:.0f}</span>'
            f"</div>"
        )

    rows = ""
    for rank, (s, c) in enumerate(ranked, 1):
        rc = rating_colors[s.rating]
        pct = s.total_score
        total_bar = (
            f'<div style="background:#1e293b;border-radius:4px;height:18px;width:200px;overflow:hidden;display:inline-block;">'
            f'<div style="background:{rc};height:100%;width:{pct:.1f}%;"></div></div>'
        )
        ticker = f" ({c.ticker})" if c.ticker else " (Private)"
        rows += f"""
        <tr>
          <td style="color:#94a3b8;">{rank}</td>
          <td><strong>{html.escape(c.name)}</strong><span style="color:#64748b;font-size:12px;">{ticker}</span></td>
          <td style="color:#94a3b8;font-size:12px;">{html.escape(c.operations.industry)}</td>
          <td>{total_bar} <span style="color:{rc};font-weight:700;">{s.total_score:.1f}</span></td>
          <td><span style="color:{rc};font-weight:700;">{s.rating}</span><br/><span style="font-size:16px;">{s.rating_emoji}</span></td>
        </tr>"""

    detail_sections = ""
    for s, c in ranked:
        rc = rating_colors[s.rating]
        dims = [
            ("Asset Suitability", s.asset_suitability, s.asset_notes),
            ("Revenue Predictability", s.revenue_predictability, s.revenue_notes),
            ("Balance Sheet Need", s.balance_sheet_motivation, s.balance_sheet_notes),
            ("Deal Scale", s.deal_scale, s.scale_notes),
            ("Creditworthiness", s.creditworthiness, s.credit_notes),
        ]
        dim_rows = ""
        for dim_name, dim_score, notes in dims:
            color = score_color(dim_score / 20 * 100)
            dim_rows += f"""
            <tr>
              <td style="color:#cbd5e1;font-weight:600;white-space:nowrap;">{dim_name}</td>
              <td>{bar_html(dim_score)}</td>
              <td style="color:#94a3b8;font-size:13px;">{html.escape(notes)}</td>
            </tr>"""

        # Indicative stack
        est_deal = c.financials.asset_value_to_finance_usd_m
        backstops = " / ".join(c.operations.potential_backstop_entities[:3]) or "None identified"
        deal_desc = html.escape(c.comparable_deal) if c.comparable_deal else "No comparable deal on record"

        detail_sections += f"""
        <div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:28px;margin-bottom:24px;">
          <div style="display:flex;align-items:center;gap:16px;margin-bottom:16px;">
            <div>
              <h2 style="margin:0;color:#f1f5f9;">{html.escape(c.name)}
                {"<span style='color:#64748b;font-size:14px;font-weight:400;'> (" + c.ticker + ")</span>" if c.ticker else ""}
              </h2>
              <div style="color:#64748b;font-size:13px;">{html.escape(c.operations.industry)} &nbsp;·&nbsp; {c.operations.headquarters_country}</div>
            </div>
            <div style="margin-left:auto;text-align:right;">
              <div style="font-size:28px;font-weight:800;color:{rc};">{s.total_score:.1f}<span style="font-size:16px;color:#64748b;">/100</span></div>
              <div style="color:{rc};font-weight:700;">{s.rating}</div>
            </div>
          </div>
          <p style="color:#94a3b8;font-size:14px;margin-bottom:16px;">{html.escape(c.description)}</p>
          <div style="color:#64748b;font-size:12px;margin-bottom:20px;">Comparable: {deal_desc}</div>

          <table style="width:100%;border-collapse:collapse;margin-bottom:20px;">
            <thead>
              <tr style="border-bottom:1px solid #1e293b;">
                <th style="text-align:left;color:#64748b;font-size:12px;padding:6px 8px;width:22%;">Dimension</th>
                <th style="text-align:left;color:#64748b;font-size:12px;padding:6px 8px;width:22%;">Score</th>
                <th style="text-align:left;color:#64748b;font-size:12px;padding:6px 8px;">Notes</th>
              </tr>
            </thead>
            <tbody>{dim_rows}</tbody>
          </table>

          <div style="background:#1e293b;border-radius:8px;padding:16px;">
            <div style="color:#94a3b8;font-size:12px;font-weight:700;margin-bottom:8px;">INDICATIVE SPV DEBT STACK</div>
            <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:12px;">
              <div style="background:#0f172a;padding:10px;border-radius:6px;border-left:3px solid #22c55e;">
                <div style="color:#64748b;font-size:11px;">A1/A2 NOTES (SENIOR)</div>
                <div style="color:#22c55e;font-weight:700;">${est_deal*0.65:,.0f}M</div>
                <div style="color:#64748b;font-size:11px;">65% LTV · Target AAA/AA</div>
              </div>
              <div style="background:#0f172a;padding:10px;border-radius:6px;border-left:3px solid #06b6d4;">
                <div style="color:#64748b;font-size:11px;">MEZZANINE</div>
                <div style="color:#06b6d4;font-weight:700;">${est_deal*0.15:,.0f}M</div>
                <div style="color:#64748b;font-size:11px;">15% · Target BBB</div>
              </div>
              <div style="background:#0f172a;padding:10px;border-radius:6px;border-left:3px solid #eab308;">
                <div style="color:#64748b;font-size:11px;">SUBORDINATED</div>
                <div style="color:#eab308;font-weight:700;">${est_deal*0.10:,.0f}M</div>
                <div style="color:#64748b;font-size:11px;">10% · Target BB</div>
              </div>
              <div style="background:#0f172a;padding:10px;border-radius:6px;border-left:3px solid #ef4444;">
                <div style="color:#64748b;font-size:11px;">FIRST-LOSS EQUITY</div>
                <div style="color:#ef4444;font-weight:700;">${est_deal*0.10:,.0f}M</div>
                <div style="color:#64748b;font-size:11px;">10% · Sponsor/Equity</div>
              </div>
            </div>
            <div style="color:#94a3b8;font-size:12px;">
              <strong style="color:#cbd5e1;">Backstop Guarantor:</strong> {html.escape(backstops)}
            </div>
          </div>
        </div>"""

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>SPV Financing Suitability Report — {today}</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ background: #020617; color: #e2e8f0; font-family: 'Segoe UI', system-ui, sans-serif; padding: 40px 20px; }}
  .container {{ max-width: 1100px; margin: 0 auto; }}
  h1 {{ font-size: 28px; font-weight: 800; color: #f8fafc; }}
  h2 {{ font-size: 20px; }}
  .subtitle {{ color: #64748b; font-size: 14px; margin-top: 6px; margin-bottom: 36px; }}
  table.summary {{ width: 100%; border-collapse: collapse; margin-bottom: 48px; }}
  table.summary th {{ text-align: left; color: #64748b; font-size: 12px; padding: 10px 12px; border-bottom: 1px solid #1e293b; }}
  table.summary td {{ padding: 12px; border-bottom: 1px solid #0f172a; vertical-align: middle; }}
  .section-header {{ font-size: 18px; font-weight: 700; color: #94a3b8; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 20px; padding-bottom: 8px; border-bottom: 1px solid #1e293b; }}
  tbody tr:hover td {{ background: #0f172a; }}
</style>
</head>
<body>
<div class="container">
  <h1>Off-Balance Sheet SPV Financing Suitability</h1>
  <p class="subtitle">
    Structure modelled on: Apollo / Blackstone → SPV → Google TPUs → Anthropic (lessee) + Broadcom (backstop) &nbsp;·&nbsp; Report date: {today}
  </p>

  <div class="section-header">Summary Rankings</div>
  <table class="summary">
    <thead>
      <tr>
        <th>#</th><th>Company</th><th>Industry</th><th>Total Score</th><th>Rating</th>
      </tr>
    </thead>
    <tbody>{rows}</tbody>
  </table>

  <div class="section-header">Detailed Analysis</div>
  {detail_sections}

  <div style="color:#334155;font-size:12px;text-align:center;margin-top:40px;padding-top:20px;border-top:1px solid #1e293b;">
    This analysis is for educational and illustrative purposes only. Financial data is approximate.
    SPV suitability is one input into a broader structuring process that requires legal, tax, and accounting review.
  </div>
</div>
</body>
</html>"""

    return html_content
