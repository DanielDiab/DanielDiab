<a href="https://danieldiab.github.io/?ref=github"><picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/cover-still.webp"><source media="(max-width: 600px)" srcset="assets/cover-small.webp"><img src="assets/cover.webp" width="100%" alt="Daniel Diab, AI Engineer. I build AI agents you can audit, and I test them before they ship. Below the name, a sculpture of gold and cream slats turns from a disc into a sphere, a ring and snow-capped mountains."></picture></a>

<p><a href="https://danieldiab.github.io/?ref=github"><img src="assets/btn-portfolio.svg" width="25%" alt="Portfolio"></a><a href="https://danieldiab.github.io/Daniel_Diab_Resume.pdf"><img src="assets/btn-resume.svg" width="25%" alt="Résumé (PDF)"></a><a href="https://www.linkedin.com/in/daniel-felipe-diab-gonzalez/"><img src="assets/btn-linkedin.svg" width="25%" alt="LinkedIn"></a><a href="https://danieldiab.github.io/?ref=github#hello"><img src="assets/btn-contact.svg" width="25%" alt="Contact"></a></p>

**Evaluation gates, guardrails, traces and cost controls**, from the ingestion pipeline to the agent
people talk to.

Based in Bogotá (UTC−5). Starting a master’s at Uniandes in January 2027. I answer in English or Spanish.

<img src="assets/proof.svg" width="100%" alt="1st in Colombia at IEEEXtreme 19.0. 6 MCP servers behind one runtime in Charter. 25% lower LLM operating cost for a freelance client. 70+ members in the IEEE chapter I lead.">

### Work

<table>
<tr>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/kith/?ref=github"><img src="https://danieldiab.github.io/og/kith.jpg" alt="Kith: native agent over your own Apple data" width="100%"></a>

**Kith** is an agent for Mac and iPhone over your Calendar, Reminders and Contacts. The app, Siri and MCP clients all pass through one gate, instructions planted in your data are withheld before any model sees them, and nothing is written until you confirm it.

Quality suite **6/10 → 12/12** and red-team **6/6 with 0 writes executed**, on real models with nothing leaving the Mac. <sub>First run: 10 cases. Now: 12 cases and stricter checks. Small sample; runs vary.</sub>

`Swift` `Foundation Models` `MCP` `Ollama`

<a href="https://danieldiab.github.io/work/kith/?ref=github"><img src="assets/btn-case.svg" height="36" alt="Case study"></a> <a href="https://github.com/DanielDiab/Kith"><img src="assets/btn-code.svg" height="36" alt="Code"></a>

</td>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/charter/?ref=github"><img src="https://danieldiab.github.io/og/charter.jpg" alt="Charter: agent platform with an evaluation gate" width="100%"></a>

**Charter** declares LLM agents as versioned YAML manifests that must pass an evaluation gate before they can be published: their own suite, shared injection and PII suites at 100%, and a cost and latency budget. Six MCP servers, one LangGraph runtime.

The billing agent passes **15/15 cases** in its own suite. In the last full run three agents passed and the gate held back a fourth. **235 tests** run without a model.

`Python` `LangGraph` `MCP` `Evals`

<a href="https://danieldiab.github.io/work/charter/?ref=github"><img src="assets/btn-case.svg" height="36" alt="Case study"></a> <a href="https://github.com/DanielDiab/Charter"><img src="assets/btn-code.svg" height="36" alt="Code"></a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/botville/?ref=github"><img src="https://danieldiab.github.io/og/botville.jpg" alt="Botville: pixel-art office for your coding agents" width="100%"></a>

