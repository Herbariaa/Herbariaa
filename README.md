<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&amp;weight=600&amp;size=24&amp;duration=3000&amp;pause=800&amp;color=2F81F7&amp;center=true&amp;vCenter=true&amp;width=720&amp;lines=Full-Stack+AI+Engineer;LLM+Apps+%C2%B7+CUDA+Acceleration+%C2%B7+Inference+Serving;Math+background%2C+systems+mindset%2C+AI+in+production" alt="Typing SVG" />

</div>

<h2 align="left">Hi there! 👋 I'm Herbariaa, Full-Stack AI Engineer 💻</h2>

<img src="assets/tech-stack.svg" alt="Tech Stack" width="100%" />

## 👨🏻‍💻 About Me

- I'm a Full-Stack AI Engineer focused on LLM applications (RAG / Agent / LoRA fine-tuning) and algorithm engineering (CUDA / TensorRT / C++ SDK), with production experience in financial asset management scenarios.
- I work across backend, frontend, and deployment, building with **Python, FastAPI, TypeScript, and Astro**.
- I write technical deep dives on [Herbaria's Blog](https://herbaria.blog), covering AI, backend engineering, and the details behind the abstractions.
- I care about the full path from model internals to shipped services—CUDA kernels, inference latency, retrieval quality, and the engineering that keeps them reliable in production.

## 🎯 Current Focus

- RAG retrieval & reranking: semantic chunking + vector retrieval + reranking, Recall@5 improved from 0.72 to 0.86 on a 200-item human-annotated eval set.
- CUDA numerical acceleration: GPU parallelization for batch asset valuation/backtesting, 100k-asset batch reduced from 15min to 2min, peak VRAM from 18GB to 9GB.
- Inference serving: production TensorRT FP16 latency 8.5ms → 4.2ms; public synthetic vLLM serving on RTX 3070 reaches 1,882.3 tok/s at concurrency 8 with 25.60ms p50 TTFT (not a production SLA).
- Quantitative backtesting & optimization: Python multiprocessing, NumPy, C++ extension, objective/constraint modeling.
- Public benchmark: [ai-prod-bench](https://github.com/Herbariaa/ai-prod-bench) — checked-in synthetic results for RTX 3070 / 4090 CUDA, TensorRT, RAG and RTX 3070 vLLM serving, with production references and synthetic measurements kept separate.

## 🛠️ Technologies and Tools I Use

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <strong>Languages</strong>
      <p>
        <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python" height="28" /></a>
        <a href="https://www.java.com/"><img src="https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&amp;logo=openjdk&amp;logoColor=white" alt="Java" height="28" /></a>
        <a href="https://isocpp.org/"><img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&amp;logo=cplusplus&amp;logoColor=white" alt="C++" height="28" /></a>
      </p>
      <p>
        <a href="https://developer.mozilla.org/en-US/docs/Web/JavaScript" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#fff8db;color:#6b5600;text-decoration:none;border:1px solid #eadba4"><img src="https://img.shields.io/badge/JavaScript-fff8db?style=flat" alt="JavaScript" height="20" /></a>
        <a href="https://www.typescriptlang.org/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#fff8db;color:#6b5600;text-decoration:none;border:1px solid #eadba4"><img src="https://img.shields.io/badge/TypeScript-fff8db?style=flat" alt="TypeScript" height="20" /></a>
        <a href="https://go.dev/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/Go-e8f2fb?style=flat" alt="Go" height="20" /></a>
        <a href="https://www.gnu.org/software/bash/manual/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/Shell-e8f2fb?style=flat" alt="Shell" height="20" /></a>
        <a href="https://www.mathworks.com/products/matlab.html" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/MATLAB-e8f2fb?style=flat" alt="MATLAB" height="20" /></a>
        <a href="https://www.r-project.org/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/R-e8f2fb?style=flat" alt="R" height="20" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <strong>LLM &amp; AI</strong>
      <p>
        <a href="https://pytorch.org/"><img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&amp;logo=pytorch&amp;logoColor=white" alt="PyTorch" height="28" /></a>
        <a href="https://www.langchain.com/"><img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&amp;logo=langchain&amp;logoColor=white" alt="LangChain" height="28" /></a>
        <a href="https://en.wikipedia.org/wiki/Retrieval-augmented_generation"><img src="https://img.shields.io/badge/RAG-6F42C1?style=for-the-badge" alt="RAG" height="28" /></a>
      </p>
      <p>
        <a href="https://www.tensorflow.org/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#f1ecfb;color:#4b2f8a;text-decoration:none;border:1px solid #d8c9f0"><img src="https://img.shields.io/badge/TensorFlow-f1ecfb?style=flat" alt="TensorFlow" height="20" /></a>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#f1ecfb;color:#4b2f8a;text-decoration:none;border:1px solid #d8c9f0"><img src="https://img.shields.io/badge/OCR%2Flayout_parsing-f1ecfb?style=flat" alt="OCR/layout parsing" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#f1ecfb;color:#4b2f8a;text-decoration:none;border:1px solid #d8c9f0"><img src="https://img.shields.io/badge/Agent_workflows-f1ecfb?style=flat" alt="Agent workflows" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#f1ecfb;color:#4b2f8a;text-decoration:none;border:1px solid #d8c9f0"><img src="https://img.shields.io/badge/Prompt_engineering-f1ecfb?style=flat" alt="Prompt engineering" height="20" /></span>
        <a href="https://arxiv.org/abs/2305.14314" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#f1ecfb;color:#4b2f8a;text-decoration:none;border:1px solid #d8c9f0"><img src="https://img.shields.io/badge/LoRA%2FQLoRA_fine--tuning-f1ecfb?style=flat" alt="LoRA/QLoRA fine-tuning" height="20" /></a>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#f1ecfb;color:#4b2f8a;text-decoration:none;border:1px solid #d8c9f0"><img src="https://img.shields.io/badge/Vector_retrieval_%2B_reranking-f1ecfb?style=flat" alt="Vector retrieval + reranking" height="20" /></span>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Inference &amp; Acceleration</strong>
      <p>
        <a href="https://developer.nvidia.com/cuda-toolkit"><img src="https://img.shields.io/badge/CUDA-76B900?style=for-the-badge&amp;logo=nvidia&amp;logoColor=white" alt="CUDA" height="28" /></a>
        <a href="https://developer.nvidia.com/tensorrt"><img src="https://img.shields.io/badge/TensorRT_FP16-76B900?style=for-the-badge&amp;logo=nvidia&amp;logoColor=white" alt="TensorRT FP16" height="28" /></a>
        <a href="https://docs.vllm.ai/"><img src="https://img.shields.io/badge/vLLM-FF6F00?style=for-the-badge" alt="vLLM" height="28" /></a>
        <a href="https://isocpp.org/"><img src="https://img.shields.io/badge/C%2B%2B_SDK-00599C?style=for-the-badge&amp;logo=cplusplus&amp;logoColor=white" alt="C++ SDK" height="28" /></a>
      </p>
      <p>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/kernel_fusion-e6f7f7?style=flat" alt="kernel fusion" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/operator_fusion-e6f7f7?style=flat" alt="operator fusion" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/memory_optimization-e6f7f7?style=flat" alt="memory optimization" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/async_copy-e6f7f7?style=flat" alt="async copy" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/dynamic_library_packaging-e6f7f7?style=flat" alt="dynamic library packaging" height="20" /></span>
        <a href="https://pandas.pydata.org/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/Pandas-e8f2fb?style=flat" alt="Pandas" height="20" /></a>
        <a href="https://numpy.org/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/NumPy-e8f2fb?style=flat" alt="NumPy" height="20" /></a>
        <a href="https://docs.python.org/3/library/concurrency.html" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/Python_multiprocessing_%2F_multi--threading-e6f7f7?style=flat" alt="Python multiprocessing / multi-threading" height="20" /></a>
        <a href="https://docs.python.org/3/reference/introduction.html#alternate-implementations" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e6f7f7;color:#0f5e5e;text-decoration:none;border:1px solid #c3e9e8"><img src="https://img.shields.io/badge/PyPy_%2F_CPython-e6f7f7?style=flat" alt="PyPy / CPython" height="20" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <strong>Engineering</strong>
      <p>
        <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" height="28" /></a>
        <a href="https://spring.io/projects/spring-boot"><img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&amp;logo=springboot&amp;logoColor=white" alt="Spring Boot" height="28" /></a>
        <a href="https://vuejs.org/"><img src="https://img.shields.io/badge/Vue3-4FC08D?style=for-the-badge&amp;logo=vuedotjs&amp;logoColor=white" alt="Vue3" height="28" /></a>
        <a href="https://www.docker.com/"><img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker" height="28" /></a>
      </p>
      <p>
        <a href="https://kubernetes.io/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f1fb;color:#1e4f8f;text-decoration:none;border:1px solid #c6d9ef"><img src="https://img.shields.io/badge/Kubernetes-e8f1fb?style=flat" alt="Kubernetes" height="20" /></a>
        <a href="https://developer.mozilla.org/en-US/docs/Glossary/REST" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#fdf0e3;color:#8a4b08;text-decoration:none;border:1px solid #f1d8bd"><img src="https://img.shields.io/badge/RESTful_API-fdf0e3?style=flat" alt="RESTful API" height="20" /></a>
        <a href="https://vite.dev/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/Vite-e8f2fb?style=flat" alt="Vite" height="20" /></a>
        <a href="https://astro.build/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/Astro-e8f2fb?style=flat" alt="Astro" height="20" /></a>
        <a href="https://tailwindcss.com/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/Tailwind_CSS-e8f2fb?style=flat" alt="Tailwind CSS" height="20" /></a>
        <a href="https://developer.mozilla.org/en-US/docs/Web" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f2fb;color:#1f4e79;text-decoration:none;border:1px solid #c9def2"><img src="https://img.shields.io/badge/JavaScript%2FHTML%2FCSS-e8f2fb?style=flat" alt="JavaScript/HTML/CSS" height="20" /></a>
        <a href="https://prometheus.io/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f1fb;color:#1e4f8f;text-decoration:none;border:1px solid #c6d9ef"><img src="https://img.shields.io/badge/Prometheus%2FGrafana-e8f1fb?style=flat" alt="Prometheus/Grafana" height="20" /></a>
        <a href="https://git-scm.com/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#e8f1fb;color:#1e4f8f;text-decoration:none;border:1px solid #c6d9ef"><img src="https://img.shields.io/badge/Git-e8f1fb?style=flat" alt="Git" height="20" /></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Data &amp; Storage</strong>
      <p>
        <a href="https://www.mysql.com/"><img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&amp;logo=mysql&amp;logoColor=white" alt="MySQL" height="28" /></a>
        <a href="https://redis.io/"><img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&amp;logo=redis&amp;logoColor=white" alt="Redis" height="28" /></a>
        <a href="https://milvus.io/"><img src="https://img.shields.io/badge/Milvus-00A1EA?style=for-the-badge" alt="Milvus" height="28" /></a>
        <a href="https://github.com/facebookresearch/faiss"><img src="https://img.shields.io/badge/FAISS-0467DF?style=for-the-badge" alt="FAISS" height="28" /></a>
        <a href="https://www.elastic.co/elasticsearch"><img src="https://img.shields.io/badge/Elasticsearch-00BFB3?style=for-the-badge&amp;logo=elasticsearch&amp;logoColor=white" alt="Elasticsearch" height="28" /></a>
      </p>
      <p>
        <a href="https://dev.mysql.com/doc/refman/8.4/en/partitioning.html" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#fdecec;color:#8b2e2e;text-decoration:none;border:1px solid #f2caca"><img src="https://img.shields.io/badge/MySQL_partitioning-fdecec?style=flat" alt="MySQL partitioning" height="20" /></a>
        <a href="https://redis.io/solutions/caching/" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#fdecec;color:#8b2e2e;text-decoration:none;border:1px solid #f2caca"><img src="https://img.shields.io/badge/Redis_caching-fdecec?style=flat" alt="Redis caching" height="20" /></a>
        <a href="https://milvus.io/docs/index.md" style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#fdecec;color:#8b2e2e;text-decoration:none;border:1px solid #f2caca"><img src="https://img.shields.io/badge/vector_indexing-fdecec?style=flat" alt="vector indexing" height="20" /></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <strong>Math &amp; Optimization</strong>
      <p>
        <a href="https://en.wikipedia.org/wiki/Convex_optimization"><img src="https://img.shields.io/badge/Convex_Opt.-2F648F?style=for-the-badge" alt="Convex Opt." height="28" /></a>
        <a href="https://en.wikipedia.org/wiki/Nonlinear_programming"><img src="https://img.shields.io/badge/Nonlinear_Opt.-356A93?style=for-the-badge" alt="Nonlinear Opt." height="28" /></a>
        <a href="https://en.wikipedia.org/wiki/Stochastic_dynamic_programming"><img src="https://img.shields.io/badge/DP_%26_Stochastic_Opt.-3D6D8C?style=for-the-badge" alt="DP &amp; Stochastic Opt." height="28" /></a>
        <a href="https://en.wikipedia.org/wiki/Numerical_analysis"><img src="https://img.shields.io/badge/Numerical_Analysis-4E7186?style=for-the-badge" alt="Numerical Analysis" height="28" /></a>
      </p>
      <p>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#eef1f5;color:#334155;text-decoration:none;border:1px solid #d5dde8"><img src="https://img.shields.io/badge/Robust_Estimation-eef1f5?style=flat" alt="Robust Estimation" height="20" /></span>
        <span style="display:inline-block;padding:2px 8px;margin:2px 4px 2px 0;font-size:12px;line-height:1.4;border-radius:999px;background:#eef1f5;color:#334155;text-decoration:none;border:1px solid #d5dde8"><img src="https://img.shields.io/badge/model_abstraction_to_objective_%2B_constraints-eef1f5?style=flat" alt="model abstraction to objective + constraints" height="20" /></span>
      </p>
    </td>
  </tr>
</table>

## 🚀 Featured Projects

| Project | What it does | Stack |
| --- | --- | --- |
| **[ai-prod-bench](https://github.com/Herbariaa/ai-prod-bench)** | Reproducible synthetic benchmarks for CUDA asset backtest, TensorRT FP16 risk MLP, Chinese RAG reranking and OpenAI-compatible vLLM serving. RTX 3070 vLLM serving (1,882.3 tok/s at concurrency 8) and RTX 4090 CUDA / TensorRT reruns are checked in; `prodbench-rag-report` (v0.3.0) recomputes paired bootstrap CI and exact McNemar tests from committed per-query results. Production references and synthetic results stay separate. | Python · CUDA · TensorRT · RAG · vLLM |
| **[docrag](https://github.com/Herbariaa/docrag)** | Evaluable, citation-first Chinese RAG toolkit v0.6.0 — structure-aware chunking, BM25 + hashed-vector RRF, optional BGE embedding and cross-encoder A/B, FAISS and Milvus index backends, JSON index persistence, PDF layout parsing with page + bbox citations, cited answers, FastAPI and a Recall@K / MRR benchmark (54 tests). | Python · BM25 · RRF · BGE · FAISS · Milvus · PyMuPDF · FastAPI |
| **[invest-opt-engine](https://github.com/Herbariaa/invest-opt-engine)** | Constrained mean-variance optimizer v0.3.0: FISTA plus Python / C++17 parity for budget and box constraints, OSQP for sector exposure ceilings and a total L1 turnover cap, covariance shrinkage, risk-aversion frontier scan, FastAPI and vectorized walk-forward backtest. | Python · C++17 · OSQP · FISTA · FastAPI |
| **[agent-guard](https://github.com/Herbariaa/agent-guard)** | Runtime guardrails for tool-calling agents v0.3.0: risk-aware policy, fail-closed approval, budgets, sync / async runtimes with hard per-tool timeouts, explicit idempotent retries, redacted JSONL audit traces and a LangGraph interrupt approval example (74 tests). | Python · asyncio · LangGraph · JSONL |
| **[finetune-lab](https://github.com/Herbariaa/finetune-lab)** | QLoRA lab for Qwen2.5-0.5B-Instruct v0.2.0: local Alpaca / Dolly adapters, contamination checks, answer-only loss, EM / Token F1, optional BERTScore / LLM-judge interfaces, and a real AutoDL RTX 4090 training + generation-eval smoke on synthetic examples. RTX 3070 reproduction is still pending in Issue #1. | Python · PyTorch · PEFT · QLoRA · BERTScore |
| **[militai-gateway](https://github.com/Herbariaa/militai-gateway)** | Spring Boot gateway v0.4.0: tool registry, MySQL call records, Redis / in-memory rate limiting, tool proxying with timeout / retry / error mapping, API key / HS256 JWT whitelist auth, Prometheus metrics and a Grafana dashboard (20 tests). Kubernetes manifests and alerting rules remain open. | Java 17 · Spring Boot · MySQL · Redis · Prometheus · Grafana |
| **[Any2MD](https://www.militai.top/projects/any2md)** · [Code](https://github.com/Herbariaa/any2md) | Converts DOCX, PDF and images to Markdown right in the browser (files never leave the device); the local installer adds OCR, speech transcription and video support. | Python · FastAPI · RapidOCR · faster-whisper · browser-native |
| **[Herbaria's Blog](https://herbaria.blog)** · [Code](https://github.com/Herbariaa/Herbariaa_blog) | A personal technical blog with deep dives into Python, AI, and backend engineering, built on a customized Astro site. | Astro · TypeScript · Tailwind CSS |
| **[MilitAI](https://www.militai.top)** · [Code](https://github.com/Herbariaa/MilitAI) | **Militate against the odds** — a long-term open-source AI lab: an eight-project matrix, four browser-native demos, reproducible benchmarks and a public build-in-the-open process. | Vue 3 · Vite · TypeScript · Tailwind CSS |

> The personal open-source projects above use synthetic demo data. My company work is not open-sourced; the three production metrics are documented as public case studies with a clear production-vs-synthetic boundary: [CUDA backtest](https://herbaria.blog/posts/403-cuda-backtest-benchmark/), [TensorRT FP16](https://herbaria.blog/posts/404-tensorrt-fp16-accuracy-regression/) and [RAG reranking](https://herbaria.blog/posts/405-rag-recall-evaluation/).

## 📝 Technical Writing

- [CUDA backtest 15min→2min: making a production metric reproducible](https://herbaria.blog/posts/403-cuda-backtest-benchmark/) — fused kernel, coalesced access, CPU/CUDA parity, and why the public repo does not invent GPU numbers
- [TensorRT FP16 halves latency while AUC moves by 0.001](https://herbaria.blog/posts/404-tensorrt-fp16-accuracy-regression/) — ONNX export, FP16 engine, latency distribution and AUC regression on one fixed test set
- [RAG Recall@5 0.72→0.86: 200 queries, rerank gains and failure analysis](https://herbaria.blog/posts/405-rag-recall-evaluation/) — paired bootstrap CI, exact McNemar test, candidate-pool misses, the latency cost of reranking, and an offline `prodbench-rag-report` CLI that recomputes the statistics from committed per-query JSON
- [Building an evaluable Chinese RAG from scratch: real gains from chunking, RRF and reranking](https://herbaria.blog/posts/400-docrag-rag-evaluation/) — why a one-hit improvement at Recall@3 is still worth reporting, and what the benchmark does not prove
- [The same constrained optimization problem, written in Python and C++](https://herbaria.blog/posts/401-invest-opt-engine-python-cpp/) — exact box+simplex projection, FISTA with adaptive restart, cross-language parity checks, and the conditions behind the example speedup (the current repo reports 6.31× median on M4 Pro; general constraints route through OSQP)
- [Five gates before an agent calls a tool](https://herbaria.blog/posts/402-agent-guard-tool-calling/) — policy, fail-closed approval, budgets, idempotent retries, redacted audit traces, hard per-tool timeouts in the async runtime and a LangGraph approval example (v0.3.0)

## 🤝 Let's Get Connected

<div align="left">
  <img src="./assets/connect-caption.svg" width="49" height="16" alt="Connect" />
</div>

<p align="left">
  <a href="https://github.com/Herbariaa"><img src="https://img.shields.io/badge/GitHub-Herbariaa-24292f?style=flat-square&amp;logo=github&amp;logoColor=white&amp;labelColor=24292f" alt="GitHub: Herbariaa" /></a>
  <a href="mailto:dclls@foxmail.com"><img src="https://img.shields.io/badge/Email-dclls%40foxmail.com-c2410c?style=flat-square&amp;labelColor=c2410c" alt="Email: dclls@foxmail.com" /></a>
  <a href="https://www.youtube.com/@Herbariaa"><img src="https://img.shields.io/badge/YouTube-%40Herbariaa-ff0000?style=flat-square&amp;logo=youtube&amp;logoColor=white&amp;labelColor=ff0000" alt="YouTube: @Herbariaa" /></a>
  <a href="https://x.com/Herbaria_"><img src="https://img.shields.io/badge/X-Herbaria__-000000?style=flat-square&amp;logo=x&amp;logoColor=white&amp;labelColor=000000" alt="X: Herbaria_" /></a>
  <a href="https://space.bilibili.com/651073865"><img src="https://img.shields.io/badge/Bilibili-651073865-00A1D6?style=flat-square&amp;logo=bilibili&amp;logoColor=white&amp;labelColor=FB7299" alt="Bilibili: 651073865" /></a>
  <span><img src="https://img.shields.io/badge/WeChat%3A%20AiHa1bara-07c160?style=flat-square&amp;logo=wechat&amp;logoColor=white&amp;labelColor=07c160" alt="WeChat: AiHa1bara" /></span>
</p>

<div align="left">
  <img src="./assets/live-projects-caption.svg" width="72" height="16" alt="Live Projects" />
</div>

<p align="left">
  <a href="https://herbaria.blog"><img src="https://img.shields.io/badge/Herbaria%27s_Blog-herbaria.blog-6D28D9?style=flat-square&amp;logo=astro&amp;logoColor=white&amp;labelColor=4C1D95" alt="Herbaria's Blog: herbaria.blog" /></a>
  <a href="https://www.militai.top"><img src="./assets/militai-badge.svg" width="110" height="20" alt="MilitAI: militai.top" /></a>
  <a href="https://www.militai.top/projects/any2md"><img src="https://img.shields.io/badge/Any2MD-Live_Demo-3a4b5c?style=flat-square&amp;logoColor=white&amp;labelColor=24292f" alt="Any2MD: Live Demo" /></a>
</p>

## 📊 Contributions

<table width="100%">
  <tr>
    <td width="100%" valign="top">
      <img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Herbariaa&amp;theme=github_dark" width="100%" style="display:block;height:auto" alt="GitHub repositories per language" />
    </td>
  </tr>
  <tr>
    <td colspan="1" align="center">
      <img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Herbariaa&amp;theme=github_dark" width="100%" style="display:block;height:auto" alt="GitHub profile details summary" />
    </td>
  </tr>
</table>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/bonsai-dark.svg" />
    <img src="assets/bonsai-light.svg" width="600" alt="My bonsai, grown from my GitHub activity" />
  </picture>
</p>
