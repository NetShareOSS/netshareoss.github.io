# Registro de alterações

## 2.9.0 - 2026-12-14

Veja quem está conectado ao seu host.

- New: Mapa de dispositivos: durante a hospedagem, a tela do servidor mostra um radar no estilo AirDrop com o seu dispositivo no centro e cada dispositivo conectado ao redor, com nome, ícone da plataforma e selo de criptografia. Um dispositivo que fica em silêncio esmaece, e um que desconecta sai do mapa. Toque em um dispositivo para ver plataforma, endereço, estado da criptografia, horário da conexão e última atividade, e alterne entre o mapa e o registro de solicitações a qualquer momento.
- New: Nome do dispositivo: escolha em Configurações o nome que os outros dispositivos veem para você. Por padrão, é o nome do próprio dispositivo.
- Improved: Dispositivos com uma versão mais antiga do Netshare continuam aparecendo no mapa, pelo endereço; atualize os dois lados para ver nomes e plataformas.

## 2.8.0 - 2026-12-08

Compartilhe seu Wi-Fi, e o Netshare em 9 idiomas.

- New: Compartilhar Wi-Fi (Premium): mostre um código QR de Wi-Fi padrão para que outro celular entre na rede com uma única leitura. O nome da rede é preenchido para você, e a senha é pedida uma vez e pode ser lembrada com segurança neste dispositivo. Gratuito no desktop, onde o Premium não é vendido.
- New: O Netshare agora fala 9 idiomas: inglês, turco, árabe, indonésio, coreano, russo, alemão, português do Brasil e vietnamita. Ele segue o idioma do sistema, e você pode escolher um nas Configurações. Layouts da direita para a esquerda são compatíveis.
- Improved: A barra do app cabe em telas estreitas: o status da conexão é encurtado em vez de transbordar, e Premium, Compartilhar Wi-Fi e Configurações passam para um menu em telas pequenas.
- Improved: Privacidade: a análise de terceiros e a gravação de sessão foram removidas, e os relatórios de erro não incluem mais o nome do dispositivo nem endereços da LAN.
- Fixed: Corrigido um erro de layout no cabeçalho da lista de arquivos.

## 2.6.1 - 2026-11-18

Correções de navegação, conexão e disponibilidade.

- Fixed: Os gestos de deslizar para voltar (iOS) e de voltar preditivo (Android) funcionam novamente em todas as telas.
- Improved: A tela de compra do Premium agora abre como um painel inferior, que você pode fechar deslizando para baixo.
- Fixed: O conteúdo não fica mais por baixo da barra de navegação do sistema Android.
- Fixed: A tela de conexão agora preenche a sub-rede com base no IP da LAN do seu dispositivo e ignora endereços de VPN, rede móvel e Wi-Fi Direct.
- Fixed: O Netshare agora está disponível no Google Play para dispositivos sem hardware de Wi-Fi.

## 2.6.0 - 2026-11-17

Criptografia de ponta a ponta em todas as transferências.

- New: Criptografia de ponta a ponta: todo o tráfego entre cliente e servidor passa por um canal X25519 + ChaCha20-Poly1305.
- New: Saiba com quem você está se conectando: o código QR traz a impressão digital da chave do servidor, e as conexões manuais são confirmadas com um código de 6 dígitos.
- New: Indicador do status da criptografia, com um aviso claro quando a conexão volta para HTTP sem criptografia com dispositivos em versões mais antigas.
- New: Compra Premium para remover anúncios.
- New: Seção Sobre nas Configurações, com um link para este registro de alterações.
- Improved: O compartilhamento da área de transferência agora usa long polling em vez de consultas a cada 1,5 segundo, para uma sincronização mais rápida e menos tráfego na rede.

## 2.5.1 - 2026-10-24

Endereços recentes e correções nas plataformas.

