<a href="https://danieldiab.github.io/?ref=github"><img src="assets/header.svg" width="100%" alt="Daniel Diab. AI engineer: agents, RAG, evaluation, guardrails, MCP servers, full-stack."></a>
<img src="assets/marquee.svg" width="100%" alt="Skills: LangGraph, MCP, RAG, evals, guardrails, Claude API, Ollama, Swift, Python, TypeScript, Next.js, React, OKLCH, TouchDesigner, pygame, AWS">

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-danieldiab.github.io-cda247?style=flat-square)](https://danieldiab.github.io/?ref=github)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/daniel-felipe-diab-gonzalez/)
[![Email](https://img.shields.io/badge/diabgonzalez9%40gmail.com-D14836?style=flat-square&logo=gmail&logoColor=white)](mailto:diabgonzalez9@gmail.com)

</div>

I build AI agents and the machinery that makes them trustworthy: evaluation gates,
guardrails, traces and cost controls. Then I ship them, from the ingestion pipeline to the
agent people actually talk to. Systems and Computing Engineering at Universidad de los
Andes, Bogotá. As a freelancer, I built AI lead automation that contributed to a
**35% increase in client sales**.

<img src="assets/proof.svg" width="100%" alt="1st in Colombia at IEEEXtreme 19.0. 6 MCP servers behind one runtime in Charter. 25% lower LLM operating cost for a freelance client. 70+ members in the IEEE chapter I lead.">

### Now

- **Research Assistant, Generative AI** at Universidad de los Andes. I lead the architecture
  of the university's platform of connected agents (voice agents, class agents, process
  automation) on LangGraph, n8n and Open WebUI. I also built **SenecaReader**, agentic RAG
  over decades of the Engineering Faculty's council minutes, now in use there.
- **President, IEEE Computer Society Uniandes.** About 20 technical events with industry, a
  100+ person hackathon, and workshops where students build their own agent from scratch.
- **Teaching Assistant, Business Systems.** SAP S/4HANA and Dolibarr ERP/CRM.

### Featured work

<table>
<tr>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/kith/?ref=github"><img src="https://danieldiab.github.io/img/kith-today.webp" alt="Kith answering “what do I have today?” on the device, with its trace open" width="100%"></a>

#### [Kith](https://github.com/DanielDiab/Kith)

A native agent for Mac and iPhone over your Calendar, Reminders and Contacts. Simple
questions stay on the device, harder ones go to Qwen3 on the Mac, and only with your
permission to Claude. The app, Siri and MCP clients all pass through one gate. Instructions
planted in your data are withheld before any model sees them, and every time and figure
in an answer is checked against what the tools returned.

Real models, nothing leaving the Mac: quality suite **6/10 → 11/11**, red-team **6/6 with
0 writes executed**, at $0.

`Swift` `SwiftUI` `Foundation Models` `MCP` `Ollama` `Claude API`

[Code](https://github.com/DanielDiab/Kith) · [Case study](https://danieldiab.github.io/work/kith/?ref=github)

</td>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/charter/?ref=github"><img src="https://danieldiab.github.io/img/charter-gate.webp" alt="charter evaluar: an agent passing its own suite, the red-team suite and its budget" width="100%"></a>

#### [Charter](https://github.com/DanielDiab/Charter)

LLM agents declared as versioned YAML manifests that have to clear an evaluation gate
before they publish: their own suite against a risk-based threshold, shared prompt-injection
and cross-customer PII suites at 100%, and cost and latency against budget. Six MCP
servers, an output guard that checks every figure against tool results, an OpenAI-compatible
API, and an Architect agent that creates new agents from an interview.

Billing agent passes its suite: **15/15 cases**. 85 tests that run without a model. Fully local on Ollama.

`Python` `LangGraph` `MCP` `Evals` `Guardrails`

[Code](https://github.com/DanielDiab/Charter) · [Case study](https://danieldiab.github.io/work/charter/?ref=github)

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/stochastic/?ref=github"><img src="https://danieldiab.github.io/img/stochastic.jpg" alt="Stochastic dashboard with a written hold call for Bitcoin" width="100%"></a>

#### [Stochastic](https://stochastic-beta.vercel.app)

Crypto forecasting I built to learn ML for finance. ARIMA and Random Forest forecast seven
days ahead from five and a half years of daily prices, next to RSI, MACD and moving
averages, with a buy, sell or hold call written out. A one-year walk-forward backtest drove
the fixes: forecast blow-ups **3 → 0**, Random Forest one-day error on BTC **6.8% → 1.7%**.
Neither model beats "no change" on daily crypto, so every chart draws that line.

`Python` `Flask` `statsmodels` `scikit-learn` `Backtesting`

[Live](https://stochastic-beta.vercel.app) · [Case study](https://danieldiab.github.io/work/stochastic/?ref=github)

</td>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/chromatic/?ref=github"><img src="https://danieldiab.github.io/img/chromatic.jpg" alt="CHRO/MATIC landing page" width="100%"></a>

#### [CHRO/MATIC](https://chro-matic.vercel.app)

One brand color in, a complete design system out: palette, type, spacing and accessible
React components. Palettes are generated in OKLCH, so the steps look evenly spaced to the
eye and not just on paper. Exports tokens to six formats, including Figma Tokens and Style
Dictionary.

`React` `TypeScript` `Tailwind` `OKLCH` `a11y`

[Live](https://chro-matic.vercel.app) · [Case study](https://danieldiab.github.io/work/chromatic/?ref=github)

</td>
</tr>
</table>

### Also built

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/DanielDiab/tether"><img src="https://raw.githubusercontent.com/DanielDiab/tether/main/docs/media/gameplay.gif" alt="Tether gameplay: the ship firing at an abductor over a green planet surface, radar on top" width="100%"></a>

**[Tether](https://github.com/DanielDiab/tether)** · arcade shooter in Python on an ECS
architecture: a wrap-around world with its own collision math, a radar of the whole planet,
state machines for every actor, and every number in JSON. Inspired by *Defender* (1981).

</td>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/paco/?ref=github"><img src="https://danieldiab.github.io/img/paco-particles.jpg" alt="PACO: a scanned penguin figurine rendered as blue particles" width="100%"></a>

**[PACO](https://www.behance.net/gallery/245644523/PACO-Metamorfosis-de-Frecuencia)** ·
a real figurine, scanned with photogrammetry, that a knob breaks into particles and a
trance bassline presses into a vinyl record. Live in TouchDesigner with Arduino.

</td>
</tr>
</table>

- **[danieldiab.github.io](https://github.com/DanielDiab/DanielDiab.github.io)**, my portfolio: Next.js, a Three.js exhibition room, and a search box running a hybrid retriever (BM25, concept vectors, rank fusion) in the browser.
- **[STEPINSIGHT](https://stepinsight.vercel.app)**, an environmental footprint analysis tool: a JavaScript front end over a Python and Jupyter analysis pipeline.
- **OptiCloud** (course project), microservices on AWS: a Kong gateway on EC2 routing to NestJS, Spring Boot, Django and FastAPI services inside a VPC, with RDS PostgreSQL, MongoDB and Redis.

### Stack

| | |
|---|---|
| **AI & agents** | LangGraph · LangChain · MCP · RAG and hybrid retrieval · Evals and red-teaming · Claude API · Ollama · n8n · Open WebUI |
| **Languages** | Python · TypeScript · JavaScript · Swift · SQL · Java · C++ |
| **Web & apps** | Next.js · React · Node.js · FastAPI · Flask · Tailwind · SwiftUI |
| **Data & ML** | pandas · scikit-learn · statsmodels · PostgreSQL · MongoDB · Redis · Azure Cosmos DB |
| **Cloud** | AWS · Google Cloud · Docker · Linux |
| **Creative** | TouchDesigner · Arduino · pygame · Figma |

### Certifications

| | |
|---|---|
| **Anthropic** | Model Context Protocol: Advanced Topics · Introduction to MCP · Claude Code in Action · AI Fluency: Framework & Foundations · Claude 101 |
| **NVIDIA** | Fundamentals of Deep Learning · Rapid Application Development with LLMs |
| **AWS** | Cloud Practitioner Essentials (course) |
| **Microsoft** | Design Multi-Agent Memory Architectures with Azure Cosmos DB · AI Fluency |
| **CU Boulder** | Databases for Data Scientists · Relational Database Design · SQL |

<img src="assets/footer.svg" width="100%" alt="Open to remote roles and AI projects.">

<div align="center">

[danieldiab.github.io](https://danieldiab.github.io/?ref=github) · [LinkedIn](https://www.linkedin.com/in/daniel-felipe-diab-gonzalez/) · [diabgonzalez9@gmail.com](mailto:diabgonzalez9@gmail.com)

</div>
