# LLM và Agent

> **Ngày:** 18 tháng 12, 2026

- LLM là mô hình AI ngôn ngữ lớn được trên lượng dữ liệu lớn, có khả năng hiểu, biểu diễn và sinh ngôn ngữ tự nhiên tuỳ theo kiến trúc và mục tiêu huấn luyện (Họ GPT, họ Qween,…)
- LLM-based Agent là LLM được tích hợp thêm các công cụ, trong đó LLM đóng vai trò bộ não, điều phối sử dụng các công cụ để đạt được mục tiêu.

## Token

- Là đơn vị dữ liệu cơ bản của LLM sử dụng để biểu diễn và xử lý ngôn ngữ, đồng thời cũng là đơn vị đo dữ liệu đầu vào và dữ liệu đầu ra của LLM.
- Từ ngôn ngữ tự nhiên được người dùng nhập vào, sẽ có một bộ phận Tokenizer sẽ ánh xạ input của người dùng thành dãy token (Tokenization). Và từ kết quả xử lý cũng sẽ được Tokenizer ánh xạ ngược lại sang ngôn ngữ tự nhiên (Detokenization).
- Tuỳ theo từng thuật toán Tokenization, token có thể tương ứng với một char, một word hoặc là một subword.

## Context Window

- Là giới hạn tổng số token mà LLM có thể tiếp nhận và xử lý trong một ngữ cảnh tại một lần thực thi, bao gồm các token đầu vào và token đầu ra, tuỳ theo kiến trúc mô hình
- Kích thước Context Window bị giới hạn bởi chi phí tính toán, dung lượng bộ nhớ và khả năng xử lý ngữ cảnh dài của mô hình (Thực tế có thể mô hình được train ở tập dữ liệu mà các thành phần đều dài tối đa 256 token thì truyền dữ liệu đầu vào 512 token có thể giảm chất lượng suy luận).
- Kích thước giới hạn cho một lần gọi LLM, không phải trong một phiên.

## Tính không tất định của output

- Là đặc tính mà LLM có thể sinh ra kết quả khác nhau giữa các lần thực thi, dẫu input context đưa vào giữa các lần gọi LLM là như nhau.
- Thực tế có thể tạo ra mô hình tồn tại phụ thuộc hàm (context input → context output), tuy nhiên như vậy sẽ giảm sự đa dạng đầu ra, có thể tạo ra văn bản lặp lại.
- Do vậy, thường khi sinh token, ta sẽ không chọn token có xác suất phù hợp cao nhất mà ta sẽ lấy mẫu ngẫu nhiên theo phân bố xác suất. Việc chọn token có xác suất phù hợp cao nhất ở hiện tại chưa chắc cho kết quả phù hợp nhất ở toàn cục (Nguyên lý tham lam)
- Sai số khi tính toán số thực cũng có thể gây ảnh hưởng đến output đầu ra.
- Việc output có tính không tất định dẫn đến khó có thể tái hiện lại phục vụ cho audit.

## Hallucination - Ảo giác AI

- Là hiện tượng LLM sinh ra thông tin sai lệch, không có căn cứ hoặc mâu thuẫn với dữ liệu nguồn, nhưng trình bày có vẻ hợp lý và đáng tin cậy.
- Nguyên do là LLM được huấn luyện với mục tiêu là sinh văn bản hợp lý với ngữ cảnh chứ không đảm bảo được chính xác thông tin được sinh ra có hợp lý hay không.
- Một token được sinh ra không chính xác có thể sẽ dẫn đến sự sai sót lây chuyền, vì sinh token $N + 1$ thì sẽ phù thuộc với xác suất phù hợp với $N$ token trước đó. Dẫn đến mặc dù kiến thức thì sai lè nhưng đọc thì rất thuận miệng.
- Đối với Agent thì còn nguy hiểm hơn, do kết quả đầu ra không chỉ để cung cấp cho người dùng, mà còn được sử dụng để quyết định thực thi các công cụ khác.

## Tool Use

- Là cơ chế cho phép LLM truy cập và sử dụng các công cụ bên ngoài để mở rộng khả năng thực hiện công việc.
- LLM được cung cấp các công cụ có sẵn, từ đó suy luận, sử dụng công cụ và sinh yêu cầu sử dụng công cụ cùng các tham số mà công cụ yêu cầu và phù hợp với mục tiêu.

## Vòng lặp Agent

```mermaid
flowchart TD
    G["User Goal<br/>Mục tiêu của người dùng"] --> C["Xây dựng ngữ cảnh"]
    C --> L["LLM lập kế hoạch và suy luận"]
    L --> Q{"Hoàn thành mục tiêu"}
    Q -->|"Chưa"| T["Gọi công cụ"]
    T --> R["Tiếp nhận kết quả"]
    R -->|"Cập nhật ngữ cảnh, lặp lại"| C
    Q -->|"Rồi"| O["Trả về kết quả"]
```

