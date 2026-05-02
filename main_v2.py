import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(img_rgb)

    if results.multi_hand_landmarks and results.multi_handedness:
        for handLms, handType in zip(results.multi_hand_landmarks, results.multi_handedness):

            label = handType.classification[0].label  # Left / Right

            lm = handLms.landmark

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            fingers = []

            # ---------- THUMB FIX ----------
            # Right hand → thumb open if tip.x > ip.x
            # Left hand → thumb open if tip.x < ip.x

            if label == "Right":
                if lm[4].x > lm[3].x:
                    fingers.append(0)
                else:
                    fingers.append(1)
            else:  # Left hand
                if lm[4].x < lm[3].x:
                    fingers.append(0)
                else:
                    fingers.append(1)

            # ---------- OTHER FINGERS ----------
            tip_ids = [8, 12, 16, 20]

            for tip in tip_ids:
                if lm[tip].y < lm[tip - 2].y:
                    fingers.append(1)
                else:
                    fingers.append(0)

            total = sum(fingers)

            names = ["Fist", "One", "Two", "Three", "Four", "Open Hand"]
            gesture = names[total] if total <= 5 else ""

            # ---------- DISPLAY ----------
            cv2.putText(img, f'Gesture: {total}', (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 3)

            cv2.putText(img, gesture, (10, 110),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,255), 3)

            cv2.putText(img, f'Hand: {label}', (10, 160),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,0), 2)

    cv2.imshow("Hand Gesture V2 (Stable Final)", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
