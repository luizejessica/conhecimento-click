# webPosto - Parceiros - Perguntas e Respostas


## Parceiros

### O que é «Parceiros» e como funciona?

O portal PARCEIROS é um CRM de integração entre a Quality e suas Revendas. A plataforma centraliza a gestão de máquinas, redes e filiais, além do controle de usuários, técnicos da Quality e das Revendas, em um único ambiente integrado.
Acesse o CRM Parceiros
- Alterar Sequência de NFe
- Login Rápido com o usuário de suporte
- Monitorar Serviços
- Como atualizar a versão do webPostoPDV pelo site de Parceiros
- Filiais - Status de implantação (flag Implantado) no site de Parceiros
- Filiais - Login Rápido por filial no site de Parceiros

### Como alterar Sequência de NFe?

O primeiro passo é ter uma nota com a situação “Em Digitação” no Retaguarda, após isso, acesse o site
dos representantes Parceiros, e siga os passos a seguir:
Faça o login.
Acessar o menu Filial.
Busque pela lial que deseja fazer a alteração e na aba “Ações”, clique na engrenagem.
No “Gerenciador Cadastro da Filial”, selecione Alterar Sequência NFe, preencha com o Número NFe e
Número de série. Clique em Salvar.
As próximas notas virão com o número sequencial ao que foi preenchido.

### O que é «Login Rápido com o usuário de suporte» e como funciona?

Funcionalidade exclusiva para a equipe de Suporte do webPosto, incluindo tanto o suporte da empresa quanto os parceiros com acesso ao portal de Parceiros.
A nova funcionalidade de Login Rápido simplifica o processo para usuários de suporte, reduzindo etapas ao acessar o sistema. Com essa melhoria, é possível copiar automaticamente o usuário de rede (primeiro usuário criado ao cadastrar a rede no site de parceiros) e sua senha, além de liberar o dispositivo, tudo em um único clique. Basta selecionar "Login Rápido", copiar as credenciais e colá-las na tela de login do Retaguarda, agilizando o acesso.
As credenciais copiadas em Login Rápido expiram em 10 minutos.

### O que é «Monitorar Serviços» e como funciona?

No menu Monitorar Serviços, é possível buscar a filial pelo IDQ ou pelo nome, e visualizar os serviços instalados nas máquinas locais. As informações exibidas incluem: nome dos dispositivos, endereço MAC, serviço, versão, data da última integração, nome da base de dados, IP da máquina, IP da base e IP real.
Atenção: esta funcionalidade é exclusiva para o Suporte ao sistema webPosto que tem acesso ao portal de Parceiros.

### Como atualizar a versão do webPostoPDV pelo site de Parceiros?

Saia do site de parceiros, faça login novamente e atualize a página utilizando Ctrl + F5. Em seguida, acesse o Menu Usuário e habilite a permissão Atualizar versão PDV para o usuário desejado.

### Como funciona «Buscar filial e atualizar a versão do webPostoPDV» em «Como atualizar a versão do webPostoPDV pelo site de Parceiros»?

Após acessar com um usuário que possua a permissão Atualizar PDV, vá até o menu Filial, localize a filial desejada e clique em Atualizar Versão PDV. Selecione a opção Quality PDV Novo, escolha a versão desejada e clique em Salvar. Em seguida, quando o funcionário operador do webPostoPDV se desconectar e entrar novamente no sistema, será solicitada a atualização.
Após o processo, será atualizado o webPostoPDV e a versão de Integraweb correspondente.
Assista o vídeo abaixo para visualizar como funciona:
2025-09-01 15-27-15.mp4

### O que é «Filiais - Status de implantação (flag Implantado) no site de Parceiros» e como funciona?

Disponível a partir da versão: Parceiros v26.2.4 / Retaguarda release 26.2 | Módulo: Site de Parceiros > Filiais / Usuários | Referência: QP-32674 - Getting issue details... STATUS

### O que é «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

Objetivo: identificar, por filial, se ela já foi implantada ou se ainda está em processo de implantação, por meio da flag Implantado (Sim/Não) no cadastro de filiais do site de Parceiros. A alteração dessa flag é controlada por uma permissão de usuário específica.
Quando utilizar: ao cadastrar uma nova filial (que nasce como Não implantada) e ao concluir a implantação, marcando a filial como Implantado. Isso resolve o caso em que uma nova filial de uma rede já existente herda o parceiro da rede, impedindo que o suporte saiba se ela ainda está com a equipe de implantação ou já com o suporte.

