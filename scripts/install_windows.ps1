# Criar tarefa agendada no Windows para abrir ao logar
$action = New-ScheduledTaskAction -Execute 'python.exe' -Argument "$PSScriptRoot\..\client_app\main.py"
$trigger = New-ScheduledTaskTrigger -AtLogOn
Register-ScheduledTask -Action $action -Trigger $trigger -TaskName "AraujoConnectAgent" -User $env:USERNAME
Write-Host "Tarefa de inicialização criada no Windows."# Araújo Connect - Script de Persistência Windows
# Desenvolvido por Déborah Iara Vitor Barbosa

Write-Host "------------------------------------------------" -ForegroundColor Magenta
Write-Host " Configurando Autostart: ARAÚJO CONNECT (Windows)" -ForegroundColor Magenta
Write-Host "------------------------------------------------" -ForegroundColor Magenta

# Define caminhos absolutos baseados na localização deste script
$ScriptPath = Split-Path -Parent $MyInvocation.MyCommand.Definition
$ProjectRoot = Split-Path -Parent $ScriptPath
$ClientPath = "$ProjectRoot\client_app\main.py"
$VenvPython = "$ProjectRoot\.venv\Scripts\pythonw.exe"

# Verifica se o pythonw existe (ele roda o app sem abrir o CMD preto)
if (-not (Test-Path $VenvPython)) {
    $VenvPython = "pythonw.exe"
    Write-Warning "Ambiente virtual não detectado. Usando pythonw global."
}

# Cria a ação da tarefa
$Action = New-ScheduledTaskAction -Execute $VenvPython -Argument $ClientPath

# Define o gatilho (Ao fazer Logon do Usuário)
$Trigger = New-ScheduledTaskTrigger -AtLogOn

# Configurações de performance (Rodar com prioridade e em background)
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -Priority 1

# Registra a tarefa no sistema
Register-ScheduledTask -Action $Action -Trigger $Trigger -Settings $Settings -TaskName "AraujoConnectAgent" -Description "Informativo Corporativo Araújo - Déborah Iara" -Force

Write-Host "[V] Sucesso! O Agente foi registrado no Agendador de Tarefas do Windows." -ForegroundColor Green