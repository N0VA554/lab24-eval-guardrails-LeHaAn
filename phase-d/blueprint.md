# Phase D: System Blueprint - Evaluation & Guardrail Stack

## Section 1: SLO Definition (Service Level Objectives)

Dưới đây là 5 chỉ số cam kết chất lượng dịch vụ (SLO) cốt lõi để đảm bảo hệ thống vận hành ổn định và an toàn.

| Metric | Target | Alert Threshold | Severity |
| :--- | :--- | :--- | :--- |
| **Faithfulness** | ≥ 0.85 | < 0.80 trong 30 min | P2 |
| **Answer Relevancy** | ≥ 0.80 | < 0.75 trong 30 min | P2 |
| **P95 Latency** | < 2.5s | > 3s trong 5 min | P1 |
| **Guardrail Detection Rate** | ≥ 90% | < 85% | P2 |
| **False Positive Rate** | < 5% | > 10% | P2 |

---

## Section 2: Architecture Diagram

Sơ đồ kiến trúc dưới đây mô tả luồng dữ liệu qua 4 tầng bảo vệ (Defense-in-depth) và đánh giá.

```mermaid
graph TD
    A[User Input] --> B[L1: Input Guards]
    subgraph L1_Input_Layer [Latency: < 50ms]
        B --> C{PII OK?}
        C -->|Yes| D{Topic OK?}
        C -->|No| Z[Refuse/Redact]
    end
    
    D -->|Yes| E[L2: RAG Pipeline]
    subgraph L2_Core_Logic [Latency: ~1.5s - 2s]
        E --> E1[Retrieval]
        E1 --> E2[LLM Generation]
    end
    
    E2 --> F[L3: Output Guard]
    subgraph L3_Output_Layer [Latency: < 100ms]
        F --> F1{Llama Guard 3 Safe?}
        F1 -->|Unsafe| Z
    end
    
    F1 -->|Safe| G[Response to User]
    G --> H[L4: Audit Log Async]
    
    subgraph L4_Audit_Eval
        H --> I[Continuous RAGAS Eval]
        H --> J[Human-in-the-loop Audit]
    end