### Quais são os benefícios de «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

- Distingue filiais em implantação das filiais já sob responsabilidade do suporte, mesmo quando herdam o parceiro da rede.
- Facilita a triagem e a priorização dos chamados.
- Permite filtrar e exibir a coluna Implantado na lista de filiais.
- Restringe a alteração do status a usuários autorizados.

### Quais são os pré-requisitos de «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

- Acesso ao site de Parceiros (versão v26.2.4 ou superior).
- Usuário com a permissão Permite editar status de implantação para alterar a flag.

### Como acessar «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

Menu no sistema:
- Parceiros > Filiais (lista de filiais, coluna Implantado e filtro Exibir Colunas)
- Parceiros > Filiais > Incluir / Alterar filial (campo Implantado)
- Parceiros > Usuários > Incluir / Editar usuário > campo Permissões
Link de acesso: https://www.qualityautomacao.com.br/adm-parceiros/#/filial
Perfil necessário: usuário do site de Parceiros com a permissão Permite editar status de implantação. Sem ela, o controle de implantação não fica disponível para alteração.
Observação: a permissão deve ser liberada por um administrador do site de Parceiros. Após liberar, saia e entre novamente no site e atualize a página (Ctrl + F5) para que ela seja aplicada.

### Qual é o resumo rápido para usar «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

Fluxo resumido:
[Usuários: liberar permissão] > [Filiais: localizar a filial] > [Marcar/desmarcar Implantado] > [Conferir na coluna Implantado]
- 1: Ação: Em Usuários, edite o usuário e marque a permissão Permite editar status de implantação.; Resultado esperado: Permissão salva no usuário.
- 2: Ação: Em Filiais, exiba a coluna Implantado e localize a filial.; Resultado esperado: A lista mostra se cada filial está implantada.
- 3: Ação: Marque a filial como Implantado ao concluir a implantação.; Resultado esperado: A filial passa a constar como implantada (Sim).

### Quais permissões são necessárias para «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

1. Acesse Parceiros > Usuários.
2. Clique em editar (lápis) no usuário desejado, ou inclua um novo usuário.
3. No campo Permissões, pesquise por “Permite” e marque Permite editar status de implantação.
4. Clique em Salvar.
5. Peça ao usuário para sair, entrar novamente e atualizar a página (Ctrl + F5).
Print da tela:

### Como funciona «Exibir a coluna Implantado na lista de filiais» em «Filiais - Status de implantação (flag Implantado) no site de Parceiros»?

1. Acesse Parceiros > Filiais.
2. Abra o Filtro e, em Exibir Colunas, marque Implantado.
3. Aplique o filtro. A lista passa a exibir a coluna Implantado para cada filial.
Print da tela:

### O que é «Filiais - Login Rápido por filial no site de Parceiros» e como funciona?

Objetivo: gerar, direto da lista de filiais do site de Parceiros, um login rápido que já leva à filial escolhida, sem precisar selecionar a filial manualmente depois de entrar no sistema.
Quando utilizar: no atendimento de suporte, quando for preciso acessar uma filial específica de uma rede. Para acessar a rede como um todo, continue usando o Login Rápido da tela de Redes.
Observação (11/12/2026): na data desta publicação, o login rápido por filial está disponível somente no site de Parceiros. A entrada direta na filial será disponibilizada de forma gradual no Retaguarda, no webPosto Mobile, no webPostoTRR, no webContagem e no webColetor. Caso o recurso ainda não esteja funcionando em algum desses sistemas, não é necessário abrir chamado, pois a implementação segue em andamento.

### Quais são os benefícios de «Filiais - Login Rápido por filial no site de Parceiros»?

- Menos etapas no atendimento: o acesso já é gerado para a filial certa.
- O login pode ser copiado ou lido pelo QR Code com o celular.
- O login expira em 10 minutos, o que limita o uso indevido.

### Quais são os pré-requisitos de «Filiais - Login Rápido por filial no site de Parceiros»?

- Usuário do site de Parceiros com a permissão Liberar Máquina, a mesma usada no Login Rápido da tela de Redes.
- Parceiro vinculado à rede da filial. Usuários que não são da Quality só geram o login para filiais a que o parceiro tem acesso.
- Filial vinculada a uma rede, e rede com o usuário do suporte configurado. O login rápido entra no sistema com esse usuário.
- Site de Parceiros na versão 26.12.2 ou superior.

