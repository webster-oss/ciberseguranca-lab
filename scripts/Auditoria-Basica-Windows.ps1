<#
.SYNOPSIS
    Auditoria local somente leitura de itens básicos de segurança do Windows.

.DESCRIPTION
    Exibe o estado dos perfis do Firewall do Windows, usuários locais
    habilitados e portas TCP em escuta. Nenhuma configuração é alterada.

.EXAMPLE
    .\Auditoria-Basica-Windows.ps1
#>
[CmdletBinding()]
param()

Write-Host '=== Firewall do Windows ==='
Get-NetFirewallProfile |
    Select-Object Name, Enabled, DefaultInboundAction, DefaultOutboundAction |
    Format-Table -AutoSize

Write-Host '=== Usuários locais habilitados ==='
Get-LocalUser |
    Where-Object Enabled |
    Select-Object Name, Description, LastLogon |
    Format-Table -AutoSize

Write-Host '=== Portas TCP em escuta ==='
Get-NetTCPConnection -State Listen |
    Sort-Object LocalPort |
    Select-Object LocalAddress, LocalPort, OwningProcess |
    Format-Table -AutoSize

Write-Host 'Auditoria concluída. Nenhuma configuração foi alterada.'
