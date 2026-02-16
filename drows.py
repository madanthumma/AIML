import cv2
import requests  # For sending API request to Alexa
import time

# Load Haar cascades for face and eye detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# Constants for drowsiness detection
EYE_CLOSED_FRAMES = 20
eye_closed_counter = 0
last_alert_time = 0  # To avoid frequent alerts
ALERT_DELAY = 10  # Minimum delay between alerts in seconds

# Alexa Alert Function
def alexa_alert():
    try:
        # Replace <API_ENDPOINT> with your Alexa-trigger Lambda endpoint
        response = requests.post("https://abcd1234.execute-api.us-east-1.amazonaws.com/prod/trigger_alert", 
                         json={"alert": "Drowsiness Detected"})
        if response.status_code == 200:
            print("Alexa alert triggered successfully.")
        else:
            print("Failed to trigger Alexa alert.")
    except Exception as e:
        print(f"Error triggering Alexa: {e}")

# Start video capture
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    drowsy_state = "NOT DROWSY"  # Default state

    for (x, y, w, h) in faces:
        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        roi_gray = gray[y:y+h, x:x+w]

        # Detect eyes within the face region
        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=10, minSize=(15, 15))

        # Check if eyes are detected
        if len(eyes) == 0:
            eye_closed_counter += 1
        else:
            eye_closed_counter = 0  # Reset counter if eyes are open

        # Determine drowsy state
        if eye_closed_counter >= EYE_CLOSED_FRAMES:
            drowsy_state = "DROWSY"
            cv2.putText(frame, "DROWSINESS ALERT!", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 8)

            # Trigger Alexa alert if delay is passed
            current_time = time.time()
            if current_time - last_alert_time > ALERT_DELAY:
                alexa_alert()
                last_alert_time = current_time

    # Display the drowsy state on the screen
    cv2.putText(frame, f"State: {drowsy_state}", (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0) if drowsy_state == "NOT DROWSY" else (0, 0, 255), 2)

    # Show the video feed
    cv2.imshow("Drowsiness Detection", frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release video capture and close windows
cap.release()
cv2.destroyAllWindows()
