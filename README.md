<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=30&pause=1000&color=0E75B6&center=true&vCenter=true&width=700&lines=Hi+there!+I'm+Vedant+Pandhare;AI+Engineer;LLMs+%C2%B7+RAG+%C2%B7+Agentic+AI;Research+%2B+Engineering" alt="Typing SVG" />

###

<p align="center">
  <a href="https://vedant.sparkstudio.co.in/"><img src="https://img.shields.io/badge/Portfolio-0E75B6?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/vedant-pandhare/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://medium.com/@vedant11734"><img src="https://img.shields.io/badge/Medium-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium" /></a>
  <a href="https://orcid.org/0009-0003-4503-8256"><img src="https://img.shields.io/badge/ORCID-A6CE39?style=for-the-badge&logo=orcid&logoColor=white" alt="ORCID" /></a>
  <a href="mailto:vedant11734@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

</div>

---

## 🎯 About Me

```python
class VedantPandhare:
    def __init__(self):
        self.role      = "AI Engineer"
        self.based_in  = "Pune, India 🇮🇳"
        self.education = "B.Tech, AI & Data Science"
        self.works_on  = ["LLMs", "RAG", "AI Agents", "LLM Inference"]
        self.research  = ["LLM efficiency", "Multilingual NLP", "Agent security"]
        self.writes_at = "Towards AI"
        self.fuel      = "☕ + curiosity"

    def say_hi(self):
        print("Thanks for visiting! Let's build something amazing.")

me = VedantPandhare()
me.say_hi()
```

---

## Featured Projects

