# The-last-hope
The last hope é um jogo desenvolvido em Python.

RELATÓRIO:

THE LAST HOPE 
 
INTEGRANTES: 
- Camila de Sá Vaz <csv> 
- Eduardo Antonio Lima Da Silva <eals> 
- Jailson Miqueias de Lima Santana <jmls> 
- João Pedro Jardim de Araujo Pascoal <jpjap> 
- Nícolas de Luna Lisboa Ximenes <nllx> 
 
ARQUITETURA E ORGANIZAÇÃO:

O projeto The Last Hope foi desenvolvido em Python, utilizando a biblioteca Pygame, e organizado de forma modular, separando suas funcionalidades em arquivos e pastas de acordo com suas responsabilidades. Essa organização facilita a manutenção do código, a identificação de erros e o desenvolvimento independente de cada parte do jogo.

Na raiz do projeto, o arquivo main.py é responsável por iniciar a execução do programa, criando uma instância da classe Jogo, localizada em jogo.py. Esse último arquivo funciona como o controlador geral. Ele é responsável por compilar funcionalidades do menu inicial, gerenciamento da partida, identificação da fase atual, transição entre as fases e da tela de derrota.

O jogo é dividido em duas fases principais: espacial e terrestre. Cada uma possui sua própria pasta, contendo os arquivos responsáveis por suas funcionalidades específicas. Na fase espacial, estão os arquivos relacionados à nave do jogador, aos inimigos, às ondas de adversários e ao chefe final. Na fase terrestre, estão os arquivos responsáveis pelo personagem, pelos inimigos terrestres, pelo gerenciamento dos adversários e pelo funcionamento do cenário. Além disso, cada fase possui uma pasta própria de assets, onde ficam armazenadas suas imagens.

Para organizar o funcionamento das fases, são utilizadas classes responsáveis por reunir seus elementos e controlar suas atualizações, movimentações, eventos e desenhos na tela. Duas classes importantes são as classes FaseEspacial e FaseTerrestre, responsáveis pelas duas grandes fases do jogo. Outro componente importante é a pasta sistema_coleta, que contém os arquivos responsáveis pela criação, atualização e gerenciamento dos objetos coletáveis. Esse sistema é utilizado pelas duas fases, permitindo controlar diferentes itens, como os cristais de energia, as peças tech e os sobreviventes, respeitando as características de cada etapa do jogo. A pasta utils também reúne funções auxiliares compartilhadas, como a verificação de colisões. 


Sobre o funcionamento do jogo, ele começa pelo main.py, que inicia o objeto Jogo. Em seguida, o jogador acessa o menu e inicia a partida. O arquivo jogo.py começa chamando a classe FaseEspacial, que executa suas próprias funcionalidades e interage com o sistema de coleta. Após a conclusão dos objetivos espaciais e a chegada ao planeta, ocorre a transição para a fase terrestre, que passa a ser controlada pela classe FaseTerrestre. Durante todo esse processo, o controlador principal acompanha o estado da partida e gerência as mudanças necessárias. Dessa forma, a arquitetura do projeto busca separar as responsabilidades, reutilizar funcionalidades compartilhadas e manter cada parte do jogo organizada. 
 
GALERIA DE IMAGENS DO JOGO:   
     
<img width="400" alt="Captura de tela 2026-12-09 204648" src="https://github.com/user-attachments/assets/a016bb60-8d3f-4725-a6ad-4a3f6824c503" />
<img width="400" alt="Captura de tela 2026-12-09 204745" src="https://github.com/user-attachments/assets/0ada0022-14f5-4ebb-bea3-64c236d05236" />
<img width="400" alt="Captura de tela 2026-12-09 204814" src="https://github.com/user-attachments/assets/7dbb7717-5eb1-4820-92be-21ea7ab47113" />
<img width="400" alt="Captura de tela 2026-12-09 204949" src="https://github.com/user-attachments/assets/280cf8c1-38d9-4b56-ba00-c6e73ac5fbad" />
<img width="400" alt="Captura de tela 2026-12-09 205008" src="https://github.com/user-attachments/assets/366c91fe-806b-43c8-8810-0a3c22fae8fa" />
<img width="400" alt="Captura de tela 2026-12-09 205020" src="https://github.com/user-attachments/assets/a9d91eea-1872-42b0-9b2e-6fdcb5b2c8a3" />

 
FERRAMENTAS, BIBLIOTECAS E TECNOLOGIAS UTILIZADAS:


