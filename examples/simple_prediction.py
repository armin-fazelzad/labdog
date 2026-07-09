from labdog import labdog

# Replace with your image path
image_path = "dog.jpg"

# Predict breed
breed, confidence = labdog(image_path)

print(f"🐕 Breed: {breed}")
print(f"📊 Confidence: {confidence:.2f}%")
