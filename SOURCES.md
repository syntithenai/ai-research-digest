# AI & Computing Research Digest — Sources & Discovery Strategy

Audience: mathematician / computer scientist. Tone: technical, no marketing fluff.
Emphasis (in priority order): **model releases** > **agentic research** > general AI research > computing/systems/theory.

---

## 1. Source catalogue

### 1.1 Preprint feeds (primary novelty signal)
| Source | URL | Notes |
|---|---|---|
| arXiv recent listings | `https://arxiv.org/list/{cat}/recent` | Categories: `cs.LG`, `cs.CL`, `cs.AI`, `cs.MA`, `cs.DS`, `cs.DC`, `cs.GT`, `cs.CR`, `cs.NE`, `cs.OS`, `stat.ML`, `math.OC`, `math.LO`, `quant-ph`. Announcements run Sun–Thu US Eastern; a Monday digest must cover the weekend (72 h window). |
| Hugging Face Daily Papers | `https://huggingface.co/papers` | Community-upvoted; the single best importance filter for new papers. Upvote count ≈ filtered attention. |
| alphaXiv trending | `https://www.alphaxiv.org` | Trending + author-linked discussion; catches papers before HF peaks. |
| OpenReview | `https://openreview.net` | In-season signal for ICLR/NeurIPS/ICML/COLT: high-scoring submissions, rebuttal-period surprises. |
| Semantic Scholar API | `https://api.semanticscholar.org/graph/v1/paper/search?fields=citationCount,venue,publicationDate&query=...` | Citation velocity on papers < 6 months old = fast-rising work. |
| arXiv sanity/skim feeds | `https://arxiv.org/list/cs.MA/recent`, paper-digest topic pages | Cross-check for missed subfields. |

### 1.2 Model releases (labs & trackers)
| Source | URL |
|---|---|
| Hugging Face trending models | `https://huggingface.co/models?sort=trending` |
| Key org pages on HF | `meta-llama`, `Qwen`, `deepseek-ai`, `mistralai`, `microsoft`, `google/gemma`, `nvidia`, `moonshotai`, `zai-org`, `xai-org`, `openai` (gpt-oss family), `apple` |
| OpenAI news + model changelog | `https://openai.com/news/`, `https://platform.openai.com/docs/changelog` |
| Anthropic news | `https://www.anthropic.com/news` |
| Google DeepMind blog | `https://deepmind.google/discover/blog/` |
| Google Research blog | `https://research.google/blog/` |
| Meta AI blog | `https://ai.meta.com/blog/` |
| Mistral news | `https://mistral.ai/news` |
| xAI news | `https://x.ai/news` |
| Microsoft Research blog | `https://www.microsoft.com/en-us/research/blog/` |
| Apple ML Research | `https://machinelearning.apple.com/research` |
| AWS / Amazon Science | `https://www.amazon.science/blog` |
| IBM Research | `https://research.ibm.com/blog` |

### 1.3 Benchmark & leaderboard verification (confirm release claims)
| Leaderboard | URL |
|---|---|
| LMArena (Chatbot Arena) | `https://lmarena.ai/leaderboard` |
| Artificial Analysis | `https://artificialanalysis.ai` (quality index, cost, speed) |
| SWE-bench (Verified / Pro) | `https://www.swebench.com` |
| Terminal-Bench | `https://www.tbench.ai` |
| GAIA | `https://huggingface.co/spaces/gaia-benchmark/leaderboard` |
| ARC Prize (ARC-AGI-2) | `https://arcprize.org/leaderboard` |
| Humanity's Last Exam | `https://lastexam.ai` |
| LiveCodeBench / LiveBench | `https://livecodebench.github.io`, `https://livebench.ai` |
| Epoch AI capability tracker | `https://epoch.ai/benchmarks` |
| GPQA / MMLU-Pro / HLE scoreboards | via papers & Artificial Analysis |

