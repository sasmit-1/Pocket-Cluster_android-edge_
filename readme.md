# ⚡ Project Sidecar: The Android AI Bridge

> **Why buy a Raspberry Pi when you have a spare phone?**

![Project Status](https://img.shields.io/badge/Status-Alive-brightgreen)
![Vibe](https://img.shields.io/badge/Vibe-Cyberpunk-purple)

## 🧐 What is this?

I wanted a powerful AI assistant, but I didn't want to burn up my laptop's CPU or pay for cloud hosting. So, I turned my **Realme 9i 5G** into a dedicated "AI Sidecar."

This project creates a **physical bridge** between my laptop and my phone. 
1.  My laptop runs a **Cyberpunk Terminal UI** (because it looks cool).
2.  It tunnels requests over USB to my phone.
3.  The phone acts as a secure gateway, routing the heavy lifting to Groq's LPU cloud.

Result? I get **Llama 3 70B** intelligence running on a customized, distraction-free terminal with **zero latency**.

---

## 📸 The Interface
*(Add a screenshot of your terminal here!)*

---

## ⚙️ How it works (The "Secret Sauce")

It’s not just a chatbot. It’s a hybrid edge-cloud setup.

1.  **The Tunnel:** I use `ADB Reverse Forwarding` to pipe TCP traffic from my laptop directly into the phone's localhost. No Wi-Fi lag, no network exposure.
2.  **The Brain:** The phone runs a Python **FastAPI** server inside Termux. It holds the API keys securely (so my laptop doesn't have to).
3.  **The Engine:** The phone shoots the prompt to **Groq**, which returns the answer at ~500 tokens/second.
4.  **The Display:** The laptop renders the markdown response in a custom HTML/CSS terminal that types out answers character-by-character.

---

## 🛠️ Tech Stack
* **Phone Side:** Python 3.11, FastAPI, Uvicorn (running in Termux).
* **Laptop Side:** HTML5, CSS (Retro/Cyberpunk theme), Vanilla JS.
* **The Glue:** Android Debug Bridge (ADB).
* **The Intelligence:** Llama 3.3 70B via Groq.

---

## 🚀 How to Run It

### 1. Prep the Phone (The Server)
You need **Termux** installed.
```bash
# Install the basics
pkg install python
pip install fastapi uvicorn requests

# Clone the repo and start the engine
uvicorn main:app --host 0.0.0.0 --port 8000