## Những kiểu AI hay sai

### Misunderstanding - Hiểu sai yêu cầu

- AI hiểu sai mục đích, ý định và ràng buộc của người dùng.
- Chẳng hạn như yêu cầu người dùng kiểm tra xem tồn tại lỗ hổng ở trong mã nguồn không thì AI tiện tay sửa vài file lại cho đúng theo ý chí của AI mà không được người dùng yêu cầu.
- Cách khắc phục là bổ sung ngữ cảnh, đưa ra những ràng buộc cụ thể, làm rõ yêu cầu.

### Hallucination - Sinh thông tin sai lệch

- AI tạo ra AI không có căn cứ hoặc mâu thuẫn với dữ liệu thực tế
- Ví dụ như AI kết luận chương trình sử dụng một thư viện có tồn tại CVE không tồn tại.
- Nguyên nhân là do giới hạn kiến thức, dữ liệu huấn luyện hoặc cơ chế sinh token
- Giải pháp là cross check kết quả của AI trước khi kết luận.

### Reasoning Error - Suy luận sai

- AI có thông tin đầu vào chính xác nhưng quá trình suy luận hoặc lập kế hoạch không chính xác.
- Ví dụ như AI xác định được tồn tại một mảng tồn tại buffer overflow nhưng lại đi sửa mảng khác.
- Giải pháp là kiểm chứng từng bước một, chia nhỏ công việc ra nhiều giai đoạn.

### Tool Use Error - Sử dụng công cụ sai

- AI xác định được đúng mục tiêu cần làm nhưng lại sử dụng sai công cụ để thực hiện nhiệm vụ.
- Ví dụ như xác định được file cần sửa nhưng lại gọi công cụ `edit_file` với tham số là file khác=))).
- Giải pháp là cross check, kiểm tra quyền của agent,…

### Context & State Error - Sai lệch ngữ cảnh và trạng thái

- AI sử dụng thông tin lỗi thời, bỏ sót ràng buộc trước đó hoặc nhận định sai về trạng thái hiện tại của môi trường.
- Nếu sử dụng thông tin lỗi thời, thì do có thể bộ dữ liệu huấn luyện của LLM đã cũ thì khó mà khắc phục ngoài việc train tiếp.
- Ví dụ như nhận định chức năng đã qua tất cả các bài test nhưng thực tế thì cái gì cũng failed.

## Prompt Caching

- Là kỹ thuật lưu trữ và tái sử dụng các kết quả tính toán từ phần ngữ cảnh đầu vào đã được xử lý trước đó, nhằm giảm chi phí tính toán và thời gian phải hồi cho những lần gọi LLM tiếp theo.
- Ví dụ một Agent liên tục gọi LLM với:
  - System Prompt: 2K token
  - Tool Definitions: 3K token
  - Tài liệu nghiệp vụ: 15K token
  - User Prompt: Thay đổi theo từng yêu cầu

  Ta thấy rằng, 20K token tiền tố đầu tiên luôn luôn được đưa vào cho LLM ở tất cả lần gọi và kết quả đầu ra ở phần này thường giống nhau, do vậy thay vì tính toán ở tất cả ở tất cả các lần gọi, ta sẽ chỉ tính toán 1 lần và lưu lại, sau đó những prompt sau nếu prefix hit với cache thì ta lôi kết quả tính toán đã lưu ra và tái sử dụng.
- Do vậy mục tiêu ta phải cố gắng tăng độ dài prefix ở những lần gọi LLM để giảm chi phí.

## Chi phí token

| Tên mô hình | Giá trên 1M token Input | Giá trên 1M token Output |
| :--- | :--- | :--- |
| Claude Fable 5.2 | \$8 | \$40 |
| Claude Opus 5.5 | \$4 | \$20 |
| Claude Sonnet 5.5 | \$2 | \$10 |
| Gemini 4 Carbon | \$4 | \$20 |
| Gemini 4 Neon | \$3 | \$15 |
| Gemini 4 Hydrogen | \$1.50 | \$7.50 |
| Deepseek V4.1-Flash | Hit(\$0.003 Off-peak; \$0.006 peak)<br>Miss(\$0.15 Off-peak; \$0.3 peak) | \$0.6 Off-peak; \$1.2 peak |
| Deepseek V4-Pro | Hit(\$0.022 Off-peak; \$0.044 peak)<br>Miss(\$0.66 Off-peak; \$1.32 peak) | \$1.98 Off-peak; \$3.96 peak |
