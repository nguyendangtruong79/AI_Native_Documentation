# AI-Native Documentation

Lộ trình học tập, hệ thống tài liệu kỹ thuật, thư viện Agent Skills và các dự án thực chiến cho hành trình **AI-Native Fullstack Engineer: From Zero to Hero** — chuyển dịch từ **Implementer** *(tự gõ code)* sang **Orchestrator** *(thiết kế hệ thống, viết đặc tả, điều phối AI Agents và kiểm định chất lượng)*.

> [!NOTE]
> Chương trình gồm **8 tuần Full-Time (40 ngày học)** + **~24 tuần Part-Time**, với 2 ngôn ngữ chính **JavaScript / TypeScript** và **Python**. Lộ trình bám theo chứng chỉ **Claude Certified Developer – Professional (CCDV-P)** và **Claude Certified Architect – Professional (CCAR-P)**, với đích cuối là **dùng thành thạo bất kỳ AI tool nào**.

## Tổng quan lộ trình

```mermaid
flowchart LR
    P1["Phase 1 (Tuần 1-2)\nOrchestrator Mindset &\nSpec-Driven Workflow"] --> P2["Phase 2 (Tuần 3-4)\nAI-Native Fullstack:\nAPIs, Tools & Hybrid RAG"]
    P2 --> P3["Phase 3 (Tuần 5-6)\nMulti-Agent Orchestration,\nMCP & SDLC Automation"]
    P3 --> P4["Phase 4 (Tuần 7-8)\nAI Evals, Security,\nProduction & Capstone"]
    P4 --> P5["Phase 5 (Part-Time)\nProfessional Track:\nCCDV-P & CCAR-P"]
    P5 --> P6["Phase 6 (Part-Time)\nTool-Agnostic Mastery"]
```

| Phase | Thời lượng | Mục tiêu chuyển hóa | Dự án thực chiến (`App/`) | Chi tiết |
| :--- | :---: | :--- | :--- | :--- |
| **Phase 1** | Tuần 1–2 (Ngày 1–10) | Zero → Intern Orchestrator | Fullstack Learning & Spec Tracker (TS UI + Python FastAPI) | [Phase 1 Plan](./Plan/Phase1_Foundations_and_AI_Workflow.md) |
| **Phase 2** | Tuần 3–4 (Ngày 11–20) | Intern → Junior AI-Native Fullstack | AI Study Copilot Fullstack (SSE Streaming + Hybrid RAG + Tools) | [Phase 2 Plan](./Plan/Phase2_Building_AI_Features.md) |
| **Phase 3** | Tuần 5–6 (Ngày 21–30) | Junior → Proficient System Orchestrator | AI Engineering Orchestrator + Custom MCP Server | [Phase 3 Plan](./Plan/Phase3_Agents_MCP_and_Automation.md) |
| **Phase 4** | Tuần 7–8 (Ngày 31–40) | Proficient → Foundations-Ready | Capstone Project End-to-End + Eval Suite + Guardrails | [Phase 4 Plan](./Plan/Phase4_Evals_Production_and_Capstone.md) |
| **Phase 5** | 18 tuần Part-Time | Foundations → Professional (CCDV-P, CCAR-P) | Production Evidence Pack | [Phase 5 Plan](./Plan/Phase5_Professional_Certification_Track.md) |
| **Phase 6** | 6 tuần Part-Time | Professional → Tool-Agnostic Hero | Model-Agnostic Capstone v2 + Tool Selection Report | [Phase 6 Plan](./Plan/Phase6_Tool_Agnostic_Mastery.md) |

Xem bản đồ chi tiết và bảng tiến độ tại [Plan/RoadMap.md](./Plan/RoadMap.md) và nhật ký hàng ngày tại [Plan/Progress_Log.md](./Plan/Progress_Log.md).

## Phân vai công nghệ (Polyglot Stack)

