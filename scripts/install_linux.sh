#!/bin/bash

# Araújo Connect - Script de Persistência Linux
# Desenvolvido por Déborah Iara Vitor Barbosa

echo "------------------------------------------------"
echo "  Configurando Autostart: ARAÚJO CONNECT (Linux)"
echo "------------------------------------------------"

# Obtém o caminho absoluto da pasta raiz do projeto
PROJECT_ROOT=$(dirname "$(readlink -f "$0")")/..
CLIENT_PATH="$PROJECT_ROOT/client_app/main.py"
VENV_PATH="$PROJECT_ROOT/.venv/bin/python3"

# Verifica se o ambiente virtual existe
if [ ! -f "$VENV_PATH" ]; then
    VENV_PATH=$(which python3)
    echo "[!] Ambiente virtual não encontrado. Usando Python padrão do sistema."
fi

# Cria a pasta de autostart caso não exista
mkdir -p ~/.config/autostart

# Cria o arquivo .desktop
cat <<EOF > ~/.config/autostart/araujo_connect.desktop
[Desktop Entry]
Type=Application
Name=Araujo Connect
Comment=Informativo Corporativo em Tempo Real
Exec=$VENV_PATH $CLIENT_PATH
Icon=dialog-information
Terminal=false
X-GNOME-Autostart-enabled=true
EOF

chmod +x ~/.config/autostart/araujo_connect.desktop

echo "[V] Sucesso! O Informativo abrirá automaticamente no próximo login."