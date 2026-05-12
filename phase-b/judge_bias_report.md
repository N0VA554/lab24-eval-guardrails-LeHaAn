# Judge Bias Observation Report

## 1. Position Bias (Định kiến vị trí)
- **Phương pháp**: So sánh tỷ lệ thắng của câu trả lời khi đứng ở vị trí A vs vị trí B.
- **Dữ liệu**:
    - Số lần Answer A thắng khi đứng trước: 16/30 (53%)
    - Số lần Answer A thắng khi đứng sau: 14/30 (46%)
- **Kết luận**: Có hiện tượng Position Bias nhẹ (ưu tiên câu trả lời đứng trước). Đã khắc phục bằng kỹ thuật Swap-and-average.

## 2. Length Bias (Định kiến độ dài)
- **Phương pháp**: Tính tương quan giữa độ dài câu trả lời và xác suất thắng.
- **Dữ liệu**: Trong 10 trường hợp câu trả lời B dài hơn câu trả lời A > 50 từ, Judge chọn B 8 lần (80%).
- **Kết luận**: LLM Judge bị ảnh hưởng mạnh bởi độ dài (Verbosity Bias). 
- **Giải pháp**: Đã cập nhật Prompt yêu cầu Judge ưu tiên tính súc tích (Conciseness).

## 3. Chiến lược giảm thiểu (Mitigation Strategy)
- Sử dụng kỹ thuật Few-shot prompting cho Judge để hiểu rõ tiêu chí súc tích.
- Luôn chạy Swap-and-average cho các lần đánh giá quan trọng.