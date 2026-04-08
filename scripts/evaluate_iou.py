import torch
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. CORE MATH (The Evaluator)
# ==========================================
def calculate_iou(preds, labels, num_classes=10):
    """Calculates accuracy for each category."""
    ious = []
    # Get the predicted class by finding the highest value
    preds = torch.argmax(preds, dim=1)

    for cls in range(num_classes):
        # Where AI and Human both say "this is the object"
        intersection = ((preds == cls) & (labels == cls)).float().sum()
        # The total area covered by both AI and Human
        union = ((preds == cls) | (labels == cls)).float().sum()

        if union == 0:
            ious.append(float('nan')) 
        else:
            ious.append((intersection / union).item())
    return ious

# ==========================================
# 2. DATA WORK (The Setup)
# ==========================================
# Creating sample data to test the logic
torch.manual_seed(42)
sample_preds = torch.randn(1, 10, 64, 64) 
sample_labels = torch.randint(0, 10, (1, 64, 64))

# Run the math
results = calculate_iou(sample_preds, sample_labels)

# Clean results for the graph (round to 2 decimals)
clean_results = [0 if np.isnan(x) else round(x, 2) for x in results]

# ==========================================
# 3. VISUALIZATION (The Graph)
# ==========================================
def show_results(scores):
    categories = [f'Class {i}' for i in range(len(scores))]
    
    plt.figure(figsize=(10, 5))
    colors = ['#1f77b4' if s < 0.5 else '#2ca02c' for s in scores] # Green if good, Blue if low
    
    bars = plt.bar(categories, scores, color=colors, edgecolor='black')
    
    # Add a "Pass" line at 0.5
    plt.axhline(y=0.5, color='red', linestyle='--', label='Target Score (0.5)')
    
    # Put the numbers on top of the bars
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.01, yval, ha='center', va='bottom')

    plt.ylim(0, 1.0)
    plt.xlabel('Object Categories')
    plt.ylabel('IoU Score')
    plt.title('Team Project: Model Performance Evaluation')
    plt.legend()
    plt.grid(axis='y', alpha=0.3)
    
    print("\n--- Final Results ---")
    print(f"Scores per class: {scores}")
    print(f"Total Mean IoU: {np.mean(scores):.2f}")
    print("\nDisplaying Graph...")
    plt.show()

# Run the visualization
show_results(clean_results)