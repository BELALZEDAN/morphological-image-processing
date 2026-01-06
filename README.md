# Morphological Image Processing with Python

This repository contains a Python project that demonstrates fundamental **morphological image processing** techniques applied to binary images.
The project focuses on **binary image conversion**, **region filling**, and **skeletonization**, implemented using OpenCV and NumPy.

The goal of this project is educational, providing a clear and practical example of how morphological operations work and how they can be applied to analyze the structure of shapes in digital images.

---

## 📌 Features

* Convert grayscale or color images into binary images using thresholding
* Apply **Region Filling** to fill closed shapes and internal holes
* Extract the **Skeleton (Medial Axis)** of binary shapes
* Automatically generate a demo image if no input image is provided
* Save and visualize all intermediate and final results

---

## 🧠 Concepts Covered

* Binary Image Representation
* Morphological Operations (Dilation, Erosion, Opening)
* Region Filling Algorithm
* Skeletonization Algorithm
* Structuring Elements

---

## 🛠 Technologies Used

* **Python**
* **OpenCV**
* **NumPy**
* **Matplotlib**
* **SciPy**

---

## 📂 Project Structure

```
.
├── main.py
├── 1_binary_image.png
├── 2_region_filling.png
├── 3_skeletonization.png
├── morphological_results.png
└── README.md
```

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/BELALZEDAN/morphological-image-processing.git
```

2. Install required libraries:

```bash
pip install opencv-python numpy matplotlib scipy
```

3. Run the program:

```bash
python main.py
```

4. Enter an image path when prompted, or press **Enter** to use the demo image.

---

## 🖼 Output

The program produces:

* A binary image
* A region-filled image
* A skeletonized image
* A combined visualization comparing the results

All outputs are saved automatically in the project directory.

---

## 🎓 Educational Purpose

This project was developed as part of studying **Digital Image Processing** and aims to help students understand how morphological operations work in practice through clear implementation and visualization.

---

## 📜 License

This project is open-source and available for educational and academic use.

---

## ✨ Author

**Belal Basam Zedan**
Computer Engineering Student
Interest areas: Image Processing, AI, Blockchain, and Software Engineering
