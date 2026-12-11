import cv2
import mediapipe as mp
import serial
import time

# Arduino Serial Communication
arduino = serial.Serial(
    port='COM10',
    baudrate=9600,
    timeout=1
)

time.sleep(2)

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_drawing = mp.solutions.drawing_utils


# Function to detect fingers
def detect_fingers(hand_landmarks, handedness):

    finger_tips = [8, 12, 16, 20]
    finger_states = [0, 0, 0, 0, 0]

    # Thumb detection
    thumb_tip = 4
    thumb_ip = 3

    if handedness == "Right":
        if hand_landmarks.landmark[thumb_tip].x < hand_landmarks.landmark[thumb_ip].x:
            finger_states[0] = 1

    else:
        if hand_landmarks.landmark[thumb_tip].x > hand_landmarks.landmark[thumb_ip].x:
            finger_states[0] = 1

    # Other four fingers detection
    for idx, tip in enumerate(finger_tips):

        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            finger_states[idx + 1] = 1

    return finger_states


# Start Webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not detected!")
    arduino.close()
    hands.close()
    exit()


print("Hand Gesture Recognition Started!")
print("Press ESC to exit.")

try:

    while cap.isOpened():

        success, image = cap.read()

        if not success:
            print("Camera frame not received!")
            break

        # Flip and convert image
        image = cv2.flip(image, 1)

        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        results = hands.process(rgb_image)

        if results.multi_hand_landmarks:

            for hand_landmarks, handedness in zip(
                results.multi_hand_landmarks,
                results.multi_handedness
            ):

                # Get hand label
                hand_label = handedness.classification[0].label

                # Draw landmarks
                mp_drawing.draw_landmarks(
                    image,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                # Detect fingers
                fingers_state = detect_fingers(
                    hand_landmarks,
                    hand_label
                )

                # Send data to Arduino
                arduino.write(bytes(fingers_state))

                # Display output
                print("Hand:", hand_label)
                print("Fingers State:", fingers_state)

                cv2.putText(
                    image,
                    f"Fingers: {sum(fingers_state)}",
                    (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

        cv2.imshow("Hand Gesture Recognition", image)

        # Press ESC to exit
        if cv2.waitKey(5) & 0xFF == 27:
            break

finally:

    cap.release()
    hands.close()
    cv2.destroyAllWindows()

    arduino.close()

    print("Project Stopped!")
