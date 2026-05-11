# 🟣 Araújo Connect - Sistema de Comunicação Real-Time

O **Araújo Connect** é uma solução corporativa de alta performance desenvolvida para otimizar a comunicação crítica entre o suporte técnico (TI) e as pontas operacionais (Balcão e Gerência) da rede Drogaria Araújo. O sistema garante que alertas sobre quedas de sistema, manutenções e avisos de segurança cheguem de forma imediata e visual.

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)

---

## 📸 Demonstração Visual

Integração total entre o painel do técnico e o terminal do cliente, mantendo a identidade visual corporativa em tons de lilás e funcionalidade 100% real-time.

<p align="center">
  <img src="screenshots/admin.png" width="45%" title="Painel Admin - Visão do Técnico">
</p>

---

## ✨ Diferenciais do Projeto

* **⚡ Tecnologia WebSocket:** Comunicação bi-direcional que permite a abertura instantânea da janela informativa nos terminais assim que o técnico clica em "Publicar".
* **🛡️ Segurança & Integridade:** Validação via **X-Araujo-Auth (API Key)** no cabeçalho das requisições, impedindo manipulações por usuários não autorizados.
* **🎨 Design Responsivo:** Interface moderna desenvolvida em **CustomTkinter**, organizada em cartões que se adaptam a qualquer resolução de monitor.
* **🚀 Pop-up Automático:** O sistema força a abertura da janela (Topmost) mesmo se estiver minimizada, garantindo a visualização do alerta.
* **♻️ Persistência:** Inclui scripts de automação para iniciar com o sistema operacional (Linux/Windows).

---

## 📂 Estrutura do Repositório

```text
araujo_connect/
├── backend/                # Servidor API & Gestão de WebSockets
│   ├── main.py             # Distribuição de mensagens em tempo real
│   └── database.json       # Banco de dados (JSON) dos alertas
├── client_app/             # Aplicativo do Balcão/Gerência (Agente)
│   ├── main.py             # Lógica de escuta e foco da janela
│   └── ui_journal.py       # Layout responsivo estilo informativo
├── admin_app/              # Painel de Controle (Equipe Técnica)
│   └── main.py             # Interface de publicação e monitoramento
└── scripts/                # Automação de Inicialização
    ├── install_linux.sh    # Script de autostart para Linux
    └── install_windows.ps1 # Script de persistência para Windows
```
🔧 Configuração e Instalação
1. Requisitos
Instale as dependências necessárias:
```text
pip install "uvicorn[standard]" websockets customtkinter requests websocket-client
```
2. Automação de Inicialização
Windows: Execute o script scripts/install_windows.ps1 com o PowerShell.

Linux: Execute chmod +x scripts/install_linux.sh && ./scripts/install_linux.sh.

🚀 Fluxo de Operação
Backend: Inicie o servidor em backend/main.py.

Clientes: Inicie o agente em client_app/main.py.

Admin: Use o painel técnico para disparar atualizações instantâneas.

✒️ Autoria
Desenvolvido por Déborah Iara Vitor Barbosa.

Technical Support Analyst & Junior Developer.

```text

### Passo a passo para aplicar no GitHub:
1.  Vá ao seu repositório no GitHub.
2.  Clique no arquivo `README.md`.
3.  Clique no ícone de **lápis** (Edit this file).
4.  **Apague tudo** o que estiver lá.
5.  **Cole** o código que te passei acima.
6.  Desça a página e clique no botão verde **"Commit changes"**.

Prontinho! Seu projeto agora está com uma documentação de nível sênior. Ficou alguma dúvida sobre as imagens?