**Botville** shows every Claude Code session you have open as a robot in a pixel-art office. See who is working, who is stuck and who is waiting for you, then message, stop or hire agents from one local page. Built with [Jeronimo Lopez](https://github.com/Jeringa5).

Open source under MIT, and **installs with one command**. No third-party packages in the reader, the server or the page.

`Python` `TypeScript` `Claude Code plugin`

<a href="https://danieldiab.github.io/work/botville/?ref=github"><img src="assets/btn-case.svg" height="36" alt="Case study"></a> <a href="https://github.com/DanielDiab/botville"><img src="assets/btn-code.svg" height="36" alt="Code"></a>

</td>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/senecareader/?ref=github"><img src="https://danieldiab.github.io/og/senecareader.jpg" alt="SenecaReader: retrieval agent over decades of council minutes" width="100%"></a>

**SenecaReader** answers questions in plain language over decades of council minutes: PDFs, scans read with OCR and Word files. Keyword and semantic search are separate tools, because semantic search alone missed exact resolution numbers and dates.

**In production** at the Faculty of Engineering, Universidad de los Andes. The system belongs to the university, so its code is private.

`LangGraph` `RAG` `OCR` `Google Cloud`

<a href="https://danieldiab.github.io/work/senecareader/?ref=github"><img src="assets/btn-case.svg" height="36" alt="Case study"></a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/chromatic/?ref=github"><img src="https://danieldiab.github.io/og/chromatic.jpg" alt="CHRO/MATIC: design system generator" width="100%"></a>

**CHRO/MATIC** turns one brand color into a complete design system: palette, type, spacing, elevation and accessible React components. Palettes are generated in OKLCH, so the steps look even to the eye.

**Live and free to use**, with export to six formats, including Figma Tokens and Style Dictionary.

`React` `TypeScript` `Tailwind` `OKLCH`

<a href="https://danieldiab.github.io/work/chromatic/?ref=github"><img src="assets/btn-case.svg" height="36" alt="Case study"></a> <a href="https://chro-matic.vercel.app"><img src="assets/btn-live.svg" height="36" alt="Live"></a>

</td>
<td width="50%" valign="top">

<a href="https://danieldiab.github.io/work/stochastic/?ref=github"><img src="https://danieldiab.github.io/og/stochastic.jpg" alt="Stochastic: crypto forecasting with a walk-forward backtest" width="100%"></a>

**Stochastic** forecasts crypto prices seven days ahead with ARIMA and Random Forest. I built it to learn ML for finance, with a one-year walk-forward backtest that says how far each model can be trusted.

Forecast blow-ups **3 → 0**, and Random Forest one-day error on BTC **6.8% → 1.7%**. Neither model beats “no change”, so every chart draws that line.

`Python` `scikit-learn` `statsmodels`

<a href="https://danieldiab.github.io/work/stochastic/?ref=github"><img src="assets/btn-case.svg" height="36" alt="Case study"></a> <a href="https://stochastic-beta.vercel.app"><img src="assets/btn-live.svg" height="36" alt="Live"></a>

</td>
</tr>
</table>

### Now

- **Research Assistant, Generative AI**, Universidad de los Andes. I built SenecaReader and lead
  the architecture of the university's platform of connected agents: voice agents, class agents
  and process automation.
- **President, IEEE Computer Society Uniandes.** Nearly 20 technical events with industry, a
  100+ person hackathon, and workshops where students build their own agent.
  [The chapter's story](https://danieldiab.github.io/ieee/?ref=github)
- **Teaching Assistant, Business Systems**, Universidad de los Andes. SAP S/4HANA and Dolibarr ERP/CRM.
- **Master’s in Systems and Computing Engineering (MISIS)**, Universidad de los Andes. Starting January 2027.
- **B.Sc. Systems and Computing Engineering**, Universidad de los Andes. Coursework completed
  December 2026, degree expected April 2027.

Before that, as a freelance developer, I cut a client's LLM operating cost by **25%** and built
lead automation that contributed to a **35% increase in client sales**.

### Also built

- **[Tether](https://github.com/DanielDiab/tether)**, an arcade shooter in Python on an ECS architecture: a wrap-around world, a radar of the whole planet and every number in JSON. Inspired by *Defender* (1981).
- **[PACO](https://danieldiab.github.io/work/paco/?ref=github)**, a real figurine, scanned with photogrammetry, that a knob breaks into particles and a trance bassline presses into a vinyl record. TouchDesigner and Arduino.
- **[danieldiab.github.io](https://github.com/DanielDiab/DanielDiab.github.io)**, my portfolio: Next.js, a Three.js exhibition room, and a search box running a hybrid retriever (BM25, concept vectors, rank fusion) in the browser.
- **[STEPINSIGHT](https://stepinsight.vercel.app)**, an environmental footprint analysis tool: a JavaScript front end over a Python and Jupyter analysis pipeline.
- **OptiCloud** (course project), microservices on AWS: a Kong gateway routing to NestJS, Spring Boot, Django and FastAPI services inside a VPC.
- **[The cover of this page](tools/cover/)**, 2,600 slats that never leave the scene, only rearrange. Made with code, in Three.js.

### Stack

| | |
|---|---|
| **AI & agents** | LangGraph · LangChain · LangSmith · MCP · RAG and hybrid retrieval · Evals and red-teaming · Claude API · Ollama · Voice agents · n8n · Open WebUI |
| **Languages** | Python · TypeScript · JavaScript · Swift · SQL · Java · C · C++ |
| **Web & apps** | Next.js · React · Node.js · FastAPI · Flask · Tailwind · SwiftUI |
| **Data & ML** | pandas · scikit-learn · statsmodels · PostgreSQL · MongoDB · Redis · Azure Cosmos DB |
| **Cloud** | AWS · Google Cloud · Docker · Linux |
| **Creative** | TouchDesigner · Arduino · Photogrammetry · Figma |

<details>
<summary><b>Certifications</b></summary>

| | |
|---|---|
| **Anthropic** | [Model Context Protocol: Advanced Topics](https://verify.skilljar.com/c/jz3nj4s82uyn) · [Introduction to MCP](https://verify.skilljar.com/c/q5nvmih2swtz) · [Claude Code in Action](https://verify.skilljar.com/c/qdxzw3oemtvf) · [AI Fluency: Framework & Foundations](https://verify.skilljar.com/c/d2v6qkyw8szb) · [AI Fluency for Students](https://verify.skilljar.com/c/qk95226xfkeq) · [Claude 101](https://verify.skilljar.com/c/de8tnfizypqo) |
| **NVIDIA** | Fundamentals of Deep Learning · Rapid Application Development with LLMs |
| **Microsoft** | Design Multi-Agent Memory Architectures with Azure Cosmos DB · AI Fluency |
| **AWS** | Cloud Practitioner Essentials (course) |
| **CU Boulder** | Databases for Data Scientists · Relational Database Design · SQL |
| **Uniandes** | Fundamentals of Agent Building · Introduction to UML |

</details>

<img src="assets/footer.svg" width="100%" alt="AI Engineer. Starting a master’s at Uniandes in January 2027.">

<div align="center">

[danieldiab.github.io](https://danieldiab.github.io/?ref=github) · [LinkedIn](https://www.linkedin.com/in/daniel-felipe-diab-gonzalez/) · [diabgonzalez9@gmail.com](mailto:diabgonzalez9@gmail.com)

</div>
