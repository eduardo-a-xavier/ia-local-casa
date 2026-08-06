# WireGuard — acesso remoto

Este projeto usa WireGuard **self-hosted** (não Tailscale) para acesso
remoto porque o requisito é zero envolvimento de terceiros — inclusive no
plano de controle. Tailscale criptografa o tráfego ponto-a-ponto, mas
depende de um serviço de coordenação (SaaS) da própria Tailscale para
troca de chaves e NAT traversal; WireGuard puro não depende de nenhum
serviço externo.

## Passo a passo (na sua máquina doméstica)

1. Instale o WireGuard no host que vai rodar o servidor (`apt install
   wireguard` em Debian/Ubuntu).
2. Gere o par de chaves do servidor:
   ```
   wg genkey | tee server_private.key | wg pubkey > server_public.key
   ```
3. Gere um par de chaves para cada dispositivo autorizado (ex.: celulares e
   notebooks dos moradores) — não um por pessoa, um por
   dispositivo.
4. Copie `wg0.conf.example` para `wg0.conf` (fora do controle de versão —
   já está no `.gitignore`), preencha as chaves geradas e a sub-rede
   (`WIREGUARD_CIDR` do `.env`).
5. Configure seu roteador para encaminhar a porta UDP do WireGuard
   (padrão 51820) para o host do servidor. Se seu IP público não for fixo,
   configure um DDNS (ex.: DuckDNS, próprio ou self-hosted).
6. Suba a interface: `wg-quick up ./wg0.conf`.
7. Gere um arquivo de config de cliente para cada dispositivo (mesma
   estrutura, papéis invertidos) e importe no app oficial do WireGuard no
   celular/notebook.

## Upgrade futuro (opcional)

Se o NAT traversal manual for um incômodo recorrente, considere
[Headscale](https://github.com/juanfont/headscale) — uma reimplementação
open-source e self-hosted do plano de controle do Tailscale. Mantém a
experiência de uso do Tailscale, mas com o plano de controle rodando na
sua própria infraestrutura, preservando o princípio de "zero terceiros".
