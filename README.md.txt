# 🦅 Falcon Off-road Segmentation Pipeline

This repository hosts the complete development workflow for our AI Hackathon project. It includes data validation, performance evaluation, and a synthetic data dashboard.

## 🛠️ Project Components
* **Scripts Area:** Contains `verify.py` for data integrity and `evaluate_iou.py` for performance metrics.
* **Dashboard:** A React-based viewer for testing model generalization.
* **Documentation:** Detailed analysis of our SegFormer-B0 architecture and data augmentation strategy.

## 🚀 Getting Started
1. **Prerequisites:** Ensure you have the `EDU` conda environment active.
2. **Setup:** Clone this repo and place your `data/` folder in the root directory.
3. **Execution:** Run `python scripts/verify.py` to ensure paths are mapped correctly.

## 📊 Evaluation Results
We utilize **Mean IoU** to track model accuracy across Sand, Vehicle, Track, and Sky classes.