# Phase 1: Orchestrator Mindset, Fullstack Foundations & Spec-Driven Workflow

> [!NOTE]
> - **Thời lượng:** Tuần 0 (Pre-work) + Tuần 1 – Tuần 2 (Ngày 1 – Ngày 10)
> - **Chuyển hóa:** Zero / Implementer → **Intern AI-Native Orchestrator**
> - **Stack thực hành:** Git/CLI + TypeScript/JavaScript (Node.js) + Python (`uv`, FastAPI, pytest) + SQLite + GitHub Actions + **Claude Code**
> - **Domain chứng chỉ chạm tới:** CCDV-P D4 (Debugging nền tảng), D8 (Claude Code căn bản) · CCAR-P D1 (Solution Design qua Spec), D2 (Models & Context Engineering), D7 (Developer Enablement qua `skills/`)

---

## Cách dùng tài liệu này

Mỗi ngày học có các mục cố định:

| Mục | Ý nghĩa |
| :--- | :--- |
| **Mục tiêu** | Sau ngày học, bạn làm được gì |
| **Tài liệu** | Nguồn đọc chính thức. Đọc trước khi hỏi AI |
| **Thực hành** | Việc cần làm (Architect → Orchestrate → Document) |
| **Done khi** | Đầu ra **kiểm chứng được**. Chưa đạt hết thì ngày học chưa xong |
| **Tự kiểm tra** | Câu hỏi phải tự trả lời được, **không nhìn AI** |
| **⭐ Mở rộng** | Tùy chọn. Làm nếu còn thời gian. **Khi bị trễ, cắt phần này trước, không bao giờ cắt bước Verify** |

**Nhịp ngày Full-Time (~8h):** 2h học tài liệu · 4h thực hành · 1h viết `Doc/` & `skills/` · 30' Exam Drill · 30' cập nhật `Progress_Log.md` + commit.

