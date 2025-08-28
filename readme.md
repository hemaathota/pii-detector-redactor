# PII Detector & Redactor

## 📌 Overview
This project is part of the **ISCP Cybersecurity Challenge**.  
The task was to build a **PII (Personally Identifiable Information) Detector & Redactor** that processes a CSV dataset, identifies sensitive information, and outputs a redacted version.

## 🚀 Features
- Detects and redacts:
  - Phone Numbers
  - Aadhaar Numbers
  - Passport Numbers
  - UPI IDs
  - Email Addresses
- Adds a column `is_pii` → `True` or `False`
- Outputs redacted CSV file

## 🛠️ Tech Stack
- **Python 3**
- **pandas** for CSV handling
- **regex** for PII detection
- (Optional) can be extended with **spaCy NER**

## 📂 Project Structure
