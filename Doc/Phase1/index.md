# Phase 1 Documentation — Orchestrator Mindset & Fullstack Foundations

Thư mục này lưu trữ toàn bộ kiến thức tự tổng hợp, kết quả thực nghiệm, bản đặc tả (Spec) và checklist kiểm định của **Phase 1 (Tuần 1–2 | Ngày 1–10)**.

> [!NOTE]
> Tham chiếu kế hoạch học tập chi tiết tại [Plan/Phase1_Foundations_and_AI_Workflow.md](../../Plan/Phase1_Foundations_and_AI_Workflow.md).

## Mục lục tài liệu Phase 1

| Tài liệu | Ngày | Trạng thái | Nội dung chính |
| :--- | :---: | :---: | :--- |
| `index.md` *(file này)* | Ngày 1 | Đang cập nhật | LLM Mental Model & Nguyên tắc Orchestrator |
| `polyglot-foundations.md` | Ngày 2 | Chưa bắt đầu | Cheat sheet đọc & audit code TS/JS vs Python FastAPI |
| `context-engineering-lab.md` | Ngày 3 | Chưa bắt đầu | Thực nghiệm A/B: Vibe Coding vs Spec-Driven Context |
| `project1-spec.md` | Ngày 4 | Chưa bắt đầu | Engineering Mini-Spec cho Project 1 (Learning & Spec Tracker) |
| `verification-playbook.md` | Ngày 6 | Chưa bắt đầu | Verification-First & 6-Point Human Diff Audit Checklist |

---

## 1. LLM Mental Model cho Kỹ sư Phần mềm *(Ngày 1)*

> [!TIP]
> Ghi lại phần này bằng chính ngôn từ và ví dụ thực tế của bạn theo phương pháp Feynman.

### Các khái niệm cốt lõi cần nắm vững
- **Token & Tokenization:** *(Ghi chú của bạn...)*
- **Context Window & Context Rot:** *(Tại sao hội thoại càng dài AI càng dễ quên ràng buộc hoặc sinh lỗi?)*
- **Roles (`system`, `user`, `assistant`, `tool`):** *(Phân vai & mức độ ưu tiên chỉ dẫn)*
- **Temperature & Non-determinism:** *(Ảnh hưởng đến tính ổn định của code và JSON output)*
- **Hallucination:** *(Ví dụ thực tế về 1 lần AI bịa đặt API/hàm không tồn tại và cách phát hiện)*

---

## 2. Nguyên tắc của AI-Native Orchestrator

- **Spec trước, Code sau:** Không yêu cầu AI viết tính năng khi chưa chốt Input/Output, Edge Cases và Acceptance Criteria.
- **Chia nhỏ để kiểm soát:** Tách task thành các bước nhỏ độc lập thay vì tạo 1 diff khổng lồ khó review.
- **Verification-First:** Dựa vào TypeScript strict mode, Pydantic validation, Automated Tests và `git diff` để kiểm chứng thay vì cảm tính.
- **Trách nhiệm 100%:** Chỉ chấp nhận và commit mã nguồn mà bạn hiểu rõ luồng chạy và có thể tự giải thích lại.

---

## 3. Nhật ký lỗi gặp phải & Bài học (Lessons Learned)

| Ngày | Tình huống / Lỗi | Nguyên nhân gốc | Cách phòng tránh bằng Quy trình / Skill |
| :--- | :--- | :--- | :--- |
| *TBD* | *Ghi nhận lỗi thực tế đầu tiên khi làm việc với AI hoặc Git* | *...* | *...* |
