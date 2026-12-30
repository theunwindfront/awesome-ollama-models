# Awesome Ollama Models 🦙

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![Auto-Update Ollama Models](https://github.com/theunwindfront/awesome-ollama-models/actions/workflows/update-models.yml/badge.svg)](https://github.com/theunwindfront/awesome-ollama-models/actions/workflows/update-models.yml)
[![GitHub Stars](https://img.shields.io/github/stars/theunwindfront/awesome-ollama-models?style=flat&logo=github)](https://github.com/theunwindfront/awesome-ollama-models/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/theunwindfront/awesome-ollama-models?style=flat&logo=github)](https://github.com/theunwindfront/awesome-ollama-models/network/members)
[![Last Commit](https://img.shields.io/github/last-commit/theunwindfront/awesome-ollama-models?style=flat)](https://github.com/theunwindfront/awesome-ollama-models/commits/main)
[![Views](https://komarev.com/ghpvc/?username=theunwindfront-awesome-ollama-models&label=Views&color=0e75b6&style=flat)](https://github.com/theunwindfront/awesome-ollama-models)
[![GitHub Issues](https://img.shields.io/github/issues/theunwindfront/awesome-ollama-models?style=flat)](https://github.com/theunwindfront/awesome-ollama-models/issues)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/theunwindfront/awesome-ollama-models/pulls)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **A curated, auto-updated directory of all [Ollama](https://ollama.com/library) LLM models organized by category and real-world use case — synced daily from `ollama.com`.**

Finding the right local LLM shouldn't require scrolling through hundreds of model pages. This repository automatically scrapes the official Ollama Model Library every day, classifies every model into **category-wise folders**, and documents its **use cases, parameter sizes, capabilities, pull counts, and quick-run commands**.

---

## Quick Start

1. [Install Ollama](https://ollama.com/download) on macOS, Linux, or Windows.
2. Pick a category below that matches your use case.
3. Run any model locally with one command:

```bash
ollama run llama3.1
```

---

## Categories (Folder-Wise)

<!-- AUTO-GENERATED:CATEGORIES:START -->
_Last synced: `2026-12-30 05:09 UTC` — **286** total models indexed across **10** categories._

| Category | Models | Best For |
| :--- | ---: | :--- |
| [💬 General Chat & Instruction](categories/general-chat/README.md) | 139 | Chatbots, content drafting, summarization, translation, and general assistant workflows. |
| [💻 Coding & Software Development](categories/coding-and-dev/README.md) | 74 | IDE autocomplete, bug fixing, unit test generation, code review, and script writing. |
| [🧠 Reasoning & Thinking](categories/reasoning-and-thinking/README.md) | 95 | Complex analysis, planning, logic puzzles, architecture decisions, and step-by-step verification. |
| [👁️ Vision & Multimodal](categories/vision-and-multimodal/README.md) | 73 | OCR, image captioning, UI/diagram analysis, document parsing, and visual Q&A. |
| [🛠️ Tool Calling & AI Agents](categories/tool-calling-and-agents/README.md) | 124 | Autonomous agents, API orchestration, JSON extraction, MCP servers, and workflow automation. |
| [🔎 Embeddings & RAG](categories/embeddings-and-rag/README.md) | 15 | Vector databases, semantic search, document retrieval, similarity matching, and RAG pipelines. |
| [🎙️ Audio & Speech](categories/audio-and-speech/README.md) | 10 | Voice assistants, audio transcription/analysis, and multimodal speech tasks. |
| [⚡ Lightweight & Edge (<= 4B)](categories/lightweight-and-edge/README.md) | 94 | Offline mobile/laptop inference, fast local autocomplete, CI checks, and low-latency routing. |
| [📐 Math & Science](categories/math-and-science/README.md) | 18 | Symbolic math, homework/research assistance, data analysis, and scientific Q&A. |
| [🛡️ Safety, Guardrails & Moderation](categories/safety-and-moderation/README.md) | 23 | Input/output guardrails, toxicity detection, compliance filtering, and routing decisions. |
<!-- AUTO-GENERATED:CATEGORIES:END -->

---

## Top 20 Most Popular Models

<!-- AUTO-GENERATED:TOP_MODELS:START -->
| Model | Description | Use Case | Sizes | Capabilities | Pulls | Quick Run |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| [**llama3.1**](https://ollama.com/library/llama3.1) | Llama 3.1 is a new state-of-the-art model from Meta available in 8B, 70B and 405B parameter sizes. | Function calling & AI agents | `8b`, `70b`, `405b` | `tools` | 122.3M | `ollama run llama3.1` |
| [**nomic-embed-text**](https://ollama.com/library/nomic-embed-text) | A high-performing open embedding model with a large token context window. | Semantic search & RAG embeddings | — | `embedding` | 102.2M | `ollama run nomic-embed-text` |
| [**deepseek-r1**](https://ollama.com/library/deepseek-r1) | DeepSeek-R1 is a family of open reasoning models with performance approaching that of leading models, such as O3 and Gemini 2.5 Pro. | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `1.5b`, `7b`, `8b`, `14b`, `32b`, `70b` (+1) | `tools`, `thinking` | 96.4M | `ollama run deepseek-r1` |
| [**llama3.2**](https://ollama.com/library/llama3.2) | Meta's Llama 3.2 goes small with 1B and 3B models. | Function calling & AI agents; Fast local / edge inference | `1b`, `3b` | `tools` | 90.7M | `ollama run llama3.2` |
| [**qwen2.5**](https://ollama.com/library/qwen2.5) | Qwen2.5 models are pretrained on Alibaba's latest large-scale dataset, encompassing up to 18 trillion tokens. The model supports up to 12... | Function calling & AI agents; Fast local / edge inference | `0.5b`, `1.5b`, `3b`, `7b`, `14b`, `32b` (+1) | `tools` | 54.2M | `ollama run qwen2.5` |
| [**qwen3**](https://ollama.com/library/qwen3) | Qwen3 is the latest generation of large language models in Qwen series, offering a comprehensive suite of dense and mixture-of-experts (M... | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `0.6b`, `1.7b`, `4b`, `8b`, `14b`, `30b` (+2) | `tools`, `thinking` | 49.9M | `ollama run qwen3` |
| [**gemma3**](https://ollama.com/library/gemma3) | The current, most capable model that runs on a single GPU. | Image understanding, OCR & visual Q&A; Fast local / edge inference | `270m`, `1b`, `4b`, `12b`, `27b` | `vision` | 43.1M | `ollama run gemma3` |
| [**gemma2**](https://ollama.com/library/gemma2) | Google Gemma 2 is a high-performing and efficient model available in three sizes: 2B, 9B, and 27B. | Fast local / edge inference | `2b`, `9b`, `27b` | — | 38.4M | `ollama run gemma2` |
| [**mistral**](https://ollama.com/library/mistral) | The 7B model released by Mistral AI, updated to version 0.3. | Function calling & AI agents | `7b` | `tools` | 34.6M | `ollama run mistral` |
| [**gemma4**](https://ollama.com/library/gemma4) | Gemma 4 models are designed to deliver frontier-level performance at each size. They are well-suited for reasoning, agentic workflows, co... | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `e2b`, `e4b`, `12b`, `26b`, `31b` | `vision`, `tools`, `thinking`, `audio` | 32.7M | `ollama run gemma4` |
| [**qwen3.5**](https://ollama.com/library/qwen3.5) | Qwen 3.5 is a family of open-source multimodal models that delivers exceptional utility and performance. | Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A; Function calling & AI agents | `0.8b`, `2b`, `4b`, `9b`, `27b`, `35b` (+1) | `vision`, `tools`, `thinking` | 32.5M | `ollama run qwen3.5` |
| [**llama3**](https://ollama.com/library/llama3) | Meta Llama 3: The most capable openly available LLM to date | General chat, Q&A & text generation | `8b`, `70b` | — | 26.3M | `ollama run llama3` |
| [**qwen2.5-coder**](https://ollama.com/library/qwen2.5-coder) | The latest series of Code-Specific Qwen models, with significant improvements in code generation, code reasoning, and code fixing. | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Function calling & AI agents | `0.5b`, `1.5b`, `3b`, `7b`, `14b`, `32b` | `tools` | 25.9M | `ollama run qwen2.5-coder` |
| [**mxbai-embed-large**](https://ollama.com/library/mxbai-embed-large) | State-of-the-art large embedding model from mixedbread.ai | Semantic search & RAG embeddings | `335m` | `embedding` | 18.6M | `ollama run mxbai-embed-large` |
| [**phi3**](https://ollama.com/library/phi3) | Phi-3 is a family of lightweight 3B (Mini) and 14B (Medium) state-of-the-art open models by Microsoft. | Fast local / edge inference | `3.8b`, `14b` | — | 18.5M | `ollama run phi3` |
| [**gpt-oss**](https://ollama.com/library/gpt-oss) | OpenAI’s open-weight models designed for powerful reasoning, agentic tasks, and versatile developer use cases. | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `20b`, `120b` | `tools`, `thinking` | 17.2M | `ollama run gpt-oss` |
| [**llava**](https://ollama.com/library/llava) | 🌋 LLaVA is a novel end-to-end trained large multimodal model that combines a vision encoder and Vicuna for general-purpose visual and lan... | Image understanding, OCR & visual Q&A | `7b`, `13b`, `34b` | `vision` | 15.7M | `ollama run llava` |
| [**qwen3-coder**](https://ollama.com/library/qwen3-coder) | Alibaba's performant long context models for agentic and coding tasks. | Code generation, debugging & refactoring; Function calling & AI agents | `30b`, `480b` | `tools` | 12.6M | `ollama run qwen3-coder` |
| [**bge-m3**](https://ollama.com/library/bge-m3) | BGE-M3 is a new model from BAAI distinguished for its versatility in Multi-Functionality, Multi-Linguality, and Multi-Granularity. | Semantic search & RAG embeddings | `567m` | `embedding` | 10.1M | `ollama run bge-m3` |
| [**qwen3.8**](https://ollama.com/library/qwen3.8) | Qwen3.8 delivers substantial gains across coding, professional work, research, and long-horizon agentic tasks. | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `27b` | `vision`, `tools`, `thinking` | 9.9M | `ollama run qwen3.8` |
<!-- AUTO-GENERATED:TOP_MODELS:END -->

---

## Recently Updated Models

<!-- AUTO-GENERATED:RECENT_MODELS:START -->
| Model | Description | Use Case | Sizes | Capabilities | Pulls | Quick Run |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| [**gemma3**](https://ollama.com/library/gemma3) | The current, most capable model that runs on a single GPU. | Image understanding, OCR & visual Q&A; Fast local / edge inference | `270m`, `1b`, `4b`, `12b`, `27b` | `vision` | 43.1M | `ollama run gemma3` |
| [**gemma4**](https://ollama.com/library/gemma4) | Gemma 4 models are designed to deliver frontier-level performance at each size. They are well-suited for reasoning, agentic workflows, co... | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `e2b`, `e4b`, `12b`, `26b`, `31b` | `vision`, `tools`, `thinking`, `audio` | 32.7M | `ollama run gemma4` |
| [**qwen3.5**](https://ollama.com/library/qwen3.5) | Qwen 3.5 is a family of open-source multimodal models that delivers exceptional utility and performance. | Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A; Function calling & AI agents | `0.8b`, `2b`, `4b`, `9b`, `27b`, `35b` (+1) | `vision`, `tools`, `thinking` | 32.5M | `ollama run qwen3.5` |
| [**gpt-oss**](https://ollama.com/library/gpt-oss) | OpenAI’s open-weight models designed for powerful reasoning, agentic tasks, and versatile developer use cases. | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `20b`, `120b` | `tools`, `thinking` | 17.2M | `ollama run gpt-oss` |
| [**qwen3.8**](https://ollama.com/library/qwen3.8) | Qwen3.8 delivers substantial gains across coding, professional work, research, and long-horizon agentic tasks. | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `27b` | `vision`, `tools`, `thinking` | 9.9M | `ollama run qwen3.8` |
| [**glm-ocr**](https://ollama.com/library/glm-ocr) | GLM-OCR is a multimodal OCR model for complex document understanding, built on the GLM-V encoder–decoder architecture. | Image understanding, OCR & visual Q&A; Function calling & AI agents | — | `vision`, `tools` | 9.8M | `ollama run glm-ocr` |
| [**qwen3.6**](https://ollama.com/library/qwen3.6) | Qwen3.6 delivers substantial upgrades in agentic coding and thinking preservation than previous Qwen models. | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `27b`, `35b` | `vision`, `tools`, `thinking` | 8.7M | `ollama run qwen3.6` |
| [**qwen3-vl**](https://ollama.com/library/qwen3-vl) | The most powerful vision-language model in the Qwen model family to date. | Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A; Function calling & AI agents | `2b`, `4b`, `8b`, `30b`, `32b`, `235b` | `vision`, `tools`, `thinking` | 8.7M | `ollama run qwen3-vl` |
| [**translategemma**](https://ollama.com/library/translategemma) | A new collection of open translation models built on Gemma 3, helping people communicate across 55 languages. | Image understanding, OCR & visual Q&A; Fast local / edge inference | `4b`, `12b`, `27b` | `vision` | 3.2M | `ollama run translategemma` |
| [**nemotron-3-super**](https://ollama.com/library/nemotron-3-super) | NVIDIA Nemotron 3 Super is a 120B open MoE model activating just 12B parameters to deliver maximum compute efficiency and accuracy for co... | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `120b` | `tools`, `thinking` | 3.1M | `ollama run nemotron-3-super` |
| [**gemma3n**](https://ollama.com/library/gemma3n) | Gemma 3n models are designed for efficient execution on everyday devices such as laptops, tablets or phones. | Image understanding, OCR & visual Q&A | `e2b`, `e4b` | `vision` | 2.8M | `ollama run gemma3n` |
| [**qwen4**](https://ollama.com/library/qwen4) | Qwen 4 is Alibaba's newest open model, is fast and efficient, built for long, multi-step work like coding, agents and everyday knowledge... | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | — | `vision`, `tools`, `thinking` | 2.5M | `ollama run qwen4` |
| [**glm-4.7-flash**](https://ollama.com/library/glm-4.7-flash) | As the strongest model in the 30B class, GLM-4.7-Flash offers a new option for lightweight deployment that balances performance and effic... | Step-by-step reasoning & complex problem solving; Function calling & AI agents | — | `tools`, `thinking` | 2.4M | `ollama run glm-4.7-flash` |
| [**qwen3-coder-next**](https://ollama.com/library/qwen3-coder-next) | Qwen3-Coder-Next is a coding-focused language model from Alibaba's Qwen team, optimized for agentic coding workflows and local development. | Code generation, debugging & refactoring; Function calling & AI agents | — | `tools` | 2.4M | `ollama run qwen3-coder-next` |
| [**lfm2.5-thinking**](https://ollama.com/library/lfm2.5-thinking) | LFM2.5 is a new family of hybrid models designed for on-device deployment. | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `1.2b` | `tools`, `thinking` | 1.4M | `ollama run lfm2.5-thinking` |
| [**lfm2**](https://ollama.com/library/lfm2) | LFM2 is a family of hybrid models designed for on-device deployment. LFM2-24B-A2B is the largest model in the family, scaling the archite... | Function calling & AI agents | `24b` | `tools` | 1.2M | `ollama run lfm2` |
| [**nemotron-3-nano**](https://ollama.com/library/nemotron-3-nano) | Nemotron-3-Nano is a new Standard for Efficient, Open, and Intelligent Agentic Models, now updated with a 4B parameter count model. | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `4b`, `30b` | `tools`, `thinking` | 1.2M | `ollama run nemotron-3-nano` |
| [**nemotron-3.5-lightning**](https://ollama.com/library/nemotron-3.5-lightning) | NVIDIA Nemotron 3.5 Lightning is an open 30B mixture-of-experts (MoE) model with 3B active parameters built for always-on agents. | Step-by-step reasoning & complex problem solving; Function calling & AI agents | `30b` | `tools`, `thinking` | 1.1M | `ollama run nemotron-3.5-lightning` |
| [**ornith**](https://ollama.com/library/ornith) | A self-improving family of open-source models for agentic coding | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Function calling & AI agents | `9b`, `35b` | `tools`, `thinking` | 958.8K | `ollama run ornith` |
| [**nemotron3**](https://ollama.com/library/nemotron3) | NVIDIA Nemotron 3 Nano Omni is a multimodal large language model that unifies video, audio, image, and text understanding to support ente... | Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A; Audio & speech processing | `33b` | `vision`, `tools`, `thinking`, `audio` | 826.3K | `ollama run nemotron3` |
<!-- AUTO-GENERATED:RECENT_MODELS:END -->

---

## License

This project is licensed under the [MIT License](LICENSE). Model weights and individual model licenses belong to their respective creators on [ollama.com](https://ollama.com/library).

---

<p align="center"><b>If this helped you, consider giving it a ⭐</b></p>