- New: Endereços conectados recentemente: adicione, reutilize e remova servidores aos quais você já se conectou.
- Improved: A versão mínima exigida do macOS passou a ser a 12.0.
- Fixed: Corrigido um travamento no iOS 27.
- Fixed: Corrigidos problemas no serviço de download e na interface no macOS.
- Fixed: Corrigido o desalinhamento do botão da área de transferência.

## 2.4.5 - 2026-08-26

Compartilhamento da área de transferência e download direto para macOS.

- New: Compartilhamento da área de transferência entre dispositivos, incluindo links que abrem diretamente.
- New: Download direto do DMG para macOS, além da Mac App Store.
- Improved: Melhor desempenho ao selecionar arquivos muito grandes.
- Improved: O progresso do envio agora é sincronizado entre servidor e cliente.
- Fixed: Clientes iOS agora recebem o conteúdo da área de transferência do servidor.
- Fixed: Corrigidas a assinatura e a notarização do DMG para macOS.

## 2.4.3 - 2026-08-07

Downloads que podem ser retomados e nomes de arquivo mais confiáveis.

- New: Downloads que podem ser retomados, usando requisições HTTP Range.
- Fixed: Arquivos com nomes e URLs em codificação percentual agora são baixados corretamente.

## 2.4.0 - 2026-07-19

Transferências mais rápidas, proteção por PIN e conexões mais inteligentes.

- New: Cancele e tente de novo os envios; o servidor mostra o estado dos arquivos recebidos.
- New: Autenticação por código PIN.
- New: O endereço IP é detectado automaticamente, com o último endereço salvo como alternativa.
- Improved: Velocidade de transferência muito maior.

## 2.3.3 - 2026-05-26

Acesso ao armazenamento no Android e refinamentos no desktop.

- Improved: O modo Servidor no Android agora usa o Storage Access Framework.
- Improved: O servidor mostra apenas a caixa de diálogo mais recente ao abrir um arquivo de texto.
- Fixed: O tratamento das permissões de fotos e vídeos foi alinhado à política do Google Play.

## 2.3.0 - 2026-03-14

Novo mecanismo de download, progresso do envio e permissões no macOS.

- New: Porcentagem do progresso do envio.
- Improved: Novo ícone do app.
- Improved: Passamos a usar o file_saver_ffi para salvar arquivos no cliente e no servidor.
- Improved: Verificação de permissões no macOS com uma caixa de diálogo explicativa.
- Fixed: Corrigida a filtragem por tipo no seletor de arquivos do iOS.

## 2.2.0 - 2026-01-17

Envie textos entre dispositivos.

- New: Envie textos entre dispositivos, com opção de copiar o conteúdo de texto no servidor.
- New: Suporte à bandeja do sistema no desktop.
- Improved: Compatível com o Flutter 3.38; o Gradle do Android foi migrado para Kotlin DSL.
- Fixed: A sobreposição do código QR não é mais cortada na borda direita.

## 2.1.0 - 2023-08-12

Lançamento para iOS e interface do Flutter 3.10.

- New: Lançamento para iOS.
- New: Interface do Flutter 3.10: alça de arraste no painel inferior da lista de arquivos e âncora de pesquisa.
- Fixed: Corrigido o download de arquivos com espaços no nome no iOS.
- Fixed: Corrigido o estado do download que não era atualizado no iOS.
- Fixed: Corrigida a seleção de arquivos de mídia no modo Cliente no iOS.
- Fixed: Corrigido um travamento ao compartilhar arquivos no modo Servidor no iOS.

## 2.0.0

Windows e Linux, modos Cliente e Servidor.

- New: Versões para Windows e Linux.
- New: Alterne entre os modos Cliente e Servidor.
- New: Conecte-se escaneando um código QR.
- New: Arraste e solte arquivos na tela de envio.
- New: Ícones por tipo de arquivo, estados dos arquivos e tempo de atividade do servidor.
- Fixed: Corrigidos a URL de arquivo incorreta, o estado inválido ao mudar para o modo Cliente e o estouro de layout ao redimensionar a janela no desktop.
