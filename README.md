# 💊 Drug Detector

### Image-Based Drug Detection Using Machine Learning

Drug Detector is a Python-based image classification project that identifies whether an input image belongs to the **Drug** or **Non-Drug** category using a trained machine learning model.

The project uses image classification techniques to analyze input images and generate predictions based on patterns learned from the training dataset.

## 🎯 Objective

The primary objective of this project is to develop an automated image classification system that distinguishes drug-related images from non-drug images.

The system performs binary classification:

- **Drug:** Identifies images classified as drug-related.
- **Non-Drug:** Identifies images classified as non-drug-related.

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- Machine Learning
- Image Processing

## 📂 Project Structure

```text
Drug-Detector/
│
├── .vscode/
│
├── DRUG(img)/
│
├── input_folder/
│
├── not drug/
│
├── main.py
├── model.h5
├── labels.txt
├── requirements.txt
│
├── pills.jpg
├── food.webp
│
└── README.md
```

## ⚙️ How It Works

1. **Image Input:** Provide an image to the detection system.
2. **Preprocessing:** The input image is prepared for model prediction.
3. **Model Loading:** The trained model (`model.h5`) is loaded.
4. **Classification:** The model analyzes the image and predicts its category.
5. **Result:** The system displays whether the image is classified as Drug or Non-Drug.

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- pip

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project

```bash
cd Drug-Detector
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python main.py
```

## 📊 Model

The project uses a pre-trained model stored in `model.h5` for image classification.

The classification labels are maintained in `labels.txt`.

## 🔮 Future Improvements

- Improve model accuracy.
- Expand the image dataset.
- Support more diverse image categories.
- Develop a user-friendly web interface.
- Deploy the application for real-world testing.

## ⚠️ Disclaimer

This project is developed for educational purposes. Its predictions are experimental and should not be used as the sole basis for medical, forensic, or law-enforcement decisions.

## 👩‍💻 Author

**Gopika S**

B.Tech Information Technology Student

---

If you find this project interesting, consider giving the repository a star!
