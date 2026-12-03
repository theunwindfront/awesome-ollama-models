#!/usr/bin/env python3
"""
Scrape all models from https://ollama.com/library, classify them by category
and use case, and generate:
  - data/models.json
  - categories/<category>/README.md
  - Auto-updated tables in README.md

Uses only the Python 3 standard library so it runs anywhere with zero setup.
"""

from __future__ import annotations

import json
import re
import urllib.request
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

LIBRARY_URL = "https://ollama.com/library"
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
CATEGORIES_DIR = ROOT_DIR / "categories"
ROOT_README = ROOT_DIR / "README.md"

CATEGORIES: dict[str, dict[str, str]] = {
    "general-chat": {
        "title": "General Chat & Instruction",
        "emoji": "💬",
        "description": "Versatile conversational, Q&A, summarization, and instruction-following LLMs for everyday tasks.",
        "use_cases": "Chatbots, content drafting, summarization, translation, and general assistant workflows.",
    },
    "coding-and-dev": {
        "title": "Coding & Software Development",
        "emoji": "💻",
        "description": "Models specialized in code generation, completion (FIM), debugging, refactoring, and SQL/DevOps.",
        "use_cases": "IDE autocomplete, bug fixing, unit test generation, code review, and script writing.",
    },
    "reasoning-and-thinking": {
        "title": "Reasoning & Thinking",
        "emoji": "🧠",
        "description": "Chain-of-thought and deep-thinking models built for complex multi-step logic and problem solving.",
        "use_cases": "Complex analysis, planning, logic puzzles, architecture decisions, and step-by-step verification.",
    },
    "vision-and-multimodal": {
        "title": "Vision & Multimodal",
        "emoji": "👁️",
        "description": "Multimodal models capable of understanding images, screenshots, charts, and scanned documents.",
        "use_cases": "OCR, image captioning, UI/diagram analysis, document parsing, and visual Q&A.",
    },
    "tool-calling-and-agents": {
        "title": "Tool Calling & AI Agents",
        "emoji": "🛠️",
        "description": "Models with native function-calling and structured output support for agentic pipelines.",
        "use_cases": "Autonomous agents, API orchestration, JSON extraction, MCP servers, and workflow automation.",
    },
    "embeddings-and-rag": {
        "title": "Embeddings & RAG",
        "emoji": "🔎",
        "description": "Text and multimodal embedding models for semantic search, clustering, and Retrieval-Augmented Generation.",
        "use_cases": "Vector databases, semantic search, document retrieval, similarity matching, and RAG pipelines.",
    },
    "audio-and-speech": {
        "title": "Audio & Speech",
        "emoji": "🎙️",
        "description": "Models supporting audio input/output, speech understanding, and voice-enabled workflows.",
        "use_cases": "Voice assistants, audio transcription/analysis, and multimodal speech tasks.",
    },
    "lightweight-and-edge": {
        "title": "Lightweight & Edge (<= 4B)",
        "emoji": "⚡",
        "description": "Compact models (4B parameters or smaller) optimized for laptops, low-VRAM GPUs, and edge devices.",
        "use_cases": "Offline mobile/laptop inference, fast local autocomplete, CI checks, and low-latency routing.",
    },
    "math-and-science": {
        "title": "Math & Science",
        "emoji": "📐",
        "description": "Models tuned for mathematics, theorem proving, physics, biology, and scientific research.",
        "use_cases": "Symbolic math, homework/research assistance, data analysis, and scientific Q&A.",
    },
    "safety-and-moderation": {
        "title": "Safety, Guardrails & Moderation",
        "emoji": "🛡️",
        "description": "Policy enforcement, prompt-injection defense, content moderation, and decision/classification models.",
        "use_cases": "Input/output guardrails, toxicity detection, compliance filtering, and routing decisions.",
    },
}


@dataclass
class OllamaModel:
    name: str
    url: str
    description: str = ""
    capabilities: list[str] = field(default_factory=list)
    sizes: list[str] = field(default_factory=list)
    pulls: str = "0"
    pulls_num: int = 0
    tags_count: int = 0
    updated_relative: str = ""
    updated_at: str = ""
    categories: list[str] = field(default_factory=list)
    use_case: str = ""


