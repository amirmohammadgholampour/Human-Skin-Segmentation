# ==========================
# Import required packages 
# ==========================

import cv2 as cv 
import numpy as np 
import matplotlib.pyplot as plt 
from show_img import show_images

# ==========================
# List to store images for display
# ==========================

image_list_for_display = [] 

# ==========================
# Image paths
# ==========================

image_paths = [
    "input_data/000001.jpg",
    "input_data/000003.jpg",
    "input_data/000007.jpg",
    "input_data/000008.jpg",
    "input_data/000009.jpg"
]


for path in image_paths:  # Loop through all images

    # ==========================
    # Image configuration
    # ==========================

    image = cv.imread(path)  # Read image from path
    
    YCrCb_img = cv.cvtColor(image, cv.COLOR_BGR2YCrCb)  # Convert BGR image to YCrCb color space

    Y, Cr, Cb = cv.split(YCrCb_img)  # Split Y, Cr, and Cb channels
    
    # ==========================
    # Skin mask configuration
    # ==========================
    
    lower = np.array([123, 73], dtype=np.uint8)  # Lower bound for Cr and Cb

    upper = np.array([162, 112], dtype=np.uint8)  # Upper bound for Cr and Cb

    mask = cv.inRange(np.stack([Cr, Cb], axis=2), lower, upper)  # Apply mask on Cr and Cb channels
    
    # ==========================
    # Morphology operations to refine skin regions
    # ==========================

    kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (5, 5))  # Define morphological kernel

    mask_clean = cv.morphologyEx(mask, cv.MORPH_CLOSE, kernel)  # Closing operation to fill small holes
    
    mask_clean = cv.morphologyEx(mask_clean, cv.MORPH_OPEN, kernel)  # Opening operation to remove noise
    
    # ==========================
    # Apply mask and store images for display
    # ==========================

    output = cv.bitwise_and(image, image, mask=mask_clean)  # Apply mask to original image
    
    image_list_for_display.extend([
        (image, "Original"),
        (mask_clean, "Mask"),
        (output, "Output")
    ])

show_images(image_list_for_display, cols=3, figsize=(15, 10))