### Como acessar «Filiais - Login Rápido por filial no site de Parceiros»?

Menu no sistema: Parceiros > Filiais > Ações > Login Rápido ()
Link de acesso: https://www.qualityautomacao.com.br/parceiros-v3/#/filiais
Perfil necessário: usuário de suporte (Quality ou revenda) com a permissão Liberar Máquina.
Observação: não há liberação interna. A permissão Liberar Máquina é concedida no cadastro do usuário, em Parceiros > Usuários.

### Qual é o resumo rápido para usar «Filiais - Login Rápido por filial no site de Parceiros»?

Fluxo resumido:
[Parceiros > Filiais] > [Filtrar a filial] > [Clicar em ] > [Copiar o login ou ler o QR Code] > [Colar na tela de login do sistema]
- 1: Ação: Acesse Filiais e use os filtros para localizar a filial.; Resultado esperado: A filial aparece na lista com o ícone na coluna Ações.
- 2: Ação: Clique no ícone.; Resultado esperado: Abre a janela “Login rápido”, que mostra “Gerando login...” e, em seguida, o QR Code.
- 3: Ação: Clique em Copiar para a área de transferência ou leia o QR Code com o celular.; Resultado esperado: O botão muda para “Copiado!” e o login fica na área de transferência.
- 4: Ação: Cole o login na tela de login do sistema em até 10 minutos. Nos aplicativos mobile, toque e segure na logo do webPosto para ler o QR Code.; Resultado esperado: O sistema faz o login com o usuário do suporte da rede e entra direto na filial escolhida.

### Como funciona «Gerar o login rápido da filial» em «Filiais - Login Rápido por filial no site de Parceiros»?

1. Acesse Parceiros > Filiais.
2. Use os filtros (por exemplo, Buscar) e clique em Filtrar para localizar a filial.
3. Na coluna Ações da filial, clique no ícone (Login Rápido), o primeiro da coluna. O ícone só aparece para quem tem a permissão Liberar Máquina e para filiais vinculadas a uma rede.
4. Aguarde a mensagem “Gerando login...”. Em seguida, a janela “Login rápido” mostra o QR Code e o texto “Escaneie o qrcode com o celular ou copie o login”.
Print da tela:

### Como funciona «Copiar o login e acessar o sistema» em «Filiais - Login Rápido por filial no site de Parceiros»?

1. Na janela “Login rápido”, clique em Copiar para a área de transferência. No celular, leia o QR Code.
2. Confira se o botão mudou para “Copiado!”. A confirmação some depois de alguns segundos. O login fica na área de transferência no formato webposto-login=... e vale por 10 minutos.
3. Abra a tela de login do sistema que deseja acessar: Retaguarda, webPosto Mobile, webPostoTRR, webContagem ou webColetor.
4. Cole o login copiado ou, nos aplicativos mobile, leia o QR Code. No Retaguarda (desktop), por exemplo, basta abrir a tela de login e pressionar Ctrl+V com o cursor no campo Usuário: o login é feito automaticamente, sem digitar usuário nem senha.
5. O sistema entra com o usuário do suporte da rede, direto na filial escolhida.
6. Clique em Fechar, no X ou fora da janela para fechá-la no site de Parceiros.
Print da tela:
Observação: nos aplicativos mobile, o leitor de QR Code não fica visível na tela de login. Para abri-lo, toque e segure na logo do webPosto e aponte a câmera para o QR Code da janela “Login rápido”.

### Quais são os campos de «Filiais - Login Rápido por filial no site de Parceiros» e como preenchê-los?

- Ícone (Login Rápido): Descrição: Gera o login rápido da filial. Só aparece para quem tem a permissão Liberar Máquina e para filiais vinculadas a uma rede.; Obrigatório?: Não; Exemplo: Coluna Ações da lista de filiais
- QR Code: Descrição: Contém o mesmo login copiado, para leitura no celular.; Obrigatório?: Não; Exemplo: —
- Copiar para a área de transferência: Descrição: Copia o login completo para colar na tela de login. Após o clique, o botão mostra “Copiado!”.; Obrigatório?: Não; Exemplo: webposto-login=...
- Validade do login: Descrição: O login vale por 10 minutos a partir da geração. Depois disso, gere outro.; Obrigatório?: —; Exemplo: Gerado às 14:00, vale até 14:10
- Usuário do login: Descrição: O login entra com o usuário do suporte configurado na rede da filial, o mesmo do Login Rápido por rede.; Obrigatório?: —; Exemplo: —

