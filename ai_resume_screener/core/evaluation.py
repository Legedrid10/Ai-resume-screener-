
from typing import List, Set

def calculate_metrics(relevant_docs: List[str], retrieved_docs: List[str]):
    """
    Calculate Precision, Recall, and F1-score at K (where K is len(retrieved_docs))
    relevant_docs: Set of relevant document IDs (Ground Truth)
    retrieved_docs: List of retrieved document IDs (Predictions)
    """
    relevant_set = set(relevant_docs)
    retrieved_set = set(retrieved_docs)
    
    true_positives = len(relevant_set.intersection(retrieved_set))
    
    precision = true_positives / len(retrieved_set) if retrieved_set else 0.0
    recall = true_positives / len(relevant_set) if relevant_set else 0.0
    
    f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    return {
        "precision": precision,
        "recall": recall,
        "f1_score": f1
    }
