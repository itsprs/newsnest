# 📰 NewsNest

A fast and lightweight Python-based desktop utility to download and archive e-paper pages from online newspaper sources.

This project currently focuses on scraping and storing e-paper images (page-wise) for offline access and archival purposes. It is designed with scalability in mind and will evolve into a full desktop application in the future.

---

## 🚀 Features

* 📅 Download e-paper pages by date range
* ⚡ Multi-threaded downloads for speed
* 🔁 Automatic retries for failed downloads
* 📁 Organized folder structure (YYYY/MM/DD)
* ⏩ Skips already downloaded pages
* 🛑 Stops automatically when pages end

---

## 📂 Folder Structure

```
newsnest/
│
├── epaper_scrapper.py
├── README.md
└── 2017/
    └── 06/
        └── 21/
            ├── page_1.jpg
            ├── page_2.jpg
            └── ...
```

---

## ⚙️ How It Works

The script:

1. Iterates through a given date range
2. Visits each e-paper page URL
3. Extracts the actual image URL using regex
4. Downloads images concurrently using threads
5. Stores them in a structured folder format

Your current implementation:


---

## 🧠 Core Concepts Used

* `requests.Session()` for connection reuse
* `ThreadPoolExecutor` for parallel downloads
* Regex-based HTML parsing
* Retry + failure handling system
* Dynamic folder creation

---

## 🛠️ Configuration

Modify these variables in the script:

```python
start_date = datetime(2017, 6, 21)
end_date = datetime(2017, 7, 3)

MAX_WORKERS = 5
RETRIES = 3
SLEEP_BETWEEN = 0.4
```

---

## ▶️ Usage

```bash
python epaper_scrapper.py
```

---

## ⚠️ Notes

* This project is for educational and personal use
* Ensure you comply with the website's terms of service
* Avoid aggressive scraping to prevent blocking

---

## 🔮 Future Improvements

* 🖥️ Desktop GUI (Electron / PyQt / Tauri)
* 🔍 Search & preview pages
* 📦 PDF compilation per day
* ☁️ Cloud sync / storage
* 🧠 Smart page detection (no hardcoded limits)
* 🌐 Multi-newspaper support

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork and improve this project.

---

## 📜 License

MIT License

---

## 👤 Author

Built with ❤️ by Pratham Raj Singh