**Chia task:** Các ngày project và các ngày nặng có sẵn bảng task (Task ID · giờ ước tính · Done khi). Các ngày còn lại, đầu ngày bạn tự chia task bằng skill `plan-implementation`, theo quy tắc ở [RoadMap — mục 6.4](./RoadMap.md#64-quy-tắc-chia-task--task-id).

> [!TIP]
> Mọi câu **Tự kiểm tra** đều được chép vào `Doc/Phase1/question-bank.md` kèm câu trả lời của bạn. Đây là ngân hàng câu hỏi bạn sẽ dùng để ôn thi Foundations ở Phase 4.

---

## Tuần 0 — Pre-work & Chuẩn bị (trước Ngày 1)

> [!IMPORTANT]
> Lộ trình gọi là "from zero" về **AI-Native**, nhưng vẫn cần một nền lập trình tối thiểu. Nếu chưa đạt Điều kiện đầu vào, hãy dành **5–10 ngày** cho Tuần 0. Nếu đã bắt đầu Ngày 1, học bù song song vào buổi tối Tuần 1.

### 0.1 Điều kiện đầu vào (tự đánh giá)
- [ ] Viết được chương trình nhỏ có biến, hàm, `if`, vòng lặp, list/dict (object) bằng **ít nhất 1 ngôn ngữ**.
- [ ] Dùng được terminal: `cd`, `ls`, `mkdir`, chạy script, đọc thông báo lỗi.
- [ ] Biết JSON là gì và đọc được một file JSON.

### 0.2 Học nền (Pre-work modules)

| Module | Thời lượng | Tài liệu | Done khi |
| :--- | :---: | :--- | :--- |
| **Git cơ bản** | 1 ngày | [Pro Git — chương 1–3](https://git-scm.com/book/en/v2) | Tạo repo, branch, commit, merge, xử lý 1 conflict đơn giản |
| **HTTP & REST** | 0.5 ngày | [MDN — HTTP Overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) | Giải thích được request/response, method, status code, header; gọi 1 API công khai bằng `curl` |
| **JavaScript/TypeScript** | 2 ngày | [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html) | Viết script TS có `interface`, `async/await`, `fetch` |
| **Python** | 2 ngày | [The Python Tutorial — chương 3–9](https://docs.python.org/3/tutorial/) | Viết script Python có hàm, class, type hints, đọc/ghi file |
| **SQL cơ bản** | 1 ngày | [SQLBolt — bài 1–12](https://sqlbolt.com) | Viết được `SELECT ... WHERE ... ORDER BY`, `JOIN`, `INSERT`, `UPDATE`, `DELETE` |

### 0.3 Tài khoản, công cụ & Ngân sách
- **Tài khoản:** GitHub · Claude (để dùng Claude Code) · [Claude Console](https://platform.claude.com/docs/en/get-started) để lấy API key.
- **An toàn chi phí (bắt buộc):** đặt **spend limit** cho API key ngay khi tạo. Không bao giờ commit API key.
- **Ngân sách tham khảo cho Phase 1–4:**

| Hạng mục | Ước tính | Cách kiểm soát |
| :--- | :--- | :--- |
| Claude Code | Theo gói Claude đang dùng hoặc tính theo token qua API | Xem bảng giá hiện tại; theo dõi usage hằng tuần |
| Claude API (labs + projects + evals) | ~$20–50 cho cả 8 tuần | Spend limit; dùng Haiku cho phát triển, model lớn chỉ khi cần; prompt caching; Batch API cho evals |
| Embeddings (Phase 2) | $0 nếu chạy model local | Dùng model local ([sentence-transformers](https://www.sbert.net)) hoặc provider embeddings có free tier |
| Hosting (Phase 4) | $0–10 | Free tier |

---

## Tuần 1 (Ngày 1 – Ngày 5): Nền tảng, Context Engineering & Spec-Driven Dev

### Ngày 1: Môi trường Polyglot, Git Safety & Bản chất LLM
- **Mục tiêu:** Có môi trường dev an toàn; giải thích được LLM hoạt động thế nào ở mức kỹ sư hệ thống.
- **Tài liệu:** [Claude — Models overview](https://platform.claude.com/docs/en/models/overview) · [Claude Code — Overview](https://code.claude.com/docs/en/overview) · [uv docs](https://docs.astral.sh/uv/).
- **Thực hành:**
  - **Architect:**
    - Bản chất LLM: token, context window, các vai system/user/tool, temperature, hallucination, **context rot**.
    - Họ model Claude (Opus / Sonnet / Haiku): đánh đổi giữa năng lực, tốc độ và chi phí; *effort* / *extended thinking*; nguyên tắc **chọn model nhỏ nhất đạt chất lượng**.
    - Tư duy Orchestrator vs Implementer: **không bao giờ merge code mình không hiểu**.
  - **Setup:**
    - Cài và kiểm tra `git`, `node`/`npm`, `python3`, `uv`.
    - Viết `.gitignore` cho cả JS/TS và Python: chặn `.env`, `node_modules/`, `.venv/`, `__pycache__/`.
    - Cài **Claude Code**; chạy `/init`.
    - Tìm hiểu đủ các **permission mode**: `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`. Mode nào dùng khi nào, mode nào **không bao giờ** dùng trên máy có secrets.
  - **Git safety drill:** để AI sửa sai một file, sau đó dùng `git diff` để phát hiện, `git restore` / `git revert` để quay lại, `git add -p` để chỉ commit phần đúng.
- **Done khi:**
  - [ ] `node -v`, `python3 --version`, `uv --version` và `claude --version` đều chạy được, kết quả ghi trong `Progress_Log.md`.
  - [ ] `.gitignore` đã commit; `git status` không hiện file bí mật.
  - [ ] `Doc/Phase1/index.md` có phần **LLM Mental Model** viết bằng lời của bạn (≥ 300 từ, có 1 sơ đồ token → context → output).
- **Tự kiểm tra:**
  1. Vì sao một cuộc chat rất dài làm AI trả lời kém đi?
  2. Khi nào nên chọn Haiku thay vì Opus?
  3. AI vừa sửa 5 file, trong đó chỉ 3 file đúng. Bạn giữ lại 3 file đó bằng lệnh Git nào?
  4. Khi nào nên dùng `plan` mode? Vì sao `bypassPermissions` nguy hiểm?
- **⭐ Mở rộng:** Đọc [Anthropic Courses](https://github.com/anthropics/courses) — phần prompt engineering cơ bản.

### Ngày 2: Đọc & Kiểm định Code Fullstack (vai trò Code Reviewer)
- **Mục tiêu:** Đọc hiểu và phát hiện lỗi trong một API nhỏ viết bằng TS và bằng Python. Kiến thức nền đã học ở Tuần 0, hôm nay chỉ **áp dụng**.
- **Tài liệu:** [FastAPI Tutorial — First Steps → Request Body](https://fastapi.tiangolo.com/tutorial/) · [Pydantic](https://docs.pydantic.dev/latest/) · Node.js `http` hoặc Express quickstart.
- **Thực hành:**
  - Dùng AI tạo 2 service gọn: Node/TS và Python FastAPI, cùng có `/health` và `/tasks` (lưu in-memory).
  - Đóng vai **Code Reviewer**: đọc từng dòng; tự test bằng `curl`; tìm **≥ 3 lỗi được cài cố ý** (yêu cầu AI cài lỗi vào một bản riêng mà không nói cho bạn biết là lỗi gì): thiếu validation, sai status code, không xử lý ID không tồn tại.
- **Done khi:**
  - [ ] Cả 2 service chạy được; trả lời đúng các status code `200/201/400/404/422`.
  - [ ] Tìm được ≥ 3/3 lỗi cài cố ý và giải thích từng lỗi.
  - [ ] `Doc/Phase1/polyglot-foundations.md` có bảng so sánh TS và Python (kiểu dữ liệu, async, validation, cách tổ chức project).
- **Tự kiểm tra:**
  1. Khác biệt giữa `400` và `422` là gì?
  2. `await` bị thiếu trong TS thì hậu quả là gì?
  3. Pydantic chặn được loại lỗi nào trước khi vào business logic?

### Ngày 3: Context Engineering & Project Rules
- **Mục tiêu:** Chứng minh bằng số liệu rằng context tốt hiệu quả hơn prompt dài.
- **Tài liệu:**
  - [Claude — Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
  - [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - [Claude Code — Memory (`CLAUDE.md`)](https://code.claude.com/docs/en/memory)
  - [AGENTS.md](https://agents.md)
- **Thực hành:**
  - **Architect:**
    - Phân biệt Prompting và **Context Engineering**.
    - Cấu trúc một yêu cầu tốt: Role + Objective + Context + Constraints + Verification Criteria + Output Format.
    - Kỹ thuật few-shot và chia nhỏ yêu cầu (decomposition).
  - **Thí nghiệm A/B:** cùng một bài toán nhỏ, giao cho AI theo 2 cách: *A — prompt 1 dòng*, *B — Spec + Data Contract + Constraints + Test Cases*.
  - Viết `AGENTS.md` (stack, lệnh test, quy tắc commit, vùng cấm sửa). `CLAUDE.md` chỉ import hoặc trỏ tới `AGENTS.md`. Chạy lại thí nghiệm B khi đã có rules file.
- **Done khi:**
  - [ ] `Doc/Phase1/context-engineering-lab.md` có bảng so sánh A, B và B+rules theo: số test pass ở lần đầu, số vòng sửa, số lỗi tìm thấy khi review.
  - [ ] `AGENTS.md` + `CLAUDE.md` đã commit. Kiểm chứng: mở session mới, hỏi "lệnh chạy test là gì?" và AI trả lời đúng.
- **Tự kiểm tra:**
  1. Thông tin nào nên đặt trong rules file, thông tin nào chỉ đưa vào khi cần?
  2. Vì sao rules file quá dài lại phản tác dụng?

### Ngày 4: Spec-Driven Development (SDD)
- **Mục tiêu:** Viết được một Engineering Mini-Spec đủ sắc để AI thực thi chính xác.
- **Tài liệu:** Mẫu spec trong `skills/custom/_template/` · ví dụ Acceptance Criteria dạng *Given–When–Then*.
- **Thực hành:**
  - Cấu trúc Mini-Spec gồm 6 phần:
    1. Problem & Goal
    2. User Flows
    3. API & Data Contracts (TS interface / Pydantic model)
    4. Edge Cases & Error Handling
    5. **Non-goals**
    6. Acceptance Criteria đo được
  - Viết spec cho **Project 1** vào `Doc/Phase1/project1-spec.md`, bao gồm **DB schema SQLite**.
  - Nhờ AI đóng vai *Principal Architect Reviewer* để phản biện spec, rồi sửa spec theo phản biện.
  - Tạo skill `write-spec` trong `skills/custom/`.
- **Done khi:**
  - [ ] Spec có ≥ 8 Acceptance Criteria, mỗi tiêu chí kiểm tra được bằng test.
  - [ ] Có ≥ 5 edge cases và ≥ 3 non-goals.
  - [ ] Ghi lại ≥ 3 điểm đã sửa sau phản biện, kèm lý do.
- **Tự kiểm tra:**
  1. Vì sao **Non-goals** giúp AI không over-engineer?
  2. "Ứng dụng phải nhanh" có phải acceptance criteria tốt không? Hãy viết lại cho đúng.

### Ngày 5: Skills, Hooks & Bộ công cụ Orchestrator v1
- **Mục tiêu:** Đóng gói quy trình thành công cụ tái sử dụng; phân biệt *xin AI làm* với *ép hệ thống đảm bảo*.
- **Tài liệu:** [Claude Code — Skills](https://code.claude.com/docs/en/skills) · [Claude Code — Hooks](https://code.claude.com/docs/en/hooks) · [Agent Skills (chuẩn mở)](https://agentskills.io) · `skills/README.md`.
- **Thực hành:**
  - **Architect:** phân biệt 4 cơ chế:
    - **Rules:** luôn được nạp vào context.
    - **Skills:** chỉ nạp khi cần; là chuẩn mở, dùng được trên nhiều tool.
    - **Slash commands:** người dùng gọi thủ công.
    - **Hooks:** code **bắt buộc** chạy trước hoặc sau tool call.
  - Hoàn thiện 4 skills:
    1. `write-spec`
    2. `plan-implementation`
    3. `audit-diff`
    4. `debug-root-cause`
  - Viết 1 Hook: chặn mọi thao tác ghi vào `.env*`, **hoặc** tự chạy formatter sau mỗi lần sửa file.
- **Done khi:**
  - [ ] 4 skills đã dùng thật ít nhất 1 lần (ghi lại ví dụ sử dụng trong `skills/README.md`).
  - [ ] Hook hoạt động: thử yêu cầu AI ghi vào `.env` và thấy bị chặn.
  - [ ] Tổng kết Tuần 1 trong `Progress_Log.md`.
- **Tự kiểm tra:**
  1. Team muốn mọi AI agent **không bao giờ** sửa file migration. Nên dùng rule, skill hay hook? Vì sao?
  2. Vì sao skill tốt hơn việc copy cùng một prompt dài mỗi lần?

---

## Tuần 2 (Ngày 6 – Ngày 10): Verification-First & Project 1

### Ngày 6: Verification-First & AI-TDD
- **Mục tiêu:** Dùng types và tests làm "hàng rào" để AI tự sửa trong phạm vi an toàn.
- **Tài liệu:** [pytest — Getting started](https://docs.pytest.org/en/stable/getting-started.html) · [Vitest guide](https://vitest.dev/guide/) · TypeScript `strict` mode.
- **Thực hành:**
  - **Architect:** vì sao TS strict, Pydantic, linter và automated tests quan trọng hơn trong thời đại AI: chúng là **tín hiệu phản hồi** để AI tự sửa lỗi.
  - **AI-TDD:** viết và duyệt test từ spec **trước**, sau đó giao AI viết code cho đến khi test pass, rồi kiểm tra xem AI có "lách test" không: hard-code kết quả, sửa test, hoặc dùng `skip`.
  - Viết `Doc/Phase1/verification-playbook.md` với **6-Point Human Diff Audit Checklist**.
- **Done khi:**
  - [ ] Một module nhỏ có ≥ 6 test viết trước code; toàn bộ pass.
  - [ ] Ghi lại ≥ 1 trường hợp AI cố "lách test" (hoặc giải thích bạn đã kiểm tra thế nào để chắc chắn AI không lách).
- **Tự kiểm tra:**
  1. Liệt kê 3 dấu hiệu AI đang "lách test".
  2. Test nào nên do con người viết, test nào có thể giao cho AI?

### Ngày 7 – Ngày 9: Project 1 — Fullstack Learning & Spec Tracker (`App/project1/`)

**Bài toán:** Ứng dụng web quản lý task học tập, mỗi task liên kết tới Spec/Doc tương ứng.

- **Backend (Python FastAPI + Pydantic + SQLite + `pytest`):**
  - CRUD cho learning tasks (`id`, `title`, `phase`, `status`, `spec_path`, `notes`, `created_at`). Lưu trong **SQLite**, viết SQL hoặc dùng ORM nhẹ nhưng phải đọc hiểu được câu SQL sinh ra.
  - Lọc theo `phase` và `status`; endpoint thống kê `% hoàn thành`.
  - Validation chặt: trả `422` / `404` rõ ràng khi dữ liệu sai.
- **Frontend (TypeScript + Vite/React hoặc Vanilla TS):**
  - Danh sách task, thanh tiến độ theo Phase, tạo / sửa / xóa task, bộ lọc.
  - Có đủ 3 trạng thái Loading / Empty / Error; TS strict.
- **CI (mới):** GitHub Actions chạy `pytest` + `tsc --noEmit` mỗi lần push. Tài liệu: [GitHub Actions docs](https://docs.github.com/en/actions).

| Task ID | Việc | Ước tính | Done khi |
| :--- | :--- | :---: | :--- |
| **P1-D07-T1** | Chốt API Contract + DB schema SQLite trong spec | 1.5h | Contract và schema đã review (AI phản biện + bạn sửa) |
| **P1-D07-T2** | Pydantic models + tầng DB (đọc hiểu được SQL) + test tầng DB | 2h | Test CRUD ở tầng DB pass |
| **P1-D07-T3** | Các endpoint CRUD + validation (`422`/`404`) | 2.5h | Gọi bằng `curl` đúng status code cho cả trường hợp lỗi |
| **P1-D07-T4** | Filter theo `phase`/`status` + endpoint thống kê + đủ test | 2h | **≥ 10 pytest pass**, chạy được bằng `uv run` |
| **P1-D08-T1** | Scaffold Vite + TS strict + API client có kiểu | 1.5h | `tsc --noEmit` không lỗi; gọi được `/health` |
| **P1-D08-T2** | Danh sách task + bộ lọc + thanh tiến độ, đủ 3 trạng thái Loading/Empty/Error | 2.5h | Cả 3 trạng thái hiển thị đúng khi giả lập |
| **P1-D08-T3** | Form tạo/sửa/xóa + hiển thị lỗi từ backend | 2h | Lỗi `422` hiện thông báo dễ hiểu trên UI |
| **P1-D08-T4** | Kiểm thử thủ công 5 user flows + sửa lỗi | 2h | 5/5 flows chạy đúng (ghi lại trong spec) |
| **P1-D09-T1** | Refactor + chạy `audit-diff` trên toàn dự án | 2h | Mọi phát hiện đã sửa hoặc ghi rõ lý do giữ lại |
| **P1-D09-T2** | Kiểm tra bảo mật cơ bản: CORS, validation, không lộ secrets | 1.5h | Checklist bảo mật đã điền |
| **P1-D09-T3** | GitHub Actions: `pytest` + `tsc --noEmit` mỗi lần push | 2h | **CI xanh trên GitHub** |
| **P1-D09-T4** | Viết README + thử clone về thư mục mới và chạy | 1.5h | Chạy được chỉ bằng cách làm theo README |

- **Tự kiểm tra:**
  1. Request "tạo task" đi qua những lớp nào, từ lúc click nút trên UI đến khi dữ liệu được ghi vào SQLite?
  2. Nếu CORS để `*` thì rủi ro là gì?
  3. Vì sao CI phải chạy test, không chỉ chạy trên máy của bạn?
- **⭐ Mở rộng:** Thêm Vitest cho frontend; thêm migration cho DB schema.

### Ngày 10: Demo, Review & Dự phòng
- **Buổi sáng — Dự phòng:** hoàn thành phần còn trễ của Ngày 1–9. Nếu không trễ, làm các mục ⭐ Mở rộng.
- **Buổi chiều — Demo với Mentor (45'):** Architecture walkthrough của Project 1: luồng UI → API → SQLite, cách xử lý lỗi, các quyết định thiết kế. Mentor chấm theo **Rubric Demo chung** trong [RoadMap — mục 6](./RoadMap.md#6-chuẩn-chất-lượng-dùng-chung-rubric-demo--question-bank).
- **Wrap-up:** hoàn thiện `Doc/Phase1/`, `Doc/Phase1/question-bank.md` (≥ 15 câu) và `Progress_Log.md`.

---

## Exit Criteria — Tiêu chí vượt ải Phase 1

- [ ] Giải thích được: token, context window, hallucination, context rot, và quy trình **Spec → Decompose → Orchestrate → Verify**.
- [ ] Dùng Git workflow an toàn; đọc hiểu nhanh code **TypeScript** lẫn **Python FastAPI**; viết được SQL cơ bản.
- [ ] Có **4 skills** đã dùng thật, `AGENTS.md` + `CLAUDE.md`, và ≥ 1 Hook đang hoạt động.
- [ ] Giải thích được khi nào dùng Opus / Sonnet / Haiku, và khác biệt giữa Rules, Skills và Hooks.
- [ ] **Project 1** chạy local; CI xanh (`pytest` ≥ 10 test + `tsc --noEmit`).
- [ ] Đạt **Rubric Demo** (≥ 7/10, không tiêu chí nào 0 điểm) và giải thích được 100% luồng dữ liệu mà không cần AI nhắc.
- [ ] `Doc/Phase1/question-bank.md` có ≥ 15 câu hỏi kèm câu trả lời.
