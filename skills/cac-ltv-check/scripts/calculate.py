#!/usr/bin/env python3
"""
CAC/LTV Check — compara o money model do usuário com os benchmarks do livro
"$100M Money Models" (Alex Hormozi).

Uso:
    python3 calculate.py \
        --cac 80 \
        --revenue-30d 680 \
        [--cost-30d 100] \
        [--avg-ticket-total 900] \
        [--recurring-monthly 97] \
        [--churn-monthly 0.05] \
        [--billing-cycle monthly|quarterly|annual] \
        [--currency BRL]

Calcula: razão receita/CAC, profit 30d, LTV, LTV/CAC, payback, veredito self-fund.
Compara churn com benchmarks (mensal 10.7% / tri 5% / anual 2%).
"""

import argparse
import json
import sys


BENCHMARK_CHURN = {
    "monthly": 0.107,
    "quarterly": 0.05,
    "annual": 0.02,
}

SELF_FUND_THRESHOLDS = {
    "emergencia": 1.0,   # abaixo = sangrando
    "fragil": 2.0,       # abaixo = depende de capital externo pra escalar
    "robusto": 3.0,      # acima = pode escalar ads agressivamente
}


def fmt_money(value, currency="BRL"):
    symbol = "R$" if currency == "BRL" else "$"
    return f"{symbol} {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def pct(value):
    return f"{value*100:.1f}%"


def calculate(args):
    out = {}
    out["inputs"] = {
        "cac": args.cac,
        "revenue_30d": args.revenue_30d,
        "cost_30d": args.cost_30d,
        "avg_ticket_total": args.avg_ticket_total,
        "recurring_monthly": args.recurring_monthly,
        "churn_monthly": args.churn_monthly,
        "billing_cycle": args.billing_cycle,
    }

    # Profit 30d (se custo não dado, assume 0 → nota isso no output)
    cost_30d = args.cost_30d if args.cost_30d is not None else 0
    profit_30d = args.revenue_30d - cost_30d
    out["profit_30d"] = profit_30d
    out["cost_assumed_zero"] = args.cost_30d is None

    # Razões core
    out["revenue_to_cac"] = args.revenue_30d / args.cac if args.cac > 0 else None
    out["profit_to_cac"] = profit_30d / args.cac if args.cac > 0 else None

    # Veredito self-fund
    ratio = out["profit_to_cac"] or 0
    if ratio < SELF_FUND_THRESHOLDS["emergencia"]:
        out["self_fund_status"] = "SANGRANDO"
        out["self_fund_note"] = (
            "Cada cliente custa mais do que retorna em 30 dias. "
            "Modelo depende de capital externo pra existir — não só pra escalar."
        )
    elif ratio < SELF_FUND_THRESHOLDS["fragil"]:
        out["self_fund_status"] = "FRAGIL"
        out["self_fund_note"] = (
            "Paga o CAC mas não sobra pra reinvestir. "
            "Escalar ads exige capital externo. Alvo mínimo: 2x."
        )
    elif ratio < SELF_FUND_THRESHOLDS["robusto"]:
        out["self_fund_status"] = "SELF-FUND OK"
        out["self_fund_note"] = (
            "Cada cliente paga ele mesmo + outro. Modelo escalável com cautela."
        )
    else:
        out["self_fund_status"] = "ROBUSTO"
        out["self_fund_note"] = (
            "Cada cliente paga 3+ CACs em 30 dias. "
            "Pode escalar ads agressivamente. Dinheiro na mesa se não o fizer."
        )

    # Ticket médio total vs inicial (sinal de Estágio II)
    if args.avg_ticket_total is not None:
        out["upsell_multiplier"] = args.avg_ticket_total / args.revenue_30d if args.revenue_30d > 0 else None
        mul = out["upsell_multiplier"]
        if mul is None:
            out["upsell_status"] = None
        elif mul < 1.2:
            out["upsell_status"] = "SEM UPSELL"
            out["upsell_note"] = "Cliente não compra nada além da oferta inicial. Estágio II morto."
        elif mul < 2.0:
            out["upsell_status"] = "UPSELL FRACO"
            out["upsell_note"] = "Algum upsell, mas muito espaço. Alvo: 3x+ (ex: Burger Shop 11x)."
        elif mul < 5.0:
            out["upsell_status"] = "UPSELL OK"
            out["upsell_note"] = "Upsell funcionando. Pode dobrar com Menu Upsell bem executado."
        else:
            out["upsell_status"] = "UPSELL FORTE"
            out["upsell_note"] = "Ticket multiplicado saudavelmente. Foco vira retenção/continuity."
    else:
        out["upsell_multiplier"] = None
        out["upsell_status"] = None

    # LTV e churn
    if args.recurring_monthly is not None and args.churn_monthly is not None and args.churn_monthly > 0:
        out["ltv"] = args.recurring_monthly / args.churn_monthly
        out["ltv_to_cac"] = out["ltv"] / args.cac if args.cac > 0 else None
    else:
        out["ltv"] = None
        out["ltv_to_cac"] = None

    # Payback em meses (se continuity)
    if args.recurring_monthly and args.recurring_monthly > 0:
        out["payback_months"] = args.cac / args.recurring_monthly
    else:
        out["payback_months"] = None

    # Benchmark de churn
    if args.churn_monthly is not None and args.billing_cycle:
        bench = BENCHMARK_CHURN.get(args.billing_cycle)
        if bench is not None:
            out["churn_benchmark"] = bench
            out["churn_vs_benchmark"] = "MELHOR" if args.churn_monthly < bench else "PIOR"
        else:
            out["churn_benchmark"] = None
    else:
        out["churn_benchmark"] = None

    return out


