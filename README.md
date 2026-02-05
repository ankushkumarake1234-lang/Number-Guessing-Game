# 🎮 Number Guessing Game

Ek **complete aur professional** Number Guessing Game banaya gaya hai Python aur Pygame se!

---

## ✨ Features

### 🎯 Core Gameplay
- **3 Difficulty Levels**: Easy (1-10), Medium (1-50), Hard (1-100)
- **Smart Feedback**: Too High, Too Low, ya Correct batata hai
- **Limited Attempts**: Har level mein alag attempts milte hain
- **Score System**: Difficulty aur remaining attempts ke basis pe score

### 🎨 Graphics & UI
- ✅ Beautiful gradient background
- ✅ Multiple screens (Start, Difficulty, Game, Result)
- ✅ Smooth animations
- ✅ Professional button designs
- ✅ Trophy aur Game Over images
- ✅ Color-coded feedback (Red = Too High, Blue = Too Low)

### 🎵 Sound System
- ✅ Button click sounds (ready to add)
- ✅ Wrong guess sounds (ready to add)
- ✅ Correct guess sounds (ready to add)
- ✅ Win/Lose sounds (ready to add)
- ✅ Voice feedback support (ready to add)

### 📊 Scoring & Stats
- ✅ Dynamic score calculation
- ✅ High score tracking (saved locally)
- ✅ Attempts counter
- ✅ Previous guesses history
- ✅ Score multiplier based on difficulty

### 🎮 Controls
- **Numbers (0-9)**: Type kar ke guess karo
- **ENTER**: Guess submit karo
- **BACKSPACE**: Last digit remove karo
- **R**: Restart current game
- **ESC**: Game se exit karo

---

## 📁 Folder Structure

```
Number Guessing Game/
│
├── number_guessing_game.py   # Main game file (yahi run karna hai)
├── README.md                  # Instructions (yahi file)
├── high_score.json            # High score storage (auto-create hogi)
│
├── images/                    # Game graphics
│   ├── background.png         # ✅ Background image
│   ├── easy_button.png        # ✅ Easy difficulty button
│   ├── medium_button.png      # ✅ Medium difficulty button
│   ├── hard_button.png        # ✅ Hard difficulty button
│   ├── trophy.png             # ✅ Win trophy
│   └── game_over.png          # ✅ Game over image
│
└── sounds/                    # Sound effects folder
    ├── click.wav              # Button click (optional - add karo)
    ├── wrong.wav              # Wrong guess (optional)
    ├── correct.wav            # Correct guess (optional)
    ├── win.wav                # Win sound (optional)
    ├── lose.wav               # Lose sound (optional)
    ├── too_high.wav           # Voice: "Too High" (optional)
    ├── too_low.wav            # Voice: "Too Low" (optional)
    └── you_win.wav            # Voice: "You Win" (optional)
```

---

## 🚀 Installation & Setup

### Step 1: Python Install Karo (agar nahi hai)
- **Windows**: https://www.python.org/downloads/
- **Mac**: Python pre-installed hai, ya `brew install python3`
- **Linux**: `sudo apt-get install python3`

### Step 2: Pygame Install Karo

Terminal ya Command Prompt mein ye command run karo:

```bash
pip install pygame
```

Ya agar pip3 use karte ho:

```bash
pip3 install pygame
```

### Step 3: Verify Installation

```bash
python -m pygame --version
```

Agar version show ho gaya, matlab sab set hai! ✅

---

## 🎮 How to Run the Game

### Method 1: Terminal se (Recommended)

1. Game folder mein jao:
```bash
cd "/Users/ankushkumar/Desktop/Game/Number Guessing Game"
```

2. Game run karo:
```bash
python number_guessing_game.py
```

Ya Mac/Linux pe:
```bash
python3 number_guessing_game.py
```

### Method 2: Double-click (Windows)

- `number_guessing_game.py` pe double-click karo
- Agar nahi chala toh Right-click → Open with → Python

---

## 🎯 How to Play

### 1️⃣ Start Screen
- Game start karne ke liye **"START GAME"** button pe click karo

### 2️⃣ Select Difficulty
- **EASY**: 1-10 range, 5 attempts
- **MEDIUM**: 1-50 range, 7 attempts  
- **HARD**: 1-100 range, 10 attempts

### 3️⃣ Guess the Number
- Keyboard se number type karo
- **ENTER** dabao guess submit karne ke liye
- Game batayega:
  - ⬆️ **Too Low** - Number zyada hai
  - ⬇️ **Too High** - Number kam hai
  - ✅ **Correct!** - Sahi guess!

### 4️⃣ Win or Lose
- **Win**: Sahi guess kiya toh score milega! 🏆
- **Lose**: Attempts khatam toh Game Over! 😢
- **Play Again** ya **Quit** select karo

---

## 🎵 Adding Sounds (Optional but Recommended!)

### Sound Files Kahan Se Lao?

1. **Free Sound Websites**:
   - https://freesound.org/
   - https://mixkit.co/free-sound-effects/
   - https://pixabay.com/sound-effects/

2. **Voice Files**:
   - Google Text-to-Speech se generate karo
   - Ya khud record karo: "Too High", "Too Low", "You Win"

### Sound Files Kaise Add Karein?

1. `.wav` format mein sounds download karo
2. `sounds/` folder mein copy karo with ye names:
   - `click.wav`
   - `wrong.wav`
   - `correct.wav`
   - `win.wav`
   - `lose.wav`

