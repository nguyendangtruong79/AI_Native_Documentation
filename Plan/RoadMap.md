# Lộ trình AI-Native Fullstack Orchestrator: From Zero to Hero

> [!NOTE]
> - **Vai trò đồng hành:** AI-Native Engineering Mentor
> - **Hồ sơ học viên:** Beginner / Intern — **Full-Time** (Tuần 1–8), sau đó **Part-Time song song khi đi thực tập/đi làm** (Phase 5–6)
> - **Tech Stack chính:** **JavaScript / TypeScript** (Frontend, Fullstack Web, Node.js, MCP) + **Python** (AI Pipelines, FastAPI, Pydantic, RAG, Automated Evals)
> - **Hệ sinh thái AI chính để học sâu:** **Claude** (Messages API, Agent SDK, Claude Code, MCP) — vì 2 chứng chỉ mục tiêu đều kiểm tra tình huống thực tế trên sản phẩm Claude
> - **Chứng chỉ mục tiêu:**
>   - **Claude Certified Developer – Professional (CCDV-P)**
>   - **Claude Certified Architect – Professional (CCAR-P)**
>   - Mốc trung gian: **Developer – Foundations (CCDV-F)** và **Architect – Foundations (CCAR-F)**
> - **Đích đến cuối cùng:** **Tool-Agnostic Orchestrator** — làm chủ *nguyên lý* đủ sâu để dùng **bất kỳ AI tool / model / provider nào** một cách hiệu quả, đo lường được và an toàn
> - **Thời lượng:** **8 tuần Full-Time** (Phase 1–4) + **~24 tuần Part-Time** (Phase 5–6)

---

## 0. Kỳ vọng thực tế về chứng chỉ (Đọc trước khi bắt đầu)

> [!WARNING]
> CCDV-P và CCAR-P là chứng chỉ **cấp Professional** dành cho kỹ sư đã có kinh nghiệm production:
> - **CCDV-P:** hướng tới Senior/Staff Engineer, Platform/SRE; khuyến nghị đã **đưa ít nhất 1 tool-using agent lên production** (không chỉ chatbot/summarizer), có nền tảng observability, CI/CD với eval gates, môi trường multi-tenant.
> - **CCAR-P:** hướng tới người có **3+ năm kiến trúc hệ thống/platform** và **6+ tháng vận hành Claude trên production**.
>
> Vì vậy lộ trình chia 3 mốc rõ ràng thay vì hứa hẹn "8 tuần thi đỗ Professional":

| Mốc | Thời điểm | Mục tiêu |
| :--- | :--- | :--- |
| **Mốc 1 — Foundations-Ready** | Hết Phase 4 (Tuần 8) | Sẵn sàng thi **CCDV-F** (và ôn **CCAR-F**); Portfolio đã chạm đủ 8 domain của CCDV-P ở mức thực hành |
| **Mốc 2 — Professional-Ready** | Hết Phase 5 (~4–5 tháng sau Mốc 1) | Có **bằng chứng production thật** (từ thực tập/dự án) → thi **CCDV-P**, sau đó **CCAR-P** |
| **Mốc 3 — Tool-Agnostic Hero** | Hết Phase 6 | Chuyển giao toàn bộ năng lực sang **bất kỳ AI tool nào**, chứng minh bằng số liệu eval đa model |

> [!NOTE]
> Thông tin domain & tỷ trọng dưới đây lấy theo Exam Guide **v1.1 (hiệu lực 07/12/2026)** được tổng hợp từ các nguồn bên thứ ba. **Luôn đối chiếu lại Exam Guide chính thức của Anthropic trước khi đăng ký thi.**

---

## 1. Tư duy cốt lõi: Từ "Implementer" sang "Orchestrator"

