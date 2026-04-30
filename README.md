# 💬 TCP Multi-Client Chat Application

A simple yet powerful **real-time chat system** built using **Python sockets and multithreading**.
This project demonstrates how multiple clients can communicate simultaneously through a central server using TCP/IP.

---

## 🚀 Features

* 🔗 Multi-client support (multiple users connected at once)
* 💬 Real-time message broadcasting
* 👤 Username-based chat system
* 🧵 Multithreading for handling concurrent clients
* ⚡ Lightweight and terminal-based

---

## 🛠️ Tech Stack

* **Language:** Python
* **Concepts:** Socket Programming, TCP/IP, Multithreading
* **Tools:** VS Code, Git, GitHub

---

## 🧠 How It Works

* The **server** listens for incoming client connections
* Each client connects via TCP and sends a username
* Messages from one client are **broadcast to all connected clients**
* Threads allow multiple clients to communicate simultaneously

---

## 📂 Project Structure

```
chat_project/
│── server.py
│── client.py
│── README.md
```

---

## ▶️ How to Run

### 1️⃣ Start Server

```bash
python server.py
```

### 2️⃣ Start Clients (in multiple terminals)

```bash
python client.py
```

### 3️⃣ Enter Username and Start Chatting 🎉

---

## 💡 Example

```
Anandi: Hello everyone!
Sakshi: Hi Anandi!
```

---

## 📌 Future Improvements

* 🔒 Private messaging (`/msg user`)
* 📜 Chat history
* 🖥️ GUI interface (Tkinter/JavaFX)
* 🌐 Deployment over network

---

## 🎯 Learning Outcomes

* Understanding of **client-server architecture**
* Hands-on experience with **TCP socket programming**
* Managing **concurrent connections using threads**
* Real-time data communication

---

## 👩‍💻 Author

**Anandi Sah**
B.Tech CSE | Chandigarh University

---

