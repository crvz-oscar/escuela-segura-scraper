# 🛡️ Project Locker: CDMX School Safety Monitor

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white) ![Selenium](https://img.shields.io/badge/Selenium-4.0-green?style=for-the-badge&logo=selenium&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)

A **Data Engineering** tool designed to automate the auditing of structural safety and civil protection status for over 2,500 private schools in Mexico City.

## 📌 The Problem
The government portal *Escuela Segura* presents significant technical barriers that prevent mass data analysis:
* **Lazy Loading:** Critical information is hidden behind infinite scrolls.
* **Complex Navigation:** Built on JavaServer Faces (JSF) with dynamic IDs (PrimeFaces), making standard scraping difficult.
* **No Public API:** Lack of open data endpoints or bulk download options.

## 🚀 Technical Solution (The Bot)

This repository hosts an **autonomous bot** (`scraper.py`) engineered to overcome these challenges:

1.  **Resilient Navigation:** Implements a "controlled brute-force" algorithm that automatically restarts the browser session to prevent timeouts and memory leaks during long-running processes.
2.  **Surgical Scroll:** Direct DOM manipulation using `document.querySelector` to force the loading of infinite lists within specific UI containers.
3.  **Master-Detail Extraction:** Handles deep navigation (List -> Detail View -> Back) with a position recovery system to ensure no data is skipped.
4.  **Transactional Persistence:** Saves data row-by-row (`append` mode) to prevent data loss in case of network failure or power outages.

## 🛠️ Tech Stack

* **Language:** Python 3.12
* **Engine:** Selenium WebDriver (Chrome)
* **Processing:** Pandas (ETL & Excel Export)
* **Error Handling:** Nested Try/Except blocks with automatic retry logic.

## 📂 Project Structure

```text
├── src/
│   └── scraper.py      # Main bot logic (v35)
├── data/               # Output folder (Excel reports)
├── requirements.txt    # Project dependencies
└── README.md           # Technical documentation