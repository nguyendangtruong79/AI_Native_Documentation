# Model Claude

| Tên mô hình | Chi phí (Input/Output) | Nên dùng theo đề xuất của Anthropic |
| :--- | :--- | :--- |
| **Opus** | 4 / 20 | Cần một lựa chọn mặc định, nhất là cho tác vụ lập trình dài |
| **Sonnet** | 2 / 10 | Khối lượng lớn, có bước kiểm tra lại kết quả |
| **Haiku** | 0,10 / 0,50 (prompt trên 100K token: 0,50 / 2,50) | Cần tốc độ: phân loại, trích xuất, định tuyến |
| **Fable** | 8 / 40 | Opus 5.5 đã tăng mức effort mà vẫn không đạt |

Nếu việc không gấp thì gửi prompt theo batch sẽ giảm chi phí một nửa.

Để chọn một mô hình AI cho một tác vụ phù hợp, ta nên:

- Đưa ra một bộ test case cho tác vụ ấy và yêu cầu cần đạt
- Thử từng mô hình từ hiện đại nhất đến cùi bắp nhất, nếu mô hình X-1 đạt được các tiêu chí đặt ra, không dại gì tiếp tục dùng tiếp mô hình X.
- Nếu mô hình X-1 không đạt được ta thử tăng effort và áp dụng một số kỹ thuật tăng hiệu quả, nếu không đạt thì mới chốt là dùng mô hình X.
