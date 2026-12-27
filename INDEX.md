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
- [2023-facure-causal-inference-python.pdf](2023-facure-causal-inference-python.pdf)
  - Livro (O'Reilly): inferência causal aplicada à indústria de tech em Python — resultados potenciais, grafos causais, propensity score, diff-in-diff, controle sintético e efeitos heterogêneos (CATE) para personalização
- [2026-elfattah-causal-inference-bayesian-networks.pdf](2026-elfattah-causal-inference-bayesian-networks.pdf)
  - Livro (Packt, Early Access, com Reza Bagheri): inferência causal com redes bayesianas em R e Python — probabilidade e Bayes, redes bayesianas e modelos causais estruturais (SCMs); versão parcial, só os capítulos 1-4

## Estatística

- [2026-bruce-ai-assisted-statistics-data-scientists.pdf](2026-bruce-ai-assisted-statistics-data-scientists.pdf)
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
- [2012-schkufza-stochastic-superoptimization.pdf](2012-schkufza-stochastic-superoptimization.pdf)
  - Superotimização estocástica: usa MCMC para buscar programas curtos sem laços, com correção e desempenho juntos na função de custo (tema: reduzir programas)
- `2013-boyar-logic-minimization-cryptology.pdf` (sem PDF)
  - Logic Minimization Techniques (com Matthews e Peralta): reduz portas de circuitos em duas etapas, a não linear e a linear; na linear, NP-difícil, explora o cancelamento de termos, com teste na S-box do AES (tema: reduzir programas) ([link](https://csrc.nist.gov/pubs/journal/2013/04/logic-minimization-techniques-with-applications-to/final))
- [2019-jain-checkmate-tensor-rematerialization.pdf](2019-jain-checkmate-tensor-rematerialization.pdf)
  - Checkmate: decide por MILP quais valores descartar e recomputar para caber na memória ao treinar redes neurais; permite entradas até 5,1× maiores (tema: registradores)
- `2020-xiang-optimizing-linear-layers.pdf` (sem PDF)
  - Optimizing Implementations of Linear Layers: heurística que reduz o número de XORs de matrizes binárias usadas em criptografia simétrica, na métrica s-XOR (tema: reduzir programas) ([link](https://eprint.iacr.org/2020/903))
- [2022-kauers-flip-graphs-matrix-multiplication.pdf](2022-kauers-flip-graphs-matrix-multiplication.pdf)
  - Flip graph original: acha esquemas de multiplicação de matrizes por passeio aleatório num grafo em que cada "flip" troca um esquema por outro do mesmo tamanho e cada redução tira uma multiplicação (ler antes do Adaptive Flip Graph)
- [2023-arai-adaptive-flip-graph.pdf](2023-arai-adaptive-flip-graph.pdf)
  - Adaptive Flip Graph: acrescenta a "plus transition", que piora a solução de propósito para escapar de platôs, e restringe a busca aos poucos; baixa 4×5 por 5×5 de 76 para 73 multiplicações, em característica 2 (ler primeiro)
- [2025-perminov-parallel-additive-complexity-reduction.pdf](2025-perminov-parallel-additive-complexity-reduction.pdf)
  - Busca aleatória paralela de subexpressões comuns para reduzir somas na multiplicação rápida de matrizes, com pontuação heurística rápida no lugar da avaliação exata; supera o Greedy-Potential em 102 de 149 esquemas (tema: reduzir programas)

## Produto e Organização de Engenharia

- [2008-cagan-inspired.pdf](2008-cagan-inspired.pdf)
  - Inspired (1ª ed.): como criar produtos que os clientes amam — papéis do PM frente a design, engenharia e marketing, discovery de produto, personas e processo de gestão de produto
- [2011-ries-lean-startup.pdf](2011-ries-lean-startup.pdf)
  - The Lean Startup: ciclo construir-medir-aprender, MVP, contabilidade de inovação e a decisão de pivotar ou perseverar para criar produtos sob incerteza (indicado no summit da ABI)
- [2018-forsgren-accelerate.pdf](2018-forsgren-accelerate.pdf)
  - Accelerate (com Jez Humble e Gene Kim): pesquisa do State of DevOps que liga práticas técnicas e de gestão às métricas de entrega (lead time, frequência de deploy, MTTR, taxa de falha) e ao desempenho da empresa
- [2021-khononov-learning-domain-driven-design.pdf](2021-khononov-learning-domain-driven-design.pdf)
  - Livro (O'Reilly): DDD na prática — subdomínios, linguagem ubíqua e bounded contexts para alinhar o design do software ao negócio, padrões de lógica de negócio (até event sourcing) e uso em projetos reais (indicado no summit da ABI)
- [2025-hoskins-product-minded-engineer.pdf](2025-hoskins-product-minded-engineer.pdf)
  - Livro (O'Reilly): como engenheiros podem pensar como PMs — personas e cenários, guiar o usuário pelo produto, acompanhar o uso real, simulação e arquitetura orientada a produto (indicado no summit da ABI)
- [2025-osmani-beyond-vibe-coding.pdf](2025-osmani-beyond-vibe-coding.pdf)
  - Livro (O'Reilly): programar com IA além do "vibe coding" — onde ele funciona bem, fluxos práticos com assistentes e agentes, e segurança, confiabilidade e ética do código gerado (indicado no summit da ABI)
- [2025-skelton-team-topologies.pdf](2025-skelton-team-topologies.pdf)
  - Team Topologies (2ª ed., com Manuel Pais): Lei de Conway, carga cognitiva, os quatro tipos de time (stream-aligned, enabling, complicated-subsystem, platform) e os três modos de interação para otimizar o fluxo

## Engenharia de IA

- [2024-huyen-ai-engineering.pdf](2024-huyen-ai-engineering.pdf)
  - AI Engineering (O'Reilly): como construir aplicações sobre modelos de fundação — avaliação, prompt engineering, RAG e agentes, fine-tuning, engenharia de dados, otimização de inferência e arquitetura com feedback de usuários
- [2026-ghashami-ai-engineering-interviews.pdf](2026-ghashami-ai-engineering-interviews.pdf)
  - Livro (O'Reilly, com Ali Torkamani): mais de 350 perguntas e respostas de entrevista de engenharia de IA, explicando os fundamentos de ML e LLMs por trás de cada uma

## Engenharia de Software

- [2020-anaya-clean-code-python.pdf](2020-anaya-clean-code-python.pdf)
  - Clean Code in Python (Packt, 2ª ed.): código pythônico, SOLID, decorators, descriptors, geradores e async, testes unitários, refatoração e design patterns
- [2023-beck-tidy-first.pdf](2023-beck-tidy-first.pdf)
  - Tidy First?: pequenas arrumações no código antes de mudar comportamento, quando fazê-las (antes, depois ou nunca) e a teoria econômica por trás — acoplamento, coesão e opcionalidade
- [2024-taulli-ai-assisted-programming.pdf](2024-taulli-ai-assisted-programming.pdf)
  - Livro (O'Reilly): programação assistida por IA — prompt engineering, GitHub Copilot, ChatGPT e outras ferramentas, aplicadas a planejamento, requisitos, código, debug, testes e deploy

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
