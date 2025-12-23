#Image Matrix Manipulation

import numpy as np

image = np.array([
    [40, 90, 120, 200],
    [30, 50, 90, 100],
    [20, 50, 120, 210],
    [10, 40, 80, 140]
])

print("Original Image:\n", image)

def image_matrix(image):    

    bright_image = image + 40
    bright_image = np.clip(bright_image, 0, 255)
    print("Brightened Image:\n", bright_image)

    inverted_image = 255 - image
    print("\nInverted Image:\n", inverted_image)

    cropped_image = image[1:3, 1:3]
    print("Cropped Image:\n", cropped_image)

    normalized_image = image / 255.0
    print("Normalized Image:\n", normalized_image)

    #Contrast Adjustment
    mean = np.mean(image)
    contrast_factor = 1.5  

    contrast_image = mean + contrast_factor * (image - mean)
    contrast_image = np.clip(contrast_image, 0, 255)

    print("Contrast Adjusted Image:\n", contrast_image)

    #Thresholding
    threshold = 100

    binary_image = np.where(image >= threshold, 255, 0)

    print("Binary Image (Thresholded):\n", binary_image)




image_matrix(image)
