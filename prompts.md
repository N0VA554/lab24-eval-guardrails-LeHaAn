# AI Prompts Collection - Lab 24

File này lưu trữ toàn bộ các Prompt đã được sử dụng trong hệ thống Evaluation và Guardrail để đảm bảo tính minh bạch.

## 1. Giai đoạn A: Synthetic Test Set Generation
**Mục tiêu:** Tạo câu hỏi từ tài liệu với các độ khó khác nhau (Simple, Reasoning, Multi-context).

> "Verify if the following input is related to academic advising or recruitment..."
> (Sử dụng thông qua thư viện Ragas TestsetGenerator với các evolution types: simple, reasoning, multi_context).

## 2. Giai đoạn B: LLM-as-Judge

### Pairwise Comparison (So sánh cặp)
**Mục tiêu:** So sánh hai câu trả lời để tìm ra câu tốt hơn, chống bias vị trí.

```text
You are an impartial evaluator. Compare two answers to the same question.
Question: {question}
Answer A: {answer_a}
Answer B: {answer_b}

Rate based on: Factual accuracy, Relevance to question, Conciseness.
Output JSON only: {"winner": "A" or "B" or "tie", "reason": "..."}