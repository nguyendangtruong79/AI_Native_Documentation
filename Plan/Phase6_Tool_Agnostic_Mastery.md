# Phase 6: Tool-Agnostic Mastery — Dùng được Bất kỳ AI Tool nào

> [!NOTE]
> - **Thời lượng:** **6 tuần Part-Time** (8–10 giờ/tuần) — 5 tuần học + 1 tuần Hero Defense & dự phòng
> - **Chuyển hóa:** Professional Claude Engineer → **Tool-Agnostic AI-Native Orchestrator (Mốc 3 — Hero)**
> - **Đích đến:** Đổi AI tool, model hay provider **không làm bạn mất năng lực** — vì bạn làm chủ *nguyên lý*, dùng *chuẩn mở*, và chọn tool bằng *số liệu eval*.

> [!IMPORTANT]
> **Nguyên tắc của Phase 6:** Tool thay đổi mỗi quý, nguyên lý thì không. Một Hero không hỏi *"Tool nào tốt nhất?"* mà hỏi *"Với bài toán này, đo bằng eval của tôi, tool/model nào đạt chất lượng mong muốn với chi phí & rủi ro thấp nhất?"*

---

## 0. Chuẩn bị trước khi vào Phase 6

### 0.1 Điều kiện đầu vào
- [ ] Hoàn thành Phase 5 (hoặc ít nhất đã thi CCDV-P).
- [ ] Capstone có: interface `LLMClient`, Golden Dataset, Red-Team Suite, eval runner chạy trong CI.
- [ ] Rules đã nằm trong `AGENTS.md`; `skills/` và MCP Server từ Phase 3 đang hoạt động.

### 0.2 Chọn bộ công cụ để thực hành

Chọn **trước Tuần 1** và ghi vào `Doc/Phase6/tool-lineup.md`. Ưu tiên free tier / bản dùng thử; mỗi nhóm phải khác "họ" với Claude để việc chuyển giao có ý nghĩa.

| Nhóm | Số lượng | Ví dụ loại công cụ |
| :--- | :---: | :--- |
| **LLM API / model** | ≥ 3 (gồm Claude) | 1 model Claude, 1 model của provider khác, 1 model open-weight chạy local hoặc qua API |
| **AI coding tool** | ≥ 3 (gồm Claude Code) | 1 AI IDE, 1 coding agent dạng CLI của hãng khác, 1 tích hợp trong IDE/nền tảng Git |
| **AI client hỗ trợ MCP** | ≥ 3 | Bất kỳ client nào hỗ trợ MCP (desktop app, IDE, CLI agent) |

> [!NOTE]
> Hệ sinh thái AI tool thay đổi rất nhanh. Tự kiểm chứng tính năng của từng tool tại thời điểm học bằng **tài liệu chính thức** của tool đó và ghi rõ **ngày kiểm chứng**. Không dựa vào trí nhớ hay bài viết cũ.

### 0.3 Ngân sách dự kiến

| Hạng mục | Ước tính | Cách kiểm soát |
| :--- | :--- | :--- |
| API của ≥ 2 provider ngoài Claude | $20–40 tổng | Đặt spend limit ở từng provider; chạy cross-model eval bằng batch nếu provider hỗ trợ |
| Gói trả phí AI coding tool (nếu cần) | $0–40 / tháng | Ưu tiên bản dùng thử; chỉ mua trong tháng làm Transfer Drill |
| Model local | $0 | Chạy model nhỏ trên máy nếu phần cứng cho phép |

