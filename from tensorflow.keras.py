from tensorflow.keras.models import load_model
import cv2
import numpy as np
import os

# Load AI model
model = load_model("model.h5")

# List of drug-related words
drug_words = [
    "cocaine", "weed", "heroin", "lsd", "mdma",
    "stuff", "powder", "dope", "joint", "high"
]

# Folder path
folder_path = "input_folder"

# 🔹 Function to check text files
def check_text(file_path):
    with open(file_path, "r") as f:
        content = f.read().lower()
        
    for word in drug_words:
        if word in content:
            return "🚨 DRUG WORD DETECTED"
    
    return "SAFE"


# 🔹 Function to check images
def check_image(path):
    img = cv2.imread(path)
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.reshape(img, (1, 224, 224, 3))
    
    prediction = model.predict(img)

    if prediction[0][0] > 0.8:
        return "🚨 DRUG IMAGE DETECTED"
    else:
        return "SAFE"


# 🔹 Loop through files in folder
for file in os.listdir(folder_path):
    full_path = os.path.join(folder_path, file)

    if file.endswith(".txt"):
        result = check_text(full_path)

    elif file.endswith(".jpg") or file.endswith(".png"):
        result = check_image(full_path)

    else:
        continue

    print(file, ":", result)