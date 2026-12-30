# Claude Code(1): Cách vận hành

> **Ngày:** 29 tháng 12, 2026

## Session

- Session là một phiên tương tác giữa người dùng và AI Agent, trong đó Claude duy trì lịch sử hội thoại và ngữ cảnh để thực hiện các tác vụ lập trình liên quan.
- Một session có thể bao gồm:
  - Prompt của người dùng
  - Phản hồi của Claude
  - Các lời gọi tool
  - Kết quả thực thi tool
  - Ngữ cảnh về mã nguồn và dự án
  - Tiến trình thực hiện nhiệm vụ

## Resume / Fork

- Resume và Fork đều là hai khái niệm liên quan đến session.
- Resume có tác dụng mở và tiếp tục trao đổi thông tin với một session đã tồn tại trước đó (không đổi session id)
- Fork có tác dụng nhân bản session hiện tại nhằm tạo một session mới kế thừa toàn bộ thông tin của session gốc và tiếp tục thực hiện trao đổi thông tin không ảnh hưởng đến session kia (Kết quả là sẽ có 2 session khác sessionid cùng kế thừa thông tin từ session gốc nhưng từ đấy sẽ phát triển sang hai hướng khác nhau, tương tự cơ chế fork process).

## Compaction

- Compaction là cơ chế nén ngữ cảnh (context) của một session bằng cách tóm tắt hoặc rút gọn ngữ cảnh, lịch sử tương tác nhằm giảm bớt lượng token của LLM nhưng vẫn giữ lại được thông tin quan trọng để Agent thực hiện nhiệm vụ.
- Thông tin cần giữ lại thường bao gồm:
  - Mục tiêu và yêu cầu của người dùng
  - Các quyết định đã thực hiện.
  - Kết quả quan trọng từ những lần gọi tool.
  - Những vấn đề chưa được giải quyết.
  - Các thông tin cần thiết để hoàn thành nhiệm vụ.
- Có hai loại Compaction:
  - Auto Compaction: Tự động nén ngữ cảnh khi lượng token tiến tới ngưỡng giới hạn.
  - Manual Compaction: Chủ động nén ngữ cảnh theo yêu cầu của người dùng.
    - Command: `/compact`
    - Khi chủ động nén ngữ cảnh, người dùng có thể đưa ra những trọng tâm ưu tiên giữ lại khi nén.
  - Claude sẽ tiếp tục phiên làm việc sau khi nén session mà không cần phải mở session mới.
- Compaction là một dạng nén có mất mát, do vậy thông tin chưa chắc được giữ lại, ví dụ như:
  - Yêu cầu ban đầu của người dùng.
  - Mất các yêu cầu hoặc ràng buộc ban đầu.
  - Tóm tắt sai nội dung tool result.
  - Mất thông tin về nguồn gốc và độ tin cậy của dữ liệu.

## Checkpoint/ Rewind

- Checkpoint là cơ chế đánh dấu và lưu lại trạng thái tại một thời điểm nhất định trong quá trình AI thực hiện nhiệm vụ, nhằm khôi phục lại trạng thái khi cần thiết
- Rewind là cơ chế hoàn tác một trạng thái bất kỳ, cho phép khôi phục đoạn hội thoại, mã nguồn hoặc cả hai tuỳ theo cơ chế của người dùng.
- Claude Code tự động tạo Checkpoint khi có một lượt tương tác mới, đồng thời lưu phiên bản của các tệp đã được chỉnh sửa thông qua công cụ chỉnh sửa file.
- Chỉ có thể lưu và hoàn tác những trạng thái có thể quản lý, những ảnh hưởng do thao tác đã thực hiện thì không thể hoàn tác: Gọi API, Gọi lệnh bash, …

## Permission Mode

- Permission Mode là cơ chế quy định cách thức xét duyệt các hành động do LLM đề xuất, đặc biệt khi gọi tool truy cập tài nguyên hoặc thay đổi trạng thái của môi trường thực thi.
- Permission Mode quyết định:
  - Hành động nào Agent được tự động thực hiện
  - Hành động nào cần người dùng xác nhận
  - Hành động nào bị từ chối
  - Mức độ tự chủ của Agent

```mermaid
flowchart TD
    A["LLM đề xuất phương án"] --> B["Permission Management<br/>Kiểm tra quyền và quy tắc"]
    B --> ALLOW["ALLOW"]
    B --> ASK["ASK"]
    B --> DENY["DENY"]
    ALLOW --> RUN["Thực hiện"]
    ASK -->|"USER OK"| RUN
    ASK -->|"USER REJECT"| BLOCK["Ngăn chặn"]
    DENY --> BLOCK
```

- Các Permission Mode trong Claude Code:
  - `default`/`manual`: Yêu cầu người dùng xác nhận các hành động cần cấp quyền.
  - `acceptEdits`: Tự động chấp thuận các yêu cầu chỉnh sửa file thuộc phạm vi cho phép.
  - `plan`: Phân tích và lập kế hoạch, hạn chế các hành động thay đổi trạng thái
  - `auto`: Sử dụng bộ phân loại an toàn để tự động đánh giá các hành động thay vì thường xuyên hỏi người dùng.
  - `dontAsk`: Từ chối các hành động cần cấp quyền mà không cần hỏi người dùng.
  - `bypassPermissions`: Bỏ qua phần lớn yêu cầu xác nhận quyền, mức độ rủi ro cao.
- Phân biệt Permission Mode và Permission Rule:
  - Permission Mode quy định cách thức duyệt hành động
  - Permission Rule quy định quyền hạn của những hành động và tài nguyên cụ thể.
