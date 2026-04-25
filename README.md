#  TikTok Mass Reporter - Professional Edition V3

Welcome to the **Pro Edition** of the TikTok Mass Reporter. This isn't just a script; it's a high-performance automation engine rebuilt from the ground up for stability, speed, and cross-platform dominance. Optimized for high-end setups (like i9 processors and massive RAM), this tool handles heavy concurrency with ease.

###  Developed By
This project is a technical collaboration fueled by code and coffee:
* **Sertralline** & **Joy**

---

###  Why This Version? (Key Features)

* **Modular Architecture:** Clean, organized code separated into `core/` modules for networking, reporting, and UI. No more messy single-file scripts.
* **Massive Multi-Threading:** Designed to push your hardware to the limit. Execute hundreds of reports simultaneously without breaking a sweat.
* **Intelligent Proxy Fallback:**
    * **Tier 1:** Uses your premium ProxyEmpire list from `config/config.json`.
    * **Tier 2:** Automatically falls back to `proxies.txt` or scrapes fresh public proxies if needed.
* **Dual-Action Reporting:**
    * **Precision Mode:** Hammer a target with one specific violation type (using numeric IDs 1-15).
    * **Mass Cycle:** Rotate through all 15 TikTok violation categories to maximize impact.
* **Cyber Dashboard Aesthetics:** A modernized UI featuring high-density 3D ASCII art, Neon-Green success logs, and real-time telemetry.

---

### Installation (The Pro Way)

We use **Pipenv** to ensure your environment is identical across Kali Linux and Windows.

1. **Install Pipenv:**
   ```bash
   pip install pipenv
   ```
2. **Clone & Build:**
   ```bash
   pipenv install
   ```
3. **Activate:**
   ```bash
   pipenv shell
   ```

---

###  Usage Guide

1. **Configure:** Open `config/config.json` and add your ProxyEmpire list in `USER:PASS@IP:PORT` format:
   ```json
   {
       "proxies": [
           "username:password@host:port",
           "username:password@host:port"
       ]
   }
   ```
2. **Launch:**
   ```bash
   python main.py
   ```
3. **Targeting:** Provide the number of threads (e.g., 100-500 for i9 setups) and your target's Report URL.

####  How to capture the Report URL:
1. Open TikTok in a desktop browser.
2. Open **Developer Tools** (`F12` or `Ctrl+Shift+I`) and go to the **Network** tab.
3. Report the user manually.
4. Look for a network request containing the word `feedback`.
5. Right-click it and **Copy URL**. This is your payload link.

---

###  Disclaimer

This tool is created strictly for **educational purposes** and authorized ethical testing. The developers (**Sertralline & Joy**) are not responsible for any misuse, malicious activity, or violations of TikTok's Terms of Service. Play fair and stay ethical.

---
*Built with passion and a touch of wit.*