| Góc nhìn | Implementer (Truyền thống) | Vibe Coder (Bẫy Beginner) | AI-Native Orchestrator (Mục tiêu) |
| :--- | :--- | :--- | :--- |
| **Vai trò chính** | Tự tay gõ mọi dòng code từ đầu | Ra lệnh mơ hồ rồi copy-paste không đọc | **Kiến trúc sư + Người điều phối + Người kiểm định** |
| **Trước khi code** | Nghĩ sơ rồi bắt tay code luôn | Gõ 1 câu prompt dài mong AI làm hết | Viết **Spec rõ ràng**, định nghĩa **Contract/Types**, chia task nhỏ |
| **Cách làm việc với AI** | Dùng AI như Google/autocomplete | Để AI tự sửa lung tung tới khi hết lỗi | Thiết kế **Context, Rules, Skills, Workflows** để AI làm đúng ngay từ đầu |
| **Kiểm soát chất lượng** | Tự test thủ công hoặc viết test sau | Nhìn UI thấy chạy là xong | **Verification-First:** Type-safety (TS/Pydantic), Automated Tests, Diff Audit, AI Evals |
| **Hiểu biết nền tảng** | Sâu cú pháp, chậm khi mở rộng stack | Mù kiến trúc, chết đứng khi gặp bug lạ | Nắm chắc **nguyên lý hệ thống** (HTTP, DB, Async, Security, LLM) để đọc-hiểu và phán xét đúng |
| **Quan hệ với công cụ** | Gắn chặt 1 IDE/1 thói quen | Phụ thuộc 1 tool, đổi tool là "mất nghề" | **Tool-Agnostic:** nguyên lý chung + lớp chuẩn mở (MCP, Skills, `AGENTS.md`) + Eval để chọn tool bằng số liệu |

> [!IMPORTANT]
> **Châm ngôn của Orchestrator:** AI có thể viết 80–90% dòng code, nhưng **bạn chịu trách nhiệm 100%** cho kiến trúc, tính đúng đắn, bảo mật và trải nghiệm người dùng.

### Chiến lược "Deep then Wide" (Học sâu 1 hệ sinh thái → Chuyển giao sang mọi tool)
1. **Deep (Phase 1–5):** Học sâu **Claude** đến mức thi được chứng chỉ Professional — hiểu tận gốc API, agent loop, context, tool use, MCP, evals, guardrails.
2. **Abstract (xuyên suốt):** Mỗi kỹ năng đều ghi lại dưới dạng **nguyên lý chung** trong `Doc/` và **chuẩn mở** trong `skills/` — không khóa chặt vào 1 vendor.
3. **Wide (Phase 6):** Áp dụng cùng nguyên lý lên các AI tool/model khác và **chọn tool bằng Eval**, không bằng cảm giác.

---

## 2. Bản đồ 6 Phases

```mermaid
flowchart LR
    P1["Phase 1 (Tuần 1-2)\nOrchestrator Mindset &\nSpec-Driven + Claude Code"] --> P2["Phase 2 (Tuần 3-4)\nClaude API, Tools\n& Hybrid RAG"]
    P2 --> P3["Phase 3 (Tuần 5-6)\nAgents, MCP &\nAgent Fleet Ops"]
    P3 --> P4["Phase 4 (Tuần 7-8)\nEvals, Security,\nProduction & Capstone"]
    P4 --> M1{{"Mốc 1\nCCDV-F / CCAR-F"}}
    M1 --> P5["Phase 5 (Part-Time 18 tuần)\nProfessional Track:\nProduction Ops & Architecture"]
    P5 --> M2{{"Mốc 2\nCCDV-P → CCAR-P"}}
    M2 --> P6["Phase 6 (Part-Time 6 tuần)\nTool-Agnostic Mastery"]
    P6 --> M3{{"Mốc 3\nAny-AI-Tool Hero"}}
```

