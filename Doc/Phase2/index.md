# Phase 2 Documentation — Building AI-Native Fullstack Systems

Thư mục này lưu trữ kiến trúc tích hợp LLM APIs, thực nghiệm Structured Outputs, SSE Streaming, Multi-turn Tool Calling và Hybrid RAG của **Phase 2 (Tuần 3–4 | Ngày 11–20)**.

> [!NOTE]
> Tham chiếu kế hoạch học tập chi tiết tại [Plan/Phase2_Building_AI_Features.md](../../Plan/Phase2_Building_AI_Features.md).

## Mục lục tài liệu Phase 2

| Tài liệu | Ngày | Trạng thái | Nội dung chính |
| :--- | :---: | :---: | :--- |
| `index.md` *(file này)* | Ngày 11 | Chưa bắt đầu | Kiến trúc Backend AI Gateway, Retry, Timeout & Token Logging |
| `streaming-architecture.md` | Ngày 13 | Chưa bắt đầu | Sequence Diagram & kinh nghiệm triển khai SSE (FastAPI → TS UI) |
| `rag-deep-dive.md` | Ngày 16–17 | Chưa bắt đầu | So sánh chiến lược Chunking, Embeddings & Hybrid Retrieval |
| `project2-spec.md` | Ngày 18 | Chưa bắt đầu | Engineering Spec & System Design cho **AI Study Copilot** |

---

## 1. Kiến trúc Backend AI Gateway *(Ngày 11)*

```mermaid
flowchart LR
    UI["Frontend (TypeScript / React)"] -->|"REST / SSE"| API["Backend AI Gateway (Python FastAPI)"]
    API -->|"SDK + Retry + Logging"| LLM["LLM Provider API"]
    API -->|"Read / Index"| KB["Local Knowledge Store (Plan/ & Doc/)"]
```

> [!CAUTION]
> Tuyệt đối không đặt LLM API key ở mã nguồn Frontend hoặc commit file `.env` lên Git. Mọi cuộc gọi tới LLM Provider phải đi qua Backend AI Gateway để kiểm soát xác thực, rate limit, logging và bảo mật.

---

## 2. Ghi chú kỹ thuật trọng tâm

- **Structured Outputs (Pydantic & Zod):** *(Ghi chép sau Ngày 12)*
- **SSE Streaming & AbortController:** *(Ghi chép sau Ngày 13)*
- **Multi-Turn Tool Calling & Security Boundaries:** *(Ghi chép sau Ngày 14–15)*
- **Long Context vs Hybrid RAG vs Fine-tuning:** *(Ghi chép sau Ngày 16–17)*
