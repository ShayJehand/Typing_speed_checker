# ⌨️ Typing Speed Checker
 
A simple command-line typing speed checker built with Python.
 
## 📋 Description
This program tests your typing speed and accuracy by giving you a random sentence to type. It calculates your Gross Speed, Net Speed, and Accuracy after every attempt.
 
## ✨ Features
- 10 random sentences to keep practice fresh
- Gross Speed (raw typing speed)
- Net Speed (speed after error penalty)
- Accuracy percentage
- Play again option
## 🚀 How to Run
Make sure you have Python installed, then run:
```
python typing_speed_checker.py
```
 
## 📖 How it Works
1. A random sentence appears on the screen
2. Type the sentence as fast and accurately as you can
3. Press Enter when done
4. Your results are displayed:
   - **Gross Speed** — raw words per minute
   - **Net Speed** — words per minute after deducting errors
   - **Accuracy** — percentage of correctly typed characters
5. Choose to play again or quit
## 🧮 Formulas Used
- **Gross Speed** = total words typed / time in minutes
- **Net Speed** = gross speed - (errors / 5) / time in minutes
- **Accuracy** = (correct characters / total characters) × 100
## 🛠️ Libraries Used
- `time` — to measure typing duration
- `random` — to pick a random sentence
## 👨‍💻 Author
Made with ❤️ using Python
 
