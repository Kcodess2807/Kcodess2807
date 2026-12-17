## Arush Karnatak

AI engineer. I build infrastructure and memory for agents, and I'm now working down the
stack into inference serving.

[Portfolio](https://arushk.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/arush-karnatak-894bb52a1/) · [X](https://x.com/Kcodess) · [Email](mailto:arushkarnatak1881@gmail.com)

## Open source

I work mostly on LLM serving and the infrastructure around it: gateways, KV-cache-aware
routing, and the controllers that run training and inference on Kubernetes.

<!-- OSS:START -->
**12 merged and 3 open pull requests, plus 38 issues, across 19 projects**, including [vllm](https://github.com/vllm-project/vllm), [nuclei](https://github.com/projectdiscovery/nuclei), [jaeger](https://github.com/jaegertracing/jaeger). Updated daily.

| Project | Pull request | Status |
|---|---|---|
| [agentrail-co/software-factory](https://github.com/agentrail-co/software-factory) · ★ 100 | [Clamp an execution gate's timeout to what a timer can hold](https://github.com/agentrail-co/software-factory/pull/220) | Merged |
| [agentrail-co/software-factory](https://github.com/agentrail-co/software-factory) · ★ 100 | [Listen for the scheduler's stop once, not once per idle poll](https://github.com/agentrail-co/software-factory/pull/219) | Merged |
| [agentrail-co/software-factory](https://github.com/agentrail-co/software-factory) · ★ 100 | [Key cached execution results by the runner they ran in](https://github.com/agentrail-co/software-factory/pull/154) | Merged |
| [agentrail-co/software-factory](https://github.com/agentrail-co/software-factory) · ★ 100 | [Read .factory/ at the base revision in gate run --base](https://github.com/agentrail-co/software-factory/pull/153) | Merged |
| [agentrail-co/software-factory](https://github.com/agentrail-co/software-factory) · ★ 100 | [Add factory doctor preflight diagnostics](https://github.com/agentrail-co/software-factory/pull/152) | Merged |
| [vllm-project/aibrix](https://github.com/vllm-project/aibrix) · ★ 5.3k | [Retry Envoy's local reply in the concurrent ModelAdapter e2e wait](https://github.com/vllm-project/aibrix/pull/3850) | Merged |
| [kgateway-dev/kgateway](https://github.com/kgateway-dev/kgateway) · ★ 5.8k | [Sort ext auth headersToAdd keys](https://github.com/kgateway-dev/kgateway/pull/15177) | Merged |
| [gemaraproj/go-gemara](https://github.com/gemaraproj/go-gemara) · ★ 7 | [Open file:///C:/ and file://localhost/ URIs](https://github.com/gemaraproj/go-gemara/pull/169) | In review |
| [gemaraproj/go-gemara](https://github.com/gemaraproj/go-gemara) · ★ 7 | [Fix readme conversion examples and cue module version](https://github.com/gemaraproj/go-gemara/pull/168) | In review |
| [ossf/oss-crs](https://github.com/ossf/oss-crs) · ★ 240 | [Follow a changed crs source.url in an existing checkout](https://github.com/ossf/oss-crs/pull/578) | In review |

[All 15 pull requests →](https://github.com/search?q=is%3Apr+is%3Apublic+author%3AKcodess2807+-user%3AKcodess2807+-org%3AAIGravity+created%3A%3E%3D2026-11-01&type=pullrequests)

| Project | Issue | Status |
|---|---|---|
| [ardia-browser/ardia](https://github.com/ardia-browser/ardia) · ★ 4.5k | [Site: every ardia.dev request waits ~0.3 s at the server via the Singapore edge, and…](https://github.com/ardia-browser/ardia/issues/10073) | Open |
| [kubernetes-sigs/gateway-api-inference-extension](https://github.com/kubernetes-sigs/gateway-api-inference-extension) · ★ 816 | [A request body over 10 MiB fails the ext_proc stream instead of returning 413](https://github.com/kubernetes-sigs/gateway-api-inference-extension/issues/3101) | Open |
| [kubeflow/sdk](https://github.com/kubeflow/sdk) · ★ 170 | [update_trainjob_status drops the final report when it comes within 5s of the last one, so…](https://github.com/kubeflow/sdk/issues/1027) | Open |
| [ai-dynamo/dynamo](https://github.com/ai-dynamo/dynamo) · ★ 8.7k | [ext-proc epp ignores RequestTrailers, so a request with trailers is never routed in…](https://github.com/ai-dynamo/dynamo/issues/20164) | Open |
| [llm-d/llm-d-router](https://github.com/llm-d/llm-d-router) · ★ 511 | [Drop extra allocations in TokensToKVBlockKeys](https://github.com/llm-d/llm-d-router/issues/5005) | Open |
| [llm-d/llm-d-router](https://github.com/llm-d/llm-d-router) · ★ 511 | [Guard the trace logs on the evict path with Enabled()](https://github.com/llm-d/llm-d-router/issues/5004) | Resolved |
| [vllm-project/aibrix](https://github.com/vllm-project/aibrix) · ★ 5.3k | [Every async POST /v1/videos returns 503 in standalone (local) mode, because static…](https://github.com/vllm-project/aibrix/issues/3764) | Closed |
| [jaegertracing/jaeger](https://github.com/jaegertracing/jaeger) · ★ 23.5k | [ai gateway appends acp tool_call_update rawInput as another TOOL_CALL_ARGS delta, so the…](https://github.com/jaegertracing/jaeger/issues/10361) | Open |
| [kubeflow/trainer](https://github.com/kubeflow/trainer) · ★ 2.3k | [model initializer: huggingface allow_patterns skip chat_template.jinja, so recent chat…](https://github.com/kubeflow/trainer/issues/4595) | Resolved |
| [kgateway-dev/kgateway](https://github.com/kgateway-dev/kgateway) · ★ 5.8k | [ext auth: httpService headersToAdd is translated in random map order, so identical input…](https://github.com/kgateway-dev/kgateway/issues/15176) | Resolved |

[All 38 issues →](https://github.com/search?q=is%3Aissue+is%3Apublic+author%3AKcodess2807+-user%3AKcodess2807+-org%3AAIGravity+created%3A%3E%3D2026-11-01&type=issues)
<!-- OSS:END -->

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
