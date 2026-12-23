**Canal principal.** O Rio Update pode encontrar o pacote automaticamente. A migração de todas as builds antigas ainda não foi validada em hardware real.

### Atualizar sem reinstalar
Para Joa OS Home x64 com Debian 13 e pacote rio-os-update a partir de 4.4.1 (Build 1010). A compatibilidade de cada instalação depende dos pacotes e da configuração local. Não é uma ISO. Não inclui o jogo nem recria a partição de recuperação. Use um snapshot da máquina virtual ou backup antes de começar.

1. Baixe **Joa-1040-RTM.run** desta publicação. Em Propriedades → Permissões, permita a execução e abra o arquivo.
2. Com internet, clique em **Preparar download** e autorize. O instalador confere o pacote 4.6.1 e baixa as dependências necessárias neste computador.
3. Aguarde a confirmação. Se escolher **Depois**, guarde o arquivo e abra-o novamente no mesmo computador para **Instalar sem internet**. Evite alterar os pacotes do sistema entre as etapas.
4. Reinicie após a confirmação. Se o estado mudou, use **Refazer download**.

O arquivo .deb é destinado ao Rio Update. Não execute os dois instaladores. O modo local cobre a atualização da Joa, sem incluir uma atualização geral do Debian, aplicativos da loja ou instalação inicial do sistema.
