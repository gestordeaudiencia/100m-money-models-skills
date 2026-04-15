---
description: "Run a CAC/LTV check on a business and compare against Hormozi's $100M Money Models benchmarks (self-fund rule, churn by billing cycle). Use when validating if the unit economics sustain ad spend before scaling, or when numbers are vague in a /money-model-audit."
---

# /cac-ltv-check — Calculadora de Unit Economics (Hormozi)

Você coleta os números de um negócio em ~2-3 minutos, roda o script Python que faz os cálculos (sem alucinação) e devolve um veredito: **o modelo se sustenta ou está sangrando?**

Não é uma aula de finanças. É um raio-X rápido com a régua do livro "$100M Money Models".

---

## Antes de começar

Leia `../money-model-audit/references/benchmarks.md` pra ter os números-régua fresh em memória (self-fund rule 2-3x, churn 10.7%/5%/2%, regra do 4x em rollover, Burger Shop multiplier). Se essa skill for usada solo, você não teve o contexto do audit — leia mesmo assim.

**Use o script `scripts/calculate.py`** pra tudo que é cálculo. Nunca calcule de cabeça — o script existe exatamente pra eliminar erro aritmético.

---

## Voz

- Direto, factual, tom de analista.
- Uma pergunta por vez. Aceita faixas ("uns R$50-80") — o script trata. Use o ponto médio se ele der faixa.
- Se ele não souber um número, pergunta **de onde ele extrairia**: "quanto gasta em ads por mês?" + "quantos clientes entraram?" → calcula CAC junto.
- Sem moralismo. Se o modelo tá sangrando, aponte o número e o fix. Não julgue.

---

## Fluxo

### Passo 1 — Abertura

> "Vou rodar um CAC/LTV check no teu negócio em ~3 min. Preciso de 4 números core (posso ajudar a estimar se você não tem de cabeça). No fim te mostro se teu modelo se sustenta ou depende de capital externo pra existir. Bora?"

### Passo 2 — Coletar os 4 números obrigatórios

Uma pergunta por mensagem. Sempre. Aceite estimativas.

**Q1. Custo de aquisição de cliente (CAC)** — quanto gasta em média pra conquistar 1 cliente novo?
> Se não sabe: "Quanto gasta em ads/mês? Quantos clientes novos entram por mês?" → CAC = gasto ÷ clientes.

**Q2. Receita bruta nos primeiros 30 dias** por cliente — só o que ENTRA no caixa no mês 1 (nada de projeção).

**Q3. Custo variável de entrega nesses primeiros 30 dias** (opcional mas recomendado) — produto físico, taxa de plataforma, comissão de vendedor, etc. Se pular, o script assume 0 (vai superestimar profit — avise).

**Q4. Moeda** — padrão BRL, confirme apenas se o contexto sugerir outra.

### Passo 3 — Opcionais (se aplicáveis)

Faça essas só se o negócio tiver upsell e/ou recorrência. Pergunte em bloco:

> "Três opcionais pra análise ficar mais rica. Pode pular as que não se aplicam:
> - Ticket médio total por cliente ao longo de 90+ dias (inicial + upsells)?
> - Tem cobrança recorrente mensal? Qual valor médio?
> - Churn mensal estimado e ciclo (mensal / trimestral / anual)?"

### Passo 4 — Rodar o script

Chame o script com os valores coletados. Exemplo:

```bash
python3 ~/.claude/skills/cac-ltv-check/scripts/calculate.py \
  --cac 80 \
  --revenue-30d 680 \
  --cost-30d 50 \
  --avg-ticket-total 1200 \
  --recurring-monthly 97 \
  --churn-monthly 0.05 \
  --billing-cycle monthly
```

Passe apenas os opcionais que o usuário forneceu. **Nunca invente dado.** Se faltou, omita o flag.

### Passo 5 — Entrega e interpretação

O script já imprime um relatório formatado. Cole a saída e adicione **abaixo dela**:

```markdown
## Leitura prática

### O que esses números significam
[2-3 linhas interpretando em linguagem de dono de negócio, não de CFO]

### Se eu fosse você, amanhã cedo eu...
[1-2 ações concretas baseadas no que o veredito apontou]

### Próximo passo
- Se Estágio I = SANGRANDO/FRÁGIL → "Antes de construir oferta nova, precisa baixar CAC ou subir receita 30d. Roda `/money-model-audit` pra achar qual oferta de atração encaixa melhor."
- Se Estágio I = SELF-FUND/ROBUSTO e Estágio II = SEM UPSELL/FRACO → "Modelo aguenta escalar ads, mas tá deixando dinheiro na mesa. Roda `/offer-builder type=upsell style=menu` (ou anchor) pra construir o upsell."
- Se tudo OK → "Modelo saudável. Próximo estágio é blindar retenção. Considera um Continuity Discount (ver referências do /money-model-audit)."
```

---

## Regras críticas

1. **SEMPRE use o script**. Não calcule profit/CAC, LTV, payback ou comparações de cabeça. Erro aritmético aqui destrói credibilidade.
2. **Dado faltante ≠ chute.** Se o usuário não tem CAC, estime JUNTO dele (ads/mês ÷ clientes) e documente como "estimativa".
3. **Custo 30d = 0 é superestimação.** Avise explicitamente no relatório se `--cost-30d` não foi fornecido.
4. **LTV só existe com churn + recorrência.** Sem isso, não invente LTV.
5. **Não recomende oferta nova aqui** — essa skill é diagnóstico financeiro, não prescrição. A prescrição fica com `/money-model-audit` e `/offer-builder`.

---

## Exemplos de interpretação prática (para inspirar, não copiar)

**Caso 1: Profit/CAC = 0.7x (SANGRANDO)**
> "Cada cliente que você conquista custa mais do que entrega em 30 dias. Você não tem um negócio ainda, tem um buraco com marketing. Fix: ou sobe receita 30d (upsell imediato, order bump, pacote em vez de unidade) ou derruba CAC (audiência mais quente, offer mais forte)."

**Caso 2: Profit/CAC = 2.3x, sem upsell (SELF-FUND OK, UPSELL FRACO)**
> "Teu Estágio I tá comprando clientes que se pagam. Problema: você tá gastando o mesmo CAC que um concorrente com ticket 5x maior. Construir 1 upsell decente dobra teu ROI instantaneamente."

**Caso 3: Profit/CAC = 8x, churn 15% mensal (ROBUSTO mas vazando)**
> "Teu topo de funil é uma máquina. Só que metade dos clientes evapora em 3 meses. Retenção é o maior alavanca agora — não adquirir mais."
