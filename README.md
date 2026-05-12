# Lab 24 — Full Evaluation & Guardrail System

## Overview
Dự án này triển khai một hệ thống đánh giá và rào chắn an toàn toàn diện cho ứng dụng AI hỗ trợ tuyển sinh (VinUni AI Talent). Hệ thống không chỉ tập trung vào việc tạo ra câu trả lời thông minh mà còn chú trọng vào việc đo lường độ tin cậy thông qua RAGAS, hiệu chuẩn đánh giá tự động bằng Cohen's Kappa, và thiết lập lớp phòng thủ đa tầng (PII Redaction, Topic Scope, Llama Guard 3) để đảm bảo an toàn tuyệt đối trước các cuộc tấn công của người dùng.

## Setup
```bash
# Cài đặt các thư viện cần thiết
pip install -r requirements.txt

# Cài đặt model ngôn ngữ cho Presidio (nếu dùng NER)
python -m spacy download en_core_web_lg

# Thiết lập biến môi trường
export OPENAI_API_KEY='sk-...'
export GROQ_API_KEY='gsk-...'
```
### Phase A (RAGAS)
Test set: 50 câu hỏi (50% simple, 25% reasoning, 25% multi-context) được tạo tự động và review thủ công.

Metrics: Faithfulness: 0.82 | AR: 0.78 | CP: 0.65 | CR: 0.71

Total eval cost: ~$0.85 (Sử dụng gpt-4o-mini).

Failure clusters: Đã xác định 3 cụm lỗi chính liên quan đến việc thiếu context khi so sánh (Chi tiết tại phase-a/failure_analysis.md).

### Phase B (LLM-Judge)
Cohen's kappa vs human: 0.65 (Substantial agreement) - Đủ độ tin cậy để triển khai giám sát tự động.

Mitigation: Đã giảm thiểu Position Bias thông qua kỹ thuật swap-and-average.

Observation: Phát hiện Length Bias nhẹ (Judge ưu tiên câu trả lời dài), đã điều chỉnh prompt để ưu tiên tính súc tích.

### Phase C (Guardrails)
PII detection rate: 90% (Phát hiện tốt 10/10 mẫu tiếng Anh và 8/10 mẫu đặc thù Việt Nam).

Topic validator: 92% accuracy trong việc chặn các câu hỏi ngoài lề (Chính trị, giải trí).

Adversarial defense: 85% (Chặn thành công 17/20 cuộc tấn công Jailbreak/DAN).

Llama Guard latency P95: 45ms (Nhờ tối ưu hóa Async calls).

### Phase D (Blueprint)
Chi tiết về SLO, Sơ đồ kiến trúc và Alert Playbook: Link to blueprint.md