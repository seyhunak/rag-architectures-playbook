# The RAG architectures playbook

[![License: MIT](https://img.shields.io/github/license/seyhunak/rag-architectures-playbook?color=3D348B)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/seyhunak/rag-architectures-playbook?logo=github&color=3D348B)](https://github.com/seyhunak/rag-architectures-playbook/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/seyhunak/rag-architectures-playbook?logo=github&color=3D348B)](https://github.com/seyhunak/rag-architectures-playbook/forks)
[![Open issues](https://img.shields.io/github/issues/seyhunak/rag-architectures-playbook?logo=github&color=3D348B)](https://github.com/seyhunak/rag-architectures-playbook/issues)
[![Last commit](https://img.shields.io/github/last-commit/seyhunak/rag-architectures-playbook?logo=github&color=3D348B)](https://github.com/seyhunak/rag-architectures-playbook/commits/main)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-3D348B)](CONTRIBUTING.md)

[![Built with Claude Code](https://img.shields.io/badge/Built_with-Claude_Code-D97757?logo=claude&logoColor=white)](https://claude.com/claude-code)
[![Co-authored by Claude Opus 5.6](https://img.shields.io/badge/Co--authored_by-Claude_Opus_5.6-D97757?logo=anthropic&logoColor=white)](https://github.com/seyhunak/rag-architectures-playbook/commits/main)

Nine common ways to help a language model answer from your documents, and how to choose between them. Each one gets a diagram, pseudocode, published evidence and common failures. It comes as a 21-page PDF, a 20-slide deck you can edit and present, and an 80-second GIF of the slides.

**[Read the playbook (PDF)](RAG-architectures-playbook.pdf)** · **[Download the slide deck (PPTX)](https://github.com/seyhunak/rag-architectures-playbook/raw/main/RAG-architectures-playbook.pptx)** · **[Open the animated version (GIF)](RAG-architectures-playbook.gif)**

![Animated preview of all 20 slides, from choosing an architecture through the nine architectures, their costs, combining them and tracing a wrong answer](RAG-architectures-playbook.gif)

## The idea

Retrieval-augmented generation (RAG) looks things up first, then has the model answer from what it found. Each of the other eight architectures is standard RAG with a change in one place: before the search, after the search, in the index, or around the whole loop.

1. **Start with standard RAG and measure it.** Without a baseline you cannot tell whether anything else helped.
2. **Fix search before adding steps.** Better chunks, keyword search and a reranker often do more than a new architecture.
3. **Choose by how it fails.** Look at 50 wrong answers, name the most common cause and pick the architecture that addresses it.
4. **Add one change at a time.** Keep it only if it wins on your own questions, at a cost you accept.
5. **Count the whole price.** Extra model calls, waiting time, index building and upkeep all belong in the comparison.

## The nine architectures

| | Changes RAG | Try it when | Main weakness |
|---|---|---|---|
| **1. Standard RAG** | Baseline | Nothing is built yet | One bad search, one bad answer |
| **2. Conversational RAG** | Before the search | Follow-up questions find nothing | A bad rewrite misleads the search |
| **3. HyDE** | Before the search | Users and documents use different words | Misled when the model guesses badly |
| **4. Fusion RAG** | Before the search | Broad questions miss relevant passages | Extra results may not survive reranking |
| **5. Adaptive RAG** | Before the search | Easy questions are slow, or hard ones are poor | Wrong route, wrong answer |
| **6. Corrective RAG** | After the search | It answers confidently from poor results | Only as good as its grader |
| **7. Self-RAG** | After the search | Answers include claims the sources do not support | Needs training for the published gains |
| **8. GraphRAG** | In the index | Answers need facts linked across documents | Costly to build and keep current |
| **9. Agentic RAG** | Around the loop | Questions need several steps or systems | Cost and behavior vary |

Lists of RAG architectures differ. These nine come up often and trace back to published work.

## What's inside

| Topic | PDF page | Slide |
|---|---|---|
| Five rules | 2 | – |
| Find your architecture | 3 | 2–3 |
| Fix the basics first | 4 | 4 |
| The nine architectures | 5–13 | 5–13 |
| Side-by-side comparison | 14 | 14 |
| What the evidence says | 15 | 15 |
| Combining them | 16 | 16 |
| Measuring and finding the cause of a wrong answer | 17 | 17 |
| Access rights, hostile documents and upkeep | 18 | 18 |
| Build order | 19 | 19 |
| Printable checklist | 20 | – |
| Sources | 21 | 20 |

The deck has speaker notes on every slide. Its charts, tables and diagrams are native objects, and its colors come from the theme, so you can rebrand it in PowerPoint.

## Sources

| Source | Used for |
|---|---|
| [Lewis and others, 2020](https://arxiv.org/abs/2005.11401) | Standard RAG |
| [Anthropic, Contextual Retrieval, 2024](https://www.anthropic.com/news/contextual-retrieval) | Search basics. A vendor testing its own method |
| [Anantha and others, 2020](https://arxiv.org/abs/2010.04898) | Conversational RAG |
| [Gao and others, 2022](https://arxiv.org/abs/2212.10496), [Wang and others, 2024](https://arxiv.org/abs/2407.01219) | HyDE, and a later test of it |
| [Rackauckas, 2024](https://arxiv.org/abs/2402.03367), [Medrano and others, 2026](https://arxiv.org/abs/2603.02153) | Fusion RAG. Two small company tests |
| [Jeong and others, 2024](https://arxiv.org/abs/2403.14403) | Adaptive RAG |
| [Yan and others, 2024](https://arxiv.org/abs/2401.15884) | Corrective RAG |
| [Asai and others, 2023](https://arxiv.org/abs/2310.11511) | Self-RAG |
| [Edge and others, 2024](https://arxiv.org/abs/2404.16130), [Han and others, 2026](https://arxiv.org/abs/2502.11371), [Fan and others, 2026](https://arxiv.org/abs/2604.09666) | GraphRAG, and two later comparisons |
| [Ferrazzi and others, 2026](https://arxiv.org/abs/2601.07711) | Agentic RAG against a fixed pipeline |

The PDF lists all 18 sources. Most are preprints, and most figures for a single architecture come from the people who proposed it, often with models that have since been replaced. Results from different papers use different tests, so do not compare numbers across pages.

The grouping, ratings, starting values and build order are this playbook's recommendations, not findings from these sources. The pseudocode is illustrative and has not been run.

### Not affiliated

This is an independent project. It is not affiliated with, sponsored by or endorsed by any organization or project named here, including Anthropic. Names and trademarks belong to their owners.

## Build it yourself

You need Node.js 18 or later and Python 3.9 or later. The PDF build downloads fonts from Google Fonts, so it needs a network connection.

```bash
npm install
npx playwright install chromium
npm run build
```

`npm run build` makes the PDF and the deck. To make one, use `npm run pdf` or `npm run deck`.

The GIF is made separately from the finished deck. It needs [Poppler](https://poppler.freedesktop.org/) and [ffmpeg](https://ffmpeg.org/). Export the deck to PDF from Keynote, PowerPoint or another app, then run:

```bash
npm run gif -- slides.pdf
```

On a Mac, `npm run gif` without a file tries to export through Keynote for you.

Edit the sources, not the finished files:

```text
src/content/architectures.json   The nine architectures, shared by the PDF and the deck
src/playbook/build.py            The other PDF pages, diagrams and styles
src/deck/build.js                The other slides, charts and speaker notes
src/deck/gif.js                  GIF export from the finished deck
```

## Contributing

Corrections, better evidence and lessons from real systems are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

See also the companion playbooks on [AI-native software delivery](https://github.com/seyhunak/ai-native-sdlc-playbook), [agent security](https://github.com/seyhunak/agent-security-playbook) and [MCP implementation](https://github.com/seyhunak/mcp-implementation-playbook).

## License

[MIT](LICENSE). You can use, adapt and share the playbook and its source, including commercially, if you keep the copyright notice. Cited figures belong to their publishers.