class OllamaLibraryParser(HTMLParser):
    """Parse model cards from https://ollama.com/library."""

    def __init__(self) -> None:
        super().__init__()
        self.models: list[OllamaModel] = []
        self._in_li = False
        self._current: OllamaModel | None = None
        self._capture: str | None = None
        self._buffer: list[str] = []
        self._in_meta_p = False
        self._meta_span_idx = -1
        self._in_meta_item = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        cls = attr_map.get("class") or ""

        if tag == "li" and "border-b" in cls:
            self._in_li = True
            self._current = None
            return

        if not self._in_li:
            return

        if tag == "a":
            href = attr_map.get("href") or ""
            if href.startswith("/library/"):
                slug = href[len("/library/"):].strip("/")
                self._current = OllamaModel(
                    name=slug,
                    url=f"https://ollama.com/library/{slug}",
                )
            return

        if self._current is None:
            return

        if tag == "p" and "text-neutral-800" in cls:
            self._capture = "description"
            self._buffer = []
        elif tag == "span" and "bg-indigo-50" in cls:
            self._capture = "capability"
            self._buffer = []
        elif tag == "span" and "bg-[#ddf4ff]" in cls:
            self._capture = "size"
            self._buffer = []
        elif tag == "p" and "text-neutral-500" in cls:
            self._in_meta_p = True
            self._meta_span_idx = -1
        elif self._in_meta_p and tag == "span":
            if "flex items-center" in cls:
                self._meta_span_idx += 1
                self._in_meta_item = True
                title = attr_map.get("title") or ""
                if title and self._meta_span_idx == 2:
                    self._current.updated_at = title.strip()
            elif self._in_meta_item and "hidden" not in cls:
                self._capture = f"meta_{self._meta_span_idx}"
                self._buffer = []

    def handle_endtag(self, tag: str) -> None:
        if not self._in_li:
            return

        if self._capture is not None and tag in ("p", "span"):
            text = " ".join("".join(self._buffer).split())
            if self._current is not None and text:
                if self._capture == "description":
                    self._current.description = text
                elif self._capture == "capability":
                    if text not in self._current.capabilities:
                        self._current.capabilities.append(text)
                elif self._capture == "size":
                    if text not in self._current.sizes:
                        self._current.sizes.append(text)
                elif self._capture == "meta_0":
                    self._current.pulls = text
                    self._current.pulls_num = parse_pulls(text)
                elif self._capture == "meta_1":
                    digits = re.sub(r"\D", "", text)
                    self._current.tags_count = int(digits) if digits else 0
                elif self._capture == "meta_2":
                    self._current.updated_relative = text
            self._capture = None
            self._buffer = []
            return

        if self._in_meta_p and tag == "p":
            self._in_meta_p = False
            self._in_meta_item = False
            return

        if tag == "li":
            if self._current is not None and self._current.name:
                self.models.append(self._current)
            self._in_li = False
            self._current = None
            self._in_meta_p = False
            self._in_meta_item = False
            self._capture = None

    def handle_data(self, data: str) -> None:
        if self._capture is not None:
            self._buffer.append(data)


def parse_pulls(text: str) -> int:
    match = re.match(r"^\s*([\d.]+)\s*([KMB]?)\s*$", text, re.IGNORECASE)
    if not match:
        return 0
    value = float(match.group(1))
    suffix = match.group(2).upper()
    multiplier = {"": 1, "K": 1_000, "M": 1_000_000, "B": 1_000_000_000}.get(suffix, 1)
    return int(value * multiplier)


def parse_size_b(size_str: str) -> float | None:
    s = size_str.strip().lower()
    m = re.match(r"^([\d.]+)\s*m$", s)
    if m:
        return float(m.group(1)) / 1000.0
    m = re.match(r"^([\d.]+)\s*b$", s)
    if m:
        return float(m.group(1))
    return None


