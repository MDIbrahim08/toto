# FINAL YEAR DEGREE PROJECT ABSTRACT & PROPOSAL

### **PROJECT TITLE:**  
## **TrustOS: An On-Device AI Guardian for Everyday Smartphone Security and Psychological Scam Mitigation**
*Zero-Permission Architecture: Combating Phishing SMS, Panic Scams, and Impulsive Financial Loss via Android Notification Interception & Cognitive Defense*

---

### **STUDENT & FACULTY CREDENTIALS:**

* **Candidate Name:** Md Ibrahim  
* **Registration Number:** CU23BCA0035A  
* **Degree / Program:** Bachelor of Computer Applications (BCA Final Year)  
* **Course Faculty & Project Guide:** Prof. Anuradha  
* **Submitted To / Department Reviewer:** Dr. Bharath  
* **Academic Year:** 2024 – 2025  

---

### **1. EXECUTIVE ABSTRACT**

Everyday mobile smartphone users face severe financial loss and emotional distress not from sophisticated cryptographic malware, but from **psychological social engineering and panic-driven scams**: fake electricity disconnection notices, courier delivery fraud, exposed one-time passwords (OTPs), and impulsive transfers to scam UPI accounts. However, existing academic proposals often fail in the real world because **commercial banking institutions strictly forbid third-party API integration**, and **platforms like Google Gmail require prohibitive, costly enterprise security audits (CASA Tier-2)** to access raw inbox APIs.

This final year degree project introduces **TrustOS (CognitiveShield)**: an ingenious, 100% on-device AI guardian engineered with a **Zero-API, Non-Invasive Architecture**. Instead of demanding inaccessible internal bank databases or restricted Gmail APIs, TrustOS leverages Android's official, permission-managed **`NotificationListenerService`** to passively intercept incoming system banners across SMS, WhatsApp, and financial apps. It combines this with Android's **`SYSTEM_ALERT_WINDOW` (Floating Overlay)** and **`upi://pay` Intent Inspection** to deliver real-time psychological protection at the exact moment of risk.

TrustOS operates via a dual-agent behavioral safety pipeline:
1. **The Notification Screening Agent (Cognitive Sanitizer):** Intercepts incoming alert banners from messaging and financial apps without accessing raw phone databases. It scans for psychological coercion levers (artificial urgency, authority impersonation, financial traps) via an **X-Ray Manipulation Breakdown** while auto-redacting sensitive OTPs from notification previews.
2. **The Mindful Execution Guardian:** Intervenes during high-risk actions. When a panic scam or unverified UPI transfer is detected, TrustOS displays an on-device **Cognitive Cool-Down overlay screen** (a 10-second reflection timer) to break the user's adrenaline spike and prompt reflective verification questions before payments occur.

Operating completely on-device without cloud servers, TrustOS delivers **100% free operation ($0.00)**, **zero privacy leakage**, and **complete platform feasibility**—requiring zero approvals from banks or Gmail.

---

### **2. SOLVING THE PLATFORM PERMISSION BOTTLENECK (HOW IT WORKS IN REAL LIFE)**

A major challenge in mobile security is that banks (SBI, HDFC, ICICI, PhonePe) do not grant third-party API access, and Gmail restricts inbox permissions. TrustOS solves this through a **100% compliant, zero-API Android OS architecture**:

```
[ Incoming SMS / WhatsApp / Gmail Alert ] ──► System Notification Tray
                                                        │
                                                        ▼
                        ┌────────────────────────────────────────────────────────┐
                        │      Android `NotificationListenerService`            │
                        │   (Captures: App Package, Title, Text Banner)          │
                        │   • No Gmail API Required!                             │
                        │   • No Banking App API Required!                       │
                        │   • No Risky `READ_SMS` Permission Needed!             │
                        └───────────────────────┬────────────────────────────────┘
                                                │
                                                ▼
                        ┌────────────────────────────────────────────────────────┐
                        │         TrustOS On-Device Behavioral Scanner           │
                        │   • Detects Fake Electricity/Courier Scams             │
                        │   • Masks OTPs (60s Self-Destruct Clipboard)           │
                        └───────────────────────┬────────────────────────────────┘
                                                │
                                 [ If Scam / Payment Risk ]
                                                │
                                                ▼
                        ┌────────────────────────────────────────────────────────┐
                        │       Floating Cognitive Cool-Down Screen              │
                        │          (`SYSTEM_ALERT_WINDOW` Overlay)               │
                        │   • 10s Calming Timer: Breaks Panic Response           │
                        │   • Intercepts `upi://pay` Deep-Links Before App Opens │
                        └────────────────────────────────────────────────────────┘
