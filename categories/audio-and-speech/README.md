# 🎙️ Audio & Speech

> Models supporting audio input/output, speech understanding, and voice-enabled workflows.

- **Typical Use Cases:** Voice assistants, audio transcription/analysis, and multimodal speech tasks.
- **Models in this category:** **10**
- **Last Synced:** `2026-12-26 04:47 UTC`
- **Back to:** [Main Directory](../../README.md)

---

| Model | Description | Use Case | Sizes | Capabilities | Pulls | Quick Run |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| [**gemma4**](https://ollama.com/library/gemma4) | Gemma 4 models are designed to deliver frontier-level performance at each size. They are well-suited for reasoning, agentic workflows, co... | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `e2b`, `e4b`, `12b`, `26b`, `31b` | `vision`, `tools`, `thinking`, `audio` | 32.3M | `ollama run gemma4` |
| [**nemotron3**](https://ollama.com/library/nemotron3) | NVIDIA Nemotron 3 Nano Omni is a multimodal large language model that unifies video, audio, image, and text understanding to support ente... | Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A; Audio & speech processing | `33b` | `vision`, `tools`, `thinking`, `audio` | 818.9K | `ollama run nemotron3` |
| [**embeddinggemma-2**](https://ollama.com/library/embeddinggemma-2) | EmbeddingGemma 2 is a multimodal embedding model from Google built on the Gemma 4 architecture. | Semantic search & RAG embeddings; Image understanding, OCR & visual Q&A; Audio & speech processing | `270m`, `440m`, `570m`, `740m` | `vision`, `embedding`, `audio` | 394.1K | `ollama run embeddinggemma-2` |
| [**phonon**](https://ollama.com/library/phonon) | Phonon is Gradium's text-to-speech family. It turns written text into spoken audio as it generates, making it useful for reading assistan... | Audio & speech processing | — | — | 228.6K | `ollama run phonon` |
| [**nemotron-3.5-bolt**](https://ollama.com/library/nemotron-3.5-bolt) | Nemotron 3.5 Bolt is NVIDIA’s compact vision-language model for local coding, reasoning, and tool use. | Code generation, debugging & refactoring; Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A | `e2b`, `e4b` | `vision`, `tools`, `thinking`, `audio` | 183.9K | `ollama run nemotron-3.5-bolt` |
| [**d1-omni**](https://ollama.com/library/d1-omni) | d1-omni is a multimodal 600M decision model from Liquid AI | Guardrails, fact-checking & content moderation; Image understanding, OCR & visual Q&A; Audio & speech processing | `600m`, `2b` | `vision`, `decision`, `audio` | 143.5K | `ollama run d1-omni` |
| [**lfm3-omni**](https://ollama.com/library/lfm3-omni) | a single end-to-end model that understands text, images, video and audio, and answers in text and speech | Image understanding, OCR & visual Q&A; Audio & speech processing; Function calling & AI agents | `2b` | `vision`, `tools`, `audio` | 140.8K | `ollama run lfm3-omni` |
| [**medgemma2**](https://ollama.com/library/medgemma2) | Google's most advanced open model for health AI, built for real-world clinical workflows. | Step-by-step reasoning & complex problem solving; Image understanding, OCR & visual Q&A; Audio & speech processing | `e4b`, `26b` | `vision`, `tools`, `thinking`, `audio` | 102.5K | `ollama run medgemma2` |
| [**lfm3-audio**](https://ollama.com/library/lfm3-audio) | LFM3-Audio-2B is a compact, fully featured audio model. | Image understanding, OCR & visual Q&A; Audio & speech processing; Function calling & AI agents | `2b` | `vision`, `tools`, `audio` | 101.2K | `ollama run lfm3-audio` |
| [**embeddinggemma-biomed**](https://ollama.com/library/embeddinggemma-biomed) | Google DeepMind’s open embedding model for medical text and images, built on EmbeddingGemma 2 and designed to run on hardware you control. | Semantic search & RAG embeddings; Image understanding, OCR & visual Q&A; Audio & speech processing | `740m` | `vision`, `embedding`, `audio` | 21.3K | `ollama run embeddinggemma-biomed` |