| Lớp hệ thống | Công nghệ chính | Vai trò trong dự án |
| :--- | :--- | :--- |
| **Frontend & Web UI** | TypeScript, React / Vite | Giao diện Streaming (SSE), hiển thị Citations, Tool states, HITL Approval |
| **Contracts & Tooling** | TypeScript, Zod, Node.js | Type-safe contracts, CLI tooling, MCP Server (`@modelcontextprotocol/sdk`) |
| **Backend & AI Layer** | Python, FastAPI, Pydantic, `uv` | AI Gateway, Structured Outputs, Hybrid RAG, Agent Workflows, Automated Evals |
| **Verification** | `tsc`, `pytest`, `vitest`, LLM-as-a-Judge | Kiểm định tự động (Types, Unit/Integration Tests, Golden Dataset Evals) |

## Quy trình làm việc của Orchestrator (S-D-O-V-R)

1. **Spec:** Chốt bài toán, Input/Output, API Contract, Edge Cases và Acceptance Criteria trước khi viết code.
2. **Decompose:** Chia nhỏ bài toán thành các bước độc lập để AI thực thi chính xác.
3. **Orchestrate:** Cung cấp đúng Context, Rules và Skills cho AI thực hiện từng phần.
4. **Verify:** Kiểm định tự động bằng Types, Tests, AI Evals kết hợp Human Diff Audit.
5. **Reflect & Codify:** Ghi chép kiến thức vào `Doc/` và đóng gói quy trình tái sử dụng vào `skills/`.

> [!IMPORTANT]
> **Nguyên tắc học tập:** AI có thể sinh 80–90% mã nguồn, nhưng bạn chịu trách nhiệm **100%** cho kiến trúc, tính đúng đắn, bảo mật và trải nghiệm người dùng. Mọi thay đổi đều phải được đọc diff và kiểm chứng thực tế.

## Cấu trúc thư mục

```text
AI_Native_Documentation/
├── Plan/                       # Lộ trình tổng thể, kế hoạch chi tiết 4 Phase và nhật ký tiến độ
│   ├── RoadMap.md
│   ├── Phase1_Foundations_and_AI_Workflow.md
│   ├── Phase2_Building_AI_Features.md
│   ├── Phase3_Agents_MCP_and_Automation.md
│   ├── Phase4_Evals_Production_and_Capstone.md
│   ├── Phase5_Professional_Certification_Track.md
│   ├── Phase6_Tool_Agnostic_Mastery.md
│   └── Progress_Log.md
├── Doc/                        # Kiến thức cốt lõi, Specs, System Design và Eval Reports
│   ├── Phase1/index.md
│   └── Phase2/index.md
├── skills/                     # Kho Agent Skills tập trung (open-source + tự phát triển)
│   ├── README.md
│   ├── open-source/            # Skills hay cài đặt từ cộng đồng (VD: create-readme)
│   └── custom/                 # Skills tự phát triển xuyên suốt lộ trình
├── .agents/skills.json         # Cấu hình tự động nhận diện skills/ cho AI Agent
├── App/                        # Mã nguồn các bài thực hành, Mini-Projects và Capstone Project
└── skills-lock.json            # Lockfile quản lý phiên bản Agent Skills đã cài đặt
```

## Agent Skills

Toàn bộ skills (bao gồm skill cài từ **open-source** tại `skills/open-source/` và skill **tự phát triển** tại `skills/custom/`) được quản lý tập trung tại [skills/README.md](./skills/README.md) và đăng ký tự động qua [.agents/skills.json](./.agents/skills.json).

Cài thêm skill từ open-source và đưa vào kho lưu trữ:

```bash
npx skills add https://github.com/github/awesome-copilot --skill create-readme
mv .agents/skills/create-readme skills/open-source/create-readme
```

## Bắt đầu nhanh

1. Kiểm tra mục tiêu và nhịp học hàng ngày trong [Plan/RoadMap.md](./Plan/RoadMap.md).
2. Cập nhật tiến độ và mục tiêu ngày hiện tại tại [Plan/Progress_Log.md](./Plan/Progress_Log.md).
3. Bắt đầu thực hành **Phase 1 — Ngày 1** theo [Plan/Phase1_Foundations_and_AI_Workflow.md](./Plan/Phase1_Foundations_and_AI_Workflow.md) và ghi chép kiến thức vào [Doc/Phase1/index.md](./Doc/Phase1/index.md).

> [!TIP]
> Giữ nhịp học ổn định mỗi ngày qua 3 chặng: **Architect & Spec** → **Orchestrate & Verify** → **Document & Skill-Up**.