3. `number_guessing_game.py` mein ye lines uncomment karo (line ~91-95):
```python
self.sounds['click'] = mixer.Sound('sounds/click.wav')
self.sounds['wrong'] = mixer.Sound('sounds/wrong.wav')
self.sounds['correct'] = mixer.Sound('sounds/correct.wav')
self.sounds['win'] = mixer.Sound('sounds/win.wav')
self.sounds['lose'] = mixer.Sound('sounds/lose.wav')
```

4. Game dubara run karo - sounds play honge! 🔊

---

## 🏆 Scoring System

Score calculate hota hai is formula se:

```
Score = Base Score (100) 
        + Attempts Bonus (Attempts Left × 10)
        + Difficulty Bonus (Difficulty Multiplier × 50)
```

**Examples:**
- **Easy** (5 attempts left): 100 + 50 + 50 = **200**
- **Medium** (7 attempts left): 100 + 70 + 100 = **270**
- **Hard** (10 attempts left): 100 + 100 + 150 = **350** 🌟

High Score automatically save hota hai!

---

## 💡 Code Explanation (Simple Hinglish mein)

### Main Components:

1. **`__init__()` function**: 
   - Game ko setup karta hai
   - Screen, fonts, images load karta hai
   - Variables initialize karta hai

2. **`reset_game()` function**:
   - Naya game start karta hai
   - Random number select karta hai
   - Attempts reset karta hai

3. **`check_guess()` function**:
   - Tumhara guess check karta hai
   - Too High/Low batata hai
   - Win/Lose decide karta hai
   - Score calculate karta hai

4. **`draw_*_screen()` functions**:
   - Alag alag screens draw karte hain
   - Start, Difficulty, Playing, Result screens

5. **`run()` function**:
   - Main game loop
   - Events handle karta hai
   - Screen update karta hai
   - 60 FPS pe smooth chalta hai

### Key Concepts Used:

- **Loops**: `while` loop game ko running rakhta hai
- **Conditions**: `if-elif-else` checks karte hain
- **Random**: `random.randint()` se number generate hota hai
- **Classes**: Clean organization ke liye `NumberGuessingGame` class
- **Functions**: Har feature ke liye alag function
- **Dictionaries**: Difficulty settings store karne ke liye

---

## 🐛 Troubleshooting

### Problem: "pygame not found"
**Solution**: 
```bash
pip install pygame
```

### Problem: "No module named 'pygame'"
**Solution**: 
```bash
python -m pip install pygame
# Ya
python3 -m pip install pygame
```

### Problem: Images load nahi ho rahe
**Solution**: 
- Check karo `images/` folder exist karta hai
- Images `.png` format mein honi chahiye
- Game bina images ke bhi chalega, bas graphics nahi dikhengi

### Problem: Sounds play nahi ho rahe
**Solution**: 
- `.wav` format use karo (MP3 nahi)
- Sound files ko `sounds/` folder mein rakho
- Code mein uncomment karo sound loading lines

### Problem: High score save nahi ho raha
**Solution**: 
- Check karo folder mein write permission hai
- `high_score.json` manually delete karke phir se try karo

---

## 🎨 Customization Ideas

### Easy Modifications:

1. **Colors Change Karo**:
   - File ke top pe `CONSTANTS` section mein colors defined hain
   - RGB values change karke apna theme banao

2. **Attempts Increase Karo**:
   - `DIFFICULTY_SETTINGS` dictionary mein `attempts` value badhao

3. **Range Change Karo**:
   - Easy mein 1-20 karna hai? `'range': (1, 20)` kar do

4. **Score Formula**:
   - `calculate_score()` function mein apna logic add karo

### Advanced Modifications:

1. **Timer Add Karo**:
   - Har guess ke liye time limit
   - Fast guess = bonus points

2. **Hints System**:
   - "Hint" button add karo
   - Points kam ho jayenge par range narrow ho jayega

3. **Multiplayer Mode**:
   - Turn-based guessing
   - Kaun jyada score karega

4. **Leaderboard**:
   - Top 10 scores save karo
   - Date aur time ke sath

---

## 🌟 What Makes This Game Professional?

✅ **Complete Feature Set**: Sabhi requested features implemented  
✅ **Clean Code**: Well-commented aur organized  
✅ **Error Handling**: Images/sounds na ho toh bhi chalta hai  
✅ **Smooth Animations**: 60 FPS gameplay  
✅ **User-Friendly**: Clear instructions aur feedback  
✅ **Persistent Data**: High score save hota hai  
✅ **Cross-Platform**: Windows, Mac, Linux sab pe chalega  
✅ **Professional UI**: Modern design with colors aur effects  

---

## 📚 Learning Resources

Agar aur seekhna hai:

1. **Pygame Documentation**: https://www.pygame.org/docs/
2. **Python Basics**: https://docs.python.org/3/tutorial/
3. **Game Development**: https://www.pygame.org/wiki/tutorials

---

## 🤝 Support

Agar koi problem aayi ya question hai toh:
1. Code mein comments padho - sabkuch explain kiya hai
2. Error message carefully padho
3. Requirements check karo (Python, Pygame installed hai?)

---

## 🎊 Enjoy the Game!

**Yaad rakho**:
- Practice se game development aur improve hota hai
- Code ko modify karke experiment karo
- Apne dosto ko dikhaao aur feedback lo
- Maza aaye toh aur features add karo!

**Happy Gaming! 🎮✨**

---

*Made with ❤️ using Python + Pygame*
*Beginner-friendly | Cross-platform | Open Source*
