# Memory Game

A pink-themed memory matching game with cute food items!

## Requirements
- Java JDK (Java Development Kit) installed
- Java must be in your system PATH

## How to Run

### Option 1: Using the batch file (Windows)
1. Double-click `run.bat` in the Memory-Game folder

### Option 2: Manual compilation and run
1. Open terminal/command prompt
2. Navigate to the Memory-Game directory:
   ```
   cd "Memory-Game"
   ```
3. Compile the Java code:
   ```
   javac src\MemoryGame.java
   ```
4. Run the game:
   ```
   java -cp src MemoryGame
   ```

**Important:** Make sure you run the program from the `Memory-Game` directory (not from the `src` directory) so it can find the images folder.

## Troubleshooting

### "javac is not recognized"
- Java JDK is not installed or not in your PATH
- Download Java JDK from: https://www.oracle.com/java/technologies/downloads/
- After installing, restart your terminal

### Images not loading
- Make sure you're running the program from the `Memory-Game` directory
- Verify that the `images` folder exists and contains:
  - back.png
  - img1.png through img8.png

### To regenerate images
Run the Python script:
```
python generate_cards.py
```
(Make sure Pillow is installed: `pip install Pillow`)


