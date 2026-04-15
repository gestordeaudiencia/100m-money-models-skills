#!/usr/bin/env bash
#
# Instalador das 3 skills do "$100M Money Models" para Claude Code.
#
# Uso:
#   curl -fsSL https://raw.githubusercontent.com/gestordeaudiencia/100m-money-models-skills/main/install.sh | bash
#
# O que faz:
#   1. Clona o repo num diretório temporário
#   2. Copia as 3 skills (money-model-audit, cac-ltv-check, offer-builder) pra ~/.claude/skills/
#   3. Limpa o temporário

set -euo pipefail

REPO="https://github.com/gestordeaudiencia/100m-money-models-skills.git"
SKILLS_DIR="$HOME/.claude/skills"
TMP_DIR=$(mktemp -d)

echo ""
echo "📦 Instalando as 3 skills do \$100M Money Models..."
echo ""

# Pré-requisitos
command -v git >/dev/null 2>&1 || { echo "❌ git não encontrado. Instala primeiro: brew install git"; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "⚠️  python3 não encontrado — a skill /cac-ltv-check precisa dele. Instala com: brew install python"; }

# Garantir pasta de skills
mkdir -p "$SKILLS_DIR"

# Clonar
echo "↓ Baixando do GitHub..."
git clone --depth 1 --quiet "$REPO" "$TMP_DIR"

# Copiar as 3 skills
for skill in money-model-audit cac-ltv-check offer-builder; do
    if [ -d "$SKILLS_DIR/$skill" ]; then
        echo "⚠️  $skill já existe em ~/.claude/skills/ — fazendo backup em $skill.bak"
        rm -rf "$SKILLS_DIR/$skill.bak"
        mv "$SKILLS_DIR/$skill" "$SKILLS_DIR/$skill.bak"
    fi
    cp -r "$TMP_DIR/skills/$skill" "$SKILLS_DIR/"
    echo "✓ $skill instalada"
done

# Limpar
rm -rf "$TMP_DIR"

echo ""
echo "✅ Pronto. As 3 skills estão em ~/.claude/skills/"
echo ""
echo "Próximo passo: reinicia o Claude Code e digita /money-model-audit"
echo ""
echo "Se quiser aprender a criar as tuas próprias skills, bora pra comunidade:"
echo "👉 https://cloudcoding.com.br/comece"
echo ""
