import pandas as pd
from sklearn.metrics import cohen_kappa_score

def compute_kappa():
    # Load dữ liệu đã label thủ công (10 mẫu)
    df = pd.read_csv('phase-b/human_labels.csv')
    
    human = df['human_winner'].tolist()
    judge = df['judge_winner'].tolist()
    
    kappa = cohen_kappa_score(human, judge)
    print(f"Cohen's Kappa: {kappa:.3f}")
    
    if kappa >= 0.6:
        print("Interpretation: Substantial agreement - Production-ready ✓")
    elif kappa >= 0.4:
        print("Interpretation: Moderate agreement - Need monitoring")
    else:
        print("Interpretation: Weak agreement - Check judge prompt or bias")

if __name__ == "__main__":
    compute_kappa()