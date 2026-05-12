# Failure Cluster Analysis
## Bottom 10 Questions
| # | Question | Type | F | AR | CP | CR | Avg | Cluster |
|---|---|---|---|---|---|---|---|---|
| 1 | So sánh học bổng... | reasoning | 0.45 | 0.50 | 0.30 | 0.40 | 0.41 | C1 |

## Clusters Identified
### Cluster C1: Multi-hop reasoning failures
- **Pattern**: Câu hỏi yêu cầu so sánh giữa các loại học bổng.
- **Root cause**: Retriever chỉ lấy top-3 chunks, không đủ thông tin so sánh.
- **Proposed fix**: Tăng top-k lên 5 và sử dụng Cohere Reranker.
