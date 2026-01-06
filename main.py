import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage

def convert_to_binary(image, threshold=127):

    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()
    
    _, binary = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY)
    
    return binary

def region_filling(binary_image):
    filled = np.zeros_like(binary_image)
    
    h, w = binary_image.shape
    seed_point = (h // 2, w // 2)
    filled[seed_point] = 255
    
    se = np.ones((3, 3), dtype=np.uint8)
    
    boundary_complement = cv2.bitwise_not(binary_image)
    
    print("Starting Region Filling process...")
    iteration = 0
    
    while True:
        iteration += 1
        previous = filled.copy()
        
        dilated = cv2.dilate(filled, se)
        
        filled = cv2.bitwise_and(dilated, boundary_complement)
        
        if np.array_equal(filled, previous):
            print(f"Filling completed after {iteration} iterations")
            break
        
        if iteration > 1000:
            print("Reached maximum number of iterations")
            break
    
    result = cv2.bitwise_or(filled, binary_image)
    
    return result

def skeletonization(binary_image):
    if np.mean(binary_image) > 127:
        binary_image = cv2.bitwise_not(binary_image)
    
    se = cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))
    
    skeleton = np.zeros_like(binary_image)
    temp = binary_image.copy()
    
    print("Starting Skeletonization process...")
    iteration = 0
    
    while True:
        iteration += 1
        
        eroded = cv2.erode(temp, se)
        
        opened = cv2.morphologyEx(eroded, cv2.MORPH_OPEN, se)
        
        subset = cv2.subtract(temp, opened)
        
        skeleton = cv2.bitwise_or(skeleton, subset)
        
        temp = eroded.copy()
        
        if cv2.countNonZero(temp) == 0:
            print(f"Skeletonization completed after {iteration} iterations")
            break
        
        if iteration > 100:
            print("Reached maximum number of iterations")
            break
    
    return skeleton

def display_results(original, binary, filled, skeleton):

    plt.figure(figsize=(16, 10))
    
    plt.subplot(2, 3, 1)
    if len(original.shape) == 3:
        plt.imshow(cv2.cvtColor(original, cv2.COLOR_BGR2RGB))
    else:
        plt.imshow(original, cmap='gray')
    plt.title('Original Image', fontsize=14, fontweight='bold')
    plt.axis('off')
    
    plt.subplot(2, 3, 2)
    plt.imshow(binary, cmap='gray')
    plt.title('Binary Image', fontsize=14, fontweight='bold')
    plt.axis('off')
    
    plt.subplot(2, 3, 4)
    plt.imshow(filled, cmap='gray')
    plt.title('Region Filling\n(Filled Regions)', fontsize=14, fontweight='bold', color='green')
    plt.axis('off')
    
    plt.subplot(2, 3, 5)
    plt.imshow(skeleton, cmap='gray')
    plt.title('Skeletonization\n(Skeleton)', fontsize=14, fontweight='bold', color='purple')
    plt.axis('off')
    
    plt.subplot(2, 3, 6)
    comparison = cv2.addWeighted(filled, 0.5, skeleton, 0.5, 0)
    plt.imshow(comparison, cmap='gray')
    plt.title('Comparison of Results', fontsize=14, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('morphological_results.png', dpi=300, bbox_inches='tight')
    print("\nResults saved to file: morphological_results.png")
    plt.show()

def save_results(binary, filled, skeleton):
    cv2.imwrite('1_binary_image.png', binary)
    cv2.imwrite('2_region_filling.png', filled)
    cv2.imwrite('3_skeletonization.png', skeleton)
    print("\nProcessed images saved:")
    print("  - 1_binary_image.png")
    print("  - 2_region_filling.png")
    print("  - 3_skeletonization.png")

def main():

    print("="*70)
    print("Morphological Operations: Region Filling & Skeletonization")
    print("="*70)
    
    image_path = input("\nEnter image path (or press Enter to use demo image): ").strip()
    
    if not image_path:
        print("\nCreating demo image...")
        img = np.zeros((400, 400), dtype=np.uint8)
        cv2.circle(img, (150, 150), 80, 255, 3)
        cv2.rectangle(img, (250, 50), (350, 250), 255, -1)
        cv2.rectangle(img, (50, 250), (80, 380), 255, -1)
        cv2.rectangle(img, (120, 250), (150, 380), 255, -1)
        cv2.rectangle(img, (50, 300), (150, 330), 255, -1)
        
        original = img.copy()
        print("Demo image created successfully!")
    else:
        original = cv2.imread(image_path)
        if original is None:
            print(f"Error: Image not found at path: {image_path}")
            return
        print(f"Image loaded: {image_path}")
    
    print("\n" + "="*70)
    
    print("\n[1] Converting image to binary...")
    binary = convert_to_binary(original)
    print("    ✓ Conversion successful")
    
    print("\n[2] Applying Region Filling operation...")
    filled = region_filling(binary)
    print("    ✓ Region Filling completed")
    
    print("\n[3] Applying Skeletonization operation...")
    skeleton = skeletonization(binary)
    print("    ✓ Skeletonization completed")
    
    print("\n[4] Saving results...")
    save_results(binary, filled, skeleton)
    
    print("\n[5] Displaying results...")
    display_results(original, binary, filled, skeleton)
    
    print("\n" + "="*70)
    print("All operations completed successfully! ✓")
    print("="*70)

if __name__ == "__main__":
    main()