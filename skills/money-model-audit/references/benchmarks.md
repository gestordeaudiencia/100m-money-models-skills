# Benchmarks Numéricos (Hormozi - $100M Money Models)

Números reais citados no livro. Usar como régua de diagnóstico. Se o usuário está muito longe do benchmark, aponte.

---

## Regra-ouro: Self-Funding no Dia 30

**Definição:** o lucro gerado por um cliente nos primeiros 30 dias deve cobrir:
1. O próprio CAC desse cliente, E
2. O CAC de **pelo menos mais 1 cliente** (idealmente 2-3).

Se não cobre, o modelo depende de capital externo pra escalar. Esse é o gargalo #1 em 80% dos negócios auditados no livro.

**Teste rápido:**
```
Profit_30d_por_cliente ÷ CAC ≥ 2
```
Abaixo de 2 = modelo frágil. Acima de 3 = modelo robusto, pode escalar ads agressivamente.

---

## Números pessoais do Alex (Gym Launch)

- **CPL (custo por lead):** $5
- **Taxa de conversão de lead pra cliente:** 25%
- **Customer acquisition cost (CAC):** $20 (= $5 × 4 leads pra fechar 1)
- **Ticket inicial:** $600 (challenge) + $80 supplement = **$680 nos primeiros 30 dias**
- **ROI:** $1 investido → $34 em 48 horas
- **Conversão para anual membership:** 2 em cada 3 clientes
- **Recorrência:** $20k/mês em recurring depois de estabilizado

Use esses números como "norte" ao avaliar negócios de serviço/educacional B2C.

---

## Churn por ciclo de cobrança (Profwell)

| Ciclo de cobrança | Churn mensal médio |
|---|---|
| Mensal | 10,7% |
| Trimestral | 5,0% |
| Anual | 2,0% |

**Implicação prática:** cobrar anual preserva ~5× mais clientes que cobrar mensal. Sempre que o produto permitir, empurre o plano anual com desconto ou bônus (ver Continuity Discount / Bonus).

---

## Exemplo Burger Shop (Profit Multiplier)

Mostra como pequenos upsells multiplicam lucro por cliente:

| Item | Profit acumulado | Multiplicador |
|---|---|---|
| Só burger | $0,25 | 1,0× |
| + Fries | $1,00 | 4,0× |
| + Drink | $2,75 | 11,0× |
| + Supersize | **$3,75** | **15,0×** |

No livro, cita multiplicador final de ~11.6× ($0,25 → $3,00) em versão mais conservadora. Use 10-15× como faixa realista quando o Menu Upsell é bem executado.

---

## Gym Launch — evolução mês a mês

| Mês | Oferta ativa | Receita/mês |
|---|---|---|
| 1 | Decoy Offer ($0 DIY vs $16k implementação) | $476k |
| 2-3 | + Classic Upsell ($36-42k/ano Gym Lords) | $1,5M |
| 4+ | + Menu Upsell + Feature Downsell | $2,3M |
| 20 | + Continuity (Prestige Labs suplementos) | $4,4M |

**Leitura:** cada estágio adicionado multiplicou a receita, não somou.

---

## Regras de precificação

### Desconto por antecipação (Pay Less Now)
- Pay upfront: desconto de **20% a 50%** vs preço total no parcelado
- Combinar com bônus só na versão "agora"

### Rollover pricing
- Regra do 4×: nova oferta ≥ crédito dado × 4
- Exemplo: $600 crédito → mínimo $2.400 oferta seguinte
- Menos que isso queima margem; mais que 6× quebra percepção de valor

### Anchor upsell
- Premium deve ser **5× a 10×** mais caro que a oferta-alvo
- Abaixo de 5× o contraste é fraco
- Acima de 10× vira piada e queima credibilidade

---

## Métricas a puxar SEMPRE num audit

Para cada estágio, peça ao usuário (estimativa vale):

**Estágio I (Atração):**
- CPL (R$)
- Taxa de conversão lead → cliente (%)
- CAC resultante (R$)
- Ticket inicial / receita 30d por cliente (R$)

**Estágio II (Upsell/Downsell):**
- % de clientes que aceitam algum upsell
- Ticket médio total por cliente (inicial + upsells)
- % de clientes recuperados por downsell

**Estágio III (Continuity):**
- % de clientes que viram recorrente
- Churn mensal
- LTV acumulado (em R$ ou em meses × ticket)

**Sem esses números, a recomendação é chutada.** Se o usuário não tem, rode primeiro `/cac-ltv-check` pra calcular o que dá e estimar o resto.
