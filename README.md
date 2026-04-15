# 100M Money Models — Skills para Claude Code

Três skills para Claude Code baseadas no livro **"$100M Money Models"** de Alex Hormozi (2024). Elas transformam os frameworks do livro — os 4 estágios, as 12 ofertas, os benchmarks numéricos — em ferramentas práticas que rodam dentro do Claude Code.

## O que são

### `/money-model-audit`
Diagnostica teu negócio em 5-7 minutos. Mapeia teu modelo atual nos 4 estágios do Hormozi (atração, upsell, downsell, continuity), aponta onde tá o buraco mais caro e recomenda **1 oferta específica** pra construir em seguida.

### `/cac-ltv-check`
Calcula CAC, LTV, profit/CAC e payback com os números reais do teu negócio. Compara com os benchmarks do livro (regra self-fund, churn por ciclo de cobrança) e te fala na cara se teu modelo se sustenta ou depende de capital externo. Usa um script Python por baixo pra eliminar erro aritmético.

### `/offer-builder`
Gera uma oferta completa adaptada ao teu nicho. Tu escolhe um dos 12 modelos do livro — decoy, anchor upsell, menu upsell, buy 1 leve 2, trial com penalidade — e a skill devolve copy, script de venda, objeções esperadas, wireframe da página e checklist de execução.

As três conversam entre si: o audit te manda pra calculadora se faltar número, a calculadora te manda pro builder quando o modelo fechar.

---

## Instalação

### Via install script (1 comando)

```bash
curl -fsSL https://raw.githubusercontent.com/gestordeaudiencia/100m-money-models-skills/main/install.sh | bash
```

### Via git (manual)

```bash
git clone https://github.com/gestordeaudiencia/100m-money-models-skills.git
cp -r 100m-money-models-skills/skills/* ~/.claude/skills/
```

### Via ZIP

1. Baixe o ZIP em **[Releases](https://github.com/gestordeaudiencia/100m-money-models-skills/releases)** (ou clique no botão verde "Code → Download ZIP")
2. Extraia
3. Copie o conteúdo de `skills/` pra `~/.claude/skills/`

Depois de qualquer método acima, as três skills aparecem no Claude Code automaticamente.

---

## Como testar

Abre o Claude Code e digita:

```
/money-model-audit
```

A skill vai te perguntar sobre o teu negócio em blocos curtos, mapear teu modelo nos 4 estágios e devolver um diagnóstico com a oferta específica a construir.

Pra ver as outras rodando:

```
/cac-ltv-check
/offer-builder type=upsell style=menu
```

---

## Origem e limites

Essas skills são **aplicação dos frameworks** do livro "$100M Money Models" adaptadas pro workflow do Claude Code. Elas não reproduzem o conteúdo do livro — os textos dos frameworks foram escritos com minhas palavras, citando apenas os exemplos e os números já públicos que o Hormozi usa em entrevistas, vídeos e no próprio livro.

Pra entender a fundo a filosofia por trás dos 4 estágios e das 12 ofertas, leia o livro original. As skills são aceleradores pra quem já leu ou quer aplicar rápido.

---

## Licença

MIT. Fork, modifica, redistribui à vontade. Se melhorar algo, pull request é bem-vindo.

---

## Quem fez

Daniel Oliveira — fundador do **[Cloud Coding Brasil](https://cloudcoding.com.br)**, comunidade brasileira sobre Claude Code.

Se quiser aprender a construir **as tuas próprias skills** (não só baixar as minhas), a [Comunidade Cloud Coding](https://cloudcoding.com.br/comece) tem templates prontos, workflows, skills DFY e suporte direto.

- Site: [cloudcoding.com.br](https://cloudcoding.com.br)
- Instagram: [@gestordeaudiencia](https://instagram.com/gestordeaudiencia)
