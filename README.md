# Softsasi Enterprise AI Suite (`0.8B` → `24B`)

Built by **[Softsasi](https://www.softsasi.com)** — *Bangladesh's #1 Open-Weight LLM & Enterprise AI Development Company*.

A production suite of **6 purpose-built, bilingual/trilingual (English, Bangla `বাংলা`, Romanized Banglish)** open-weight LLMs powering Softsasi's real-world software products—available across **GitHub**, **Hugging Face**, **Kaggle**, and **Ollama**.

---

## Complete Model Matrix & Architectural Rationale

| Model | Size | Live Production App | Links |
| :--- | :--- | :--- | :--- |
| **Store-1-Search** | `0.8B (873.4M params)` | [Softsasi Store](https://store.softsasi.com) | [GitHub](https://github.com/Softsasi/Store-1-Search) · [HF](https://huggingface.co/Softsasi/Store-1-Search) · [Kaggle](https://www.kaggle.com/models/shakilanowersamrat/store-1-search) · [Ollama](https://ollama.com/Softsasi/store-1-search) |
| **Neural-1-Verify** | `1.5B params` | [VerdictAI — The Misinformation Detective](https://verdictai.softsasi.com/) | [GitHub](https://github.com/Softsasi/Neural-1-Verify) · [HF](https://huggingface.co/Softsasi/Neural-1-Verify) · [Kaggle](https://www.kaggle.com/models/shakilanowersamrat/neural-1-verify) · [Ollama](https://ollama.com/Softsasi/neural-1-verify) |
| **Insight-1-ERP-Analytics** | `4B params` | [Softsasi ERP](https://erp.softsasi.com) | [GitHub](https://github.com/Softsasi/Insight-1-ERP-Analytics) · [HF](https://huggingface.co/Softsasi/Insight-1-ERP-Analytics) · [Kaggle](https://www.kaggle.com/models/shakilanowersamrat/insight-1-erp-analytics) · [Ollama](https://ollama.com/Softsasi/insight-1-erp) |
| **Commerce-1-Order-AI** | `8B params` | [Softsasi E-Commerce](https://www.softsasi.com/services/ecommerce) | [GitHub](https://github.com/Softsasi/Commerce-1-Order-AI) · [HF](https://huggingface.co/Softsasi/Commerce-1-Order-AI) · [Kaggle](https://www.kaggle.com/models/shakilanowersamrat/commerce-1-order-ai) · [Ollama](https://ollama.com/Softsasi/commerce-1-order) |
| **Kanban-1-Planner** | `14B params` | [Softsasi Kanban](https://www.softsasi.com/account#kanban) | [GitHub](https://github.com/Softsasi/Kanban-1-Planner) · [HF](https://huggingface.co/Softsasi/Kanban-1-Planner) · [Kaggle](https://www.kaggle.com/models/shakilanowersamrat/kanban-1-planner) · [Ollama](https://ollama.com/Softsasi/kanban-1-planner) |
| **Store-1-Publisher** | `24B params` | [Softsasi Store](https://store.softsasi.com) | [GitHub](https://github.com/Softsasi/Store-1-Publisher) · [HF](https://huggingface.co/Softsasi/Store-1-Publisher) · [Kaggle](https://www.kaggle.com/models/shakilanowersamrat/store-1-publisher) · [Ollama](https://ollama.com/Softsasi/store-1-publisher) |

### Why Each Model Size Was Chosen
1. **`Store-1-Search` (`0.8B` Qwen3.5):** Ultra-low-latency `<200ms` catalog search, query expansion, and reranking (`248K` multilingual vocab, `262K` context, `547 MB` `Q4_K_M`) replacing slow 100-app prompt stuffing.
2. **`Neural-1-Verify` (`1.5B` Qwen2.5):** Lightweight `SUPPORTS` / `REFUTES` / `NOT ENOUGH INFO` verdict engine for **VerdictAI** fact-checking (`986 MB` `Q4_K_M`).
3. **`Insight-1-ERP-Analytics` (`4B` Qwen3):** Bilingual `EN/BN` Text-to-SQL and executive BI reasoning for **Softsasi ERP** (`2.5 GB` `Q4_K_M`, `0.04627` eval loss).
4. **`Commerce-1-Order-AI` (`8B` Qwen3):** Multi-turn `<tool_call>` cart & order orchestration in `EN/BN/Banglish` for **Softsasi E-Commerce** (`5.0 GB` `Q4_K_M`, `0.1258` eval loss).
5. **`Kanban-1-Planner` (`14B` Qwen3):** Strict `Export v1` JSON sprint & board generation with valid hex/priority enums for **Softsasi Kanban** (`9.0 GB` `Q4_K_M`, `0.17946` eval loss).
6. **`Store-1-Publisher` (`24B` Mistral-Small):** Nuanced ASO/SEO copywriting and zero-placeholder legal compliance documents for **Softsasi Store** (`14.3 GB` `Q4_K_M`).

---

## Quickstart (Docker Compose + Unified FastAPI Gateway)

```bash
# 1. Start Ollama + Unified FastAPI Gateway
docker compose up -d --build

# 2. Pull any model into Ollama
ollama pull Softsasi/store-1-search

# 3. Call via Unified Gateway (http://localhost:8000/v1/{search|verify|erp|commerce|kanban|publisher})
curl -X POST http://localhost:8000/v1/search \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Expand query: dark mode bangla news reading app"}'
```

---

## Connect with Softsasi

**Softsasi** — Bangladesh's #1 Open-Weight LLM & Enterprise AI Development Company.

| Platform | Link |
| :--- | :--- |
| **Website** | [softsasi.com](https://www.softsasi.com) |
| **Sitemap** | [softsasi.com/sitemap](https://www.softsasi.com/sitemap) |
| **GitHub Suite** | [github.com/Softsasi/-Softsasi-AI-Suite](https://github.com/Softsasi/-Softsasi-AI-Suite) |
| **Hugging Face** | [huggingface.co/Softsasi](https://huggingface.co/Softsasi) ([Suite Collection](https://huggingface.co/collections/Softsasi/softsasi-enterprise-ai-suite-6b0b8c6cff9a86755a727c4c)) |
| **Kaggle** | [kaggle.com/shakilanowersamrat](https://www.kaggle.com/shakilanowersamrat) ([Suite Collection](https://www.kaggle.com/work/collections/19710065)) |
| **Ollama** | [ollama.com/Softsasi](https://ollama.com/Softsasi) |
| **LinkedIn** | [linkedin.com/company/softsasi](https://linkedin.com/company/softsasi) |
| **YouTube** | [youtube.com/@softsasillc](https://www.youtube.com/@softsasillc) |
| **X (Twitter)** | [x.com/Softsasillc](https://x.com/Softsasillc) |
| **Facebook** | [facebook.com/softsasi](https://www.facebook.com/softsasi) |

---

## Verified Proof (`Base Model` vs. `Softsasi Fine-Tune`)

Evaluated deterministically (`temperature=0.0`, `think=False`) via **[Softsasi Evals](https://github.com/Softsasi/-Softsasi-AI-Suite/tree/main/evals)** ([`softsasi-evals`](https://github.com/Softsasi/softsasi-evals)):

| Task & Compute | Model | Cases | Valid JSON Schema % | Task Accuracy % | Speed & Memory |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Store Search (CPU, EN/BN/Banglish)** | Stock `qwen3.5:0.8b` (Base) | `50` | `0.0%` (`0/50`) | `0.0%` (`0/50`) | `1.2 tok/s` · `79.73 s` · `520.2 MB` RAM |
| **Store Search (CPU, EN/BN/Banglish)** | **`Softsasi/store-1-search`** | `50` | **`100.0%` (`50/50`)** | **`86.0%` (`43/50`)** | **`4.4 tok/s` (`3.7×`) · `15.54 s` (`5.1×`) · `626.8 MB` RAM** |
| **Kanban Export v1 (`2× T4`)** | Stock `Qwen3-14B` (Base) | Unseen Probe | Failed hex/enums | Failed (`1,2,3` IDs) | Non-thinking 16-bit / QLoRA |
| **Kanban Export v1 (`2× T4`)** | **`Softsasi/Kanban-1-Planner`** | Unseen Probe | **`100.0%` Pass** | **`100.0%` Pass** | **`9.0 GB` `Q4_K_M` GGUF** |

- **Technical Report (4-Page PDF):** [`Softsasi_Enterprise_AI_Suite_Technical_Report.pdf`](https://github.com/Softsasi/-Softsasi-AI-Suite/blob/main/evals/paper/Softsasi_Enterprise_AI_Suite_Technical_Report.pdf)
- **Full 430-Case Benchmark Runner (`SQLite` Text-to-SQL, `FEVER`, `<tool_call>`, `JSON`):** [`eval_runner.py`](https://github.com/Softsasi/-Softsasi-AI-Suite/blob/main/evals/eval_runner.py)

- **Zenodo Technical Report DOI:** [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24757016.svg)](https://doi.org/10.5281/zenodo.24757016) (`10.5281/zenodo.24757016`)
