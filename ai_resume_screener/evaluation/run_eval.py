
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.evaluation import calculate_metrics

if __name__ == "__main__":
    # Mock Data
    ground_truth_relevant = ["resume_1.pdf", "resume_3.pdf"]  # Resumes that are actually good for the JD
    system_retrieved = ["resume_1.pdf", "resume_2.pdf", "resume_3.pdf", "resume_5.pdf"] # Resumes system returned
    
    print("Ground Truth:", ground_truth_relevant)
    print("Retrieved:", system_retrieved)
    
    metrics = calculate_metrics(ground_truth_relevant, system_retrieved)
    
    print("\nEvaluation Metrics:")
    print(f"Precision: {metrics['precision']:.4f}")
    print(f"Recall:    {metrics['recall']:.4f}")
    print(f"F1 Score:  {metrics['f1_score']:.4f}")