### 1.4 Agentic-research specific
- arXiv `cs.MA` + keyword sweeps: *tool use, computer use, GUI agent, multi-agent, agentic RL, RLVR, long-horizon, SWE agent, web agent*.
- Leaderboards above (SWE-bench, Terminal-Bench, tau²-bench, OSWorld, WebArena, BIRD, AgentBench, OpenHands).
- Research groups to watch: OpenAI (Codex/Operator line), Anthropic (computer use, Claude Code), DeepMind (project mariner, Jules), Berkeley (OpenHands, AgentBench), Stanford (SWE-bench), Princeton (tau-bench), UK/US AI Safety institutes (evals), METR (long-horizon task length trend — `https://metr.org/blog`).

### 1.5 Conferences & journals (periodic sweeps, not daily)
- **ML**: NeurIPS, ICML, ICLR, COLM, AISTATS, UAI, ALT, COLT → journals JMLR, TMLR, JAIR.
- **NLP**: ACL, EMNLP, NAACL, TACL, *Computational Linguistics*.
- **Theory/CS**: STOC, FOCS, LICS, SODA, ITCS, POPL, PLDI, CAV, CAiS; *SICOMP*, *TALG*, *Annals of Mathematics* for standout results.
- **Systems/HPC**: OSDI, SOSP, ASPLOS, ISCA, MICRO, HPCA, MLSys, SC, SIGCOMM, NSDI, VLDB, SIGMOD; Top500 (`https://top500.org`) for HPC.
- Sweep these when proceedings/acceptance news lands (program-commitment announcements, best-paper lists).

### 1.6 Secondary aggregators (signal amplifiers, never sole source)
Interconnects (Nathan Lambert), Ahead of AI (Raschka), The Batch, Alpha Signal, TLDR AI, Import AI; Hacker News / Lobsters (points thresholds: HN ≥ 100 for research items); LessWrong / Alignment Forum; The Register / Ars Technica (industry); MLCommons announcements.

---

## 2. Discovery strategy (how the digest is built each morning)

1. **Window.** Last 24 h of announcements; **Monday: last 72 h** (arXiv doesn't announce Fri/Sat). Timezone: Australia/Sydney.
2. **Collect.** Sweep §1.1 feeds + lab newsrooms (§1.2) + leaderboards (§1.3) + targeted keyword searches for the emphasis areas (model releases, agentic).
3. **Deduplicate.** By arXiv ID / canonical title. Then dedup against the **last 3 digests in `digests/`** — never re-report an item; a material follow-up may appear as a one-line update.
4. **Verify.** Every item needs a primary source (paper, model card, official post). Benchmark claims are quoted with their source; lab-reported numbers are labelled as such; anything only on social media is marked UNVERIFIED or dropped.
5. **Score & rank.** Importance ≈ authority of source × community signal (HF upvotes, HN points, alphaXiv rank) × benchmark impact (leaderboard jumps) × novelty × breadth. Model releases and agentic items get an emphasis boost.
6. **Bucket.** Fixed sections: **1. Model releases** (flag open-weights vs API-only, licence, sizes) · **2. Agentic research** · **3. Core AI/ML** (theory, methods, interpretability, alignment, AI-for-math/science) · **4. Computing & systems** (chips, HPC, algorithms, PL, DB) · **5. Quick hits** (one-liners with links).
7. **Write.** ~2000 words, technical register (reader fluent in maths & CS — measure concentration, category theory, compiler internals etc. need no preamble). Each substantive item: what was done, how (objective/method/training signal), key numbers vs baselines, why it matters, link.
8. **Deliver.** Save to `digests/YYYY-MM-DD.md` (Sydney date), then `python3 scripts/send_email.py digests/YYYY-MM-DD.md`. Confirm the script exits 0; retry once on failure and report the error in the session if it persists.

## 3. Housekeeping
- Digests live in `digests/` (one file per day). The email helper reads Gmail SMTP credentials from the project `.env` (git-ignored; see `.env.example`) — secrets are never committed.
- DSH automation: scheduled task "AI research digest — daily 7am" (07:00 Australia/Sydney daily) runs a fresh session in this workspace with the collection prompt.
