# AI-Native Skills Library

Thư mục này là kho lưu trữ tập trung (**Single Source of Truth**) cho toàn bộ Agent Skills sử dụng trong hành trình **AI-Native Fullstack Orchestrator** — bao gồm cả các skill hữu ích cài từ nguồn **open-source** và các skill **tự phát triển**.

> [!NOTE]
> File cấu hình [.agents/skills.json](../.agents/skills.json) đã đăng ký tự động cả hai thư mục `skills/open-source/` và `skills/custom/` (loại trừ `_template`). Mọi skill đặt đúng cấu trúc `<tên-skill>/SKILL.md` bên trong hai thư mục này đều được AI Agent tự động nhận diện.

## Cấu trúc thư mục

```text
skills/
├── README.md                  # Danh mục tổng hợp & hướng dẫn quản lý skill
├── open-source/               # Các skill hay sưu tầm & cài đặt từ cộng đồng open-source
│   └── create-readme/
│       └── SKILL.md
└── custom/                    # Các skill tự phát triển cho quy trình Fullstack Orchestrator
    └── _template/             # Mẫu chuẩn để nhân bản nhanh khi viết skill mới
        └── SKILL.md
```

---

## 1. Open-Source Skills (`skills/open-source/`)

Danh sách các skill chất lượng từ cộng đồng đã kiểm duyệt và đưa vào sử dụng:

| Skill | Nguồn | File | Mục đích |
| :--- | :--- | :--- | :--- |
| `create-readme` | `github/awesome-copilot` | [create-readme/SKILL.md](./open-source/create-readme/SKILL.md) | Tạo và chuẩn hóa `README.md` cùng tài liệu Markdown theo chuẩn GFM & GitHub Admonitions |

### Cách cài thêm skill từ nguồn Open-Source

1. Cài đặt bằng CLI:

```bash
npx skills add <repo-url> --skill <skill-name>
```

2. Chuyển skill vừa cài từ `.agents/skills/` sang `skills/open-source/` để quản lý tập trung:

```bash
mv .agents/skills/<skill-name> skills/open-source/<skill-name>
```

3. Cập nhật bảng danh mục phía trên để dễ tra cứu.

---

## 2. Custom Skills tự phát triển (`skills/custom/`)

Toàn bộ custom skill tuân theo quy ước đặt tên `<verb>-<noun>` dạng `kebab-case`:

### Phase 1 — Nền tảng Spec & Verification *(Tuần 1–2)*
- [ ] `write-spec` — Soạn và phản biện Engineering Mini-Spec trước khi code.
- [ ] `plan-implementation` — Lập kế hoạch thực thi từng bước nhỏ và liệt kê phạm vi file trước khi sửa.
- [ ] `audit-diff` — Kiểm định `git diff` theo 6 tiêu chí (đúng spec, type-safe, edge cases, secrets, code sạch, khả năng giải thích).
- [ ] `debug-root-cause` — Quy trình chẩn đoán lỗi theo giả thuyết và bước tái hiện thay vì sửa mò.

### Phase 2 — Thiết kế Hệ thống AI *(Tuần 3–4)*
- [ ] `design-schema` — Thiết kế Structured Output JSON Schema chặt bằng Zod (TS) & Pydantic (Python).
- [ ] `review-rag` — Kiểm tra thiết kế Chunking, Hybrid Search, Grounding và trích dẫn nguồn.

### Phase 3 — Fullstack SDLC Automation *(Tuần 5–6)*
- [ ] `sync-api-contract` — Đồng bộ hợp đồng dữ liệu giữa Python Pydantic và TypeScript/Zod.
- [ ] `scan-security` — Quét nhanh lỗi bảo mật cơ bản (secrets, path traversal, prompt injection, input validation).
- [ ] `generate-tests` — Sinh test cases (`pytest` / `vitest`) từ Acceptance Criteria & Edge Cases.
- [ ] `update-docs` — Đồng bộ tài liệu kỹ thuật trong `Doc/` và `README.md` sau mỗi thay đổi lớn.

### Cách tạo một Custom Skill mới

1. Nhân bản từ thư mục mẫu:

```bash
cp -r skills/custom/_template skills/custom/<verb>-<noun>
```

2. Cập nhật `name`, `description`, `Workflow` và `Constraints & Verification` trong `skills/custom/<verb>-<noun>/SKILL.md`.
3. Đánh dấu hoàn thành trong danh sách phía trên.

> [!TIP]
> Mỗi khi phát hiện một prompt tốt, một lỗi AI hay lặp lại hoặc một checklist kiểm định hiệu quả, hãy đóng gói thành một skill trong `skills/custom/` để tái sử dụng cho các dự án sau.
