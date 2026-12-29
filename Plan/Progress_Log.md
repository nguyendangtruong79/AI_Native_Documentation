# Nhật ký Học tập & Theo dõi Tiến độ (Progress Log)

## 1. Hồ sơ cá nhân hóa (Onboarding Profile)

> [!NOTE]
> - **Mục tiêu nghề nghiệp:** **AI-Native Fullstack Engineer** — chuyển dịch từ *"Implementer"* (tự gõ code) sang **"Orchestrator"** (thiết kế hệ thống, viết Spec, điều phối AI Agents và kiểm định chất lượng)
> - **Ngôn ngữ lập trình chính:** **JavaScript / TypeScript** (Frontend, Fullstack Web, Node.js, Zod, MCP) + **Python** (AI Pipelines, FastAPI, Pydantic, RAG, Automated Evals)
> - **Trình độ khởi điểm:** Beginner / Intern
> - **Lộ trình cam kết:** **Full-Time** — 8 tuần / 40 ngày học (Phase 1–4) → **Part-Time** ~24 tuần (Phase 5–6)
> - **Chứng chỉ mục tiêu:** CCDV-F → **CCDV-P** → **CCAR-P** · **Đích cuối:** Tool-Agnostic Orchestrator
> - **Nhịp học chuẩn mỗi ngày:** **Architect & Spec** → **Orchestrate & Verify** → **Document & Skill-Up**
> - **Ngày bắt đầu lộ trình:** 2026-12-29

---

## 2. Bảng sẵn sàng chứng chỉ (Certification Readiness)

Cập nhật cuối mỗi Phase (điểm mock exam theo domain, % — và link bằng chứng trong `Doc/`). Mục tiêu: **≥ 80% ở mọi domain** trước khi đăng ký thi.

### CCDV-P

| Domain | Tỷ trọng | Sau P2 | Sau P3 | Sau P4 | Sau P5 | Bằng chứng |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| D1 Agent Architecture & Orchestration | 17% | | | | | |
| D2 Production Integration, Reliability & Grounding | 20% | | | | | |
| D3 Observability & Monitoring | 12% | | | | | |
| D4 Debugging & Incident Response | 10% | | | | | |
| D5 Evaluation Engineering & QA | 12% | | | | | |
| D6 Cost & Latency Optimization | 8% | | | | | |
| D7 Runtime Guardrails & Security | 11% | | | | | |
| D8 Agent Fleet Operations | 10% | | | | | |

### CCAR-P

| Domain | Tỷ trọng | Sau P4 | Giữa P5 | Sau P5 | Bằng chứng |
| :--- | :---: | :---: | :---: | :---: | :--- |
| D1 Solution Design & Architecture | 18% | | | | |
| D2 Models, Prompting & Context Engineering | 13% | | | | |
| D3 Integration | 21% | | | | |
| D4 Evaluation, Testing & Optimization | 17% | | | | |
| D5 Governance, Safety & Risk | 16% | | | | |
| D6 Stakeholder Communication & Lifecycle | 7% | | | | |
| D7 Developer Productivity & Enablement | 8% | | | | |

---

## 3. Mẫu ghi chép theo Ngày / Tuần

```markdown
### Ngày X (Tuần Y) — [Chủ đề chính] (YYYY-MM-DD)

- **Trạng thái:** [In Progress | Done | Blocked]
- **Architect & Spec:** ...
- **Orchestrate & Verify:** ...
- **Task hôm nay** (Task ID lấy từ Plan, hoặc tự chia theo quy tắc ở RoadMap mục 6.4):

  | Task ID | Việc | Ước tính | Thực tế | Done? | Ghi chú nếu vượt > 150% |
  | :--- | :--- | :---: | :---: | :---: | :--- |
  | P1-D07-T1 | ... | 1.5h | | [ ] | |

- **Đầu ra đã tạo (Deliverables):**
  - `Doc/`: ...
  - `skills/`: ...
  - `App/`: ...
- **Bài học Orchestrator rút ra (Key Learnings):**
  - ...
- **Domain chứng chỉ liên quan & Exam Drill:**
  - [CCDV-P Dx / CCAR-P Dy] Câu hỏi tình huống tự đặt + câu trả lời
- **Lỗi gặp phải & Cách kiểm định để tránh lặp lại:**
  - ...
- **Feedback từ Mentor:**
  - ...
```

---

## 4. Nhật ký thực tế

### Ngày 1 (Tuần 1) — Onboarding, Setup Môi trường Polyglot & LLM Mental Model (2026-12-29)

- **Trạng thái:** `In Progress`
- **Mục tiêu Ngày 1:**
  - [x] Chốt hồ sơ cá nhân hóa & xây dựng lộ trình 8 tuần Full-Time trong `Plan/`
  - [x] Cài đặt skill `create-readme` từ `github/awesome-copilot` và chuẩn hóa các file `.md` trong repo theo chuẩn GFM & GitHub Admonitions
  - [ ] Kiểm tra & chuẩn hóa môi trường dev trên máy (`git`, `node`, `npm`, `python3`, `uv`/`venv`)
  - [ ] Tạo `.gitignore` chuẩn cho cả JS/TS & Python + thực hành Git safety workflow
  - [ ] Học và hoàn thiện ghi chú **LLM Mental Model & Orchestrator Principles** trong `Doc/Phase1/index.md`
  - [x] Rà soát & cập nhật lộ trình theo **CCDV-P / CCAR-P** và mục tiêu cuối **Tool-Agnostic** (thêm Phase 5–6, bảng ánh xạ domain, bảng sẵn sàng chứng chỉ)
  - [ ] Cài đặt Claude Code & tìm hiểu họ model Claude (Opus / Sonnet / Haiku)
  - [x] Chuẩn hóa Phase 1–6: định dạng ngày/tuần (Tài liệu · Done khi · Tự kiểm tra), Tuần 0 pre-work, ngân sách, chỉ tiêu nghiệm thu, Rubric Demo & Question Bank
  - [ ] Tự đánh giá **Điều kiện đầu vào Tuần 0** (Phase 1, mục 0.1) — học bù module còn thiếu vào buổi tối Tuần 1
  - [ ] Tạo API key với **spend limit**
- **Đầu ra đã tạo (Deliverables):**
  - `README.md`: Hoàn thiện tài liệu tổng quan repository theo chuẩn `create-readme`
  - `Plan/`: Hoàn thiện lộ trình **8-Week Full-Time AI-Native Fullstack Orchestrator** (`RoadMap.md`, 4 Phase plans, `Progress_Log.md`)
  - `Doc/`: Khởi tạo cấu trúc tài liệu `Doc/Phase1/index.md` và `Doc/Phase2/index.md`
  - `skills/`: Tổ chức kho skill tập trung `skills/open-source/` (đã đưa `create-readme` vào), `skills/custom/_template/`, cập nhật `skills/README.md` và cấu hình auto-discovery tại `.agents/skills.json`

> [!TIP]
> **Ghi chú từ Mentor:** Với định hướng **Fullstack Orchestrator (TS/JS + Python)** theo lịch học hàng ngày, hãy giữ vững kỷ luật 3 chặng **Architect & Spec → Orchestrate & Verify → Document & Skill-Up**: luôn chốt Spec/kiến trúc trước, kiểm định kỹ mọi diff, và không bỏ qua bước tự tóm tắt kiến thức vào `Doc/`.
