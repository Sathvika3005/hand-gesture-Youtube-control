import cv2
import mediapipe as mp
import pyautogui
import os
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 2
youtube_opened = False


def count_fingers(hand_landmarks):
    fingers = []
    tip_ids = [4, 8, 12, 16, 20]

    # Thumb (vertical check)
    if hand_landmarks.landmark[4].y < hand_landmarks.landmark[3].y:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for i in range(1, 5):
        if hand_landmarks.landmark[tip_ids[i]].y < hand_landmarks.landmark[tip_ids[i] - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers.count(1)


def is_thumb_up(hand_landmarks):
    return (
        hand_landmarks.landmark[4].y < hand_landmarks.landmark[3].y and
        hand_landmarks.landmark[8].y > hand_landmarks.landmark[6].y
    )


def is_thumb_down(hand_landmarks):
    return (
        hand_landmarks.landmark[4].y > hand_landmarks.landmark[3].y and
        hand_landmarks.landmark[8].y > hand_landmarks.landmark[6].y
    )


with mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7) as hands:

    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        current_time = time.time()

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                finger_count = count_fingers(hand_landmarks)

                cv2.putText(img, f'Fingers: {finger_count}', (10, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

                if current_time - last_action_time > cooldown:

                    # 👍 Volume Up
                    if is_thumb_up(hand_landmarks):
                        pyautogui.press("volumeup")
                        last_action_time = current_time

                    # 👎 Volume Down
                    elif is_thumb_down(hand_landmarks):
                        pyautogui.press("volumedown")
                        last_action_time = current_time

                    # 🖐 5 → Open YouTube
                    elif finger_count == 5 and not youtube_opened:
                        os.system("start https://www.youtube.com")
                        time.sleep(3)
                        pyautogui.hotkey("alt", "tab")
                        youtube_opened = True
                        last_action_time = current_time

                    # ☝️ 1 → Scroll Down
                    elif finger_count == 1 and youtube_opened:
                        pyautogui.moveTo(900, 500)
                        pyautogui.click()
                        for i in range(6):
                            pyautogui.scroll(-200)
                        last_action_time = current_time

                    # ✌️ 2 → Scroll Up
                    elif finger_count == 2 and youtube_opened:
                        pyautogui.moveTo(900, 500)
                        pyautogui.click()
                        for i in range(6):
                            pyautogui.scroll(200)
                        last_action_time = current_time

                    # 🤟 3 → Pause / Play
                    elif finger_count == 3 and youtube_opened:
                        pyautogui.press("space")
                        last_action_time = current_time

                    # 🖖 4 → Open Shorts
                    elif finger_count == 4 and youtube_opened:
                        os.system("start https://www.youtube.com/shorts")
                        last_action_time = current_time

        cv2.imshow("YouTube Gesture Control", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()