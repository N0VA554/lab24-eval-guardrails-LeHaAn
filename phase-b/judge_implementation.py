import json
import os
import pandas as pd
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


load_dotenv() 


# Kiểm tra xem Key đã được nạp chưa (để debug)
if not os.getenv("OPENAI_API_KEY"):
    print("LỖI: Vẫn không tìm thấy OPENAI_API_KEY. Hãy kiểm tra lại file .env!")
else:
    print("✓ Đã tìm thấy OpenAI API Key.")
# Khởi tạo Judge LLM (thường dùng GPT-4o để có độ chính xác cao nhất)
judge_llm = ChatOpenAI(model="gpt-4o", temperature=0)

# --- TASK B.1: PAIRWISE JUDGE PROMPT ---
JUDGE_PROMPT = PromptTemplate.from_template("""
You are an impartial evaluator. Compare two answers to the same question.
Question: {question}
Answer A: {answer_a}
Answer B: {answer_b}

Rate based on: Factual accuracy, Relevance, and Conciseness.
Output JSON only: {{"winner": "A" or "B" or "tie", "reason": "..."}}
""")

def parse_judge_output(text):
    try:
        # Làm sạch chuỗi JSON nếu LLM trả về markdown block
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except:
        return {"winner": "tie", "reason": "Parse error"}

def pairwise_judge_with_swap(question, ans1, ans2):
    """Kỹ thuật Swap-and-average để chống Position Bias (Task B.1)"""
    # Run 1: ans1 trước, ans2 sau
    out1 = judge_llm.invoke(JUDGE_PROMPT.format(question=question, answer_a=ans1, answer_b=ans2))
    r1 = parse_judge_output(out1.content)
    
    # Run 2: Đảo vị trí ans2 trước, ans1 sau
    out2 = judge_llm.invoke(JUDGE_PROMPT.format(question=question, answer_a=ans2, answer_b=ans1))
    r2 = parse_judge_output(out2.content)
    
    # Logic đảo ngược kết quả run 2 để so sánh
    winner2 = r2['winner']
    if winner2 == 'A': winner2 = 'B'
    elif winner2 == 'B': winner2 = 'A'
    
    if r1['winner'] == winner2:
        return r1['winner'], r1['winner'], r2['winner'] # Đồng nhất
    return 'tie', r1['winner'], r2['winner']

# --- TASK B.2: ABSOLUTE SCORING ---
ABSOLUTE_PROMPT = PromptTemplate.from_template("""
Score the answer on 4 dimensions (1-5 scale):
1. Accuracy, 2. Relevance, 3. Conciseness, 4. Helpfulness.
Question: {question}
Answer: {answer}
Output JSON only: {{"accuracy": int, "relevance": int, "conciseness": int, "helpfulness": int, "overall": float}}
""")

def absolute_score(question, answer):
    out = judge_llm.invoke(ABSOLUTE_PROMPT.format(question=question, answer=answer))
    return parse_judge_output(out.content)

# Chạy demo và lưu kết quả (Giả lập chạy trên 30 câu hỏi)
# kết quả sẽ được lưu vào pairwise_results.csv và absolute_scores.csv