Para o desenvolvimento do projeto, foram utilizadas diferentes ferramentas e bibliotecas, cada uma com uma função específica na construção, organização e execução do jogo. 

Linguagem de programação:

•	Python: Linguagem de programação utilizada no desenvolvimento de toda a lógica do jogo, incluindo movimentação dos personagens, sistemas de combate, gerenciamento de fases e interação com os elementos do cenário. 
Bibliotecas utilizadas:

•	Pygame: Principal biblioteca utilizada no projeto. Foi responsável pela criação da janela do jogo, renderização de imagens, execução de animações, movimentação dos personagens, detecção de colisões, reprodução de eventos e gerenciamento do funcionamento do jogo.

•	Random: Biblioteca padrão do Python utilizada para gerar valores aleatórios. No projeto, é aplicada na geração e posicionamento de inimigos, escolha de direções e gerenciamento do aparecimento de objetos coletáveis, contribuindo para tornar a experiência de jogo menos previsível. 

•	Math: Biblioteca padrão do Python utilizada em operações matemáticas. Foi aplicada principalmente em cálculos envolvendo funções trigonométricas, como o seno, para criar movimentos oscilatórios em determinados objetos do jogo.

•	Pathlib: Biblioteca padrão do Python utilizada para manipular caminhos de arquivos e diretórios. No projeto, auxilia na localização e no carregamento dos recursos gráficos, como imagens utilizadas nos personagens, inimigos e cenários.

Ferramentas de desenvolvimento:

•	Git e GitHub: Utilizados em conjunto para o controle de versões e a colaboração entre os integrantes da equipe. O Git permite acompanhar as alterações realizadas no código, mantendo o histórico de modificações, enquanto o GitHub hospeda o repositório do projeto, facilitando o compartilhamento dos arquivos, a integração das contribuições e o trabalho em equipe. 
 

DIVISÃO DE TAREFAS:


Integrante 1 (Camila de Sá) — Arquitetura e gerenciamento 
Coordenação técnica 

Responsabilidade: desenvolver a estrutura principal do jogo e integrar os módulos dos demais integrantes. 

•	Configurar o Pygame e a janela do jogo. 

•	Criar a classe principal Jogo. 

•	Desenvolver o loop principal. 

•	Criar menu inicial, pausa e telas de vitória e derrota. 

•	Implementar a transição entre a fase espacial e a terrestre. 

•	Integrar os módulos e controlar os estados do jogo. 

Principais classes: Jogo, Menu, GerenciadorFases. 

Integrante 2 (Nícolas de Luna) — Nave e combate espacial 

Responsabilidade: desenvolver a nave controlada pelo jogador e as mecânicas de combate no espaço. 

•	Criar a classe da nave. 

•	Implementar movimentação e controles. 

•	Desenvolver sistema de disparos. 

•	Implementar colisões e recebimento de dano. 

•	Criar sistema de vidas da nave. 

•	Implementar a interação da nave com os objetos coletáveis. 

Principais classes: Nave, ProjetilJogador. 

Integrante 3 (João Pedro Jardim) — Inimigos espaciais e sistema de coleta 

Responsabilidade: desenvolver os inimigos da primeira fase e o sistema central de objetos coletáveis. 

•	Criar classes para as naves inimigas. 

•	Implementar movimentação e ataques dos inimigos. 

•	Desenvolver ondas de inimigos e um chefe espacial simples. 

•	Criar a classe-base Coletavel. 

•	Criar os três tipos de objetos coletáveis. 

•	Desenvolver o gerenciamento e a contagem individual das coletas. 

•	Integrar a exibição dos contadores na interface. 

