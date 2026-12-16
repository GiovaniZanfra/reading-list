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

## Dados Tabulares

- [2025-hollmann-tabpfn-tabular-foundation-model.pdf](2025-hollmann-tabpfn-tabular-foundation-model.pdf)
  - TabPFN v2: modelo de fundação tabular pré-treinado em dados sintéticos; com até 10.000 amostras e 500 features, supera em 2,8 s um ensemble dos melhores baselines ajustado por 4 h (Nature 2025)

## Inferência Causal

- [2019-kunzel-metalearners-heterogeneous-treatment-effects.pdf](2019-kunzel-metalearners-heterogeneous-treatment-effects.pdf)
  - Meta-learners (S-, T- e X-learner) para estimar o efeito de tratamento heterogêneo (CATE) com qualquer regressor; o X-learner se adapta à estrutura do efeito (PNAS 2019)
- [2023-facure-causal-inference-python.pdf](2023-facure-causal-inference-python.pdf)
  - Livro (O'Reilly): inferência causal aplicada à indústria de tech em Python — resultados potenciais, grafos causais, propensity score, diff-in-diff, controle sintético e efeitos heterogêneos (CATE) para personalização
- [2026-elfattah-causal-inference-bayesian-networks.pdf](2026-elfattah-causal-inference-bayesian-networks.pdf)
  - Livro (Packt, Early Access, com Reza Bagheri): inferência causal com redes bayesianas em R e Python — probabilidade e Bayes, redes bayesianas e modelos causais estruturais (SCMs); versão parcial, só os capítulos 1-4
