# Basmati Rice Adulteration: Dataset Collection & Training Guide

This guide is meant for the team to understand exactly how we will build our dataset from scratch, what data points (features) we will extract, and how the model training will consume this data.

---

## 1. Image Collection Strategy (How to Click the Pictures)

A high-quality model requires a highly consistent dataset. Here is exactly how we will capture the images:

### Camera & Environment Setup
*   **Background:** Use a solid, non-reflective matte background. Black or white chart paper/cardboard works best. Consistency is key.
*   **Lighting:** Use a fixed lighting source, like a cheap ring light or a desk lamp positioned at a 45-degree angle to avoid harsh shadows. Try to avoid mixing natural and artificial light during a single batch.
*   **Camera Position:** Mount the smartphone on a tripod or a DIY stand exactly **20 to 30 cm** directly above the grains. 

### Grain Arrangement
*   **Batch Photos:** Place 20–30 grains on the background per image. Spread them out slightly so they don't overlap too much (this helps our OpenCV segmentation later). 
*   **Isolated Photos:** Also take photos of single, isolated grains for pure, uncontaminated samples. 
*   **Target Volume:** We need a minimum of **3,000 to 5,000 total images**. Each member should aim to capture hundreds of images across different rice types.

### Categories (Classes) to Photograph
1.  **Class 0 (Pure Basmati):** Premium long-grain.
2.  **Class 1 (Non-Basmati):** IR-64, Parmal, Sona Masoori.
3.  **Class 3 (Imperfect):** Broken or immature grains.
4.  **Class 4 (Foreign Matter):** Small stones, husk fragments, etc.
*(Note: Mixed grain images will be used mainly for testing our end-to-end system, rather than training individual grain classification).*

---

## 2. Dataset Annotation & Preprocessing

Once images are clicked, they are just raw pixels. We must label them.

*   **Annotation (Roboflow):** We will upload images to Roboflow. Using the bounding box tool, we will draw boxes around *each individual grain* in an image and assign it the correct Class (0-4).
*   **Augmentation (Multiplying the Data):** Using Roboflow or Python (Albumentations), we will apply transformations to our images to increase our dataset size artificially by 3x-5x:
    *   *Flips & Rotations:* Rice can be at any angle. 
    *   *Brightness/Contrast Jitter:* Simulates different room lightings.
    *   *Slight Blur:* Simulates an out-of-focus phone camera.

---

## 3. The Dataset "Fields" & "Columns" (Feature Extraction)

Deep Learning (CNNs) will use the raw images directly. However, for Classical ML models (like Random Forest or SVM) and for Statistical Analysis, we will run OpenCV to measure the physical properties of the grains and export them into a **CSV format**. 

If you were to open our processed dataset in Excel, these are the columns (features) it will have:

| Column / Feature | Data Type | Description |
| :--- | :--- | :--- |
| `Grain_ID` | String | A unique identifier for the isolated grain (e.g., `IMG102_01`). |
| `Length_mm` | Float | The maximum length (major axis) of the grain. *Basmati relies heavily on this.* |
| `Width_mm` | Float | The maximum width (minor axis) of the grain. |
| `Aspect_Ratio` | Float | Calculated as `Length / Width`. *(Basmati is typically > 3.0).* |
| `Area` | Float | Total number of pixels constituting the grain. |
| `Perimeter` | Float | The total length of the grain's boundary/outline. |
| `Circularity` | Float | A mathematical measure of how "round" the grain is. |
| `Mean_Red` | Float | Average intensity of the Red color channel. |
| `Mean_Green` | Float | Average intensity of the Green color channel. |
| `Mean_Blue` | Float | Average intensity of the Blue color channel. |
| `Whiteness_Index`| Float | A calculated feature indicating how polished/white the grain is (used for identifying artificially shined old rice). |
| `Label` | Categorical | The target variable (e.g., `"Basmati"`, `"IR-64"`, `"Broken"`, `"Stone"`). |

---

## 4. How the Dataset is Used in Training

From a data-flow perspective, here is what happens next:

### A. Data Splitting
We will split our dataset (whether it's the image folders or the CSV rows) into three buckets:
*   **Training Set (80%):** The model studies this data to learn the patterns (e.g., what an aspect ratio of 3.2 looks like).
*   **Validation Set (10%):** Used during training to check if the model is memorizing (overfitting) or actually learning.
*   **Test Set (10%):** Completely unseen data. We only run this exactly once at the end to report our >90% accuracy goal.

### B. Deep Learning (CNN / EfficientNet) Pipeline
*   **Input:** Bounding box cropped images of individual grains (e.g., 224x224 pixel grids). 
*   **Process:** The CNN looks at the spatial arrangements of pixels.
*   **Output:** Probabilities for each of the classes. 

### C. Classical Machine Learning Pipeline 
*   **Input:** The CSV rows containing `Length_mm`, `Aspect_Ratio`, `Whiteness_Index`, etc.
*   **Process:** A model like Random Forest creates decision trees (e.g., "If Aspect_Ratio > 3.0 AND Whiteness_Index > 80, then it's Basmati").
*   **Output:** The final designated class label.
