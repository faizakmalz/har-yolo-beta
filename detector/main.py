# detector/main.py
from ultralytics import YOLO
import cv2
import numpy as np
import requests
import time
from utils import extract_features_from_kps, simple_rule_based
# optional: from joblib import load; clf = load("models/clf.joblib")

# config
MODEL = "yolov8n-pose.pt"  # atau "yolov8n-pose" (ultralytics akan download)
BACKEND_URL = "http://localhost:8000/api/report"
CONF_THRESHOLD = 0.35
FPS_LIMIT = 10  # max inference per second
USE_ML = False  # kalau mau pake ML classifier

# load model
model = YOLO(MODEL)

# open camera: 0 untuk webcam, atau rtsp://... untuk CCTV
cap = cv2.VideoCapture(0)

last_sent = 0
interval = 1.0  # deteksi -> kirim ke backend tiap 1 detik (debounce)

while True:
    t0 = time.time()
    ret, frame = cap.read()
    if not ret:
        print("No frame")
        break

    results = model(frame, verbose=False)  # runs inference; returns list

    activity_label = None
    for r in results:
        # filter by confidence
        if r.boxes is None or len(r.boxes) == 0:
            continue

        # get keypoints: r.keypoints maybe
        # ultralytics result structure: r.keypoints.xy (tensor) etc.
        try:
            kps = r.keypoints.xy[0].cpu().numpy()  # Nx2 array
        except Exception:
            # fallback: skip if no keypoints
            continue

        # extract feature vector
        feat = extract_features_from_kps(kps, frame.shape)

        # rule-based classification (fast)
        activity_label = simple_rule_based(feat)

        # optional: ML classifier
        # if USE_ML:
        #     activity_label = clf.predict([feat])[0]

        # draw on frame
        for x, y in kps:
            cv2.circle(frame, (int(x), int(y)), 3, (0,255,0), -1)
        cv2.putText(frame, f"{activity_label}", (10,30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    # send to backend (debounced)
    if activity_label and (time.time() - last_sent) > interval:
        try:
            requests.post(BACKEND_URL, json={"activity": activity_label}, timeout=1.0)
            last_sent = time.time()
        except Exception as e:
            print("send failed:", e)

    cv2.imshow("HAR Detector", frame)
    # limit FPS
    dt = time.time() - t0
    if dt < 1.0 / FPS_LIMIT:
        time.sleep((1.0 / FPS_LIMIT) - dt)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