Principais classes: NaveInimiga, ChefeEspacial, Coletavel, Cristal, PecaTecnologica, Sobrevivente, GerenciadorColetas. 

Integrante 4 (Jailson Miqueias) — Fase terrestre e exploração 

Responsabilidade: desenvolver o personagem controlado pelo jogador e o ambiente do planeta. 

•	Criar a classe do personagem terrestre. 

•	Implementar movimentação horizontal e pulo. 

•	Desenvolver gravidade e colisões com plataformas. 

•	Criar o cenário do planeta destruído. 

•	Implementar obstáculos e elementos de exploração. 

•	Integrar os objetos coletáveis à fase terrestre. 

Principais classes: Personagem, Plataforma, Cenario. 

Integrante 5 (Eduardo Antônio) — Inimigos terrestres e resgate

Responsabilidade: desenvolver os desafios do planeta e a conclusão da missão. 

•	Criar classes dos dominadores do planeta. 

•	Implementar movimentação e ataques dos inimigos. 

•	Desenvolver combate e sistema de dano terrestre. 

•	Criar os humanos que precisam ser resgatados. 

•	Implementar a interação de resgate. 

•	Desenvolver a condição de conclusão da missão. 

•	Integrar o resgate ao contador de sobreviventes. 

Principais classes: InimigoTerrestre, Humano, SistemaResgate. 


CONCEITOS APRENDIDOS NA DISCIPLINA UTILIZADOS:


Durante o desenvolvimento do jogo, foram aplicados diversos conceitos estudados na disciplina de programação. Esses conceitos foram importantes para organizar o código, implementar as mecânicas e controlar o funcionamento do jogo.

Variáveis e atribuições: Para armazenar informações como vida dos personagens, velocidade, pontuação e estado do jogo.

Condicionais (if, elif e else): Para verificar colisões, controlar a vida dos personagens, identificar eventos e realizar mudanças entre as fases.

Operadores lógicos e relacionais: Para combinar condições e verificar situações, como a existência de inimigos vivos ou a ocorrência de colisões.

Laços de repetição (for e while): Para percorrer listas de inimigos, projéteis, plataformas e coletáveis.

Listas: Para armazenar e gerenciar elementos do jogo, como inimigos, projéteis e objetos coletáveis.

Dicionários: Para organizar informações e animações dos personagens.

Funções (def, parâmetros e return): Para separar as tarefas do código em partes menores, como movimentação, atualização, desenho e verificação de colisões.

Operações matemáticas: Para calcular movimentação, velocidade, gravidade e outras mecânicas do jogo.

A utilização desses conceitos contribuiu para a implementação das diferentes mecânicas do jogo.


DESAFIOS, ERROS E LIÇÕES APRENDIDAS:


Maior erro cometido durante o projeto:

Não diríamos que foi um erro, mas sim uma limitação. O fato de não termos adquirido os conhecimentos necessários sobre POO e Modulação. Certamente desenvolvemos esses conhecimentos ao longo do projeto, conforme trabalhávamos implementações de classes de objetos e as interações entre os diferentes arquivos. De fato, o “colocar a mão na massa” para produzir o jogo foi de grande importância para superarmos essas dificuldades.

Maior desafio durante o projeto:

Certamente foi a questão de integração das diferentes partes do jogo desenvolvidas ao longo das semanas de produção. Algo que nos ajudou com certeza foi separar as tarefas em semanas, então cada integrante sabia, além da sua função mais geral, o que foi necessário entregar/deixar pronto até uma certa data limite, então a integração foi trabalhada com base nessas tarefas predefinidas para certas “datas de entrega” ao longo do desenvolvimento do jogo.  

Lições aprendidas durante o projeto:

A organização e comunicação em equipe é essencial, e isso foi percebido não por ter sido uma dificuldade ao longo do projeto, mas justamente por termos conseguido manter um planejamento estável. Planejar as tarefas e dividi-las bem no início é algo muito importante, e nos ajudou a manter certa constância no desenvolvimento do trabalho.
