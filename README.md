
# ✋ Hand Gesture Controlled YouTube

A Python-based computer vision project that allows users to **control YouTube using hand gestures** detected through a webcam.
This project uses **OpenCV**, **MediaPipe**, and **PyAutoGUI** to recognize finger gestures and perform actions like opening YouTube, scrolling, pausing videos, and controlling volume.

---

## 🚀 Features

* Open YouTube automatically using hand gesture
* Scroll YouTube feed up and down
* Pause / Play videos
* Open YouTube Shorts
* Control system volume
* Real-time gesture detection using webcam

---

## 🖐 Gesture Controls

| Gesture        | Action              |
| -------------- | ------------------  |
| ✋ 5 Fingers   | Open YouTube        |
| ☝ 1 Finger    | Scroll Up           |
| ✌ 2 Fingers   | Scroll Down         |
| 🤟 3 Fingers   | Pause / Play Video  |
| 🖖 4 Fingers   | Open YouTube Shorts |
| 👍 Thumbs Up   | Volume Up           |
| 👎 Thumbs Down | Volume Down         |

---

## 🛠 Technologies Used

* **Python**
* **OpenCV**
* **MediaPipe**
* **PyAutoGUI**
* **Webbrowser module**

---

## 📦 Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/hand-gesture-youtube-control.git
```

2. Navigate to the project folder

```bash
cd hand-gesture-youtube-control
```

3. Install required libraries

```bash
pip install opencv-python mediapipe pyautogui
```


## ▶️ Run the Project

```bash
python gesture_youtube_control.py
```

After running the script, your **webcam will start detecting hand gestures**.

---

## 📸 How It Works

1. Webcam captures live video.
2. MediaPipe detects **hand landmarks**.
3. The number of fingers shown is identified.
4. Python triggers actions like **scrolling, pausing, opening YouTube**, or **volume control**.

---

## 📂 Project Structure

```
Hand-Gesture-Youtube-Control
│
├── main.py
├── README.md
└── requirements.txt
```

---

## 🎯 Future Improvements

* Add gesture recognition for **video forward/backward**
* Add **gesture sensitivity control**
* Support **Spotify / Netflix gesture control**



⭐ If you like this project, give it a **star on GitHub**!