| Phase | Thời lượng | Chuyển hóa năng lực | Trọng tâm | Dự án thực chiến (`App/`) | Tài liệu chi tiết |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Phase 1** | Tuần 0 (Pre-work) + Tuần 1–2 (Ngày 1–10) · Full-Time | Zero → Intern Orchestrator | Nền tảng LLM & họ model Claude, Git/CLI, TS/JS + Python essentials, Context Engineering (`CLAUDE.md`/`AGENTS.md`), Spec-Driven Dev, Verification-First, Skills & Hooks | **Fullstack Learning & Spec Tracker** | [Phase1_Foundations_and_AI_Workflow.md](./Phase1_Foundations_and_AI_Workflow.md) |
| **Phase 2** | Tuần 3–4 (Ngày 11–20) · Full-Time | Intern → Junior AI-Native Fullstack | Claude Messages API, Streaming, Structured Outputs, Tool Use loop, Prompt Caching, RAG vs Agentic Search, Hybrid RAG + Citations | **AI Study Copilot Fullstack** | [Phase2_Building_AI_Features.md](./Phase2_Building_AI_Features.md) |
| **Phase 3** | Tuần 5–6 (Ngày 21–30) · Full-Time | Junior → Proficient System Orchestrator | Workflow vs Agent, Claude Agent SDK & Subagents, Durable Execution, Memory/Compaction, HITL, MCP Server (local + remote), FinOps (Caching, Routing, Telemetry), **Agent Fleet Ops** với Claude Code | **AI Engineering Orchestrator + MCP Server** | [Phase3_Agents_MCP_and_Automation.md](./Phase3_Agents_MCP_and_Automation.md) |
| **Phase 4** | Tuần 7–8 (Ngày 31–40) · Full-Time | Proficient → Foundations-Ready | Evals (Golden Set, Judge Calibration, CI Gates, Batch API), Guardrails & Security, Observability (SLI/SLO), Incident Drill, Governance & ADR, Capstone | **Capstone End-to-End** + Mock Exam Foundations | [Phase4_Evals_Production_and_Capstone.md](./Phase4_Evals_Production_and_Capstone.md) |
| **Phase 5** | 18 tuần · Part-Time | Foundations → **Professional** | Reliability at scale, Production MCP & Change Mgmt, Incident Response, Online Evals, Identity/Secrets/Audit, **Deployment Surface (Bedrock/Vertex/Foundry), Managed Agents & Compliance**, Governance, Stakeholder & Lifecycle | **Production Evidence Pack** (từ thực tập/dự án thật) | [Phase5_Professional_Certification_Track.md](./Phase5_Professional_Certification_Track.md) |
| **Phase 6** | 6 tuần · Part-Time | Professional → **Tool-Agnostic Hero** | Concept Map đa tool, `AGENTS.md` + MCP + Skills portable, Provider Adapter, Cross-Model Eval, Transfer Drills | **Model-Agnostic Capstone v2** + Tool Selection Report | [Phase6_Tool_Agnostic_Mastery.md](./Phase6_Tool_Agnostic_Mastery.md) |

---

## 3. Bản đồ Chứng chỉ (Certification Coverage Map)

### 3.1 CCDV-P — Claude Certified Developer – Professional

> Định dạng tham khảo: 70 câu (60 tính điểm) · 120 phút · điểm đạt 720/1000 · câu hỏi tình huống (single/multiple-response).

| # | Domain (tỷ trọng) | Học nền tảng ở | Đào sâu Professional ở |
| :---: | :--- | :--- | :--- |
| 1 | **Advanced Agent Architecture & Orchestration** (17%) — multi-agent, subagents, context isolation, durable execution, memory/compaction, tool catalog lớn | Phase 3 (Ngày 21–23) | Phase 5 (Module A, I) |
| 2 | **Production Integration, Reliability & Knowledge Grounding** (20%) — retries/circuit breaker, rate limit, queue/backpressure, batch, multi-tenant quotas, MCP production, versioning, agentic search vs RAG | Phase 2 (Ngày 11, 16–17), Phase 3 (Ngày 23–25), Phase 4 (Ngày 34) | Phase 5 (Module A, B, I) |
| 3 | **Observability & Production Monitoring** (12%) — traces, token/cost/cache metrics, SLI/SLO, alerts, drift, sampling | Phase 4 (Ngày 34) | Phase 5 (Module C) |
| 4 | **Advanced Debugging & Incident Response** (10%) — lỗi multi-turn/multi-agent/non-deterministic, triage, rollback, postmortem → regression eval | Phase 1 (`debug-root-cause`), Phase 4 (Ngày 39) | Phase 5 (Module C) |
| 5 | **Evaluation Engineering & QA** (12%) — golden sets, regression, CI gates, LLM-as-judge calibration, A/B online | Phase 4 (Ngày 31–32) | Phase 5 (Module D) |
| 6 | **Cost & Latency Optimization at Scale** (8%) — routing/cascade, caching, batch vs realtime, per-tenant budget, TTFT, effort tuning | Phase 2 (Ngày 13, 15), Phase 3 (Ngày 26), Phase 4 (Ngày 32 — Batch API) | Phase 5 (Module B) |
| 7 | **Runtime Guardrails & Production Security** (11%) — guardrails nhiều lớp, PII, hooks policy, sandbox, prompt injection, tool/memory poisoning, identity, secrets, audit | Phase 4 (Ngày 33) | Phase 5 (Module E) |
| 8 | **Agent Fleet Operations for Software Delivery** (10%) — parallel agents + worktrees, AI code review shadow-mode, unattended agents, managed settings, MCP allowlists | Phase 1 (Ngày 5), Phase 3 (Ngày 27–29) | Phase 5 (Module F) |

