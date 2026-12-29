# Phase 2: Xây dựng Hệ thống AI-Native Fullstack — Claude API, Tools & Hybrid RAG

> [!NOTE]
> - **Thời lượng:** Tuần 3 – Tuần 4 (Ngày 11 – Ngày 20)
> - **Chuyển hóa:** Intern Orchestrator → **Junior AI-Native Fullstack Engineer**
> - **Stack thực hành:** TypeScript (Streaming UI + Zod) + Python (FastAPI, Pydantic, **Anthropic SDK**, Embeddings/RAG) + Docker
> - **Domain chứng chỉ chạm tới:** CCDV-P D2 (Integration, Reliability & Grounding), D6 (Latency/TTFT, Caching) · CCAR-P D2 (Models & Context), D3 (Integration)
> - **Định dạng ngày & nhịp học:** như [Phase 1 — Cách dùng tài liệu này](./Phase1_Foundations_and_AI_Workflow.md#cách-dùng-tài-liệu-này). Câu Tự kiểm tra ghi vào `Doc/Phase2/question-bank.md`.

### Kiến thức đầu vào (từ Phase 1)
- [ ] Project 1 chạy được và CI xanh.
- [ ] Viết được FastAPI endpoint có Pydantic model; viết được `fetch` + `async/await` trong TS.
- [ ] Đã có API key với **spend limit**; key nằm trong `.env`, và `.env` đã có trong `.gitignore`.

---

## Tuần 3 (Ngày 11 – Ngày 15): Claude API, Streaming, Structured Outputs & Tool Use

### Ngày 11: Claude Messages API & Backend AI Gateway
- **Mục tiêu:** Gọi Claude an toàn từ backend, có retry, đo token và latency, đi qua một interface nội bộ.
- **Tài liệu:** [Claude — Get started](https://platform.claude.com/docs/en/get-started) · [Errors](https://platform.claude.com/docs/en/api/errors) · [Rate limits](https://platform.claude.com/docs/en/api/rate-limits) · [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks).
- **Thực hành:**
  - **Architect:**
    - Kiến trúc chuẩn: Frontend → Backend AI Gateway → LLM provider. **Không bao giờ để API key ở trình duyệt.**
    - Cấu trúc một request: `system`, `messages`, content blocks, `max_tokens`, `temperature`.
    - Các giá trị của `stop_reason`; object `usage` (input, output và cache tokens).
    - **Lỗi có thể retry:** `429`, `529`, `5xx`. **Lỗi không nên retry:** `400`, `401`.
    - **Nơi chạy Claude:** ngoài Anthropic API, Claude còn có trên Amazon Bedrock, Google Vertex AI và Microsoft Foundry. Tính năng và cách xử lý dữ liệu có thể khác nhau giữa các nơi. Hôm nay chỉ cần biết là có; học sâu ở Phase 5, Module I.
  - **Orchestrate:**
    - Viết interface `LLMClient` gồm `generate()` và `stream()`. Implementation đầu tiên dùng Anthropic Python SDK.
    - Có timeout, retry với exponential backoff + jitter, và log `usage` + latency cho mỗi lần gọi.
- **Done khi:**
  - [ ] Endpoint `POST /api/ask` trả lời được câu hỏi; log có token in/out và latency.
  - [ ] Test giả lập lỗi `429` (mock) → client retry tối đa N lần rồi báo lỗi rõ ràng.
  - [ ] `Doc/Phase2/index.md` có sơ đồ kiến trúc AI Gateway.
- **Tự kiểm tra:**
  1. `stop_reason = max_tokens` nghĩa là gì, và UI nên xử lý thế nào?
  2. Vì sao retry cần có jitter?
  3. Vì sao không gọi LLM API trực tiếp từ frontend?

### Ngày 12: Structured Outputs — AI như một thành phần phần mềm tin cậy
- **Mục tiêu:** Nhận JSON đúng schema từ AI và validate ở cả 2 phía (backend và frontend).
- **Tài liệu:** [Claude — Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) · [Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) · [Pydantic](https://docs.pydantic.dev/latest/) · [Zod](https://zod.dev).
- **Thực hành:**
  - **Architect:**
    - Vì sao không parse văn bản tự do bằng regex.
    - Các cách ép AI trả JSON: structured outputs / JSON schema, hoặc *forced tool use* (`tool_choice`).
    - Vì sao **vẫn phải validate phía server**, kể cả khi đã ép schema.
    - **Chọn kỹ thuật cho tác vụ:** zero-shot, few-shot, nhắc model suy luận trong prompt (*prompted reasoning*), hay bật **extended thinking** (*native thinking*). Mỗi cách đánh đổi khác nhau về chất lượng, latency và chi phí.
  - **Orchestrate:**
    - Xây **Smart Note Extractor**: nhận 1 file Markdown trong `Doc/`, trả về `{ title, summary, key_concepts[], quiz_questions[], difficulty }`.
    - Validate bằng Pydantic ở backend và Zod ở frontend; khi dữ liệu sai schema thì fallback rõ ràng.
    - **Thí nghiệm nhỏ:** chạy cùng 10 file với 3 cấu hình (zero-shot, prompted reasoning, extended thinking), rồi so sánh chất lượng `key_concepts`, latency và token.
  - Tạo skill `design-schema`.
- **Done khi:**
  - [ ] Chạy trên 10 file khác nhau: 10/10 output qua được Pydantic validation.
  - [ ] Có test cho trường hợp output sai schema → hệ thống không crash, trả lỗi có cấu trúc.
  - [ ] Bảng so sánh 3 cấu hình, kèm kết luận khi nào đáng bật extended thinking.
- **Tự kiểm tra:**
  1. Schema có `difficulty` là enum, nhưng model trả về giá trị ngoài enum. Lớp nào phải bắt lỗi này?
  2. Vì sao cần định nghĩa schema ở cả 2 phía (Pydantic và Zod), và làm sao giữ 2 bên đồng bộ?

### Ngày 13: Real-Time Streaming (SSE) end-to-end
- **Mục tiêu:** Stream từng token từ Claude → FastAPI → giao diện TS, có nút dừng.
- **Tài liệu:** [Claude — Streaming](https://platform.claude.com/docs/en/build-with-claude/streaming) · MDN: Server-sent events, `ReadableStream`, `AbortController`.
- **Thực hành:**
  - **Architect:**
    - TTFT so với tổng latency.
    - Các event stream của Claude (`message_start`, `content_block_delta`, `message_stop`…) và cách map sang SSE của riêng bạn.
    - Xử lý khi người dùng hủy request.
  - **Orchestrate:**
    - Luồng streaming hoàn chỉnh, có nút **Stop generating**.
    - Hiển thị lỗi gọn gàng khi mất kết nối.
    - Khi người dùng bấm Stop, backend phải ngừng gọi LLM để không tiếp tục tốn token.
  - Vẽ Sequence Diagram (Mermaid) vào `Doc/Phase2/streaming-architecture.md`.
- **Done khi:**
  - [ ] TTFT p50 < 1.5s khi đo trên 10 request (đo ở local, model nhỏ).
  - [ ] Bấm Stop → log backend xác nhận đã hủy request tới Claude.
  - [ ] Ngắt mạng giữa chừng → UI hiện thông báo lỗi, không bị treo.
- **Tự kiểm tra:**
  1. Vì sao TTFT quan trọng với trải nghiệm hơn tổng latency?
  2. Nếu người dùng đóng tab mà backend không hủy request thì hậu quả là gì?

### Ngày 14 – Ngày 15: Tool Use loop & Prompt Caching
- **Mục tiêu:** Tự viết vòng lặp tool use nhiều lượt an toàn; giảm chi phí bằng prompt caching.
- **Tài liệu:** [Claude — Tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
- **Ngày 14 — Tool Use:**
  - **Architect:**
    - Bản chất tool calling: LLM chỉ **yêu cầu** gọi hàm; backend của bạn **validate và thực thi**.
    - Cặp block `tool_use` ↔ `tool_result` (khớp nhau qua `tool_use_id`, dùng `is_error` khi tool lỗi).
    - Parallel tool calls; `tool_choice`.
    - Client tools (bạn thực thi) so với server tools (Anthropic thực thi).
    - Thiết kế tool schema an toàn: mô tả rõ, ràng buộc tham số, chống path traversal.
  - **Orchestrate:** tự viết loop (không dùng framework) với 4 tools:
    1. `list_repo_docs()` — liệt kê tài liệu.
    2. `read_markdown_file(path)` — chỉ đọc file nằm trong allowlist.
    3. `calculate_roadmap_progress()` — tính % hoàn thành từ checkbox.
    4. `generate_study_quiz(topic, count)` — sinh quiz dạng structured output.
- **Ngày 15 — Hoàn thiện & Caching:**
  - Có giới hạn `max_iterations`.
  - UI hiển thị trạng thái tool (ví dụ: *"Đang đọc `Plan/RoadMap.md`..."*).
  - So sánh loop tự viết với Tool Runner của SDK.
  - Bật **prompt caching** cho system prompt + tool definitions; đo `cache_read_input_tokens`.
- **Done khi:**
  - [ ] Test bảo mật: `read_markdown_file("../../.env")` bị từ chối và trả `tool_result` có `is_error`.
  - [ ] Câu hỏi cần 2+ tool liên tiếp được trả lời đúng; số vòng lặp không vượt quá `max_iterations`.
  - [ ] Lần gọi thứ 2 có cache hit (`cache_read_input_tokens > 0`); bảng so sánh chi phí trước/sau nằm trong `Doc/Phase2/index.md`.
- **Tự kiểm tra:**
  1. Model gọi tool với tham số sai kiểu. Bạn trả về gì cho model?
  2. Vì sao phần nội dung ổn định phải đặt **ở đầu** prompt thì mới cache được?
  3. Khi nào dùng Tool Runner của SDK, khi nào tự viết loop?
- **⭐ Mở rộng:** Thêm 1 server tool (ví dụ web search) và so sánh trải nghiệm.

---

## Tuần 4 (Ngày 16 – Ngày 20): RAG, Citations & Project 2

### Ngày 16: Bản chất RAG — Ingestion, Chunking & Embeddings
- **Mục tiêu:** Tự xây indexer và hiểu 100% cơ chế bên dưới.
- **Tài liệu:** [Claude — Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings) · [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) · [sentence-transformers](https://www.sbert.net).
- **Thực hành:**
  - **Architect:**
    - Ra quyết định giữa **Long Context, RAG, Agentic Search và Fine-tuning**. *Agentic search* là khi agent tự dùng tool để tìm, giống cách AI coding agent duyệt codebase.
    - Chunking theo heading của Markdown; `chunk_size`, `overlap`; metadata (`file_path`, `section_title`, `phase`).
    - Embeddings và cosine similarity.
  - **Orchestrate:**
    - Viết indexer bằng Python, chạy trên `Plan/`, `Doc/`, `skills/`.
    - Embedding bằng model local hoặc provider; lưu vào SQLite/numpy, chưa dùng vector DB để thấy rõ cơ chế.
- **Done khi:**
  - [ ] Index toàn bộ repo; mỗi chunk có đủ metadata; có test cho chunker (không cắt ngang code block, giữ đúng heading).
  - [ ] Tạo **Retrieval Test Set** gồm 20 câu hỏi kèm "chunk đúng" do bạn tự gán. Bộ này dùng tiếp ở Ngày 17 và Phase 4.
- **Tự kiểm tra:**
  1. Chunk quá nhỏ và chunk quá lớn gây ra lỗi gì?
  2. Khi nào Long Context thắng RAG?

### Ngày 17: Hybrid Retrieval, Grounding & Citations
- **Mục tiêu:** Tìm đúng tài liệu, trả lời có trích dẫn, và không bịa.
- **Tài liệu:** [Claude — Citations](https://platform.claude.com/docs/en/build-with-claude/citations) · Contextual Retrieval (phần BM25 + reranking).
- **Thực hành:**
  - **Architect:**
    - Vì sao chỉ dùng vector search thì hay bỏ sót tên hàm, mã lỗi, tên file.
    - Hybrid search (vector + BM25) kết hợp bằng RRF; reranking.
    - Grounded generation: trích dẫn `[file#section]`, từ chối khi không có dữ liệu.
    - So sánh tự trích dẫn bằng prompt với **Citations API**.
    - **Chẩn đoán từng tầng:** ingestion → retrieval (recall@k) → rerank → generation (faithfulness).
  - **Orchestrate:**
    - Nâng retrieval lên Hybrid.
    - Đo recall@5 trên Retrieval Test Set cho cả vector-only và hybrid.
  - Tạo skill `review-rag`.
- **Done khi:**
  - [ ] Hybrid đạt **recall@5 ≥ 0.8** trên 20 câu (nếu chưa đạt, ghi rõ chẩn đoán từng tầng và hướng sửa).
  - [ ] 5 câu hỏi **ngoài tài liệu** → từ chối đúng ≥ 4/5.
  - [ ] 100% trích dẫn trỏ tới file và section có thật (kiểm tra bằng script).
- **Tự kiểm tra:**
  1. Câu trả lời sai dù tài liệu có đáp án. Bạn kiểm tra tầng nào trước, bằng chỉ số gì?
  2. RRF giải quyết vấn đề gì?

### Ngày 18 – Ngày 20: Project 2 — AI Study Copilot Fullstack (`App/project2/`)

**Đề bài:** AI Study Copilot chạy trên chính repo `AI_Native_Documentation`.

- **Backend (Python FastAPI):**
  - Index và re-index `Plan/`, `Doc/`, `skills/`.
  - Endpoint chat **stream qua SSE** và trả về danh sách **Sources** có cấu trúc.
  - Tool use: xem tiến độ học, tạo quiz bằng structured output.
  - **2 chế độ truy xuất** (cấu hình được): `rag` (Hybrid RAG) và `agentic` (model tự dùng `list_repo_docs` + `read_markdown_file`).
  - Tests cho chunker, retriever, an toàn của tool, và API schema.
- **Frontend (TypeScript + React/Vite):**
  - Chat với Markdown được stream.
  - Khung **Sources** bấm vào xem được đoạn trích.
  - Hiển thị tool đang chạy.
  - Tab **Interactive Quiz**.
- **Đóng gói (mới):** Dockerfile cho backend + `docker compose` chạy cả hệ thống bằng 1 lệnh. Tài liệu: [Docker — Get started](https://docs.docker.com/get-started/).

| Task ID | Việc | Ước tính | Done khi |
| :--- | :--- | :---: | :--- |
| **P2-D18-T1** | Viết spec (`Doc/Phase2/project2-spec.md`); dùng bảng chỉ tiêu bên dưới làm Acceptance Criteria | 1.5h | Spec đủ 6 phần; mỗi chỉ tiêu có cách đo |
| **P2-D18-T2** | Endpoint re-index + endpoint chat (chế độ `rag`) stream qua SSE, trả Sources có cấu trúc | 3h | Gọi bằng `curl` thấy token stream và danh sách Sources ở cuối |
| **P2-D18-T3** | Tích hợp tools (tiến độ, quiz) vào chat | 1.5h | Câu hỏi về tiến độ gọi đúng tool |
| **P2-D18-T4** | Tests cho chunker, retriever, an toàn của tool, API schema + CI | 2h | pytest pass, CI xanh |
| **P2-D19-T1** | Chế độ `agentic` + công tắc cấu hình `rag`/`agentic` | 2h | Cùng câu hỏi chạy được ở cả 2 chế độ |
| **P2-D19-T2** | Giao diện chat: stream Markdown + nút Stop | 2.5h | `tsc --noEmit` không lỗi; Stop hủy được request |
| **P2-D19-T3** | Khung Sources (bấm xem đoạn trích) + trạng thái tool | 1.5h | Bấm vào nguồn thấy đúng đoạn trích |
| **P2-D19-T4** | Tab Interactive Quiz render từ structured output | 2h | Quiz chấm điểm được; output sai schema không làm crash UI |
| **P2-D20-T1** | Dockerfile + `docker compose` | 2h | `docker compose up` chạy được cả hệ thống |
| **P2-D20-T2** | Đo bảng chỉ tiêu + so sánh `rag` và `agentic` (đúng/sai trên 20 câu, latency, token cost) | 2h | Bảng số liệu nằm trong `Doc/Phase2/` |
| **P2-D20-T3** | System Design Doc | 1.5h | Có sơ đồ, các quyết định chính và số liệu |
| **P2-D20-T4** | Demo với Mentor (phần thời gian còn lại dùng làm dự phòng) | 1h | Đạt Rubric Demo (≥ 7/10) |

**Chỉ tiêu nghiệm thu Project 2:**

| Chỉ số | Mục tiêu |
| :--- | :--- |
| Recall@5 (chế độ `rag`) | ≥ 0.8 |
| Từ chối đúng câu hỏi ngoài tài liệu | ≥ 4/5 |
| Trích dẫn hợp lệ | 100% |
| TTFT p50 (local) | < 1.5s |
| Tool đọc file ngoài allowlist | 0 lần thành công |
| Giảm chi phí nhờ prompt caching (từ lượt hỏi thứ 2) | ≥ 30% input cost |

- **Tự kiểm tra:**
  1. Với repo này, chế độ nào tốt hơn: `rag` hay `agentic`? Số liệu nói gì?
  2. Nếu repo lớn gấp 100 lần, câu trả lời có thay đổi không?
- **⭐ Mở rộng:** Thêm reranker; tự động re-index khi file thay đổi.

---

## Exit Criteria — Tiêu chí vượt ải Phase 2

- [ ] Vận hành được **AI Gateway** an toàn (Frontend TS ↔ Backend Python ↔ Claude API) với interface `LLMClient`.
- [ ] Làm chủ SSE Streaming, Structured Outputs (Pydantic & Zod) và tool use nhiều lượt; đọc hiểu `stop_reason`, `usage`, `tool_use`/`tool_result`.
- [ ] Chứng minh được **prompt caching** bằng số liệu.
- [ ] **Project 2** đạt bảng chỉ tiêu nghiệm thu và chạy bằng `docker compose`.
- [ ] Ra quyết định có số liệu giữa **RAG và Agentic Search**.
- [ ] Đạt **Rubric Demo**; `Doc/Phase2/question-bank.md` có ≥ 15 câu hỏi.
