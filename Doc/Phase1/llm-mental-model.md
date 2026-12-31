# LLM Mental Model

> **Ngày:** 30 tháng 12, 2026

LLM hay Large Language Model là một mô hình học sâu (Deep Learning) đã được huấn luyện trên tập dữ liệu ngôn ngữ khổng lồ để hiểu, phân tích và tạo ra ngôn ngữ tự nhiên.

Hiện nay các AI phổ biến thì không chỉ còn là sinh văn bản nữa, ví dụ như ChatGPT hay Claude hiện nay đã được tích hợp khả năng tạo sinh các thể loại đa phương tiện.

Các LLM hiện nay không đảm bảo được thông tin đầu ra có chính xác hay không, do cơ chế của LLM là sinh kế tiếp các token dựa trên khả năng xuất hiện của token đấy khi đã biết những token ở trước đấy, ước lượng thông qua công thức xác suất có điều kiện $P(X|Y)$, dẫn đến là câu trả lời ấy dù có thể sai bét nhè nhưng lại đọc rất trôi chảy và thuyết phục → Đây cũng chính là vấn đề kinh điển của AI là hallucination.

```mermaid
flowchart LR
    I["Văn bản đầu vào"] -->|"Tokenization"| T["Token"]
    T --> C["Ngữ cảnh"]
    C --> P["Dự đoán token tiếp theo"]
    P -->|"Nối token mới rồi lặp lại"| C
    C -->|"Gặp token kết thúc"| O["Đầu ra"]
```

Đầu tiên, văn bản đầu vào sẽ được bộ Tokenizer ánh xạ sang dãy token tương ứng, quy tắc thì tuỳ theo từng AI, sau đó dãy token sẽ được xem là ngữ cảnh và nối token mới có xác suất xuất hiện cao nhất (có thể là không cao nhất, một số AI chọn ngẫu nhiên có ràng buộc tránh đầu ra bị trùng lặp), rồi lại xem nó là ngữ cảnh mới, lặp lại hành động đến khi gặp token kết thúc.

Mỗi token đều đóng góp một phần nhỏ tác động tới việc nối token tiếp theo, và việc sinh token thì không bao giờ đúng hoàn toàn và chắc chắn có sai số. Điều này dẫn đến khi độ lớn ngữ cảnh đạt đến một lượng nhất định, những thông tin tiếp theo sẽ chệch hướng so với ban đầu và có thể bỏ sót thông tin (do thông tin đã bị pha loãng và thực tế thì yêu cầu quan trọng thì vẫn có trọng số cao như các yêu cầu và câu trả lời trước đó của AI khi ước lượng xác suất nhưng chưa chắc nó đã đủ cao để tránh bị lấn át).
