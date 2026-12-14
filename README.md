# MARL-MDS

**Multi-Agent Reinforcement Learning for Multi-Document News Summarization**

## Project Objective

Develop a multi-agent framework for generating concise, coherent and evidence-grounded summaries from multiple related news articles.

## Proposed Architecture

1. **Hamilton Packing Agent:** Selects salient sentences and reduces unnecessary input.
2. **Cross-Document Aggregation Agent:** Integrates evidence and identifies relationships or contradictions across articles.
3. **Faithful Generator Agent:** Generates the final summary using a pretrained Transformer.

## Learning Framework

- Supervised Fine-Tuning (SFT)
- Reinforcement Learning (RL)
- Multi-objective reward optimization

## Technology Stack

- Python
- PyTorch
- Hugging Face Transformers
- Sentence Transformers
- Google Colab
- VS Code

## Project Status

- [x] Initial project structure
- [ ] Dataset acquisition and verification
- [ ] Data preprocessing
- [ ] Agent implementation
- [ ] Supervised fine-tuning
- [ ] Reinforcement learning
- [ ] Baseline comparisons
- [ ] Evaluation and ablation studies