import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# The '.' means 'search in the current folder'
IMG_DIR = "data/images"
MSK_DIR = "data/masks"

def verify():
    try:
        # Get first image
        img_name = [f for f in os.listdir(IMG_DIR) if f.endswith('.jpg')][0]
        mask_name = img_name.replace(".jpg", ".png")
        
        # Load
        img = cv2.imread(os.path.join(IMG_DIR, img_name))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mask = cv2.imread(os.path.join(MSK_DIR, mask_name), cv2.IMREAD_UNCHANGED)
        
        # Plot
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 1); plt.imshow(img); plt.title("Input RGB")
        plt.subplot(1, 2, 2); plt.imshow(mask, cmap='jet'); plt.title("Class IDs")
        print(f"Success! Unique IDs in mask: {np.unique(mask)}")
        plt.show()
    except Exception as e:
        print(f"Error: {e}. Check if 'data/images' folder exists inside FalconProject!")

if __name__ == "__main__":
    verify()