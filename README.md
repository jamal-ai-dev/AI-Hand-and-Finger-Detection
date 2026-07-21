# ✋ AI Hand and Finger Detection

An AI-powered real-time hand and finger detection application built with **Python**, **OpenCV**, and **MediaPipe**. The application detects a user's hand through a webcam, tracks hand landmarks, and identifies the raised finger in real time.

---

## 📌 Features

- Real-time hand detection using a webcam
- Hand landmark tracking with MediaPipe
- Finger detection in real time
- Fast and accurate detection
- Lightweight and efficient application
- Easy-to-use Python implementation

---

## 🛠 Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

---

## 📂 Project Structure

```text
AI-Hand-and-Finger-Detection/
│
├── main.py
├── test.py
├── requirements.txt
├── .gitignore
├── README.md
└── screenshots/
    └── demo.png
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/jamal-ai-dev/AI-Hand-and-Finger-Detection.git
```

### 2. Navigate to the project folder

```bash
cd AI-Hand-and-Finger-Detection
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run the application

```bash
python main.py
```

The webcam will open automatically.

- Show your hand in front of the camera.
- The application will detect your hand and track all hand landmarks.
- It will identify the raised finger in real time.
- **Press `Q` on your keyboard to close the application.**

---

## 🧠 How It Works

This project uses **MediaPipe Hands** to detect and track hand landmarks from a live webcam feed. OpenCV captures each video frame, while MediaPipe identifies the hand and its key landmark points. The application analyzes these landmarks to determine which finger is raised and displays the result in real time.

---

## 📸 Screenshot

> Add a screenshot of your application after uploading it.

```text
screenshots/demo.png
```

Example:

```markdown
![Application Screenshot](screenshots/demo.png)
```

---

## 🎯 Future Improvements

- Detect multiple hands simultaneously
- Finger counting
- Hand gesture recognition
- Virtual mouse control
- Virtual keyboard
- Virtual volume control
- Screenshot capture
- FPS counter
- Modern graphical user interface (GUI)

---

## 🤝 Contributing

Contributions are welcome!

If you would like to improve this project, feel free to fork the repository, create a new branch, and submit a pull request.

---

## 👨‍💻 Author

**Muhammad Jamal Nasir**

GitHub: https://github.com/jamal-ai-dev

---

## ⭐ Support

If you found this project helpful, please consider giving it a **⭐ Star** on GitHub. Your support is greatly appreciated!

---