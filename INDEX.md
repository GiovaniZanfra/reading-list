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

## Agentes de IA

- [2026-zhao-autopilot-visual-agent-harness.pdf](2026-zhao-autopilot-visual-agent-harness.pdf)
  - AutoPILOT: harness visual para jogos em tempo real em que cada chamada ao modelo pode enviar uma ação, iniciar um macro ou escrever um controlador em Python que segue jogando sozinho; 68,6% de sucesso contra 38,3% do VISTA no AFK-Bench, benchmark de 120 jogos de navegador criado pelos autores (arXiv 2611.28202)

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