- Permission Management nên được thực thi tại tầng Harness, tuyệt đối không được triển khai ở prompt.
- Áp dụng nguyên tắc quyền tối thiểu, bảo mật tối đa.

## Plan Mode

- Plan Mode là chế độ cấp quyền cho phép AI Agent tập trung vào việc thu thập thông tin, phân tích yêu cầu, khám phá mã nguồn và xây dựng kế hoạch thực hiện nhiệm vụ trước khi tiến hành thay đổi môi trường.
- Plan Mode giúp:
  - Hạn chế Agent thực hiện khi chưa rõ nhiệm vụ
  - Kiểm soát mức độ tự chủ của Agent
  - Cho phép người dùng phát hiện sai sót trước khi thực thi
  - Tăng khả năng giám sát của người dùng.

```mermaid
flowchart TD
    U["User Request"] --> P["Plan Mode"]
    P --> I["Thu thập thông tin"]
    P --> N["Phân tích yêu cầu và mã nguồn"]
    P --> K["Xây dựng kế hoạch thực hiện"]
    P --> R["User review & Approval"]
    R -->|"Reject"| D["Điều chỉnh"]
    R -->|"Accept"| E["Thực thi"]
```

## Một số lệnh cơ bản trong Claude Code

### Lệnh CLI

| Cú pháp lệnh | Chức năng |
| :--- | :--- |
| `claude` | Khởi tạo phiên làm việc |
| `claude -p "prompt"` | Gửi prompt ở chế độ không tương tác |
| `claude --continue` | Tiếp tục làm việc ở session gần nhất |
| `claude --resume` | Khôi phục session đã tồn tại |
| `claude --continue --fork-session` | Fork session |
| `claude --permission-mode plan` | Khởi chạy claude ở chế độ lập kế hoạch (Plan Mode) |
| `claude --version` | Kiểm tra phiên bản |

### Slash commands

| Cú pháp lệnh | Chức năng |
| :--- | :--- |
| `/help` | Xem hướng dẫn sử dụng |
| `/init` | Phân tích dự án và khởi tạo CLAUDE.md |
| `/clear` | Bắt đầu cuộc hội thoại mới |
| `/compact` | Nén ngữ cảnh |
| `/context` | Kiểm tra mức sử dụng Context Window |
| `/resume` | Khôi phục session |
| `/rename` | Đặt tên session |
| `/rewind` | Khôi phục trạng thái trước đó |
| `/permissions` | Quản lý quyền hạn |
| `/model` | Lựa chọn mô hình |
| `/memory` | Quản lý các chỉ dẫn memory |
| `/hooks` | Quản lý hooks |
| `/agents` | Quản lý các subagents |
| `/skills` | Xem các skills khả dụng |

## Skills

- Skills là tập hợp các chỉ dẫn, kiến thức chuyên môn, quy trình thực hiện nhiệm vụ và tài nguyên được đóng gói để AI Agent có thể sử dụng lại khi cần thiết.
- Skills giúp mở rộng khả năng của Agent mà không cần huấn luyện lại hoặc thay đổi trọng số mô hình.
- Một skills có thể chứa:
  - Instructions: Chỉ dẫn thực hiện nhiệm vụ
  - Domain Knowledge: Kiến thức chuyên môn
  - Workflow: Quy trình xử lý nhiệm vụ
  - Scripts: Mã nguồn hỗ trợ thực thi
  - References: Tài liệu tham khảo
  - Templates: Mẫu dữ liệu và kết quả đầu ra
- Agent có thể tự khám phá các skills khả dụng và sử dụng skill ấy.

## Subagents

- Subagent là một AI Agent được Agent chính hoặc Harness khởi tạo và giao phó một nhiệm vụ cụ thể trong quá trình giải quyết nhiệm vụ tổng thể.
- Subagent có thể có:
  - System Prompt riêng
  - Context window riêng.
  - Model, danh sách tools riêng
  - Permission riêng
  - Skills và kiến thức chuyên biệt
  - Trạng thái thực hiện nhiệm vụ riêng
- Mục đích chính của Subagent là phân chia nhiệm vụ, chuyên môn hoá và cô lập ngữ cảnh giữa các Agent.

## Hooks

- Là cơ chế cho phép Harness tự động thực thi một hành động hoặc đoạn mã khi có một sự kiện nhất định xảy ra khi thực hiện nhiệm vụ trong vòng đời của Harness.
- Hooks hoạt động theo mô hình Event-driven (Hướng sự kiện)
- Ví dụ:
  - Khi người dùng gửi prompt → Kiểm tra dữ liệu đầu vào
  - Khi tools trả về kết quả → Kiểm tra dữ liệu tools trả về
  - LLM có nhu cầu sử dụng một tools → Kiểm tra quyền hạn và ngữ cảnh.
  - Khi khởi tạo session → Thiết lập môi trường.

## MCP

- MCP là một giao thức mở, được Anthropic giới thiệu, nhằm chuẩn hoá cách các ứng dụng AI kết nối và trao đổi thông tin với các công cụ, dịch vụ và nguồn dữ liệu bên ngoài.
- MCP cho phép AI Agent:
  - Truy cập cơ sở dữ liệu
  - Đọc tài liệu và dữ liệu từ dịch vụ bên ngoài
  - Tương tác với GitHub, GitLab, Jira,…
  - Sử dụng các công cụ phân tích mã nguồn.
  - Tương tác với trình duyệt
  - Thực hiện các hành động thông qua API
- MCP sinh ra để giải quyết bài toán N\*M khi có N mô hình AI và M ứng dụng cần sử dụng.