```

1. **Passive Notification Interception (`NotificationListenerService`):** Captures incoming notification text (e.g., *"Bill due"*, *"Electricity cut at 9:30 PM"*, *"OTP is 482910"*) directly from Android's notification manager, completely eliminating the need for Gmail or SMS inbox database permissions.
2. **Intent-Level UPI Payment Guard (`upi://pay` Deep-Links):** When a user taps a payment link or scans a QR code, Android triggers a `upi://pay` URI. TrustOS inspects the Virtual Payment Address (`pa=...`) and merchant name before the user's banking app (GPay, PhonePe, Paytm) processes the transaction.
3. **Floating Cognitive Cool-Down Screen (`SYSTEM_ALERT_WINDOW`):** Displays a calming, full-screen reflective overlay above any active app, preventing the user from acting on impulsive panic.

---

### **3. FIVE MIND-BLOWING PSYCHOLOGICAL DEFENSE FEATURES**

* **Feature 1: The "Cognitive Cool-Down" & Panic Interrupter (De-escalating Urgency):**  
  When an extreme panic message is detected (*"Immediate power cutoff"*, *"Arrest warrant"*), TrustOS intercepts the screen with a calming blue overlay and a mandatory 10-second reflection timer: *"Take a breath. Genuine electricity boards and banks never disconnect services via SMS without a 15-day official notice."*
* **Feature 2: Linguistic Manipulation X-Ray Heatmap:**  
  Visually breaks down the scammer's psychological playbook in real time:
  - 🔴 **Artificial Urgency (92% Stress Score):** Identifies deadline traps.
  - 🟡 **Fake Authority:** Highlights impersonations of police or government boards.
  - 🟣 **Action Trap:** Flags unverified phone numbers and dangerous APK links.
* **Feature 3: The "Biometric Mirror" & UPI Deep-Link Friction:**  
  When a user taps an unverified payment link under call pressure, TrustOS prompts a cognitive mirror question: *"You are about to send ₹5,000 to an unverified UPI ID. Did someone on the phone tell you this is required to receive a refund?"*
* **Feature 4: Secure OTP Vault with 60-Second Self-Destruct Mask:**  
  Incoming OTPs are completely hidden from notification drop-downs to prevent shoulder surfing or malware scraping. A floating, 1-tap copy button appears that securely wipes the clipboard after 60 seconds.
* **Feature 5: Family Shield & Senior Citizen Angel Guardian (Psychological Reassurance):**  
  When an identified high-risk extortion or digital arrest message is intercepted on an elderly family member's phone, TrustOS automatically sends a silent reassurance notice to a designated family contact: *"Father received a power cutoff scam SMS. Action was safely defused."*

---

### **4. 100% FREE, LOCAL & ZERO-COST ARCHITECTURE**

* **Local Free Models (Ollama / Llama-3.2 / Qwen-2.5):** Runs directly on student laptop/phone CPU/GPU with **$0.00 API bills**.
* **Zero Cloud Dependency:** Personal alerts and banking text remain strictly local—nothing is uploaded to third-party servers.
* **Instant Offline Test Suite:** A Python test bench simulating 50+ real-world psychological scam cases (electricity fraud, lottery, courier, digital arrest) runs in milliseconds without internet access.

---

### **5. 12-WEEK IMPLEMENTATION ROADMAP FOR FINAL YEAR SUBMISSION**

| Phase | Duration | Project Milestone | Concrete Deliverable |
| :--- | :--- | :--- | :--- |
| **Phase 1** | Weeks 1–3 | Android Notification Listener & Parser | Implements `NotificationListenerService` capturing SMS and WhatsApp alerts. |
| **Phase 2** | Weeks 4–6 | Psychological Scam Classifier & NLP | Local classifier detecting urgency, panic words, and fake authority cues. |
| **Phase 3** | Weeks 7–9 | Cognitive Cool-Down & OTP Vault | Calming 10s overlay screen and notification OTP auto-redactor with 60s copy. |
| **Phase 4** | Weeks 10–11 | UPI Intent Interceptor & Family Shield | Intercepts `upi://pay` links and triggers silent reassurance notifications. |
| **Phase 5** | Week 12 | Benchmark Evaluation & Final Viva Prep | Demonstration with 50+ real Indian scam SMS cases; complete thesis report. |

---

### **SIGNATURES:**

\
____________________________  
**Md Ibrahim**  
Candidate (Reg No: CU23BCA0035A)  

\
____________________________  
**Prof. Anuradha**  
Course Faculty & Project Guide  

\
____________________________  
**Dr. Bharath**  
Department Reviewer / Evaluator  
