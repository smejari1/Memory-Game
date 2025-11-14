# How to Install Java on Windows

## Quick Installation Guide

### Option 1: Install using Chocolatey (Recommended - Easiest)
If you have Chocolatey package manager installed:
```powershell
choco install openjdk
```

### Option 2: Manual Installation (Step by Step)

#### Step 1: Download Java JDK
1. Go to: https://adoptium.net/temurin/releases/
   - Or: https://www.oracle.com/java/technologies/downloads/
2. Select:
   - **Version**: Java 17 or Java 21 (LTS versions recommended)
   - **Operating System**: Windows
   - **Architecture**: x64 (for most modern computers)
3. Download the **JDK** (not just JRE) - you need the full JDK to compile Java code

#### Step 2: Install Java
1. Run the downloaded installer (.msi file)
2. Follow the installation wizard
3. **IMPORTANT**: Make sure to check the box that says "Add to PATH" or "Set JAVA_HOME"
4. Complete the installation

#### Step 3: Verify Installation
1. **Close and reopen** your terminal/PowerShell
2. Run these commands:
   ```powershell
   java -version
   javac -version
   ```
3. You should see version numbers - if you get "not recognized" errors, Java isn't in your PATH

#### Step 4: If Java is installed but not in PATH
1. Find where Java is installed (usually `C:\Program Files\Java\jdk-XX` or `C:\Program Files\Eclipse Adoptium\jdk-XX`)
2. Add to PATH:
   - Press `Win + X` and select "System"
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Under "System variables", find "Path" and click "Edit"
   - Click "New" and add: `C:\Program Files\Java\jdk-XX\bin` (replace XX with your version)
   - Also add: `C:\Program Files\Java\jdk-XX` (without \bin) to JAVA_HOME variable
   - Click OK on all dialogs
3. **Restart your terminal** and test again

## Quick Test After Installation
After installing, run:
```powershell
cd "C:\Users\msowm\OneDrive\Documents\Memory Game\Memory-Game"
.\run.bat
```

## Alternative: Use Online Java Compiler
If you can't install Java, you can use online IDEs like:
- https://www.onlinegdb.com/online_java_compiler
- https://replit.com/languages/java

But you'll need to upload your code and images there.


