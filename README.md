# 🌐 Multimodal Autism Spectrum Screening Platform

A web-based platform for **Autism Spectrum Disorder (ASD) screening** that integrates **standardized questionnaires**, **live video interview analysis**, and a **visual dashboard**.  
The system combines **self-reported data** with **speech recognition** and **eye-tracking** for a more comprehensive screening approach.  

---

## 🚀 Features

- **Questionnaire Screening**
  - Includes **M-CHAT-R**, **ASSQ**, and **AQ** questionnaires.
  - Automatic scoring system with individual and total risk levels.
  - Results saved in the **user dashboard**.

- **Live Video Interview**
  - Browser-based video recording.
  - **Speech Recognition** using Whisper for transcribing and analyzing spoken responses.
  - **Eye & Gaze Tracking** using MediaPipe/CNN to detect deviations in attention and behavior.

- **Dashboard**
  - Displays questionnaire scores and interview analysis results.
  - Visualizations (pie charts, bar graphs) for risk areas.
  - Centralized place to track progress and reports.

---

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS (Tailwind), JavaScript  
- **Backend:** Django (Python)  
- **Database:** SQLite / PostgreSQL  
- **Machine Learning Models:**
  - CNN for gaze classification
  - Whisper for speech recognition
- **Libraries:** OpenCV, MediaPipe, Pandas, NumPy, Matplotlib, TextBlob, spaCy

---

## 📂 Project Structure

