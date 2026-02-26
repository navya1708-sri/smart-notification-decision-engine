# 🚀 Smart Notification Decision Engine

An intelligent notification evaluation system built using FastAPI.  
This project analyzes user events and determines whether a notification should be sent immediately or delayed based on priority.

---

## 📖 Project Overview

The Smart Notification Decision Engine evaluates incoming user events such as messages, reminders, or alerts and decides:

- Send Now
- Delay
- Ignore

based on priority hints and event type.

---

## 🛠️ Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- Git & GitHub

---

## 📂 Project Structure

notification-engine/
│
├── main.py
├── models.py
├── requirements.txt
└── README.md

---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
2️⃣ Run Server
uvicorn main:app --reload
3️⃣ Open in Browser
http://127.0.0.1:8000/docs
📡 API Endpoint
POST /evaluate
Sample Request
{
  "user_id": "user1",
  "event_type": "message",
  "message": "New chat message",
  "priority_hint": "high",
  "timestamp": "2026-02-26T18:30:00"
}
Sample Response
{
  "decision": "Now",
  "reason": "High priority event",
  "evaluated_at": "2026-02-26T17:18:09.326539"
}
🧠 Features

✔️ Priority-based decision making
✔️ Clean API structure
✔️ JSON response format
✔️ Swagger documentation
✔️ Real-time evaluation

🎯 Future Improvements

Add database integration

Add authentication

Deploy on cloud (Render / Railway / AWS)

Add machine learning model

👩‍💻 Author

S. Navyasri
B.Tech - Computer Science & Engineering (AI & ML)
Sumathi Reddy Institute of Technology for Women

⭐ GitHub

If you like this project, give it a ⭐ on GitHub!


---

# ✅ After Creating README.md

Run:

```bash
git add README.md
git commit -m "Added README file"
git push