def render_report(r, currency="BRL"):
    lines = []
    lines.append("━" * 60)
    lines.append("  CAC / LTV CHECK — $100M Money Models (Hormozi)")
    lines.append("━" * 60)
    lines.append("")
    lines.append("📥 INPUTS")
    i = r["inputs"]
    lines.append(f"  CAC:                 {fmt_money(i['cac'], currency)}")
    lines.append(f"  Receita 30d/cliente: {fmt_money(i['revenue_30d'], currency)}")
    if i["cost_30d"] is not None:
        lines.append(f"  Custo 30d/cliente:   {fmt_money(i['cost_30d'], currency)}")
    if i["avg_ticket_total"] is not None:
        lines.append(f"  Ticket médio total:  {fmt_money(i['avg_ticket_total'], currency)}")
    if i["recurring_monthly"] is not None:
        lines.append(f"  Recorrente/mês:      {fmt_money(i['recurring_monthly'], currency)}")
    if i["churn_monthly"] is not None:
        lines.append(f"  Churn mensal:        {pct(i['churn_monthly'])}  ({i['billing_cycle']})")
    lines.append("")

    lines.append("💰 MÉTRICAS")
    lines.append(f"  Profit 30d:          {fmt_money(r['profit_30d'], currency)}"
                 + ("  [assumindo custo 0]" if r["cost_assumed_zero"] else ""))
    if r["revenue_to_cac"] is not None:
        lines.append(f"  Receita/CAC:         {r['revenue_to_cac']:.2f}x")
    if r["profit_to_cac"] is not None:
        lines.append(f"  Profit/CAC:          {r['profit_to_cac']:.2f}x  ← métrica-chave")
    if r["upsell_multiplier"] is not None:
        lines.append(f"  Ticket total/inicial: {r['upsell_multiplier']:.2f}x")
    if r["ltv"] is not None:
        lines.append(f"  LTV estimado:        {fmt_money(r['ltv'], currency)}")
    if r["ltv_to_cac"] is not None:
        lines.append(f"  LTV/CAC:             {r['ltv_to_cac']:.1f}x")
    if r["payback_months"] is not None:
        lines.append(f"  Payback:             {r['payback_months']:.1f} meses")
    lines.append("")

    lines.append("🎯 VEREDITO")
    lines.append(f"  Estágio I (Atração): {r['self_fund_status']}")
    lines.append(f"    → {r['self_fund_note']}")
    if r.get("upsell_status"):
        lines.append(f"  Estágio II (Upsell): {r['upsell_status']}")
        lines.append(f"    → {r['upsell_note']}")
    lines.append("")

    lines.append("📚 BENCHMARKS (Hormozi)")
    lines.append(f"  Regra self-fund (profit 30d / CAC): mínimo 2x, ideal 3x+")
    if r["churn_benchmark"] is not None:
        cmp_word = "abaixo" if r["churn_vs_benchmark"] == "MELHOR" else "acima"
        emoji = "✅" if r["churn_vs_benchmark"] == "MELHOR" else "⚠️"
        lines.append(
            f"  Churn ({r['inputs']['billing_cycle']}): benchmark {pct(r['churn_benchmark'])} — "
            f"teu está {cmp_word} disso {emoji}"
        )
    lines.append("")

    lines.append("━" * 60)
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cac", type=float, required=True, help="Customer acquisition cost")
    p.add_argument("--revenue-30d", type=float, required=True, help="Receita bruta do cliente nos primeiros 30 dias")
    p.add_argument("--cost-30d", type=float, default=None, help="Custo variável de entrega nos primeiros 30 dias")
    p.add_argument("--avg-ticket-total", type=float, default=None, help="Ticket médio total por cliente (90d+)")
    p.add_argument("--recurring-monthly", type=float, default=None, help="Receita recorrente média mensal por cliente")
    p.add_argument("--churn-monthly", type=float, default=None, help="Churn mensal (decimal, ex: 0.05 = 5%)")
    p.add_argument("--billing-cycle", choices=["monthly", "quarterly", "annual"], default="monthly")
    p.add_argument("--currency", default="BRL")
    p.add_argument("--json", action="store_true", help="Saída em JSON em vez de relatório")
    args = p.parse_args()

    r = calculate(args)

    if args.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        print(render_report(r, currency=args.currency))


if __name__ == "__main__":
    main()
