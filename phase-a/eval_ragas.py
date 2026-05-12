import pandas as pd
import json
import os
import sys
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision, context_recall
from datasets import Dataset, Features, Value, Sequence
from dotenv import load_dotenv

# Load API Key
load_dotenv()

def run_ragas_eval(testset_path, threshold=0.85):
    print(f"--- Bắt đầu đánh giá RAGAS: {testset_path} ---")
    
    if not os.path.exists(testset_path):
        print(f"Lỗi: Không tìm thấy file {testset_path}")
        sys.exit(1)

    # 1. Đọc dữ liệu và làm sạch triệt để
    df = pd.read_csv(testset_path)
    
    # Loại bỏ hoàn toàn các dòng trống (NaN)
    df = df.dropna(subset=['question']).reset_index(drop=True)

    # Đảm bảo có cột 'answer' (Yêu cầu bắt buộc để tính Faithfulness)
    if 'answer' not in df.columns:
        print("Cảnh báo: Thiếu cột 'answer'. Đang giả lập bằng 'ground_truth'...")
        df['answer'] = df['ground_truth']

    # Ép mọi cột text về string và xử lý NaN thành chuỗi rỗng
    for col in ['question', 'answer', 'ground_truth']:
        df[col] = df[col].fillna("").astype(str)

    # Chuẩn hóa format 'contexts' (Phải là List of Strings)
    def format_context(x):
        if isinstance(x, str):
            if x.startswith('['):
                try: return eval(x)
                except: return [x]
            return [x]
        return [str(x)] if pd.notna(x) else [""]
    
    df['contexts'] = df['contexts'].apply(format_context)

    # 2. Định nghĩa Schema (Features) - Đây là bước fix lỗi "should be type string"
    # Ép kiểu cứng cho từng cột trước khi nạp vào Dataset
    schema = Features({
        "question": Value("string"),
        "answer": Value("string"),
        "contexts": Sequence(Value("string")),
        "ground_truth": Value("string")
    })

    # Chỉ giữ lại các cột cần thiết cho Ragas
    df_eval = df[["question", "answer", "contexts", "ground_truth"]]
    
    dataset = Dataset.from_pandas(df_eval, features=schema)

    # 3. Thực hiện đánh giá
    print("Đang tính toán metrics (Faithfulness, Relevancy, Precision, Recall)...")
    try:
        result = evaluate(
            dataset,
            metrics=[faithfulness, answer_relevancy, context_precision, context_recall]
        )
    except Exception as e:
        print(f"Lỗi hệ thống Ragas: {e}")
        sys.exit(1)

    # 4. Lưu kết quả
    os.makedirs("phase-a", exist_ok=True)
    
    # Xử lý result_df an toàn
    res_df = result.to_pandas()
    if not isinstance(res_df, pd.DataFrame):
        res_df = pd.concat(list(res_df)) # type: ignore
        
    res_df.to_csv("phase-a/ragas_results.csv", index=False)
    
    summary = {
        "faithfulness": float(result["faithfulness"]),
        "answer_relevancy": float(result["answer_relevancy"]),
        "context_precision": float(result["context_precision"]),
        "context_recall": float(result["context_recall"])
    }
    
    with open("phase-a/ragas_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4)
    
    print("\n[SUCCESS] Kết quả đánh giá tóm tắt:")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    run_ragas_eval("phase-a/testset_v1.csv")