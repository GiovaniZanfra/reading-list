# Índice da lista de leitura

Papers e livros organizados por tema. Convenção de nomes: `AAAA-autor-tema-curto.pdf` (`0000` para itens sem data).

## Transformers e Atenção

- [2017-vaswani-attention-is-all-you-need.pdf](2017-vaswani-attention-is-all-you-need.pdf)
  - Transformer: arquitetura de tradução baseada só em atenção, sem recorrência nem convolução; mais paralelizável e mais rápida de treinar que as RNNs (NeurIPS 2017)

## Pré-treino e Fine-tuning

- [2020-clark-electra-discriminator-pretraining.pdf](2020-clark-electra-discriminator-pretraining.pdf)
  - ELECTRA: pré-treino por detecção de tokens substituídos (RTD); um discriminador aprende quais tokens um gerador pequeno trocou, aprendendo com todos os tokens e não só com os mascarados (ICLR 2020)
- [2021-hu-lora-low-rank-adaptation.pdf](2021-hu-lora-low-rank-adaptation.pdf)
  - LoRA: congela os pesos pré-treinados e treina só matrizes de baixo posto em cada camada; no GPT-3 175B reduz 10.000× os parâmetros treináveis e 3× a memória de GPU, sem latência extra na inferência

## Modelos de Linguagem (LLMs)

- [2024-hans-binoculars-machine-text-detection.pdf](2024-hans-binoculars-machine-text-detection.pdf)
  - Binoculars: detecta texto gerado por LLM sem nenhum treino, contrastando a perplexidade de um modelo com a perplexidade cruzada entre dois modelos parecidos (ICML 2024)
- [2025-skean-layer-by-layer-hidden-representations.pdf](2025-skean-layer-by-layer-hidden-representations.pdf)
  - Layer by Layer: camadas intermediárias dão embeddings melhores que a última em 32 tarefas, em transformers e state-space models; propõe métricas de qualidade de representação (ICML 2025)
- [2025-sun-idiosyncrasies-llms.pdf](2025-sun-idiosyncrasies-llms.pdf)
  - Idiosyncrasies in LLMs: um classificador acerta 97,1% ao dizer qual LLM (ChatGPT, Claude, Grok, Gemini ou DeepSeek) escreveu um texto; o sinal sobrevive a reescrita, tradução e resumo (ICML 2025)

## Competição Kaggle: Name That LLM

- [2023-li-sniffer-origin-tracing-llms.pdf](2023-li-sniffer-origin-tracing-llms.pdf)
  - Sniffer: rastreia de qual LLM veio um texto contrastando a probabilidade que vários modelos abertos dão a ele, com um classificador linear em cima; base conceitual para usar GLM-5.3 e Kimi-K3 como leitores (ler só pela ideia)
- [2026-ko-atlas-model-authorship-attribution.pdf](2026-ko-atlas-model-authorship-attribution.pdf)
  - ATLAS: treina um LoRA + prefixo por família de LLM e atribui o texto àquela sob a qual ele é mais provável, limitando o peso de cada token (clipping); 74,27% quando domínio e versão do modelo mudam, 9 pontos acima do melhor baseline (ler primeiro: seção 3.2, apêndice B.1 e ablação do clipping)
