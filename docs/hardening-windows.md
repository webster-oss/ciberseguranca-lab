# Hardening básico do Windows

Checklist defensivo para reduzir a superfície de ataque de um computador pessoal ou de laboratório.

## Atualizações e proteção

- [ ] Windows Update ativado e sem atualizações pendentes importantes
- [ ] Microsoft Defender ou antivírus confiável ativo e atualizado
- [ ] Firewall do Windows ativo nos perfis de rede
- [ ] Navegador e aplicativos atualizados
- [ ] Programas sem uso removidos

## Contas e acesso

- [ ] Conta diária sem privilégios de administrador, quando possível
- [ ] Senha forte ou Windows Hello configurado
- [ ] Bloqueio automático de tela após poucos minutos
- [ ] Usuários desconhecidos ou desativados revisados
- [ ] Acesso remoto desativado se não for necessário

## Rede

- [ ] Wi-Fi com WPA2/WPA3 e senha forte
- [ ] Senha padrão do roteador alterada
- [ ] Compartilhamento de arquivos apenas em rede confiável
- [ ] Serviços e portas em escuta revisados periodicamente

## Dados

- [ ] Criptografia de disco avaliada (BitLocker quando disponível)
- [ ] Backup testado, não apenas configurado
- [ ] Documentos importantes sincronizados ou copiados para mídia separada

## Auditoria rápida

O script [`scripts/Auditoria-Basica-Windows.ps1`](../scripts/Auditoria-Basica-Windows.ps1) faz uma leitura local do estado do firewall, dos usuários locais habilitados e das portas TCP em escuta. Ele não altera configurações.
