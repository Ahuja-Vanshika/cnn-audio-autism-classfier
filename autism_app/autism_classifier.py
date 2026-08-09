import os
import cv2
import numpy as np
import mediapipe as mp
from tensorflow.keras.models import load_model
from collections import Counter
from django.conf import settings


os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # Suppress TensorFlow logging

# === Configuration ===
MODEL_PATH = os.path.join(settings.BASE_DIR, "models", "best_model.h5")
IMAGE_SIZE = (224, 224)
EXTRACTION_SIZE = (416, 416)  # Size for eye extraction
BASE_OUTPUT_DIR = "extracted_eyes"  


mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

LEFT_EYE_LANDMARKS = [33, 133, 160, 159, 158, 157, 173, 468]
RIGHT_EYE_LANDMARKS = [362, 263, 387, 386, 385, 384, 398, 473]

label_map = {0: "Low", 1: "Mild", 2: "Medium", 3: "High"}

def get_next_video_folder(base_dir):
    """Create a new numbered folder for the video frames"""
    os.makedirs(base_dir, exist_ok=True)
    existing = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d.startswith("video_")]
    numbers = [int(name.split("_")[1]) for name in existing if len(name.split("_")) > 1 and name.split("_")[1].isdigit()]
    next_id = max(numbers) + 1 if numbers else 1
    video_folder = os.path.join(base_dir, f"video_{next_id:03d}")
    os.makedirs(video_folder, exist_ok=True)
    return video_folder

def extract_eyes_from_video(video_path, output_dir=None, time_interval_sec=1):
    """Extract eye frames from video at specified time intervals"""
    if output_dir is None:
        media_dir = os.path.dirname(os.path.dirname(video_path))
        output_dir = os.path.join(media_dir, BASE_OUTPUT_DIR)
    
    video_output_dir = get_next_video_folder(output_dir)
    print(f"🔍 Processing video: {os.path.basename(video_path)}")

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Failed to open video: {video_path}")
        return None

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(fps * time_interval_sec)
    print(f"✅ Video FPS: {fps}, extracting every {time_interval_sec} seconds ({frame_interval} frames)")

    frame_no = 0
    saved = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_no % frame_interval == 0:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb_frame)

            if results.multi_face_landmarks:
                h, w, _ = frame.shape
                landmarks = results.multi_face_landmarks[0].landmark

                for eye_label, eye_landmarks in [('left', LEFT_EYE_LANDMARKS), ('right', RIGHT_EYE_LANDMARKS)]:
                    points = [(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in eye_landmarks]

                    x_coords, y_coords = zip(*points)
                    x_min, x_max = max(min(x_coords) - 10, 0), min(max(x_coords) + 10, w)
                    y_min, y_max = max(min(y_coords) - 10, 0), min(max(y_coords) + 10, h)

                    eye_crop = frame[y_min:y_max, x_min:x_max]
                    if eye_crop.size == 0:
                        continue

                    eye_crop = cv2.resize(eye_crop, EXTRACTION_SIZE)
                    filename = f'{eye_label}_sec{int(frame_no / fps)}.jpg'
                    cv2.imwrite(os.path.join(video_output_dir, filename), eye_crop)
                    saved += 1

        frame_no += 1

    cap.release()
    print(f"✅ Saved {saved} eye images to {video_output_dir}")
    return video_output_dir if saved > 0 else None

def load_and_preprocess_image(image_path):
    """Load and preprocess an image for classification"""
    img = cv2.imread(image_path)
    if img is None:
        return None
    img = cv2.resize(img, IMAGE_SIZE)
    img = img.astype('float32') / 255.0  # Normalize
    return img

def predict_folder(model, folder_path):
    """Classify all images in a folder and return majority vote prediction"""
    image_files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    images = []

    for file in image_files:
        img_path = os.path.join(folder_path, file)
        img = load_and_preprocess_image(img_path)
        if img is not None:
            images.append(img)

    if not images:
        print(f"⚠️ No valid images found in {folder_path}")
        return None

    # Make predictions
    image_array = np.array(images)
    predictions = model.predict(image_array)
    predicted_classes = np.argmax(predictions, axis=1)
    
    # Majority vote
    most_common = Counter(predicted_classes).most_common(1)[0][0]
    return label_map[most_common]

def process_video_for_classification(video_path, model_path=MODEL_PATH, time_interval=1):
    """Process a video file and return autism severity classification"""
    print(f"🎬 Processing video: {video_path}")
    
    extracted_folder = extract_eyes_from_video(video_path, time_interval_sec=time_interval)
    if not extracted_folder:
        return "Error: Failed to extract eye frames"
    

    try:
        model = load_model(model_path)
        print("✅ Model loaded successfully.")
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return f"Error: Failed to load model: {str(e)}"
    
    # Step 3: Classify extracted frames
    severity = predict_folder(model, extracted_folder)
    
    if severity:
        print(f"🏁 Classification result for {os.path.basename(video_path)}: {severity}")
        return severity
    else:
        return "Error: Classification failed"

def process_all_videos_in_directory(directory, model_path=MODEL_PATH, time_interval=1):
    """Process all videos in a directory"""
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv']
    video_files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f)) and 
                  any(f.lower().endswith(ext) for ext in video_extensions)]
    
    results = {}
    for video_file in video_files:
        video_path = os.path.join(directory, video_file)
        result = process_video_for_classification(video_path, model_path, time_interval)
        results[video_file] = result
    
    return results

# Django integration function
def process_django_media_video(video_relative_path, media_root, model_path=MODEL_PATH, time_interval=1):
    """Process a video from Django media directory and return severity classification"""
    video_absolute_path = os.path.join(media_root, video_relative_path)
    if not os.path.exists(video_absolute_path):
        return "Error: Video file not found"
    
    return process_video_for_classification(video_absolute_path, model_path, time_interval)

# Example usage (when run directly)
if __name__ == "__main__":
    # When testing outside of Django
    import sys
    
    if len(sys.argv) > 1:
        video_path = sys.argv[1]
        result = process_video_for_classification(video_path)
        print(result)
    else:
        print("Please provide a video path to process.")
        print("Usage: python script_name.py path/to/video.mp4")