### 0.4 Tài liệu nền
- [AGENTS.md](https://agents.md) — chuẩn mở cho file rules của AI coding agent.
- [Agent Skills](https://agentskills.io) — chuẩn mở cho Skills (`SKILL.md`).
- [MCP Specification](https://modelcontextprotocol.io/specification) — lớp tích hợp dùng chung giữa các AI client.
- [OpenTelemetry GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) — trace không phụ thuộc vendor.
- Tài liệu chính thức của từng tool trong `tool-lineup.md`.

---

## 1. Định dạng chuẩn của mỗi Tuần

Mỗi tuần gồm: **Mục tiêu · Kiến thức nền bổ sung · Tài liệu · Thực hành · Done khi (đo được) · Tự kiểm tra**.
**Nhịp tuần gợi ý (8–10 giờ):** 2h đọc tài liệu tool · 5–6h thực hành · 1–2h viết báo cáo vào `Doc/Phase6/`.

---

## Tuần 1 — Concept Map: Mọi AI Tool đều là cùng một bộ nguyên lý

- **Mục tiêu:** Nhìn mọi tool qua cùng một "bản đồ nguyên lý" thay vì học thuộc từng tool.
- **Kiến thức nền bổ sung:** Không. Tuần này dùng toàn bộ kiến thức Phase 1–5.
- **Tài liệu:** Tài liệu chính thức của các tool trong `tool-lineup.md` (phần rules/config, extensions, MCP, CLI/headless, pricing).
- **Thực hành:** Lập bảng ánh xạ khái niệm:

| Nguyên lý | Claude (đã học sâu) | Tool B | Tool C | Tool D |
| :--- | :--- | :--- | :--- | :--- |
| Project rules / memory | `CLAUDE.md` → `AGENTS.md` | | | |
| Reusable skills / prompts | Skills (`SKILL.md`), slash commands | | | |
| Policy bắt buộc | Hooks, permissions | | | |
| Tích hợp công cụ ngoài | MCP | | | |
| Subagents / song song | Subagents, worktrees | | | |
| Chạy headless trong CI | `claude -p` | | | |
| Quản trị cấp tổ chức | Managed settings, MCP allowlist | | | |
| Structured output / tool use | JSON schema, `tool_use` | | | |
| Caching / batch | Prompt caching, Batches API | | | |
| Data policy | Retention, training opt-out | | | |

  - Với mỗi ô: **Có** / **Có nhưng khác** / **Không có** → nếu không có, bạn bù bằng gì (script, CI, pre-commit, review thủ công)?
- **Done khi:**
  - [ ] `Doc/Phase6/concept-map.md` điền đủ 10 hàng × 4 cột, mỗi ô có link nguồn và ngày kiểm chứng.
  - [ ] Liệt kê ≥ 5 "khoảng trống" và cách bù cho từng khoảng trống.
- **Tự kiểm tra:**
  1. Tool B không có hooks. Làm sao vẫn đảm bảo "không bao giờ sửa file migration"?
  2. Nguyên lý nào giống nhau ở **mọi** tool bạn đã xem?

---

## Tuần 2 — Portable Orchestration Layer: Rules, Skills, MCP & Policy

- **Mục tiêu:** Đóng gói năng lực làm việc với AI theo chuẩn mở để mang sang mọi tool.
- **Kiến thức nền bổ sung:** pre-commit hooks (Git), cách mỗi tool tìm file rules/skills (theo tài liệu tool).
- **Tài liệu:** AGENTS.md · Agent Skills · MCP Specification · tài liệu config của từng tool.
- **Thực hành:**
  - **Rules:** `AGENTS.md` là nguồn sự thật duy nhất. Mỗi tool chỉ có một file "adapter" mỏng trỏ về nó.
  - **Skills:** rà soát `skills/` và tách phần *nguyên lý/checklist* (dùng được ở mọi nơi) khỏi phần *đặc thù tool*. Cập nhật `.agents/skills.json` và `skills/README.md`.
  - **MCP:** kết nối MCP Server từ Phase 3 vào 3 AI client.
  - **Policy:** những gì Hooks đang đảm bảo ở Claude Code cũng phải có trong **CI / pre-commit**, để vẫn có hiệu lực dù dùng tool nào.
- **Done khi:**
  - [ ] Cả 3 AI coding tool đọc được rules của repo. Kiểm chứng: hỏi mỗi tool "lệnh chạy test của repo là gì?" và nhận câu trả lời đúng mà không cần gợi ý.
  - [ ] MCP Server gọi được từ 3 client. Khác biệt được ghi vào `Doc/Phase6/portability-notes.md`.
  - [ ] Thử commit vi phạm policy (ví dụ sửa file bị cấm, lộ secret) bị chặn **dù không dùng Claude Code**.
- **Tự kiểm tra:**
  1. Vì sao không nên copy nguyên nội dung rules vào từng file config của từng tool?
  2. Policy nào **bắt buộc** phải nằm ở CI chứ không chỉ ở AI tool?

---

## Tuần 3 — Provider Adapter: Đổi model không sửa business logic

- **Mục tiêu:** Hoàn thiện `LLMClient` để Capstone chạy được trên nhiều provider.
- **Kiến thức nền bổ sung:** Adapter pattern; khác biệt API giữa các provider (định dạng message, tool calling, streaming events, cách báo lỗi, đơn vị tính usage).
- **Tài liệu:** API reference của provider thứ 2 và thứ 3 · tài liệu Claude Messages API (để đối chiếu).
- **Thực hành:**
  - Thêm ≥ 2 implementation ngoài Claude cho `LLMClient`. Mỗi implementation hỗ trợ: chat, streaming, structured output, tool use, đo usage/cost.
  - Viết **contract tests** dùng chung: cùng một bộ test chạy với mọi implementation.
  - Thêm **fallback**: provider chính lỗi hoặc timeout thì chuyển sang provider phụ, có ghi vào trace.
- **Done khi:**
  - [ ] Contract tests pass với ≥ 3 provider/model.
  - [ ] Toàn bộ test suite Capstone pass khi đổi provider chỉ bằng biến cấu hình, không sửa business logic.
  - [ ] Fallback hoạt động trong một bài test giả lập provider chính trả `5xx`.
- **Tự kiểm tra:**
  1. Tính năng nào của Claude (ví dụ prompt caching, citations) **không** nên trừu tượng hóa? Xử lý thế nào để không mất lợi thế?
  2. Lớp trừu tượng quá dày gây hại gì?

---

## Tuần 4 — Cross-Model Evaluation & Routing có dữ liệu

- **Mục tiêu:** Chọn model bằng số liệu eval, không bằng cảm giác.
- **Kiến thức nền bổ sung:** So sánh có ý nghĩa thống kê (chạy lặp để đo độ dao động, khoảng tin cậy). Nội dung này đã học ở Phase 5, Module D.
- **Tài liệu:** Eval report từ Phase 4–5 · bảng giá chính thức của từng provider.
- **Thực hành:**
  - Chạy **cùng Golden Dataset + Red-Team Suite** trên ≥ 3 model. Mỗi model chạy ≥ 3 lượt để đo độ dao động.
  - Lập bảng: accuracy, faithfulness, tool-call success, p95 latency, cost/request, red-team pass rate.
  - Thiết kế **routing policy** (loại tác vụ nào dùng model nào) dựa trên bảng trên.
- **Done khi:**
  - [ ] `Doc/Phase6/cross-model-eval.md` có bảng đủ chỉ số và độ dao động giữa các lượt.
  - [ ] Routing policy giảm **≥ 25% chi phí** so với dùng toàn model mạnh nhất, trong khi điểm chất lượng tổng **giảm không quá 2 điểm %** và red-team pass rate không giảm. Nếu không đạt, ghi rõ vì sao và chọn phương án nào.
- **Tự kiểm tra:**
  1. Model A điểm cao hơn model B 1 điểm % nhưng dao động giữa các lượt là ±3%. Kết luận gì?
  2. Vì sao red-team pass rate phải là điều kiện bắt buộc khi đổi model?

---

## Tuần 5 — Transfer Drill & Tool Selection Rubric

- **Mục tiêu:** Chứng minh quy trình S-D-O-V-R cho kết quả tốt **bất kể dùng AI coding tool nào**.
- **Kiến thức nền bổ sung:** Không.
- **Tài liệu:** Tài liệu "getting started" của từng AI coding tool.
- **Thực hành:**
  - Chọn 1 feature nhỏ của Capstone, đã có Spec và test sẵn (ước lượng 2–3 giờ nếu tự làm).
  - Thực hiện feature đó bằng **3 AI coding tool**, mỗi tool trên một branch riêng, theo đúng S-D-O-V-R. Đo:
    - Số test pass ở lần chạy đầu và số vòng sửa
    - Thời gian và chi phí
    - Số lỗi bạn bắt được khi Diff Audit
  - Viết **Tool Selection Rubric** cho một team: chất lượng trên eval của team, bảo mật và data policy, khả năng quản trị tập trung, hỗ trợ chuẩn mở (MCP, Skills, `AGENTS.md`), chi phí, mức độ lock-in.
- **Done khi:**
  - [ ] `Doc/Phase6/transfer-drill.md` có bảng số liệu của 3 tool. Cả 3 branch đều pass toàn bộ test và qua Diff Audit.
  - [ ] `Doc/Phase6/tool-selection-report.md` áp dụng rubric để đưa ra khuyến nghị cho một team cụ thể (giả định quy mô, ngân sách, yêu cầu dữ liệu).
- **Tự kiểm tra:**
  1. Chất lượng kết quả khác nhau giữa 3 tool chủ yếu do tool hay do chất lượng Spec/context bạn đưa vào?
  2. Team có dữ liệu nhạy cảm. Tiêu chí nào trong rubric là "loại trực tiếp" thay vì chỉ trừ điểm?

---

## Tuần 6 — Hero Defense (kèm thời gian dự phòng)

- **Đầu tuần:** Hoàn thiện phần còn trễ của Tuần 1–5. Chuẩn bị **Capstone v2**: routing đa model, fallback sang provider khác, eval suite chạy trên mọi model trong CI.
- **Hero Defense cùng Mentor (90 phút):**
  1. **Cold Start Challenge (60 phút):** Nhận 1 AI tool **chưa từng dùng**. Trong 60 phút phải cấu hình rules, MCP và policy cho repo, hoàn thành 1 task nhỏ có test, rồi giải thích đã ánh xạ nguyên lý như thế nào.
  2. **Architecture Defense (15 phút):** Bảo vệ Tool Selection Report và routing policy trước các câu hỏi về lock-in, chi phí, bảo mật dữ liệu.
  3. **Teach-back (15 phút):** Trình bày cho một người mới chủ đề *"Học sâu một AI tool rồi chuyển sang tool khác như thế nào"*.

### Rubric Hero Defense

| Tiêu chí | Chưa đạt (0) | Đạt (1) | Xuất sắc (2) |
| :--- | :--- | :--- | :--- |
| **Cold Start: kết quả** | Task chưa xong hoặc test fail | Task xong, test pass | Xong sớm, Diff Audit sạch, ghi chú rõ |
| **Cold Start: quy trình** | Prompt mơ hồ, sửa mò | Theo S-D-O-V-R | Tự tìm và cấu hình rules/MCP/policy trước khi giao việc |
| **Dựa trên số liệu** | Chọn tool theo cảm tính | Dẫn được số liệu eval | Nêu cả độ dao động và giới hạn của số liệu |
| **Đánh đổi & rủi ro** | Không nhắc tới | Nêu lock-in, chi phí, dữ liệu | Có phương án giảm thiểu cho từng rủi ro |
| **Teach-back** | Người nghe không làm theo được | Người nghe hiểu ý chính | Người nghe áp dụng được ngay với tool của họ |

**Ngưỡng đạt Hero:** tổng ≥ 7/10 và không có tiêu chí nào ở mức 0.

---

## Exit Criteria — Mốc 3: Tool-Agnostic AI-Native Hero

- [ ] **Concept Map** đa tool được kiểm chứng, có ngày cập nhật.
- [ ] `AGENTS.md`, `skills/` và MCP Server dùng được trên ≥ 3 AI client mà không phải viết lại. Policy quan trọng được ép bằng CI/pre-commit.
- [ ] Capstone chạy trên ≥ 3 provider/model qua `LLMClient`, có contract tests, fallback và **cross-model eval**.
- [ ] Routing policy đạt mục tiêu chi phí/chất lượng ở Tuần 4, hoặc có giải thích bằng số liệu nếu chưa đạt.
- [ ] Hoàn thành **Transfer Drill** trên 3 AI coding tool và đạt **Rubric Hero Defense**.
- [ ] Trả lời được câu hỏi *"Năng lực nào là của Claude, năng lực nào là của tôi?"* và chứng minh phần lớn năng lực thuộc về bạn.