| Project | What it does | Stack |
|---|---|---|
| **[Capgent](https://github.com/piyushdhoka/Capgent)** | CAPTCHA in reverse: lets verified AI agents in using byte-level challenges and cryptographic proof tokens · *IEEE ICUIS 2026* | TypeScript · Cryptography |
| **[GradeU](https://github.com/piyushdhoka/GradeU)** | Personalized AI learning platform with structured theory and hands-on labs | TypeScript · AI |
| **[Depth-Pruned SLM Recovery](https://github.com/piyushdhoka/depth-pruned-slm-recovery)** | What breaks when Transformer blocks are removed from small LLMs, and what healing brings back | PyTorch · Transformers · LoRA |
| **[Language-Balanced Depth Pruning](https://github.com/VedantPandhare/Language-Balanced-Depth-Pruning-of-Small-Multilingual-LLMs)** | Does English-calibrated pruning hurt Hindi and Marathi? Multilingual block-influence pruning | PyTorch · Transformers |
| **[Gullak](https://github.com/piyushdhoka/gullak)** *(Contributor)* | Turns bank SMS alerts from UPI and card payments into automatically sorted, totalled expenses | iOS · SMS Parsing *(update stack)* |

---

## 📄 Publications

| Paper | Venue & Role | Links |
|---|---|---|
| **What Breaks and What Comes Back: Capability Damage and Recovery in Depth-Pruned Small Language Models** | `arXiv 2026`<br/><sub>Corresponding author</sub> | [![arXiv](https://img.shields.io/badge/arXiv-2611.00877-b31b1b?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2611.00877) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/piyushdhoka/depth-pruned-slm-recovery) |
| **Calibration Language Shapes Block-Influence Pruning in Multilingual Language Models** | `arXiv 2026`<br/><sub>First author</sub> | [![arXiv](https://img.shields.io/badge/arXiv-2610.21383-b31b1b?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2610.21383) [![Code](https://img.shields.io/badge/Code-GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/VedantPandhare/Language-Balanced-Depth-Pruning-of-Small-Multilingual-LLMs) |
| **Reverse-CAPTCHA Verification for Autonomous AI Agents: A Byte-Level Challenge Approach with Cryptographic Proof Tokens** | `IEEE ICUIS 2026`<br/><sub>Presented · Publication pending</sub> | [![Code](https://img.shields.io/badge/Code-Capgent-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/piyushdhoka/Capgent) |
| **Zero-Contamination Incident Response: NFS-Based Remote Forensic Execution with WORM Evidence Storage for Enterprise Web Services** | `IEEE ICUIS 2026`<br/><sub>Presented · Publication pending</sub> | ![Status](https://img.shields.io/badge/IEEE-In%20Press-00629B?style=flat-square&logo=ieee&logoColor=white) |
| **Automated Detection of Disc Degeneration in X-ray Images Using Deep Learning CNNs** | `ICAISI-25`<br/><sub>Peer-reviewed</sub> | [![DOI](https://img.shields.io/badge/DOI-Paper-0E75B6?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.1201/9781003654049-50) |
| **Document Summarizer: A Machine Learning Approach to PDF Summarization** | `ICSIAIML-25 · Atlantis Press`<br/><sub>Peer-reviewed</sub> | [![DOI](https://img.shields.io/badge/DOI-Paper-0E75B6?style=flat-square&logo=doi&logoColor=white)](https://doi.org/10.2991/978-94-6463-948-3_50) |

<details>
<summary><strong>📑 Key findings & paper summaries</strong></summary>
<br/>

**1. What Breaks and What Comes Back (arXiv 2026)**
Depth pruning makes small LLMs faster and cheaper by removing whole Transformer blocks, but what does it actually break?
- Pruned and healed **four instruction-tuned models (1.2–1.7B parameters)** and tracked **six capabilities**: structured output, function calling, instruction following, math, safety refusal and knowledge.
- **Function calling and math collapse in every model**, and the order in which capabilities fail is highly consistent across model families.
- *How* you heal matters: low-rank adapters on all blocks beat full fine-tuning of the last three blocks by **up to 0.18 mean retention**.
- A budget planner driven by short pilot runs helps the weakest capability on some models, but simply healing longer with uniform training matches or beats it once pilot cost is counted.

**2. Calibration Language Shapes Block-Influence Pruning (arXiv 2026)**
Pruning methods pick which layers to drop using a small calibration dataset, almost always in English—this paper asks what that does to other languages.
- Evaluated **Qwen2.5-1.5B-Instruct, Llama-3.2-1B and Gemma-2-2B** on English, Hindi, Marathi and Tamil.
- Late Transformer blocks show **20.7–55.5% higher Block Influence** for Hindi, Marathi and Tamil than for English, so English-only calibration undervalues them.
- High rank correlation between languages still hides large differences in *which* blocks actually get pruned.
- Language-balanced calibration (English + Hindi + Marathi, with Tamil held out) reduces damage for Qwen and Gemma, while **Llama is a counterexample**—calibration language must be validated per architecture and pruning budget.

**3. Reverse-CAPTCHA Verification for Autonomous AI Agents (IEEE ICUIS 2026)**
As autonomous AI agents browse and call APIs, services need a way to let *trusted* agents in rather than just keeping bots out.
- Proposes a **reverse-CAPTCHA**: byte-level challenges built for AI agents to solve.
- Agents that pass receive **cryptographic proof tokens** that services can verify on later requests (implemented as **[Capgent](https://github.com/piyushdhoka/Capgent)**).
<!-- Add 1–2 results: verification latency, attack resistance, etc. -->

**4. Zero-Contamination Incident Response (IEEE ICUIS 2026)**
Running forensic tools on a compromised server can alter the very evidence being collected.
- Runs forensic tooling **remotely over NFS**, so nothing is installed on or written to the compromised host.
- Stores collected evidence in **WORM (write-once, read-many) storage** to keep it tamper-proof for **enterprise web services**.
<!-- These bullets are written from the title; check them against the paper and add 1–2 results -->

**5. Automated Detection of Disc Degeneration in X-ray Images (ICAISI-25)**
- Built a CNN pipeline (CNN · YOLOv8 · OpenCV) to detect and classify intervertebral disc degeneration, including **disc-space narrowing and osteophyte formation**.
- Trained and evaluated on **10,075 annotated spinal X-ray images** for faster, more consistent radiographic assessment.

**6. Document Summarizer: A Machine Learning Approach to PDF Summarization (ICSIAIML-25)**
- Hybrid pipeline using **K-Means clustering over Sentence-Transformer embeddings** to select representative sentences, followed by abstractive summarization.
- Cuts document length by **~70%** while preserving core meaning.

</details>

---

## Experience

### 🏢 The Strelema · AI Intern
<sub>Jul 2026 – Present · Pune · On-site</sub>

- Built a **GraphRAG** pipeline that combines a knowledge graph with vector retrieval to map multi-entity relationships for sentiment and political analysis
- Created an **LLM evaluation and benchmarking** pipeline for AI calling systems, with validation metrics and regression tests
- Shipped a **RAG chatbot** over real-time news, monitored with **Langfuse** for retrieval and LLM quality

### 🏢 Wilo Group · AI Intern
<sub>Aug 2024 – Dec 2024 · Pune · Hybrid</sub>

- Built real-time **anomaly detection and fault prognostics** on multi-axis IoT sensors with ensemble models, cutting production halts and false alarms by **65%**
- Forecast **remaining useful life** of equipment with LSTM, ARIMA and Prophet, fed by an FFT-based edge pipeline for vibration data

### 🏢 Southern Command × Vishwakarma University · AI Student Intern
<sub>Jan 2024 – Jun 2024</sub>

- Built a secure **on-device AI inference** pipeline for a drone system on Raspberry Pi with a Hailo-8L accelerator

---

##  Latest Writing

<!-- BLOG-POST-LIST:START -->
- [Your Model Passed Safety Evals. Then You Quantized the KV Cache.](https://pub.towardsai.net/your-model-passed-safety-evals-then-you-quantized-the-kv-cache-042d42619b61?source=rss-579e29a132a8------2)
- [RLVR: From Human Feedback to Verifiable Truth: How Modern LLMs Actually Learn to Reason](https://pub.towardsai.net/rlvr-from-human-feedback-to-verifiable-truth-how-modern-llms-actually-learn-to-reason-6fa7b2411636?source=rss-579e29a132a8------2)
- [Mechanistic Interpretability: We Built the Most Powerful Minds in History. We Can&#39;t Read Them.](https://pub.towardsai.net/mechanistic-interpretability-we-built-the-most-powerful-minds-in-history-we-cant-read-them-72dc3c4bbce0?source=rss-579e29a132a8------2)
- [The Cognitive Singularity: What Happens When Machines Outlearn Humans at Reasoning?](https://pub.towardsai.net/the-cognitive-singularity-what-happens-when-machines-outlearn-humans-at-reasoning-20e5e6b91e33?source=rss-579e29a132a8------2)
<!-- BLOG-POST-LIST:END -->

---

## 💻 Tech Stack

**Languages**<br/>
![Python](https://img.shields.io/badge/Python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![TypeScript](https://img.shields.io/badge/TypeScript-%23007ACC.svg?style=for-the-badge&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-%23323330.svg?style=for-the-badge&logo=javascript&logoColor=%23F7DF1E)
![C](https://img.shields.io/badge/C-%2300599C.svg?style=for-the-badge&logo=c&logoColor=white)
![R](https://img.shields.io/badge/R-%23276DC3.svg?style=for-the-badge&logo=r&logoColor=white)

**LLMs, RAG & Agents**<br/>
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LlamaIndex](https://img.shields.io/badge/LlamaIndex-663399?style=for-the-badge&logoColor=white)
![LangFlow](https://img.shields.io/badge/LangFlow-FF4B4B?style=for-the-badge&logoColor=white)
![Langfuse](https://img.shields.io/badge/Langfuse-0A0A0A?style=for-the-badge&logoColor=white)
![Pinecone](https://img.shields.io/badge/Pinecone-000000?style=for-the-badge&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)

**ML & Deep Learning**<br/>
![PyTorch](https://img.shields.io/badge/PyTorch-%23EE4C2C.svg?style=for-the-badge&logo=PyTorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-%23FF6F00.svg?style=for-the-badge&logo=TensorFlow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-%23white.svg?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-%23013243.svg?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-%23150458.svg?style=for-the-badge&logo=pandas&logoColor=white)

**Backend, Data & Deployment**<br/>
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Flask](https://img.shields.io/badge/Flask-%23000.svg?style=for-the-badge&logo=flask&logoColor=white)
![React](https://img.shields.io/badge/React-%2320232a.svg?style=for-the-badge&logo=react&logoColor=%2361DAFB)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-%234ea94b.svg?style=for-the-badge&logo=mongodb&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=for-the-badge&logo=amazonaws&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-%23000000.svg?style=for-the-badge&logo=vercel&logoColor=white)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?style=for-the-badge&logo=mlflow&logoColor=white)
![Git](https://img.shields.io/badge/Git-%23F05033.svg?style=for-the-badge&logo=git&logoColor=white)

---

## Contribution Activity

<div align="center">

<!-- Streak card: public service, currently working -->
[![GitHub Streak](https://streak-stats.demolab.com?user=VedantPandhare&theme=github-dark-blue&hide_border=true&border_radius=10&card_width=496)](https://github.com/VedantPandhare)

<!-- Contribution snake: generated daily by .github/workflows/snake.yml into the "output" branch -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/VedantPandhare/VedantPandhare/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/VedantPandhare/VedantPandhare/output/github-snake.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/VedantPandhare/VedantPandhare/output/github-snake.svg" />
</picture>

</div>

---

<div align="center">

**Working on LLMs, RAG or agents? Let's talk:** [vedant11734@gmail.com](mailto:vedant11734@gmail.com)

[![Profile Views](https://komarev.com/ghpvc/?username=vedantpandhare&color=0e75b6&style=flat-square)](https://github.com/VedantPandhare)

</div>