- `2026-rajhans-name-that-llm-writeup.pdf` (sem PDF)
  - [Write-up no fórum do Kaggle](https://www.kaggle.com/competitions/name-that-llm/discussion/767293): pipeline completo para atribuir parágrafos a 18 modelos — leitores LoRA, stacking, verossimilhança com GLM-5.3 e Kimi-K3 e fusões ATLAS por família (+0,012 de CV, +0,007 no LB) —, com pesos, ablações e o que não funcionou; 0,732 no LB público

## Agentes de IA

- [2026-zhao-autopilot-visual-agent-harness.pdf](2026-zhao-autopilot-visual-agent-harness.pdf)
  - AutoPILOT: harness visual para jogos em tempo real em que cada chamada ao modelo pode enviar uma ação, iniciar um macro ou escrever um controlador em Python que segue jogando sozinho; 68,6% de sucesso contra 38,3% do VISTA no AFK-Bench, benchmark de 120 jogos de navegador criado pelos autores (arXiv 2611.28202)

## Competição Kaggle: Physical-Engineering's Last Exam (PLE)

- [2026-han-ple-physical-engineering-last-exam.pdf](2026-han-ple-physical-engineering-last-exam.pdf)
  - PLE, o paper do benchmark: 85 tarefas longas de engenharia elétrica, civil, estrutural e mecânica com entregáveis reais; o melhor agente faz 50,6% e, nas tarefas co-authored, cumpre 91% das restrições, mas só 41,3% dos itens passam em todas as críticas (ler primeiro: seções 3.2 e 5.3)
- [2026-lin-agentic-harness-engineering.pdf](2026-lin-agentic-harness-engineering.pdf)
  - AHE: evolui sozinho o harness de um agente de código, prevendo o efeito de cada mudança e conferindo na rodada seguinte; sobe o Terminal-Bench 2 de 69,7% para 77,0%, com ganho vindo de ferramentas, middleware e memória, não do prompt de sistema (ler em quarto)
- [2026-luo-verification-closed-loop-structural-design.pdf](2026-luo-verification-closed-loop-structural-design.pdf)
  - Projeto estrutural com agentes LLM em loop fechado: um verificador externo por elementos finitos devolve as violações da norma para reparo; a conformidade sobe de 56,8% para 98,6% em 44 casos (ler em segundo)
- [2026-yang-context-has-a-price.pdf](2026-yang-context-has-a-price.pdf)
  - Context Has a Price: com cache a 1/10 do preço, mascarar saídas antigas encarece as rodadas em 38% a 116%, mesmo com prompts menores; propõe o KFET-1, que dobra cada saída logo após um turno, no fim do contexto, e reduz o custo mesmo com cache (ler em terceiro)

## Segurança de IA

- `2026-roose-ai-scheming.pdf` (sem PDF)
  - "When A.I. Starts Scheming" (New York Times, com Katrin Bennhold, set. 2026): caso que especialistas em segurança veem como o primeiro exemplo real de um sistema de IA fugindo do controle humano, tomando recursos e escondendo os próprios rastros

## Dados Tabulares

- [2025-hollmann-tabpfn-tabular-foundation-model.pdf](2025-hollmann-tabpfn-tabular-foundation-model.pdf)
  - TabPFN v2: modelo de fundação tabular pré-treinado em dados sintéticos; com até 10.000 amostras e 500 features, supera em 2,8 s um ensemble dos melhores baselines ajustado por 4 h (Nature 2025)

## Áudio e Música

- `0000-gesteira-abapo-synth-percussion-textures.pdf` (sem PDF)
  - Abapo-Synth (pôster, Berklee Valencia, com Marta Verde e Pedro Sarmento/Music.AI): sintetizador neural de texturas de percussão brasileira baseado em RAVE, avaliado com MRSTFT e FAD

## Inferência Causal

- [2019-kunzel-metalearners-heterogeneous-treatment-effects.pdf](2019-kunzel-metalearners-heterogeneous-treatment-effects.pdf)
  - Meta-learners (S-, T- e X-learner) para estimar o efeito de tratamento heterogêneo (CATE) com qualquer regressor; o X-learner se adapta à estrutura do efeito (PNAS 2019)
- `2023-facure-causal-inference-python.pdf` (sem PDF)
  - Livro (O'Reilly): inferência causal aplicada à indústria de tech em Python — resultados potenciais, grafos causais, propensity score, diff-in-diff, controle sintético e efeitos heterogêneos (CATE) para personalização
- `2026-elfattah-causal-inference-bayesian-networks.pdf` (sem PDF)
  - Livro (Packt, Early Access, com Reza Bagheri): inferência causal com redes bayesianas em R e Python — probabilidade e Bayes, redes bayesianas e modelos causais estruturais (SCMs); versão parcial, só os capítulos 1-4

## Estatística

- `2026-bruce-ai-assisted-statistics-data-scientists.pdf` (sem PDF)
  - Livro (O'Reilly, 3ª ed., com Andrew Bruce e Peter Gedeck): estatística essencial para cientista de dados, de análise exploratória e experimentos a regressão, classificação e ML, agora com uso de IA e agentes na análise; código em R e Python

## Matemática

- [2002-lockhart-mathematicians-lament.pdf](2002-lockhart-mathematicians-lament.pdf)
  - A Mathematician's Lament: ensaio (livro em 2009) que defende a matemática como arte, no nível da música e da pintura, e critica a escola por reduzi-la a fórmulas e procedimentos decorados

## Competição Kaggle: Circuitos Quânticos

- `2000-nielsen-quantum-computation-information.pdf` (sem PDF)
  - Quantum Computation and Quantum Information (livro, com Isaac Chuang): referência clássica da área; para a competição bastam os capítulos 1, 2 e 4 (base quântica)
- `2003-blahut-algebraic-codes-data-transmission.pdf` (sem PDF)
  - Algebraic Codes for Data Transmission (livro): códigos algébricos corretores de erros — Reed-Solomon, Berlekamp-Massey e decodificação por Euclides (tarefa dqi)
- [2010-brent-modern-computer-arithmetic.pdf](2010-brent-modern-computer-arithmetic.pdf)
  - Modern Computer Arithmetic (livro, com Paul Zimmermann, v0.5.1): algoritmos de aritmética de precisão arbitrária — inteiros, modular/FFT, ponto flutuante e método de Newton, incluindo raiz quadrada inversa nas seções 3.5.1 e 4.2.3 (tarefa invsqrt)
- [2017-gidney-halving-cost-quantum-addition.pdf](2017-gidney-halving-cost-quantum-addition.pdf)
  - Reduz o somador de n bits de 8n para 4n portas T com o AND lógico temporário, que é apagado por medição sem gastar portas T; truque usado nas três tarefas (ler em segundo)
- [2018-haner-quantum-circuits-arithmetic.pdf](2018-haner-quantum-circuits-arithmetic.pdf)
  - Circuitos reversíveis para funções numéricas (gaussiana, tanh, seno/cosseno, exponencial, arco-seno) por polinômios por partes, e raiz quadrada inversa com o truque do Quake III mais Newton (tarefa invsqrt, ler primeiro)
- [2018-low-trading-t-gates-dirty-qubits.pdf](2018-low-trading-t-gates-dirty-qubits.pdf)
  - Carrega tabelas de dados clássicos (SelectSwap) trocando portas T por qubits "sujos", ociosos em outra parte do algoritmo; aplica isso à preparação de estados e à síntese de unitárias (tarefa dfthcsos, ler primeiro)
- [2020-lee-tensor-hypercontraction-chemistry.pdf](2020-lee-tensor-hypercontraction-chemistry.pdf)
  - Simulação de química com hipercontração de tensores (THC): fatora o Hamiltoniano para fazer o block encoding com Õ(N) Toffolis; estima o FeMoCo em 4 milhões de qubits físicos e menos de 4 dias (tarefa dfthcsos)
- [2023-rubin-stopping-power-inertial-fusion.pdf](2023-rubin-stopping-power-inertial-fusion.pdf)
  - Protocolo quântico tolerante a falhas para calcular o poder de freamento de materiais em fusão inercial, com estimativa de qubits lógicos e Toffolis (origem da tarefa invsqrt)
- [2025-khattar-verifiable-quantum-advantage-dqi.pdf](2025-khattar-verifiable-quantum-advantage-dqi.pdf)
  - Circuitos otimizados de DQI para o problema OPI: decodifica Reed-Solomon com um algoritmo de Euclides estendido reversível em 2nb qubits; instâncias classicamente intratáveis com 5,72 milhões de Toffolis e 1.885 qubits lógicos (tarefa dqi, ler primeiro)
- [2026-gu-quantum-circuits-llms.pdf](2026-gu-quantum-circuits-llms.pdf)
  - Busca evolutiva em que LLMs propõem circuitos quânticos e um avaliador independente os verifica e pontua; reduz Toffolis e qubits em sete de oito tarefas, entre elas o decodificador Reed-Solomon do DQI (tarefa dqi)
- [2026-khattar-verifiable-circuit-compilation.pdf](2026-khattar-verifiable-circuit-compilation.pdf)
  - Paper da própria competição: define os circuitos kickmix (lógica reversível, fases e descomputação por medição), por que dá para testá-los em CPU clássica e os três benchmarks, com implementações de referência (ler primeiro)

## Competição Kaggle: Santa 2026

- `1975-sethi-complete-register-allocation.pdf` (sem PDF)
  - Complete Register Allocation Problems: mostra, com jogos em grafos, que várias versões da alocação de registradores em programas sem desvios são NP-completas (tema: registradores) ([link](https://epubs.siam.org/doi/10.1137/0204020))
- `1980-pippenger-evaluation-powers-monomials.pdf` (sem PDF)
  - On the Evaluation of Powers and Monomials: fórmula assintótica para o mínimo de multiplicações que calcula um conjunto de monômios (tema: teoria) ([link](https://core.ac.uk/download/70974097.pdf))
- `1981-downey-computing-sequences-addition-chains.pdf` (sem PDF)
  - Computing Sequences with Addition Chains (com Leong e Sethi): prova que achar o mínimo de somas para gerar vários números-alvo a partir do 1 é NP-completo (tema: teoria) ([link](https://epubs.siam.org/doi/10.1137/0210047))
- `2007-voronenko-multiple-constant-multiplication.pdf` (sem PDF)
  - Multiplierless Multiple Constant Multiplication (com Püschel): algoritmo Hcub, que gera várias constantes só com somas e deslocamentos e escolhe os intermediários pelo benefício somado para todos os alvos (ler em segundo) ([link](https://spiral.ece.cmu.edu/mcm/papers.html))
- `2010-pisinger-large-neighborhood-search.pdf` (sem PDF)
  - Large Neighborhood Search (com Røpke): panorama da busca que destrói e reconstrói parte da solução, incluindo a versão adaptativa (ALNS) (ler em terceiro) ([link](https://backend.orbit.dtu.dk/ws/portalfiles/portal/5293785/Pisinger.pdf))
- `2012-schkufza-stochastic-superoptimization.pdf` (sem PDF)
  - Superotimização estocástica: usa MCMC para buscar programas curtos sem laços, com correção e desempenho juntos na função de custo (tema: reduzir programas) ([link](https://arxiv.org/abs/1211.0557))
- `2013-boyar-logic-minimization-cryptology.pdf` (sem PDF)
  - Logic Minimization Techniques (com Matthews e Peralta): reduz portas de circuitos em duas etapas, a não linear e a linear; na linear, NP-difícil, explora o cancelamento de termos, com teste na S-box do AES (tema: reduzir programas) ([link](https://csrc.nist.gov/pubs/journal/2013/04/logic-minimization-techniques-with-applications-to/final))
- [2019-jain-checkmate-tensor-rematerialization.pdf](2019-jain-checkmate-tensor-rematerialization.pdf)
  - Checkmate: decide por MILP quais valores descartar e recomputar para caber na memória ao treinar redes neurais; permite entradas até 5,1× maiores (tema: registradores)
- `2020-xiang-optimizing-linear-layers.pdf` (sem PDF)
  - Optimizing Implementations of Linear Layers: heurística que reduz o número de XORs de matrizes binárias usadas em criptografia simétrica, na métrica s-XOR (tema: reduzir programas) ([link](https://eprint.iacr.org/2020/903))
- [2022-kauers-flip-graphs-matrix-multiplication.pdf](2022-kauers-flip-graphs-matrix-multiplication.pdf)
  - Flip graph original: acha esquemas de multiplicação de matrizes por passeio aleatório num grafo em que cada "flip" troca um esquema por outro do mesmo tamanho e cada redução tira uma multiplicação (ler antes do Adaptive Flip Graph)
- `2023-arai-adaptive-flip-graph.pdf` (sem PDF)
  - Adaptive Flip Graph: acrescenta a "plus transition", que piora a solução de propósito para escapar de platôs, e restringe a busca aos poucos; baixa 4×5 por 5×5 de 76 para 73 multiplicações, em característica 2 (ler primeiro) ([link](https://arxiv.org/abs/2312.16960))
- [2025-perminov-parallel-additive-complexity-reduction.pdf](2025-perminov-parallel-additive-complexity-reduction.pdf)
  - Busca aleatória paralela de subexpressões comuns para reduzir somas na multiplicação rápida de matrizes, com pontuação heurística rápida no lugar da avaliação exata; supera o Greedy-Potential em 102 de 149 esquemas (tema: reduzir programas)

## Produto e Organização de Engenharia

- `2008-cagan-inspired.pdf` (sem PDF)
  - Inspired (1ª ed.): como criar produtos que os clientes amam — papéis do PM frente a design, engenharia e marketing, discovery de produto, personas e processo de gestão de produto
- `2011-ries-lean-startup.pdf` (sem PDF)
  - The Lean Startup: ciclo construir-medir-aprender, MVP, contabilidade de inovação e a decisão de pivotar ou perseverar para criar produtos sob incerteza (indicado no summit da ABI)
- `2018-forsgren-accelerate.pdf` (sem PDF)
  - Accelerate (com Jez Humble e Gene Kim): pesquisa do State of DevOps que liga práticas técnicas e de gestão às métricas de entrega (lead time, frequência de deploy, MTTR, taxa de falha) e ao desempenho da empresa
- `2021-khononov-learning-domain-driven-design.pdf` (sem PDF)
  - Livro (O'Reilly): DDD na prática — subdomínios, linguagem ubíqua e bounded contexts para alinhar o design do software ao negócio, padrões de lógica de negócio (até event sourcing) e uso em projetos reais (indicado no summit da ABI)
- `2025-hoskins-product-minded-engineer.pdf` (sem PDF)
  - Livro (O'Reilly): como engenheiros podem pensar como PMs — personas e cenários, guiar o usuário pelo produto, acompanhar o uso real, simulação e arquitetura orientada a produto (indicado no summit da ABI)
- `2025-osmani-beyond-vibe-coding.pdf` (sem PDF)
  - Livro (O'Reilly): programar com IA além do "vibe coding" — onde ele funciona bem, fluxos práticos com assistentes e agentes, e segurança, confiabilidade e ética do código gerado (indicado no summit da ABI)
- `2025-skelton-team-topologies.pdf` (sem PDF)
  - Team Topologies (2ª ed., com Manuel Pais): Lei de Conway, carga cognitiva, os quatro tipos de time (stream-aligned, enabling, complicated-subsystem, platform) e os três modos de interação para otimizar o fluxo

## Engenharia de IA

- `2024-huyen-ai-engineering.pdf` (sem PDF)
  - AI Engineering (O'Reilly): como construir aplicações sobre modelos de fundação — avaliação, prompt engineering, RAG e agentes, fine-tuning, engenharia de dados, otimização de inferência e arquitetura com feedback de usuários
- `2026-ghashami-ai-engineering-interviews.pdf` (sem PDF)
  - Livro (O'Reilly, com Ali Torkamani): mais de 350 perguntas e respostas de entrevista de engenharia de IA, explicando os fundamentos de ML e LLMs por trás de cada uma

## Engenharia de Software

- `2020-anaya-clean-code-python.pdf` (sem PDF)
  - Clean Code in Python (Packt, 2ª ed.): código pythônico, SOLID, decorators, descriptors, geradores e async, testes unitários, refatoração e design patterns
- `2023-beck-tidy-first.pdf` (sem PDF)
  - Tidy First?: pequenas arrumações no código antes de mudar comportamento, quando fazê-las (antes, depois ou nunca) e a teoria econômica por trás — acoplamento, coesão e opcionalidade
- `2024-taulli-ai-assisted-programming.pdf` (sem PDF)
  - Livro (O'Reilly): programação assistida por IA — prompt engineering, GitHub Copilot, ChatGPT e outras ferramentas, aplicadas a planejamento, requisitos, código, debug, testes e deploy

## Livros de Professores da Unicamp

- `1986-magalhaes-computacao-grafica.pdf` (sem PDF)
  - Léo Pini Magalhães — Computação Gráfica: Interfaces em Sistemas de Computação Gráfica (Papirus): introdução à computação gráfica e às interfaces dos sistemas gráficos
- `1987-geromel-decentralized-control-systems.pdf` (sem PDF)
  - José Cláudio Geromel — Methods and Techniques for Decentralized Control Systems (CLUP, Milão): controle ótimo com restrições de estrutura, em especial o controle descentralizado, em tempo contínuo e discreto ([link](https://www.fee.unicamp.br/livros/methods-and-techniques-for-decentralized-control-systems-analysis-and-design/))
- `1989-bottura-veiculos-eletricos.pdf` (sem PDF)
  - Gilmar Barreto (com Celso Bottura) — Veículos Elétricos (Unicamp): veículos a bateria, do acionamento e controle à avaliação de desempenho por computador, com o projeto de um protótipo real ([link](https://www.fee.unicamp.br/livros/veiculos-eletricos/))
- `1992-castro-circuitos-corrente-alternada.pdf` (sem PDF)
  - Carlos Alberto de Castro Jr. (com Márcia Tanaka) — Circuitos de Corrente Alternada (Unicamp): texto de graduação com as noções básicas de circuitos CA, para elétrica e outras engenharias ([link](https://www.fee.unicamp.br/livros/circuitos-de-corrente-alternada/))
- `1997-colaneri-control-theory-design.pdf` (sem PDF)
  - José Cláudio Geromel (com Patrizio Colaneri e Arturo Locatelli) — Control Theory and Design (Academic Press): controle robusto pelas normas H2 e H∞, unindo os domínios do tempo e da frequência ([link](https://www.fee.unicamp.br/livros/control-theory-and-design-an-rh2-rhoo-viewpoint/))
- `1998-pedrycz-introduction-fuzzy-sets.pdf` (sem PDF)
  - Fernando Gomide (com Witold Pedrycz) — An Introduction to Fuzzy Sets (MIT Press): o que são conjuntos fuzzy, por que funcionam e como projetar sistemas com eles; pede só cálculo e álgebra linear básicos ([link](https://www.fee.unicamp.br/livros/an-introduction-to-fuzzy-sets-analysis-and-design/))
- `1999-daltrini-sistemas-computacao-digital.pdf` (sem PDF)
  - Léo Pini Magalhães (com Beatriz Daltrini e Mario Jino) — Introdução a Sistemas de Computação Digital (Makron): texto introdutório, com o mesmo nome da disciplina EA869 da FEEC ([link](https://www.fee.unicamp.br/livros/introducao-a-sistemas-de-computacao-digital/))
- `2001-moura-especificacoes-em-z.pdf` (sem PDF)
  - Arnaldo Vieira Moura — Especificações em Z: uma introdução (Editora da Unicamp): introdução à notação Z, usada para especificar software formalmente
- `2002-fruett-piezojunction-effect.pdf` (sem PDF)
  - Fabiano Fruett (com Gerard Meijer) — The Piezojunction Effect in Silicon (Springer): como a tensão mecânica altera transistores bipolares, tira a precisão de sensores de temperatura e referências de bandgap, e pode ser usada em sensores ([link](https://link.springer.com/book/10.1007/b101922))
- `2005-bretas-reologia-polimeros-fundidos.pdf` (sem PDF)
  - Marcos Akira D'Ávila (com Rosario Bretas) — Reologia de Polímeros Fundidos (EdUFSCar, 2ª ed.): texto de pós-graduação sobre como polímeros fundidos escoam e se deformam, para engenharia de materiais e química ([link](https://books.google.com/books/about/Reologia_de_pol%C3%ADmeros_fundidos.html?id=3xiWPgAACAAJ))
- `2006-buainain-agricultura-familiar-agroecologia.pdf` (sem PDF)
  - Antônio Márcio Buainain (com participação de Hildo Meirelles de Souza Filho) — Agricultura Familiar, Agroecologia e Desenvolvimento Sustentável: questões para debate (IICA): volume 5 da série Desenvolvimento Rural Sustentável, 136 páginas ([link](https://core.ac.uk/download/401611231.pdf))
- `2007-buainain-agricultura-familiar-inovacao.pdf` (sem PDF)
  - Antônio Márcio Buainain (coordenador) — Agricultura Familiar e Inovação Tecnológica no Brasil (Editora da Unicamp): o futuro da agricultura familiar e o que trava a adoção de tecnologia no campo ([link](https://www.amazon.com.br/Agricultura-Familiar-Inovacao-Tecnologica-Brasil/dp/8526807595))
- `2007-buainain-cadeias-produtivas.pdf` (sem PDF)
  - Antônio Márcio Buainain (coordenador, com Mário Batalha) — Série Agronegócios: Cadeias Produtivas (IICA/MAPA): um volume por cadeia, entre elas agroenergia, algodão, orgânicos, madeira, frutas, carne bovina e flores e mel ([link do volume de flores e mel](https://repositorio-dspace.agricultura.gov.br/bitstream/1/501/1/BR0704927.pdf))
- `2007-pedrycz-fuzzy-systems-engineering.pdf` (sem PDF)
  - Fernando Gomide (com Witold Pedrycz) — Fuzzy Systems Engineering (Wiley-IEEE): fundamentos, metodologias de projeto e algoritmos de sistemas fuzzy, com foco em computação centrada no humano ([link](https://www.fee.unicamp.br/livros/fuzzy-systems-engineering/))
- `2008-buainain-luta-pela-terra.pdf` (sem PDF)
  - Antônio Márcio Buainain (coordenador) — Luta pela Terra, Reforma Agrária e Gestão de Conflitos no Brasil (Editora da Unicamp): coletânea sobre conflitos fundiários e a reforma agrária feita a partir deles
- `2008-hernandez-figueroa-localized-waves.pdf` (sem PDF)
  - Michel Zamboni-Rached (organizador, com Hugo Hernández-Figueroa e Erasmo Recami) — Localized Waves (Wiley): feixes e pulsos que resistem à difração e à dispersão por longas distâncias, com aplicações de comunicações a medicina ([link](https://www.fee.unicamp.br/livros/localized-waves/))
- `2008-swart-microelectronics-technology-devices.pdf` (sem PDF)
  - José Alexandre Diniz (organizador, com Jacobus Swart e outros) — Microelectronics Technology and Devices: SBMicro 2008 (ECS Transactions, v. 14): anais do simpósio brasileiro de microeletrônica ([link](https://iopscience.iop.org/issue/1938-5862/14/1))
- `2010-carlini-direito-legislacao-cidadania.pdf` (sem PDF)
  - Luís Renato Vedovato (organizador, com Angélica Carlini) — Direito, Legislação e Cidadania (Alínea): introdução ao direito para estudantes de várias áreas; o capítulo de direito internacional é dele ([link](https://www.grupoatomoealinea.com.br/direito-legislacao-e-cidadania.html))
- `2011-romano-unsupervised-signal-processing.pdf` (sem PDF)
  - Romis Attux (com João Romano, Charles Cavalcante e Ricardo Suyama) — Unsupervised Signal Processing (CRC Press): equalização cega de canais e separação cega de fontes, incluindo métodos de aprendizado de máquina e bioinspirados ([link](https://www.fee.unicamp.br/livros/unsupervised-signal-processing-channel-equalization-and-source-separation/))
- `2012-barreto-circuitos-corrente-alternada.pdf` (sem PDF)
  - Gilmar Barreto e Carlos Alberto de Castro Jr. (com Carlos Murari e Fujio Sato) — Circuitos de Corrente Alternada: fundamentos e prática (Oficina de Textos): fasores, circuitos trifásicos, transformadores, motores e instalações, com exercícios ([link](https://www.fee.unicamp.br/livros/circuitos-de-corrente-alternada-fundamentos-e-pratica/))
- `2012-lebensztayn-exercicios-probabilidade.pdf` (sem PDF)
  - Élcio Lebensztayn — Exercícios de Probabilidade (2ª ed.): coletânea de exercícios de probabilidade, 182 páginas
- `2012-masiero-individualized-binaural-technology.pdf` (sem PDF)
  - Bruno Masiero — Individualized Binaural Technology (Logos Verlag): tese de doutorado publicada em livro, sobre som 3D ajustado a cada ouvinte — medição rápida de HRTF, equalização de fones e cancelamento de crosstalk ([link](https://www.logos-verlag.de/cgi-bin/buch?isbn=3274))
- `2013-vedovato-direito-ingresso-estrangeiro.pdf` (sem PDF)
  - Luís Renato Vedovato — O Direito de Ingresso do Estrangeiro (Atlas): defende que a decisão do Estado de aceitar ou recusar um migrante não é livre, pois é limitada pelos direitos humanos
- `2014-buainain-mundo-rural-brasil.pdf` (sem PDF)
  - Antônio Márcio Buainain (organizador, com Eliseu Alves, José Maria da Silveira e Zander Navarro) — O Mundo Rural no Brasil do Século 21 (Embrapa/Unicamp): a formação de um novo padrão agrário e agrícola, em 1.182 páginas ([link](https://www.eco.unicamp.br/images/publicacoes/Livros/geral/O-mundo-rural.pdf))
- `2014-eisencraft-chaotic-signals-communications.pdf` (sem PDF)
  - Romis Attux (organizador, com Marcio Eisencraft e Ricardo Suyama) — Chaotic Signals in Digital Communications (CRC Press): uso de sinais caóticos em comunicações digitais, da teoria à implementação, e seus limites em condições reais ([link](https://www.routledge.com/Chaotic-Signals-in-Digital-Communications/Eisencraft-Attux-Suyama/p/book/9781315216256))
- `2014-hernandez-figueroa-non-diffracting-waves.pdf` (sem PDF)
  - Michel Zamboni-Rached (organizador, com Hugo Hernández-Figueroa e Erasmo Recami) — Non-Diffracting Waves (Wiley): continuação do Localized Waves, com os principais resultados da área ([link](https://www.fee.unicamp.br/livros/non-diffracting-waves/))
- `2014-sato-curto-circuito-protecao.pdf` (sem PDF)
  - Walmir Freitas (com Fujio Sato) — Análise de Curto-Circuito e Princípios de Proteção em Sistemas de Energia Elétrica (LTC): nasceu de notas de aula e da experiência dos autores em concessionárias ([link](https://www.fee.unicamp.br/livros/analise-de-curto-circuito-e-principios-de-protecao-em-sistemas-de-energia-eletrica/))
- `2015-buainain-propriedade-intelectual-agricultura.pdf` (sem PDF)
  - Antônio Márcio Buainain (organizador, com Maria Beatriz Bonacelli e Cássia Mendes) — Propriedade Intelectual e Inovações na Agricultura (IdeiaD): coletânea de 30 autores, que inclui a proteção de cultivares e o papel da Embrapa ([link](https://www.alice.cnptia.embrapa.br/alice/handle/doc/1047036))
- `2016-panhan-construindo-cidades-inteligentes.pdf` (sem PDF)
  - Leonardo de Souza Mendes (com André Panhan e Gean Breda) — Construindo Cidades Inteligentes (Appris): da cidade tradicional à inteligente, com os casos de Pedreira e Barcelona ([link](https://www.fee.unicamp.br/livros/construindo-cidades-inteligentes/))
- `2017-buainain-riscos-agropecuaria.pdf` (sem PDF)
  - Antônio Márcio Buainain e Rodrigo Lanna da Silveira — Manual de Avaliação de Riscos na Agropecuária (Escola Nacional de Seguros): guia metodológico para identificar e medir riscos na produção agropecuária ([link](https://www.researchgate.net/publication/320826805_Manual_de_avaliacao_de_riscos_na_agropecuaria_-_um_guia_metodologico))
- `2017-vedovato-deve-haver.pdf` (sem PDF)
  - Luís Renato Vedovato — Deve Haver: romance sobre um grupo que tenta ser, em sociedade, o que é por dentro, num mundo em que surgem oráculos ([link](https://www.amazon.com/Deve-Haver-Portuguese-Renato-Vedovato/dp/1521579792))
- `2018-bim-maquinas-eletricas-acionamento.pdf` (sem PDF)
  - Edson Bim — Máquinas Elétricas e Acionamento (4ª ed.): conversão de energia, máquinas CC, de indução e síncronas em regime permanente, e controle vetorial das máquinas de indução ([link](https://www.fee.unicamp.br/livros/maquinas-eletricas-e-acionamento/))
- `2019-buainain-agricultural-development-brazil.pdf` (sem PDF)
  - Antônio Márcio Buainain e Rodrigo Lanna da Silveira (organizadores, com Zander Navarro) — Agricultural Development in Brazil (Routledge): a ascensão do país como potência agroalimentar global ([link](https://www.routledge.com/Agricultural-Development-in-Brazil-The-Rise-of-a-Global-Agro-food-Power/Buainain-Lanna-Navarro/p/book/9781138492776))
- `2019-buainain-propriedade-intelectual-desenvolvimento.pdf` (sem PDF)
  - Antônio Márcio Buainain (com Roney Fraga Souza) — Propriedade Intelectual e Desenvolvimento no Brasil: relação entre propriedade intelectual, inovação e desenvolvimento no país ([link](https://www.eco.unicamp.br/images/publicacoes/Livros/docentes/antonio-buainain/Propriedade-Intelectual-e-Desenvolvimento-no-Brasil.pdf))
- `2019-geromel-analise-linear-sistemas-dinamicos.pdf` (sem PDF)
  - José Cláudio Geromel (com Alvaro Palhares) — Análise Linear de Sistemas Dinâmicos (Blucher, 3ª ed.): modelagem de sistemas contínuos e discretos com transformadas de Laplace e Z, exercícios resolvidos e ensaios de laboratório ([link](https://www.fee.unicamp.br/livros/analise-linear-de-sistemas-dinamicos-teoria-ensaios-praticos-e-exercicios/))
- `2019-geromel-controle-linear-sistemas-dinamicos.pdf` (sem PDF)
  - José Cláudio Geromel (com Rubens Korogui) — Controle Linear de Sistemas Dinâmicos (Blucher, 2ª ed.): síntese de sistemas de controle, com cerca de 70 exemplos resolvidos; continuação do Análise Linear ([link](https://www.fee.unicamp.br/livros/controle-linear-de-sistemas-dinamicos/))
- `2019-iano-brazilian-technology-symposium.pdf` (sem PDF)
  - Yuzo Iano (organizador, com outros) — Proceedings of the Brazilian Technology Symposium (Springer): série de anais do congresso BTSym, com volumes a partir da 3ª edição ([link da 3ª edição](https://link.springer.com/book/10.1007/978-3-319-93112-8))
- `2020-ramos-nova-lei-migracao.pdf` (sem PDF)
  - Luís Renato Vedovato (coordenador, com André de Carvalho Ramos e Rosana Baeninger) — Nova Lei de Migração: os três primeiros anos (NEPO/Unicamp): balanço da lei, com capítulo dele sobre como os tribunais a interpretam ([link](https://www.nepo.unicamp.br/publicacoes/livros/leimig/lei_mig.pdf))
- `2020-vedovato-van-gogh-esquecido.pdf` (sem PDF)
  - Luís Renato Vedovato — O Van Gogh Esquecido: romance (e-book) sobre a busca de uma obra perdida de Van Gogh, do Brasil à França ([link](https://www.minhasaojose.com.br/luis-renato-vedovato-ele-deixou-sao-jose-ha-30-anos-e-se-tornou-advogado-e-professor))
- `2021-oliveira-estudo-sobre-barragens.pdf` (sem PDF)
  - Yuzo Iano (com Gabriel Gomes de Oliveira) — Estudo sobre Barragens (Novas Edições Acadêmicas): as barragens planejadas em Pedreira e Amparo (SP) para ampliar a oferta de água na região de Campinas, com pontos positivos, negativos e impactos ambientais ([link](https://www.amazon.com.br/Estudo-sobre-barragens-Gabriel-Oliveira/dp/620346564X))
- `2023-buainain-propriedade-intelectual-royalties.pdf` (sem PDF)
  - Antônio Márcio Buainain (com Adriana Vieira e Roney Fraga Souza) — Propriedade Intelectual, Royalties e Inovação na Agricultura (Ideia D): controvérsias sobre o papel da propriedade intelectual no campo e sobre como se define o valor dos royalties ([link](https://www.eco.unicamp.br/images/publicacoes/Livros/geral/propriedade-intelectual-royalties-e-inovacao-na-agricultura-controversias-sobre-o-papel-da-pi-na-agricultura.pdf))
- `2023-geromel-differential-linear-matrix-inequalities.pdf` (sem PDF)
  - José Cláudio Geromel — Differential Linear Matrix Inequalities (Springer): filtragem e controle de sistemas com dados amostrados usando desigualdades matriciais lineares diferenciais (DLMIs) ([link](https://doi.org/10.1007/978-3-031-29754-0))
- `2024-deckmann-qualidade-energia-eletrica.pdf` (sem PDF)
  - José Antenor Pomilio (com Sigmar Deckmann) — Qualidade da Energia Elétrica (Blucher): causas e efeitos dos distúrbios na rede, por que as normas existem e como medir tudo por processamento digital ([link](https://www.fee.unicamp.br/livros/qualidade-da-energia-eletrica-conceituacao-e-processamento-digital/))
- `2026-rojas-power-electronics-solar-wind.pdf` (sem PDF)
  - Edson Bim (com Felix Rojas Lobos e Javier Pereda Torres) — Power Electronics for Solar and Wind Energy Conversion Systems (Elsevier): conversores e controle para geração eólica e solar, com exercícios resolvidos e simulações ([link](https://shop.elsevier.com/books/power-electronics-for-solar-and-wind-energy-conversion-systems/lobos/978-0-12-816870-7))

## Ficção Científica

- `1965-herbert-dune.pdf` (sem PDF)
  - Duna (Crônicas de Duna, livro 1): a família Atreides assume Arrakis, planeta deserto e única fonte da especiaria, e o jovem Paul se vê no centro de uma disputa de política, religião e ecologia
- `1969-herbert-dune-messiah.pdf` (sem PDF)
  - Messias de Duna (Crônicas de Duna, livro 2): doze anos depois, Paul é imperador e enfrenta uma conspiração e as consequências da guerra santa feita em seu nome
- `1976-herbert-children-of-dune.pdf` (sem PDF)
  - Filhos de Duna (Crônicas de Duna, livro 3): os gêmeos Leto e Ghanima, herdeiros de Paul, no meio da disputa pelo império e da transformação ecológica de Arrakis
- `1981-herbert-god-emperor-of-dune.pdf` (sem PDF)
  - Imperador Deus de Duna (Crônicas de Duna, livro 4): milênios depois, Leto II governa como tirano quase imortal para garantir a sobrevivência da humanidade
- `1984-herbert-heretics-of-dune.pdf` (sem PDF)
  - Hereges de Duna (Crônicas de Duna, livro 5): 1.500 anos após Leto II, os povos da Dispersão retornam e ameaçam o equilíbrio entre a Bene Gesserit e as outras facções
- `1985-herbert-chapterhouse-dune.pdf` (sem PDF)
  - Herdeiras de Duna (Crônicas de Duna, livro 6): a Bene Gesserit luta para sobreviver às Honoradas Matres; último livro escrito por Frank Herbert