### 3.2 CCAR-P — Claude Certified Architect – Professional

| # | Domain (tỷ trọng v1.1) | Học nền tảng ở | Đào sâu Professional ở |
| :---: | :--- | :--- | :--- |
| 1 | **Solution Design & Architecture** (18%) — bài toán vận hành, người dùng, ranh giới hệ thống, quyền quyết định, thước đo thành công, ràng buộc | Phase 1 (Ngày 4 — Spec), Phase 4 (Ngày 35 — Capstone Design), Phase 3 (Ngày 22 — chọn runtime) | Phase 5 (Module G, I) |
| 2 | **Claude Models, Prompting & Context Engineering** (13%) | Phase 1 (Ngày 1, 3), Phase 2 | Phase 5 (Module G) |
| 3 | **Integration** (21%) — hệ thống xung quanh, interfaces, permissions, data flows, tools/APIs/MCP, failure & recovery | Phase 2, Phase 3 | Phase 5 (Module A, B) |
| 4 | **Evaluation, Testing & Optimization** (17%) | Phase 4 | Phase 5 (Module D) |
| 5 | **Governance, Safety & Risk Management** (16%) — sở hữu quyền truy cập dữ liệu, approved use, incident handling, human escalation | Phase 4 (Ngày 32, 33, 35) | Phase 5 (Module D, E, H, I) |
| 6 | **Stakeholder Communication & Lifecycle Management** (7%) — chuyển rủi ro/giá trị kỹ thuật thành quyết định, discovery, release, change control | Phase 4 (Ngày 35, 39, 40) | Phase 5 (Module H) |
| 7 | **Developer Productivity & Operational Enablement** (8%) — chuẩn làm việc cho team, tài liệu, support path, rollout checks | `skills/` xuyên suốt, Phase 3 (Ngày 27) | Phase 5 (Module F) |

---

## 4. Phân vai 2 ngôn ngữ (Polyglot Strategy)

- **JavaScript / TypeScript:**
  - Frontend & Fullstack UI (React/Vite hoặc Next.js, Streaming UI).
  - Type-safe API contracts (`TypeScript` + `Zod`), Node.js tooling, **MCP Server (TS SDK)**, Anthropic TypeScript SDK.
- **Python:**
  - Backend AI Service (`FastAPI` + `Pydantic`), quản lý môi trường bằng `uv` / `venv`.
  - Anthropic Python SDK, **Claude Agent SDK**, Embeddings, Hybrid RAG pipelines, **Automated AI Evals** & Agent orchestration.
- **Cầu nối Fullstack:** REST/JSON API + OpenAPI schema + Server-Sent Events (SSE) + MCP.
- **Lớp trừu tượng Provider (từ Phase 3, hoàn thiện ở Phase 6):** mọi lời gọi LLM đi qua 1 interface nội bộ → đổi model/provider không phải sửa business logic.

---

## 5. Nhịp học hàng ngày (Daily Orchestrator Rhythm)

| Chặng | Giai đoạn | Hoạt động cụ thể |
| :---: | :--- | :--- |
| **1** | **Architect & Spec** | Học nguyên lý cốt lõi, đọc docs/code mẫu, vẽ sơ đồ luồng dữ liệu, viết Spec & Acceptance Criteria trước khi giao việc cho AI. |
| **2** | **Orchestrate & Verify** | Điều phối AI sinh code theo từng mảnh nhỏ (TS/Python), đọc kỹ mọi `git diff`, chạy Automated Tests, debug theo nguyên nhân gốc. |
| **3** | **Document & Skill-Up** | Ghi kiến thức vào `Doc/` (bằng lời của bạn), đóng gói prompt/checklist vào `skills/`, cập nhật `Plan/Progress_Log.md`, commit Git sạch. |
| **+** | **Exam Drill (15 phút)** | Gắn bài học hôm nay vào **domain chứng chỉ** tương ứng (mục 3) và tự trả lời 1–2 câu hỏi tình huống: *"Nếu là production, bạn chọn phương án nào và vì sao?"* |