def classify_model(model: OllamaModel) -> tuple[list[str], str]:
    text = f"{model.name} {model.description}".lower()
    caps = {c.lower() for c in model.capabilities}
    cats: list[str] = []

    # 1. Embeddings
    if "embedding" in caps or any(k in text for k in ("embed", "bge-", "minilm", "arctic-embed")):
        cats.append("embeddings-and-rag")

    # 2. Safety & Moderation
    if "decision" in caps or any(
        k in text for k in ("guard", "shield", "guardian", "moderation", "safety", "bespoke-minicheck")
    ):
        cats.append("safety-and-moderation")

    # 3. Audio & Speech
    if "audio" in caps or any(k in text for k in ("speech", "audio", "whisper", "voice")):
        cats.append("audio-and-speech")

    # 4. Vision & Multimodal
    if "vision" in caps or any(
        k in text for k in ("vision", "llava", "ocr", "multimodal", "moondream", "bakllava", "minicpm-v")
    ):
        cats.append("vision-and-multimodal")

    # 5. Coding & Dev
    if any(
        re.search(pat, text)
        for pat in (
            r"\bcoder\b",
            r"\bcode\b",
            r"\bcoding\b",
            r"codellama",
            r"starcoder",
            r"codestral",
            r"devstral",
            r"\bsql\b",
            r"\bprogramming\b",
            r"software engineering",
        )
    ):
        cats.append("coding-and-dev")

    # 6. Reasoning & Thinking
    if "thinking" in caps or any(
        k in text for k in ("reasoning", "deepseek-r1", "qwq", "marco-o1", "chain-of-thought", "thinking")
    ):
        cats.append("reasoning-and-thinking")

    # 7. Tool Calling & Agents
    if "tools" in caps or any(k in text for k in ("function calling", "tool calling", "agentic")):
        cats.append("tool-calling-and-agents")

    # 8. Math & Science
    if any(
        re.search(pat, text)
        for pat in (
            r"\bmath\b",
            r"\bmathematics\b",
            r"\bscience\b",
            r"\bscientific\b",
            r"\bmedical\b",
            r"\bbiology\b",
            r"\bphysics\b",
            r"\btheorem\b",
        )
    ):
        cats.append("math-and-science")

    # 9. Lightweight & Edge (has any size <= 4B, or name indicates tiny/mini/nano/small)
    has_small_size = any(
        (b := parse_size_b(sz)) is not None and b <= 4.0 for sz in model.sizes
    )
    if has_small_size or any(k in model.name.lower() for k in ("tiny", "mini", "nano", "smollm")):
        if "embeddings-and-rag" not in cats:
            cats.append("lightweight-and-edge")

    # 10. General Chat fallback (or if explicitly general-purpose conversational)
    if not cats or (
        "embeddings-and-rag" not in cats
        and "safety-and-moderation" not in cats
        and any(k in text for k in ("chat", "assistant", "instruct", "llama", "gemma", "qwen", "mistral", "phi"))
    ):
        if "embeddings-and-rag" not in cats and "safety-and-moderation" not in cats:
            if "general-chat" not in cats:
                cats.append("general-chat")

    if not cats:
        cats.append("general-chat")

    # Build concise human-readable use case
    use_case_parts: list[str] = []
    if "embeddings-and-rag" in cats:
        use_case_parts.append("Semantic search & RAG embeddings")
    if "safety-and-moderation" in cats:
        use_case_parts.append("Guardrails, fact-checking & content moderation")
    if "coding-and-dev" in cats:
        use_case_parts.append("Code generation, debugging & refactoring")
    if "reasoning-and-thinking" in cats:
        use_case_parts.append("Step-by-step reasoning & complex problem solving")
    if "vision-and-multimodal" in cats:
        use_case_parts.append("Image understanding, OCR & visual Q&A")
    if "audio-and-speech" in cats:
        use_case_parts.append("Audio & speech processing")
    if "tool-calling-and-agents" in cats:
        use_case_parts.append("Function calling & AI agents")
    if "math-and-science" in cats:
        use_case_parts.append("Math & scientific tasks")
    if "lightweight-and-edge" in cats and len(use_case_parts) < 2:
        use_case_parts.append("Fast local / edge inference")
    if "general-chat" in cats and not use_case_parts:
        use_case_parts.append("General chat, Q&A & text generation")

    return cats, "; ".join(use_case_parts[:3])


