# reading-list

Minha lista de leitura: papers, livros, ensaios e posts que estou lendo, já li ou quero ler.

## Como funciona

- A fonte de verdade é [`reading-list.yaml`](reading-list.yaml): um bloco por item.
- [`build.py`](build.py) valida o arquivo e regenera as tabelas abaixo.
- A cada push na `main`, um [GitHub Action](.github/workflows/build.yml) roda o `build.py` e commita o README atualizado. Então dá para adicionar um item editando o YAML direto no GitHub, até pelo celular.

### Adicionar um item

Cole no fim de `reading-list.yaml`:

```yaml
- title: Attention Is All You Need
  authors: Vaswani et al.
  year: 2017
  type: paper            # paper | book | article | essay | post | course | video | talk
  url: https://arxiv.org/abs/1706.03762
  topics: [transformers, nlp]
  status: to-read        # to-read | reading | done | dropped
  added: 2026-12-15
  notes: Uma frase sobre do que se trata.
```

Ao terminar, mude `status` para `done` e acrescente `finished: AAAA-MM-DD` e `rating: 1-5`. Se o arquivo tiver algum erro (status inválido, campo com a grafia errada, título repetido), o Action falha e diz qual item corrigir.

Para gerar o README localmente:

```bash
pip install pyyaml
python build.py
```

<!-- BEGIN LIST: gerado por build.py a partir de reading-list.yaml, não edite à mão -->

**9 itens**: 0 lendo agora · 9 na fila · 0 lidos · 0 abandonados

## Na fila (9)

| Título | Autores | Ano | Tipo | Tópicos | Do que se trata |
|---|---|---|---|---|---|
| [Metalearners for estimating heterogeneous treatment effects using machine learning](https://doi.org/10.1073/pnas.1804597116) | Künzel et al. | 2019 | paper | `causal-inference` `uplift` | T-, S- e X-learner para estimar efeito de tratamento heterogêneo (CATE). |
| [Idiosyncrasies in Large Language Models](https://arxiv.org/abs/2502.12150) | Sun et al. | 2025 | paper | `llm` `attribution` | Um classificador identifica qual LLM escreveu um texto com 97% de acerto entre 5 famílias. |
| [Layer by Layer: Uncovering Hidden Representations in Language Models](https://arxiv.org/abs/2502.02013) | Skean et al. | 2025 | paper | `llm` `representations` | Camadas intermediárias costumam dar embeddings melhores que a última. |
| [Spotting LLMs With Binoculars: Zero-Shot Detection of Machine-Generated Text](https://arxiv.org/abs/2401.12070) | Hans et al. | 2024 | paper | `llm` `detection` | Detecta texto de máquina comparando a perplexidade de um modelo com a perplexidade cruzada entre dois modelos. |
| [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) | Hu et al. | 2021 | paper | `llm` `fine-tuning` | Fine-tuning treinando só matrizes de baixo posto somadas aos pesos congelados. |
| [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) | Rich Sutton | 2019 | ensaio | `ml` | Métodos gerais que escalam com computação vencem conhecimento embutido à mão. |
| [ELECTRA: Pre-training Text Encoders as Discriminators Rather Than Generators](https://arxiv.org/abs/2003.10555) | Clark et al. | 2020 | paper | `pretraining` `nlp` | Pré-treino por detecção de tokens substituídos (RTD) no lugar de mascaramento. |
| [Accurate predictions on small data with a tabular foundation model](https://www.nature.com/articles/s41586-024-08328-6) | Hollmann et al. | 2025 | paper | `tabular` `foundation-models` | TabPFN v2 (Nature). Um transformer pré-treinado em dados sintéticos que prevê tabelas pequenas sem treino. |
| [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | Vaswani et al. | 2017 | paper | `transformers` `nlp` | O paper que introduziu o Transformer e a self-attention multi-cabeça. |

<!-- END LIST -->
