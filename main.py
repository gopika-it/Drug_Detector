import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

from tensorflow.keras.models import load_model
import cv2
import numpy as np

#  Load AI model
model = load_model("model.h5",compile= False)

#  List of drug-related words
drug_words = [
    "cocaine", "weed", "heroin", "lsd", "mdma",
    "stuff", "powder", "dope", "joint", "high"
]

#  Folder path
folder_path = "input_folder"


# 🔹 Function to check text files
def check_text(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read().lower()

        for word in drug_words:
            if word in content:
                return "🚨 DRUG WORD DETECTED"

        return "SAFE"

    except Exception as e:
        return f"❌ Error reading file: {e}"


# 🔹 Function to check images
def check_image(path):
    try:
        img = cv2.imread(path)

        #  Check if image loaded
        if img is None:
            return "❌ Invalid image"

        img = cv2.resize(img, (224, 224))
        img = img / 255.0
        img = np.reshape(img, (1, 224, 224, 3))

        prediction = model.predict(img)

        #  Safe prediction handling
        confidence = float(prediction[0][0])

        if confidence > 0.8:
            return f"🚨 DRUG IMAGE DETECTED ({confidence:.2f})"
        else:
            return f" 🟢 SAFE ({confidence:.2f})"

    except Exception as e:
        return f"❌ Error processing image: {e}"


# 🔹 Main loop
if not os.path.exists(folder_path):
    print("❌ input_folder not found")
else:
    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)

        if file.lower().endswith(".txt"):
            result = check_text(full_path)

        elif file.lower().endswith((".jpg", ".png", ".jpeg", ".webp", ".avif")):
            result = check_image(full_path)

        else:
            continue

        print(file, ":", result)