def escape_md(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def fetch_library_html() -> str:
    req = urllib.request.Request(
        LIBRARY_URL,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; awesome-ollama-models-bot/1.0)"
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def render_model_table(models: list[OllamaModel]) -> str:
    lines = [
        "| Model | Description | Use Case | Sizes | Capabilities | Pulls | Quick Run |",
        "| :--- | :--- | :--- | :--- | :--- | ---: | :--- |",
    ]
    for m in models:
        desc = escape_md(m.description) or "—"
        if len(desc) > 140:
            desc = desc[:137].rstrip() + "..."
        sizes = ", ".join(f"`{s}`" for s in m.sizes[:6])
        if len(m.sizes) > 6:
            sizes += f" (+{len(m.sizes) - 6})"
        if not sizes:
            sizes = "—"
        caps = ", ".join(f"`{c}`" for c in m.capabilities) if m.capabilities else "—"
        lines.append(
            f"| [**{m.name}**]({m.url}) | {desc} | {escape_md(m.use_case)} | {sizes} | {caps} | {m.pulls} | `ollama run {m.name}` |"
        )
    return "\n".join(lines)


def write_category_readmes(
    models_by_cat: dict[str, list[OllamaModel]], timestamp: str
) -> None:
    for slug, meta in CATEGORIES.items():
        cat_dir = CATEGORIES_DIR / slug
        cat_dir.mkdir(parents=True, exist_ok=True)
        cat_models = sorted(
            models_by_cat.get(slug, []),
            key=lambda m: m.pulls_num,
            reverse=True,
        )
        content = f"""# {meta['emoji']} {meta['title']}

> {meta['description']}

- **Typical Use Cases:** {meta['use_cases']}
- **Models in this category:** **{len(cat_models)}**
- **Last Synced:** `{timestamp}`
- **Back to:** [Main Directory](../../README.md)

---

{render_model_table(cat_models) if cat_models else "_No models currently matched this category._"}
"""
        (cat_dir / "README.md").write_text(content, encoding="utf-8")


def replace_section(content: str, marker: str, body: str) -> str:
    start = f"<!-- AUTO-GENERATED:{marker}:START -->"
    end = f"<!-- AUTO-GENERATED:{marker}:END -->"
    pattern = re.compile(
        re.escape(start) + r".*?" + re.escape(end),
        flags=re.DOTALL,
    )
    replacement = f"{start}\n{body}\n{end}"
    if pattern.search(content):
        return pattern.sub(lambda _: replacement, content)
    return content


def update_root_readme(
    all_models: list[OllamaModel],
    models_by_cat: dict[str, list[OllamaModel]],
    timestamp: str,
) -> None:
    readme = ROOT_README.read_text(encoding="utf-8")

    # Categories table
    cat_lines = [
        f"_Last synced: `{timestamp}` — **{len(all_models)}** total models indexed across **{len(CATEGORIES)}** categories._\n",
        "| Category | Models | Best For |",
        "| :--- | ---: | :--- |",
    ]
    for slug, meta in CATEGORIES.items():
        count = len(models_by_cat.get(slug, []))
        cat_lines.append(
            f"| [{meta['emoji']} {meta['title']}](categories/{slug}/README.md) | {count} | {meta['use_cases']} |"
        )
    readme = replace_section(readme, "CATEGORIES", "\n".join(cat_lines))

    # Top 20 models
    top_20 = sorted(all_models, key=lambda m: m.pulls_num, reverse=True)[:20]
    readme = replace_section(readme, "TOP_MODELS", render_model_table(top_20))

    # Recently updated (preserve library order or filter recently updated)
    recent_20 = [
        m for m in all_models if any(u in m.updated_relative for u in ("hour", "day", "week", "month"))
    ][:20]
    if not recent_20:
        recent_20 = all_models[:20]
    readme = replace_section(readme, "RECENT_MODELS", render_model_table(recent_20))

    ROOT_README.write_text(readme, encoding="utf-8")


def main() -> None:
    html = fetch_library_html()
    parser = OllamaLibraryParser()
    parser.feed(html)

    models = parser.models
    if not models:
        raise RuntimeError("No models parsed from https://ollama.com/library — HTML structure may have changed.")

    models_by_cat: dict[str, list[OllamaModel]] = {slug: [] for slug in CATEGORIES}
    for model in models:
        cats, use_case = classify_model(model)
        model.categories = cats
        model.use_case = use_case
        for c in cats:
            models_by_cat[c].append(model)

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "source": LIBRARY_URL,
        "updated_at": timestamp,
        "total_models": len(models),
        "categories": {
            slug: len(models_by_cat[slug]) for slug in CATEGORIES
        },
        "models": [asdict(m) for m in models],
    }
    (DATA_DIR / "models.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    write_category_readmes(models_by_cat, timestamp)
    update_root_readme(models, models_by_cat, timestamp)

    print(f"Synced {len(models)} models across {len(CATEGORIES)} categories at {timestamp}.")


if __name__ == "__main__":
    main()
