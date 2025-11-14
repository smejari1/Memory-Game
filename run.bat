@echo off
echo Compiling Memory Game...
cd src
javac MemoryGame.java
if errorlevel 1 (
    echo.
    echo ERROR: Java compiler (javac) not found!
    echo Please install Java JDK and add it to your PATH.
    echo.
    pause
    exit /b 1
)

echo.
echo Running Memory Game...
echo Make sure you're running this from the Memory-Game directory!
echo.
cd ..
java -cp src MemoryGame
pause

