# ⏯️ Smart Auto Pause System (Face Detection Media Control)

A Python-based **AI Smart Pause System** that automatically pauses and resumes videos when the user leaves or returns in front of the screen.

This project uses **face detection + automation** to create a smart hands-free media experience.

---

# 🚀 Features

✔ Real-time face detection
✔ Automatically pauses video when user leaves
✔ Resumes playback when user returns
✔ Smart hands-free media control
✔ Lightweight and responsive system

---

# 🛠 Technologies Used

* Python
* OpenCV
* PyAutoGUI
* Haar Cascade Face Detection
* Time module

---

# 📂 Project Structure

```id="pause1"
smart-auto-pause-system
│
├── main.py
└── README.md
```

👉 Rename your file to **main.py** for clean structure.

---

# ⚙️ Installation

1️⃣ Install Python 3.x

2️⃣ Install required libraries:

```bash id="pause2"
pip install opencv-python pyautogui
```

---

# ▶️ How to Run

```bash id="pause3"
git clone https://github.com/ravigautam7739/smart-auto-pause-system.git
cd smart-auto-pause-system
python main.py
```

---

# 🧠 How It Works

1. Webcam continuously monitors the user
2. Face detection checks whether user is present

### 📌 Logic:

* Face detected →

  ```id="pause4"
  USER DETECTED
  ```

* No face detected for 2 seconds →

  ```id="pause5"
  USER LEFT
  ```

3. Program presses:

* `Spacebar` → Pause video
* `Spacebar` again → Resume video

4. Works with most media players and browsers

---

# 💻 Example Output

```id="pause6"
USER DETECTED
```

OR

```id="pause7"
USER LEFT
```

---

# 🎯 Use Cases

* Smart media control
* AI-based automation
* Productivity enhancement
* Touchless interaction systems
* Computer vision learning projects

---

# ⚠️ Notes

* Requires webcam
* Media player must support spacebar pause/play
* Good lighting improves detection accuracy
* Works best with single user

---

# 🔮 Future Improvements

* Eye tracking support
* Multi-user detection
* Netflix/YouTube integration
* Sound notifications
* Sleep mode automation

---

# ⭐ Support

If you found this project useful, give it a **star ⭐**.

---

# 📱 Follow for More Projects

I regularly share **Python, AI, and automation projects**.

Stay tuned 🚀
