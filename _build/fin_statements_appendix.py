"""Appendix A-1 to A-3 (12/15, user): the three financial statements from the team model's Output Fin. (C) sheet.

Data: data/output_fin.json, extracted from 3711_Model_Final_latest_line(1).xlsx (Output Fin. (C), annual columns CP-CU,
2023-2028E). Links checked 12/15: every annual cell points to the same Model (C) row as its quarterly cells; the sheet's
income, balance-sheet and cash checks (rows 133, 195, 239) are 0 in every year; the IFRS block is used. Not used: the
non-GAAP block (rows 5-68), which rests on an employee-bonus adjustment in Model (C) rows 59-80 that is filled for only
three quarters (3Q25-1Q26).
"""
import html
import json
from pathlib import Path

DATA = json.load(open(Path(__file__).resolve().parent / "data" / "output_fin.json", encoding="utf-8"))
K = "Appendix"


def _fmt(v, kind):
    if kind == "pct":
        s = f"{v * 100:.1f}%"
    elif kind == "eps":
        s = f"{v:.2f}"
    else:
        s = f"{v / 1000:,.1f}"
    return s.replace("-", "−")


def _table(key):
    years = DATA["years"]
    n_act = DATA["actual_count"]
    cols = '<col style="width:34%">' + ''.join('<col style="width:11%">' for _ in years)
    th = '<th>NT$bn</th>' + ''.join(f'<th class="num{" fc" if k >= n_act else ""}">{y}</th>' for k, y in enumerate(years))
    body = []
    for row in DATA[key]:
        cls = row["style"]
        tds = f'<td>{html.escape(row["label"])}</td>' + ''.join(
            f'<td class="num{" fc" if k >= n_act else ""}">{_fmt(v, row["kind"])}</td>' for k, v in enumerate(row["values"]))
        body.append(f'<tr class="{cls}{" pct" if row["kind"] == "pct" else ""}">{tds}</tr>')
    return (f'<div class="nt-wrap fs-wrap"><table class="nt-table fs-table"><colgroup>{cols}</colgroup>'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>')


def _val(key, label, year):
    row = next(r for r in DATA[key] if r["label"] == label)
    return row["values"][DATA["years"].index(year)]


def build_slides(chart_slide):
    src = ("Source: team model, Output Fin. (C) (IFRS block, annual columns), linked to Model (C). "
           "2026E includes 1Q–3Q26 actuals. Checks: the balance sheet balances and cash ties out in every year (Output Fin. (C) rows 133, 195, 239 = 0).")
    rev26, rev28 = _val("income", "Net sales", "2026E"), _val("income", "Net sales", "2028E")
    eps25, eps28 = _val("income", "EPS, fully diluted (NT$)", "2025"), _val("income", "EPS, fully diluted (NT$)", "2028E")
    nd25, nd28 = _val("balance", "Net debt", "2025"), _val("balance", "Net debt", "2028E")
    fcf = {y: _val("cash", "Free cash flow (operating + investing)", y) for y in ("2026E", "2027E", "2028E")}
    S = [
        chart_slide("A-1 Income statement", K,
                    f"Income statement: sales reach NT${rev28 / 1000:,.0f}bn and diluted EPS NT${eps28:.1f} by 2028E",
                    "Summary income statement, 2023–2028E (NT$bn unless stated; shaded = forecast)", _table("income"), "", src,
                    f"The income statement from our model. Sales grow from {rev26 / 1000:,.0f} billion in 2026 to {rev28 / 1000:,.0f} billion in 2028; "
                    f"diluted EPS goes from {eps25:.1f} dollars in 2025 to {eps28:.1f} in 2028, as gross margin rises with the LEAP mix."),
        chart_slide("A-2 Balance sheet", K,
                    f"Balance sheet: capex lifts net debt from NT${nd25 / 1000:,.0f}bn to NT${nd28 / 1000:,.0f}bn by 2028E",
                    "Summary balance sheet, year-end 2023–2028E (NT$bn unless stated; shaded = forecast)", _table("balance"), "", src,
                    f"The balance sheet. Fixed assets almost triple by 2028 on AI capex, funded partly by debt: net debt rises from "
                    f"{nd25 / 1000:,.0f} billion in 2025 to {nd28 / 1000:,.0f} billion in 2028, while ROIC rises to 18 percent."),
        chart_slide("A-3 Cash flow statement", K,
                    "Cash flow: capex keeps free cash flow negative until 2028E",
                    "Summary cash flow statement, 2023–2028E (NT$bn; shaded = forecast)", _table("cash"), "", src,
                    f"The cash flow statement. Operating cash flow grows, but capex is larger, so free cash flow is "
                    f"{fcf['2026E'] / 1000:,.0f} billion in 2026 and {fcf['2027E'] / 1000:,.0f} billion in 2027 before turning positive in 2028; "
                    "the gap, and the dividend, are funded with new debt."),
    ]
    return S


FS_CSS = """
/* appendix A-1 to A-3, financial statements (fin_statements_appendix.py) */
.fig:has(> .fs-wrap){justify-content:flex-start}
.nt-table.fs-table{font-size:19px;line-height:1.2;margin-top:0}
.nt-table.fs-table th{padding:7px 14px}.nt-table.fs-table td{padding:5px 14px}
.nt-table.fs-table .fc{background:rgba(37,99,235,.06)}
.nt-table.fs-table th.fc{background:#2b4a7a}
.nt-table.fs-table tr.pct td{color:var(--text-2)}
.nt-table.fs-table tr.pct td:first-child{padding-left:30px}
"""
