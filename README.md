# 🧹 Download Butler

> *Your personal Downloads folder superhero* 🦸‍♂️

Ever feel like your Downloads folder is a digital junk drawer? Files everywhere, screenshots mixed with PDFs, installers hiding between cat memes? **Download Butler** is here to save the day!

---

## 🤔 The Problem

Picture this: You download a file. Then another. And another. Before you know it, your Downloads folder looks like a tornado hit a filing cabinet. Finding that one PDF from last week? Good luck! 🎲

**We've all been there.** Manually sorting files is:
- ⏰ Time-consuming
- 😤 Frustrating  
- 🔁 Repetitive (and boring!)

So I did what any lazy developer would do: **I automated it.**

---

## ✨ What It Does

Download Butler is your automated file organizer that works while you sip coffee ☕

### The Magic

🔍 **Scans** your Downloads folder  
📂 **Sorts** files into neat categories  
📸 **Detects** screenshots (because they deserve their own home)  
🤝 **Handles** duplicates intelligently (asks you what to do)  
📝 **Logs** everything (so you know what happened)

### 📦 File Categories

Download Butler organizes your chaos into these tidy folders:

| Category | Extensions | Emoji |
|----------|-----------|-------|
| **Images** | `.png` `.jpg` `.jpeg` `.gif` `.svg` `.webp` | 🖼️ |
| **Screenshots** | Files with "screenshot" or "img-" in name | 📸 |
| **Documents** | `.pdf` `.doc` `.docx` `.ppt` `.txt` `.xlsx` `.csv` | 📄 |
| **Videos** | `.mp4` `.mkv` `.avi` `.mov` | 🎬 |
| **Music** | `.mp3` `.wav` `.aac` `.flac` | 🎵 |
| **Compressed** | `.zip` `.rar` `.7z` `.tar` `.gz` | 🗜️ |
| **Software** | `.exe` `.msi` `.iso` | 💿 |
| **Code** | `.py` `.cpp` `.java` `.js` `.html` `.json` | 💻 |
| **Others** | Everything else that doesn't fit | 🤷 |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.6+ 🐍
- A messy Downloads folder (you probably have this already 😅)

### Installation

```bash
# Clone this repo
git clone https://github.com/yourusername/download-butler.git
cd download-butler

# Install dependencies (if any)
pip install -r requirements.txt
```

### Run It!

```bash
python organiser.py
```

That's it! Watch the magic happen ✨

---

## 🎮 How It Works

1. **Scans** your Downloads folder for files
2. **Categorizes** each file based on extension and name patterns
3. **Creates** organized folders (if they don't exist)
4. **Moves** files to their new homes
5. **Asks you** what to do with duplicates (keep, skip, or delete)
6. **Logs** all actions to `logs/` folder

### 🔄 Duplicate Handling

When Download Butler finds a duplicate file, it gives you options:

- **[K]eep both** - Renames the new file with `_copy1`, `_copy2`, etc.
- **[S]kip** - Leaves the new file where it is (default)
- **[D]elete** - Removes the new file

---

## ⚙️ Configuration

Want to customize? Edit `config.py` to:

- 📍 Change the Downloads directory path
- 📁 Add/remove file categories
- 🏷️ Modify extension mappings
- 🔍 Add screenshot detection keywords

---

## 📊 Logs

Every run creates a timestamped log in the `logs/` folder. Perfect for:

- 🕵️ Tracking what got moved where
- 🐛 Debugging issues
- 📈 Feeling productive about your organized life

---

## 🎯 Why I Built This

Because life's too short to manually organize files. I'd rather spend that time:

- ☕ Drinking coffee
- 💻 Writing more code
- 🎮 Playing games
- 🌮 Eating tacos

And now you can too! 🎉

---

## 🤝 Contributing

Found a bug? Have an idea? PRs are welcome!

1. Fork it
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License - because sharing is caring! 💝

---

## 🙏 Acknowledgments

- Inspired by every messy Downloads folder ever
- Built with Python and a healthy dose of laziness
- Powered by the desire to never manually sort files again

---

<div align="center">

**Made with ❤️ and ☕ by a developer who hates clutter**

⭐ Star this repo if Download Butler saved your sanity!

</div>
