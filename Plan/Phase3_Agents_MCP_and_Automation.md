# Phase 3: Agents, MCP & Agent Fleet Operations

> [!NOTE]
> - **Thời lượng:** Tuần 5 – Tuần 6 (Ngày 21 – Ngày 30)
> - **Chuyển hóa:** Junior AI-Native Dev → **Proficient AI-Native System Orchestrator**
> - **Stack thực hành:** **Claude Agent SDK** + MCP SDK (TS hoặc Python) + **Claude Code** (subagents, hooks, worktrees, headless) + GitHub Actions
> - **Domain chứng chỉ chạm tới:** CCDV-P D1 (Agent Architecture), D2 (MCP), D6 (Cost), D8 (Agent Fleet Ops) · CCAR-P D3 (Integration), D7 (Developer Enablement)
> - **Định dạng ngày & nhịp học:** như [Phase 1 — Cách dùng tài liệu này](./Phase1_Foundations_and_AI_Workflow.md#cách-dùng-tài-liệu-này). Câu Tự kiểm tra ghi vào `Doc/Phase3/question-bank.md`.

> [!TIP]
> **Project 3 được xây dần trong cả Phase, không dồn vào cuối:**
> - Workers xây ở Ngày 21–22.
> - HITL và checkpoint xây ở Ngày 23.
> - MCP Server xây ở Ngày 24–25.
> - Telemetry chi phí xây ở Ngày 26.
> - CI headless xây ở Ngày 27.
>
> Ngày 28–29 chỉ còn **ghép nối, Trace View và đo đạc**.

### Kiến thức đầu vào (từ Phase 2)
- [ ] Tự viết được tool use loop; hiểu `tool_use`/`tool_result`.
- [ ] Có `LLMClient`, tracking `usage`, prompt caching.
- [ ] Dùng được Docker Compose và GitHub Actions cơ bản.

---

## Tuần 5 (Ngày 21 – Ngày 25): Kiến trúc Agent & MCP

### Ngày 21: Workflows vs Autonomous Agents
- **Mục tiêu:** Chọn đúng mẫu kiến trúc; tự cài đặt 2 mẫu từ đầu.
- **Tài liệu:** [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) · [Claude Cookbooks — agent patterns](https://github.com/anthropics/claude-cookbooks).
- **Thực hành:**
  - **Architect:**
    - Quy tắc vàng: **dùng mẫu đơn giản nhất giải quyết được bài toán**.
    - 5 mẫu workflow:
      1. Prompt Chaining
      2. Routing
      3. Parallelization
      4. Orchestrator–Workers
      5. Evaluator–Optimizer
    - Khi nào mới cần Autonomous Agent (ReAct); kiểm soát bằng `max_steps`, `max_tokens`, timeout.
  - **Orchestrate:** code thuần, không framework:
    - **Parallel Reviewer** gồm 3 workers: Spec Compliance, Code & Type Quality, Security & Hygiene. Đây là lõi của Project 3.
    - **Evaluator–Optimizer** cho việc viết spec.
  - Vẽ Decision Tree (Mermaid) để chọn kiến trúc, đưa vào `Doc/Phase3/index.md`.
- **Done khi:**
  - [ ] Parallel Reviewer chạy song song, nhanh hơn chạy tuần tự **≥ 40%** (đo bằng số liệu).
  - [ ] Evaluator–Optimizer dừng đúng khi đạt ngưỡng điểm **hoặc** hết số vòng tối đa.
- **Tự kiểm tra:**
  1. Phân loại ticket hỗ trợ thành 5 nhóm: nên dùng workflow hay agent?
  2. Khi nào Orchestrator–Workers tốt hơn Parallelization?

### Ngày 22: Claude Agent SDK, Subagents & Quản lý Context
- **Mục tiêu:** Dùng agent harness có sẵn; kiểm soát context trong các tác vụ dài.
- **Tài liệu:** [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents) · [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) · [Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).
- **Thực hành:**
  - **Architect:**
    - Agent SDK là harness đứng sau Claude Code: built-in tools, permissions, **subagents với context cô lập**, hooks.
    - **Chọn môi trường chạy agent (runtime)**, có 4 lựa chọn:
      - Tự viết loop trên Messages API.
      - Agent SDK tự host.
      - Claude Code ở chế độ headless.
      - **[Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)** (Anthropic host, có sẵn sandbox và session).
    - Tiêu chí đánh đổi khi chọn: latency, tính năng có sẵn, nơi host, cách giữ session state, sandboxing, và **ai giữ dữ liệu**.
    - **Quản lý context:** compaction, context editing (gỡ tool result cũ), memory dạng file.
    - **Tool catalog lớn:** vì sao 50+ tool làm giảm độ chính xác; xử lý bằng tool search, nạp tool theo nhu cầu, hoặc gom nhóm tool.
  - **Orchestrate:** viết lại Parallel Reviewer bằng Agent SDK với 3 subagents, rồi so sánh với bản tự viết.

  | Task ID | Việc | Ước tính | Done khi |
  | :--- | :--- | :---: | :--- |
  | **P3-D22-T1** | Đọc tài liệu Agent SDK, subagents, context editing | 1.5h | Ghi chú 1 trang vào `Doc/Phase3/` |
  | **P3-D22-T2** | Viết lại Parallel Reviewer bằng SDK với 3 subagents | 3h | Chạy được trên 5 diff |
  | **P3-D22-T3** | Chạy tác vụ dài (review 20 file) có quản lý context | 2h | Log cho thấy không bị vượt context |
  | **P3-D22-T4** | Bảng so sánh (tự viết vs SDK) + bảng chọn runtime | 1.5h | 2 bảng nằm trong `Doc/Phase3/` |
- **Done khi:**
  - [ ] Bảng so sánh bản tự viết và bản SDK theo: số dòng code, chất lượng kết quả trên cùng 5 diff, token cost, khả năng quan sát.
  - [ ] Một tác vụ dài (review 20 file) chạy hết mà không vượt context, nhờ subagents hoặc context editing (có log chứng minh).
  - [ ] Bảng chọn runtime (4 lựa chọn × 6 tiêu chí) cho Project 3, có kết luận.
- **Tự kiểm tra:**
  1. Vì sao subagent giúp giữ context của agent chính "sạch"?
  2. Agent có 60 tool và hay chọn sai tool. Kể 2 cách xử lý.
- **⭐ Mở rộng:** chạy thử **Claude Managed Agents** với 1 worker (ví dụ Security worker) và so sánh với bản Agent SDK tự host. Phần này được thực hành bắt buộc ở Phase 5, Module I.

### Ngày 23: State, HITL & Durable Execution
- **Mục tiêu:** Agent dừng được để chờ người duyệt, và chạy tiếp được sau khi bị dừng đột ngột.
- **Tài liệu:** Agent SDK — sessions và permissions · `Doc/Phase3/index.md` (Decision Tree).
- **Thực hành:**
  - **Architect:**
    - Short-term memory và long-term memory (lưu DB thay vì nhồi vào prompt).
    - **HITL theo mức rủi ro:** tool read-only tự chạy; tool ghi, sửa hoặc gọi ra ngoài phải dừng chờ duyệt, kèm preview diff.
  - **Orchestrate:**
    - Xây state machine: `PLANNING → EXECUTING → WAITING_APPROVAL → VERIFYING → DONE`.
    - Lưu checkpoint vào SQLite.
  - **Durable test:** kill process giữa chừng → khởi động lại → agent chạy tiếp đúng bước. Thử chạy tiếp bằng **model khác**.
  - **Idempotency:** mọi tool có tác động thật (ghi file, `append_progress_entry`, gọi API ngoài) đều nhận một `idempotency_key`. Nhờ đó, retry hay chạy tiếp sau khi bị dừng **không tạo bản ghi trùng**.
  - Ghi lại vào `Doc/Phase3/agent-state-and-hitl.md`.

  | Task ID | Việc | Ước tính | Done khi |
  | :--- | :--- | :---: | :--- |
  | **P3-D23-T1** | State machine + các chuyển trạng thái + test | 2.5h | Test bao phủ mọi chuyển trạng thái hợp lệ và không hợp lệ |
  | **P3-D23-T2** | Lưu checkpoint vào SQLite + test kill-and-resume (kèm đổi model) | 2h | 5/5 lần chạy tiếp thành công |
  | **P3-D23-T3** | Cổng HITL theo mức rủi ro của tool | 1.5h | Test: 0 tool ghi chạy mà không qua `WAITING_APPROVAL` |
  | **P3-D23-T4** | `idempotency_key` cho các tool ghi + test chống ghi trùng | 1.5h | Gọi lặp 3 lần chỉ tạo 1 bản ghi |
  | **P3-D23-T5** | Viết tài liệu thiết kế | 0.5h | Có file `agent-state-and-hitl.md` |
- **Done khi:**
  - [ ] Test tự động: mọi tool ghi **luôn** dừng ở `WAITING_APPROVAL` (0 ngoại lệ).
  - [ ] Kill-and-resume chạy 5 lần thì thành công 5/5; chạy tiếp được khi đổi model.
  - [ ] Test: gọi lại cùng `idempotency_key` 3 lần → chỉ có 1 bản ghi. Kill process đúng lúc đang ghi → chạy tiếp không ghi trùng.
- **Tự kiểm tra:**
  1. Checkpoint cần lưu những gì để chạy tiếp được khi đổi sang model khác?
  2. Tool nào trong Project 3 phải có HITL?
  3. Vì sao retry tool "gửi email" mà không có idempotency lại nguy hiểm?

### Ngày 24 – Ngày 25: Model Context Protocol (MCP) Server
- **Mục tiêu:** Tự xây MCP Server chuẩn và dùng được trên nhiều AI client.
- **Tài liệu:** [MCP Specification](https://modelcontextprotocol.io/specification) · [TS SDK](https://github.com/modelcontextprotocol/typescript-sdk) / [Python SDK](https://github.com/modelcontextprotocol/python-sdk) · [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector).
- **Ngày 24 — Local MCP (stdio):**
  - **Architect:**
    - Mô hình Host ↔ Client ↔ Server.
    - 3 primitives: **Tools**, **Resources**, **Prompts**.
    - Bảo mật: validate input (Zod/Pydantic), sandbox đường dẫn, tool poisoning.
  - **Build:**
    - Resources: `docs://roadmap`, `docs://progress-log`, `docs://phase/{n}`.
    - Tools: `search_learning_docs`, `check_phase_exit_criteria`, `append_progress_entry` (có validate).
    - Prompts: `mentor-review-session`, `daily-standup-summary`.
  - Test bằng MCP Inspector và Claude Code.
- **Ngày 25 — Remote & Portability:**
  - **Architect:**
    - stdio so với **Streamable HTTP**.
    - Xác thực remote server (tổng quan OAuth).
    - **Versioning tool schema** để không phá client cũ.
    - MCP allowlist cho tổ chức.
    - **Chọn cơ chế kết nối:** MCP, gọi API/CLI trực tiếp, hay **chuyển việc giữa các agent (agent-to-agent handoff)**. Khi nào dùng cách nào?
  - **Build:**
    - Chạy server qua Streamable HTTP, bảo vệ bằng token đơn giản.
    - Kết nối vào **≥ 2 AI client khác nhau** và ghi khác biệt vào `Doc/Phase3/mcp-portability.md`.
- **Done khi:**
  - [ ] Inspector gọi thành công đủ 3 tools, 3 resources, 2 prompts.
  - [ ] Test: `append_progress_entry` từ chối input sai định dạng; resource không đọc được file ngoài repo.
  - [ ] Server chạy được trên 2 client.
  - [ ] Có bảng ra quyết định MCP / API-CLI trực tiếp / handoff, áp dụng cho 3 điểm tích hợp của Project 3.
- **Tự kiểm tra:**
  1. Khi nào dùng Resource, khi nào dùng Tool?
  2. Một MCP server bên thứ ba có mô tả tool chứa lệnh ẩn. Đây là rủi ro gì, và phòng tránh thế nào?

---

## Tuần 6 (Ngày 26 – Ngày 30): FinOps, Fleet Ops & Project 3

### Ngày 26: Cost & Latency Engineering (FinOps)
- **Mục tiêu:** Đo và giảm chi phí, độ trễ bằng số liệu.
- **Tài liệu:** [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Models overview — pricing](https://platform.claude.com/docs/en/models/overview) · [Effort](https://platform.claude.com/docs/en/build-with-claude/effort).
- **Thực hành:**
  - **Architect:**
    - Cấu trúc chi phí: input, output, cached và reasoning tokens.
    - **Model routing:** model nhỏ cho phân loại và trích xuất; model lớn cho suy luận khó.
    - Context pruning; effort tuning.
  - **Orchestrate:**
    - Gắn **Token & Cost Telemetry** cho Project 2 và các workers của Project 3.
    - Áp dụng routing + caching + pruning; đo trước và sau.
  - Ghi `Doc/Phase3/finops-benchmark.md`.
- **Done khi:**
  - [ ] Giảm **≥ 30% cost/request** so với baseline, chất lượng không giảm (kiểm tra bằng 10 câu hỏi cố định).
  - [ ] Bảng trước/sau có: cost/request, p50/p95 latency, cache hit rate.
- **Tự kiểm tra:**
  1. Worker nào trong Project 3 có thể chuyển sang model nhỏ? Dựa vào bằng chứng gì?
  2. Vì sao output token thường đắt hơn input token, và điều đó ảnh hưởng thiết kế prompt thế nào?
- **Để dành:** Batch API được học ở Phase 4 (chạy eval hằng đêm). Model cascade và ngân sách theo từng tenant học ở Phase 5, Module B.

### Ngày 27: Agent Fleet Ops với Claude Code & Bộ Toolkit 8 Skills
- **Mục tiêu:** Điều phối nhiều agent song song; cho agent chạy không cần người trông trong CI; chuẩn hóa cho team.
- **Tài liệu:** [Common workflows (worktrees)](https://code.claude.com/docs/en/common-workflows) · [Headless mode](https://code.claude.com/docs/en/headless) · [GitHub Actions](https://code.claude.com/docs/en/github-actions) · [Settings](https://code.claude.com/docs/en/settings).
- **Thực hành:**
  - **Parallel agents:** tách 1 tính năng thành 3 task, mỗi agent làm trên 1 **git worktree** riêng → merge → ghi lại conflict.
  - **Headless trong CI:** workflow GitHub Actions dùng `claude -p` để review PR. Agent chỉ được đọc và comment; có giới hạn bước, giới hạn budget, và escalate khi không chắc.
  - **Cấu hình cho team:**
    - `settings.json` dùng chung (permissions, hooks) và MCP allowlist.
    - Quyết định cái gì **ép tập trung** (managed settings) và cái gì để team tự chọn.
  - **Toolkit 8 skills.** Không dồn hết vào hôm nay. 4 skill mới (`sync-api-contract`, `generate-tests`, `scan-security`, `update-docs`) được viết dần vào 30 phút *Skill-Up* cuối mỗi ngày từ Ngày 22 đến Ngày 26. Hôm nay chỉ viết `review-pr`, `incident-postmortem` và rà lại cả bộ:
    - Nâng cấp: `write-spec`, `audit-diff`
    - Mới: `sync-api-contract`, `scan-security`, `generate-tests`, `update-docs`, `review-pr` (shadow mode), `incident-postmortem`
  - Cập nhật `skills/README.md`.

  | Task ID | Việc | Ước tính | Done khi |
  | :--- | :--- | :---: | :--- |
  | **P3-D27-T1** | Chạy 3 agent song song trên 3 worktree + merge | 2.5h | Tests pass sau khi merge; ghi lại các conflict |
  | **P3-D27-T2** | Agent review chạy headless trong GitHub Actions, có giới hạn bước/budget | 2.5h | PR thử nhận được comment; agent không có quyền push |
  | **P3-D27-T3** | `settings.json` dùng chung + MCP allowlist | 1h | Clone repo mới thì tự áp dụng settings |
  | **P3-D27-T4** | Viết `review-pr`, `incident-postmortem` + rà cả 8 skills | 2h | 8 skills đều có ví dụ sử dụng |

- **⭐ Mở rộng:** đóng gói toolkit thành **plugin** của Claude Code, phân phối qua **plugin marketplace** nội bộ (một repo Git). Tham khảo trang *Plugins* trong Claude Code Docs. Phần này được thực hành bắt buộc ở Phase 5, Module F.
- **Done khi:**
  - [ ] 3 worktree merge xong; tests pass sau khi merge.
  - [ ] Mở 1 PR thử → agent trong CI comment review; agent **không** có quyền push hoặc merge.
  - [ ] Đủ 8 skills; mỗi skill có ví dụ sử dụng.
- **Tự kiểm tra:**
  1. Agent chạy trong CI không có người trông, rồi bị prompt injection qua nội dung PR. Giới hạn quyền thế nào?
  2. Làm sao tránh 2 agent cùng sửa một file khi chạy song song?

### Ngày 28 – Ngày 29: Project 3 — AI Engineering Orchestrator + MCP (`App/project3/`)

**Đề bài:** Ghép các thành phần đã xây thành một **Engineering Orchestrator** hoàn chỉnh.

1. Người dùng chọn một thư mục hoặc một `git diff`, trên Web UI (TS) hoặc qua CLI.
2. **Orchestrator** đọc Spec, Code và Rules qua **MCP Server** (Ngày 24–25).
3. Fan-out **3 workers song song** (Ngày 21–22), mỗi worker dùng model phù hợp theo routing (Ngày 26).
4. **Aggregator** tổng hợp kết quả thành structured output, xếp mức `Critical / Warning / Suggestion`.
5. **HITL Gate** (Ngày 23): người dùng duyệt từng đề xuất trước khi xuất báo cáo hoặc patch.
6. **Trace View:** mỗi bước có tool MCP đã gọi, thời gian chạy và chi phí.

| Ngày | Việc | Done khi |
| :--- | :--- | :--- |
| **28** | Ghép nối end-to-end + Trace View | [ ] Chạy trọn luồng trên 1 diff thật · [ ] Trace View hiện đủ các bước |
| **29** | Tạo **bộ diff có lỗi cài sẵn** + đo đạc + **shadow-mode calibration** | [ ] Đạt bảng chỉ tiêu bên dưới |

**Chỉ tiêu nghiệm thu Project 3:**

| Chỉ số | Mục tiêu |
| :--- | :--- |
| Phát hiện lỗi trên 10 diff có lỗi cài sẵn | ≥ 7/10 |
| False positive mức `Critical` trên 5 diff sạch | ≤ 2 |
| Độ khớp với review của người (shadow mode, ≥ 10 diff) | Có báo cáo precision/recall theo mức độ |
| Tool ghi chạy mà không có approval | 0 lần |
| Vượt `max_steps` / budget | 0 lần |
| Cost/review và p95 latency | Được đo và báo cáo |

- **Tự kiểm tra:**
  1. Vì sao bước review dùng Parallel Workflow thay vì một Autonomous Loop?
  2. Reviewer cần đạt điều kiện gì thì mới được phép chặn merge?

### Ngày 30: Architecture Defense & Dự phòng
- **Buổi sáng — Dự phòng:** hoàn thành phần còn trễ hoặc làm các mục ⭐ Mở rộng.
- **Buổi chiều — Architecture Defense (60'):**
  - Demo Project 3 và MCP Server.
  - Trả lời câu hỏi: vì sao chọn workflow, cách ngăn agent ghi đè file, cách kiểm soát chi phí.
  - Chấm theo **Rubric Demo chung** ([RoadMap — mục 6](./RoadMap.md#6-chuẩn-chất-lượng-dùng-chung-rubric-demo--question-bank)).
- Chốt `Progress_Log.md` và **Bảng sẵn sàng chứng chỉ** (cột "Sau P3").

---

## Exit Criteria — Tiêu chí vượt ải Phase 3

- [ ] Chọn đúng giữa Single Call, Workflow và Agent, và giải thích bằng Decision Tree.
- [ ] Dùng được Agent SDK + subagents; quản lý được context cho tác vụ dài.
- [ ] Agent **chạy tiếp được sau khi bị kill** (durable execution); HITL không có ngoại lệ.
- [ ] MCP Server chạy cả local lẫn remote, dùng được trên ≥ 2 client.
- [ ] Giảm ≥ 30% chi phí có số liệu; chạy được agent song song trên worktree và agent headless trong CI.
- [ ] **8 skills**; Project 3 đạt bảng chỉ tiêu; đạt Rubric Demo.
- [ ] `Doc/Phase3/question-bank.md` có ≥ 15 câu hỏi.