### Vòng lặp 5 bước của Orchestrator (S-D-O-V-R)
1. **Spec:** Chốt bài toán, Input/Output, API Contract, Edge Cases, Acceptance Criteria.
2. **Decompose:** Chia bài toán thành các bước nhỏ độc lập để AI thực thi chính xác.
3. **Orchestrate:** Cung cấp đúng Context + Skills/Rules cho AI thực thi từng phần.
4. **Verify:** Kiểm định tự động (Types, Lint, Unit/Integration Tests, Evals) + Human Diff Audit.
5. **Reflect & Codify:** Biến bài học hôm nay thành tài liệu (`Doc/`) và quy tắc tái sử dụng (`skills/`).

---

## 6. Chuẩn chất lượng dùng chung: Rubric Demo & Question Bank

### 6.1 Định dạng mỗi ngày học (Phase 1–4)
**Mục tiêu · Tài liệu · Thực hành · Done khi · Tự kiểm tra · ⭐ Mở rộng (tùy chọn)**

Chi tiết xem [Phase 1 — Cách dùng tài liệu này](./Phase1_Foundations_and_AI_Workflow.md#cách-dùng-tài-liệu-này).

**Quy tắc khi bị trễ:**
1. Cắt các mục ⭐ Mở rộng trước.
2. Dùng buổi sáng dự phòng của Ngày 10, 20, 30 và 2 ngày đệm 41–42.
3. **Không bao giờ cắt bước Verify.**

### 6.2 Rubric Demo (dùng cho Ngày 10, 20, 30, 40)

| Tiêu chí | Chưa đạt (0) | Đạt (1) | Tốt (2) |
| :--- | :--- | :--- | :--- |
| **Spec & Thiết kế** | Không có spec hoặc spec mơ hồ | Spec đủ 6 phần, có Acceptance Criteria | Có cả Non-goals, edge cases và trade-off được giải thích |
| **Đúng đắn & Kiểm định** | Không có test, demo lỗi | Tests/CI xanh, đạt chỉ tiêu chính | Đạt mọi chỉ tiêu nghiệm thu, có eval/số liệu |
| **Hiểu hệ thống** | Phải nhìn AI/code mới giải thích được | Giải thích được luồng chính | Trả lời được câu hỏi "nếu… thì sao" về lỗi, scale, bảo mật |
| **Kỷ luật Orchestrator** | Không đọc diff, commit lộn xộn | Có Diff Audit, commit sạch | Dùng skills/hooks, chứng minh được đã bắt lỗi của AI |
| **Tài liệu & Skill-Up** | `Doc/` trống hoặc copy từ AI | `Doc/` viết bằng lời của bạn | Có skill mới tái sử dụng được + question bank đầy đủ |

**Ngưỡng đạt:** tổng ≥ 7/10 và không tiêu chí nào 0 điểm. Không đạt → làm lại phần thiếu trước khi sang Phase tiếp theo.

### 6.3 Question Bank & Mock Exam
- Mỗi Phase 1–4: các câu **Tự kiểm tra** + câu tình huống tự viết, lưu vào `Doc/PhaseN/question-bank.md`. Tối thiểu **15 câu/Phase**.
- Mẫu câu hỏi tình huống: *bối cảnh → ràng buộc → 4 phương án hợp lý → 1 đáp án tốt nhất + giải thích vì sao 3 phương án kia kém hơn*.
- **Ngày 40:** Mock exam Foundations gồm ≥ 60 câu từ 4 question bank, cộng câu hỏi mẫu trong Exam Guide chính thức.
- Phase 5 mở rộng thành ngân hàng ≥ 210 câu cho cấp Professional.
- **Không dùng "đề dump"**: vừa vi phạm quy định thi, vừa thường sai.

### 6.4 Quy tắc chia task & Task ID
- **Kích thước tối đa của một task trong Plan:**
  - Full-time (Phase 1–4): **≤ nửa ngày** (khoảng 4h).
  - Part-time (Phase 5–6): **≤ một buổi** (khoảng 3h).
  - Mỗi task có **đúng 1 đầu ra kiểm chứng được**.
- **Chia nhỏ hơn mức này là việc của người học**, làm vào đầu mỗi ngày bằng skill `plan-implementation`. Đây chính là bước *Decompose* của S-D-O-V-R. Plan không chia sẵn tới từng giờ.
- **Task ID:**
  - Phase 1–4: `P{phase}-D{ngày}-T{số}`, ví dụ `P2-D18-T3`.
  - Phase 5: `P5-{module}-W{tuần}-T{số}`, ví dụ `P5-I-W9-T2`.
- **Giờ ước tính** ghi trong Plan dành cho người mới có AI hỗ trợ. Ghi **giờ thực tế** vào `Progress_Log.md` để học cách ước lượng.
- **Khi giờ thực tế vượt 150% ước tính:** dừng lại, ghi nguyên nhân, áp dụng quy tắc khi bị trễ (mục 6.1), và báo mentor.

---

## 7. Cấu trúc Repository Portfolio

```text
AI_Native_Documentation/
├── AGENTS.md      # Quy tắc dự án dùng chung cho MỌI AI tool (CLAUDE.md trỏ tới file này)
├── Plan/          # Lộ trình 6 Phase, kế hoạch chi tiết & Progress_Log
├── Doc/           # Kiến thức cốt lõi, Specs, System Design, ADRs, Eval/Security/Incident Reports
├── skills/        # Kho Agent Skills tập trung (skills/open-source/ + skills/custom/)
├── .agents/       # Cấu hình skills.json giúp AI Agent tự động nạp skills từ skills/
└── App/           # Các dự án Fullstack thực chiến (TS/JS + Python) có test & deploy được
```

---

## 8. Master Progress Tracker

Cập nhật tiến độ chi tiết mỗi ngày và **Bảng sẵn sàng chứng chỉ** tại [Progress_Log.md](./Progress_Log.md).

- [x] **Onboarding:** Chốt stack (JS/TS + Python), lịch học Full-Time, mục tiêu (Fullstack Orchestrator) & cài skill `create-readme`
- [x] **Onboarding v2:** Gắn lộ trình với **CCDV-P / CCAR-P** và mục tiêu cuối **Tool-Agnostic**
- [ ] **Tuần 0 — Pre-work:** Git, HTTP, TS, Python, SQL cơ bản + tài khoản, API key có spend limit
- [ ] **Phase 1 — Tuần 1–2 (Ngày 1–10):** Orchestrator Mindset, Spec-Driven Workflow & Claude Code căn bản
  - [ ] Tuần 1 (Ngày 1–5): LLM & họ model Claude, Git/CLI/Env, Context Engineering (`CLAUDE.md`/`AGENTS.md`), Spec-Driven Dev, `skills/` v1 + Hooks
  - [ ] Tuần 2 (Ngày 6–10): Verification-First + **Project 1: Fullstack Learning & Spec Tracker** (SQLite + CI)
- [ ] **Phase 2 — Tuần 3–4 (Ngày 11–20):** Claude API & AI-Native Fullstack
  - [ ] Tuần 3 (Ngày 11–15): Messages API, Streaming, Structured Outputs, Tool Use loop, Prompt Caching
  - [ ] Tuần 4 (Ngày 16–20): Chunking/Embeddings, Hybrid RAG + Citations + **Project 2: AI Study Copilot** (2 chế độ RAG/Agentic + Docker)
- [ ] **Phase 3 — Tuần 5–6 (Ngày 21–30):** Agents, MCP & Agent Fleet Ops
  - [ ] Tuần 5 (Ngày 21–25): Workflow vs Agent, Agent SDK & Subagents, HITL & Durable Execution, MCP Server (local + remote)
  - [ ] Tuần 6 (Ngày 26–30): FinOps, Claude Code Fleet Ops (worktrees, headless CI) + **Project 3: Engineering Orchestrator + MCP**
- [ ] **Phase 4 — Tuần 7–8 (Ngày 31–40):** Evals, Security, Observability, Governance & Capstone
  - [ ] Tuần 7 (Ngày 31–35): Eval Foundation + CI Gate, Judge Calibration + Batch, Security & Guardrails, Observability & SLO, Capstone Design + ADR + Governance
  - [ ] Tuần 8 (Ngày 36–40): Capstone (nâng cấp từ Project 2/3), Eval Suite, Deploy + Incident Drill, Case Study & **Mock Exam Foundations**
  - [ ] *(Tùy chọn)* Ngày 41–42: Ngày đệm
- [ ] 🎯 **Mốc 1:** Thi **CCDV-F** (khuyến nghị) · ôn **CCAR-F**
- [ ] **Phase 5 — Part-Time 18 tuần:** Professional Certification Track (Module A → I) + Production Evidence Pack
- [ ] 🎯 **Mốc 2:** Thi **CCDV-P** → sau đó **CCAR-P**
- [ ] **Phase 6 — Part-Time 6 tuần:** Tool-Agnostic Mastery
- [ ] 🏆 **Mốc 3:** **Tool-Agnostic Hero Defense** — chứng minh bằng số liệu eval đa model/đa tool
