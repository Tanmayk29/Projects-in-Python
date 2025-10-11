# 🎙️ Voice Assistant using Python

This is a simple **voice-controlled assistant** built in Python. It can recognize spoken commands to perform various tasks like opening websites, playing songs, and reading news headlines.

## 🧠 Features

* ✅ Voice activation using the keyword **"hello"**
* 🔊 Speech feedback using `pyttsx3`
* 🌐 Opens popular websites like **YouTube** and **Google**
* 🎵 Plays music using a predefined `musiclibrary`
* 📰 Fetches and reads the latest **news headlines** using the **NewsAPI**
* 🛑 Can be stopped with the keyword **"stop"**

## 🛠️ Requirements

Install the following Python libraries before running:

```bash
pip install SpeechRecognition pyttsx3 requests
```

Also, make sure you have:

* A working **microphone**
* An active internet connection
* A valid **NewsAPI key** ([Get one here](https://newsapi.org/))

## 🗂️ Files

* `main.py`: Core script that runs the assistant
* `musiclibrary.py`: A Python file containing a dictionary `music` mapping song names to URLs (must be created separately)

## 🧾 Usage

1. Run the script:

```bash
python main.py
```

2. Say **"hello"** to activate the assistant.
3. Give a command, like:

   * "Open YouTube"
   * "Open Google"
   * "Play [song_name]" (song must exist in `musiclibrary.music`)
   * "News"
4. Say **"stop"** to end the program.

## ⚠️ Notes

* `musiclibrary` is a custom module you need to create with a dictionary of song titles and their links.
* Voice recognition can be sensitive; background noise may affect accuracy.