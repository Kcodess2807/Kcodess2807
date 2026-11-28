## Arush Karnatak

AI engineer. I build infrastructure and memory for agents, and I'm now working down the
stack into inference serving.

[Portfolio](https://arushk.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arush-karnatak-894bb52a1/) · [X](https://x.com/Kcodess) · [Email](mailto:arushkarnatak1881@gmail.com)

## Projects

**[Graphsight](https://github.com/Kcodess2807/graphsight)**: project memory for coding agents.
Turns a repo's GitHub history into a typed graph, then lets an agent add the team facts
GitHub doesn't hold. Facts can be corrected or retracted, every fact keeps its source, and a
tracer shows what the agent retrieved and what it used. On a pre-registered eval graded by
exact match: no memory 5/22, episodic memory 14/22, graph memory 16/22.
`Python` `LadybugDB` `LangGraph` `MCP` `FastAPI` `React`
· [PyPI](https://pypi.org/project/graphsight/) · [Site](https://trace-rag.vercel.app/) · [Eval](https://github.com/Kcodess2807/graphsight/tree/main/backend/eval)

**[Saadho](https://saadho.arushk.tech)**: AI/ML interview prep, day by day. Live in production.
Give it a role, an interview date and your daily hours, and it builds the plan: 300+ vetted
resources in prerequisite order, interview guides for 200+ companies, and a voice practice
room with four AI colleagues that ends in a scorecard quoting your own words.
`Next.js` `Supabase` `LLM agents` `Realtime voice`

| Project | What it is |
|---|---|
| [SmartFlow](https://github.com/Kcodess2807/SMARTFLOW) | RL traffic-signal control in SUMO. About 55% less average waiting time than a fixed-time controller; extends to a multi-agent 2x2 grid with emergency-vehicle preemption. |
| [Bodhi](https://github.com/Kcodess2807/Bodhi) | Voice-first mock interviewer: adaptive pipeline, RAG over 10K+ chunks, real-time proctoring. |
| [PADHO](https://github.com/Kcodess2807/PADHO) | Hierarchical agent orchestration with RAG, in plain Python with no framework. |
| [venvctl](https://github.com/Kcodess2807/venvctl) | Single-binary Windows CLI for Python virtual environments across PowerShell, CMD and Git Bash. Go. |
| [ReAct-CLI](https://github.com/Kcodess2807/ReaAct-CLI) | A small command-line ReAct loop: reason, act, observe. |

## Open source

**[vllm-project/aibrix](https://github.com/vllm-project/aibrix)**, the control plane for serving vLLM at scale:

| PR | Status |
|---|---|
| [Add a CI smoke test for the standalone docker compose stack](https://github.com/vllm-project/aibrix/pull/3638) | Merged |
| [Run metadata-service via its image entrypoint in standalone compose](https://github.com/vllm-project/aibrix/pull/3627) | Merged |
| [Skip ext_proc on non-inference routes in the local and standalone Envoy configs](https://github.com/vllm-project/aibrix/pull/3534) | Merged |
| [Disable ext_proc on Envoy direct_response routes](https://github.com/vllm-project/aibrix/pull/3656) | Open |
| [Build the gateway-plugins package, not main.go alone](https://github.com/vllm-project/aibrix/pull/3655) | Open |

Bug reports: prefix-cache routing misses in [aibrix](https://github.com/vllm-project/aibrix/issues/3657),
[cross-delivered replies](https://github.com/fetchai/uAgents/issues/976) and an
[unbounded pre-auth read](https://github.com/fetchai/uAgents/issues/977) in fetchai/uAgents,
a deny-mime filter bypass in [projectdiscovery/nuclei](https://github.com/projectdiscovery/nuclei/issues/8306),
and a sync checkpoint regression in [archestra](https://github.com/archestra-ai/archestra/issues/11122).

## Currently learning: inference

How a model is actually served: batching, KV-cache management, quantization and scheduling.
I'm reading [vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang)
and [llama.cpp](https://github.com/ggml-org/llama.cpp), building a small engine with
[tiny-llm](https://github.com/skyzh/tiny-llm), and keeping notes in
[inference-engineering0to100](https://github.com/Kcodess2807/inference-engineering0to100).

## Skills

| | |
|---|---|
| Languages | Python, TypeScript, Go, SQL |
| Agents and LLMs | LangGraph, MCP, RAG, tool-using agents, evals, realtime voice |
| ML | PyTorch, YOLOv8, reinforcement learning (PPO, DQN) |
| Backend and infra | FastAPI, Next.js, React, Supabase, Postgres and pgvector, Docker, Envoy, GCP |

## Background

- Built ML pipelines processing 10,000+ aerial images a day at Kanchan Drones.
- Built a real-time exam-proctoring system holding sub-200ms latency on GCP.
- Shipped a policy-aware RAG chatbot that answers in under a second.
- Taught an 8-week NLP course to 20+ students.

## Activity

<img src="./profile-3d-contrib/profile-night-green.svg" alt="3D contribution graph of the past year." width="100%"/>

<img src="./metrics.plugin.achievements.svg" alt="GitHub achievements." width="100%"/>
