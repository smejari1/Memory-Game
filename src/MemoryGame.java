import javax.swing.*;
import java.awt.*;
import java.awt.event.*;
import java.util.Random;

public class MemoryGame extends JFrame {
    private final int ROWS = 4;
    private final int COLS = 4;
    private final int PAIRS = 8;
    private final int TOTAL_CARDS = ROWS * COLS;

    private JButton[] buttons = new JButton[TOTAL_CARDS];
    private ImageIcon backIcon;
    private ImageIcon[] cardIcons = new ImageIcon[PAIRS];
    private int[] cardValues = new int[TOTAL_CARDS];
    private boolean[] matched = new boolean[TOTAL_CARDS];
    private int firstIndex = -1;
    private int secondIndex = -1;

    private Timer gameTimer;
    private int timeLeft = 60; // 60 seconds countdown
    private JLabel timerLabel;
    private JButton hintButton;

    public MemoryGame() {
        loadImages();
        setupCards();
        setupUI();
        startCountdown();
        showAllCardsBriefly();
    }

    private void loadImages() {
        // Use relative path - program should be run from Memory-Game directory
        String basePath = System.getProperty("user.dir");
        String imagesPath;
        
        // Check if we're in src directory or Memory-Game directory
        if (basePath.endsWith("src")) {
            imagesPath = "..\\images\\";
        } else if (basePath.endsWith("Memory-Game")) {
            imagesPath = "images\\";
        } else {
            // Try to find Memory-Game directory
            imagesPath = basePath + "\\Memory-Game\\images\\";
        }
        
        // Load back icon
        java.io.File backFile = new java.io.File(imagesPath + "back.png");
        if (backFile.exists()) {
            backIcon = new ImageIcon(backFile.getAbsolutePath());
        } else {
            System.err.println("Warning: Could not find back.png at " + backFile.getAbsolutePath());
            // Create a simple colored icon as fallback
            backIcon = createFallbackIcon(Color.PINK);
        }
        
        // Load card icons
        for (int i = 0; i < PAIRS; i++) {
            java.io.File imgFile = new java.io.File(imagesPath + "img" + (i + 1) + ".png");
            if (imgFile.exists()) {
                cardIcons[i] = new ImageIcon(imgFile.getAbsolutePath());
            } else {
                System.err.println("Warning: Could not find img" + (i + 1) + ".png at " + imgFile.getAbsolutePath());
                // Create a simple colored icon as fallback
                cardIcons[i] = createFallbackIcon(new Color(255, 192 + i * 5, 203));
            }
        }
    }
    
    private ImageIcon createFallbackIcon(Color color) {
        // Create a simple colored square as fallback
        java.awt.image.BufferedImage img = new java.awt.image.BufferedImage(200, 200, java.awt.image.BufferedImage.TYPE_INT_RGB);
        java.awt.Graphics2D g = img.createGraphics();
        g.setColor(color);
        g.fillRect(0, 0, 200, 200);
        g.setColor(Color.WHITE);
        g.setFont(new Font("Arial", Font.BOLD, 48));
        g.drawString("?", 85, 120);
        g.dispose();
        return new ImageIcon(img);
    }

    private void setupCards() {
        // Fill the cardValues array with pairs
        for (int i = 0; i < PAIRS; i++) {
            cardValues[2*i] = i;
            cardValues[2*i + 1] = i;
        }
        // Shuffle cards
        Random rand = new Random();
        for (int i = 0; i < TOTAL_CARDS; i++) {
            int j = rand.nextInt(TOTAL_CARDS);
            int temp = cardValues[i];
            cardValues[i] = cardValues[j];
            cardValues[j] = temp;
        }
    }

    private void setupUI() {
        setTitle("Memory Game");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLayout(new BorderLayout());

        JPanel gridPanel = new JPanel();
        gridPanel.setLayout(new GridLayout(ROWS, COLS));
        for (int i = 0; i < TOTAL_CARDS; i++) {
            JButton btn = new JButton(backIcon);
            final int index = i;
            btn.addActionListener(e -> cardClicked(index));
            buttons[i] = btn;
            gridPanel.add(btn);
        }

        // Timer label
        timerLabel = new JLabel("Time: " + timeLeft + "s");
        timerLabel.setFont(new Font("Arial", Font.BOLD, 16));

        // Hint button
        hintButton = new JButton("Hint");
        hintButton.addActionListener(e -> showHint());

        JPanel topPanel = new JPanel();
        topPanel.add(timerLabel);
        topPanel.add(hintButton);

        add(topPanel, BorderLayout.NORTH);
        add(gridPanel, BorderLayout.CENTER);

        setSize(600, 600);
        setLocationRelativeTo(null);
        setVisible(true);
        // Force window to front
        toFront();
        repaint();
        // Print debug info
        System.out.println("Game window opened. Working directory: " + System.getProperty("user.dir"));
    }

    private void startCountdown() {
        gameTimer = new Timer(1000, e -> {
            timeLeft--;
            timerLabel.setText("Time: " + timeLeft + "s");
            if (timeLeft <= 0) {
                gameTimer.stop();
                showLoseScreen();
            }
        });
        gameTimer.start();
    }

    private void showAllCardsBriefly() {
        // Show all cards for 3 seconds
        for (int i = 0; i < TOTAL_CARDS; i++) {
            buttons[i].setIcon(cardIcons[cardValues[i]]);
        }

        Timer t = new Timer(3000, e -> {
            for (int i = 0; i < TOTAL_CARDS; i++) {
                buttons[i].setIcon(backIcon);
            }
        });
        t.setRepeats(false);
        t.start();
    }

    private void cardClicked(int index) {
        if (matched[index] || index == firstIndex || secondIndex != -1) return;

        buttons[index].setIcon(cardIcons[cardValues[index]]);

        if (firstIndex == -1) {
            firstIndex = index;
        } else {
            secondIndex = index;
            Timer t = new Timer(500, e -> checkMatch());
            t.setRepeats(false);
            t.start();
        }
    }

    private void checkMatch() {
        if (cardValues[firstIndex] == cardValues[secondIndex]) {
            matched[firstIndex] = true;
            matched[secondIndex] = true;
        } else {
            buttons[firstIndex].setIcon(backIcon);
            buttons[secondIndex].setIcon(backIcon);
        }
        firstIndex = -1;
        secondIndex = -1;
        checkWin();
    }

    private void checkWin() {
        for (boolean m : matched) {
            if (!m) return;
        }
        gameTimer.stop();
        showWinScreen();
    }

    private void showWinScreen() {
        JOptionPane.showMessageDialog(this, "Congratulations! You won!");
        System.exit(0);
    }

    private void showLoseScreen() {
        JOptionPane.showMessageDialog(this, "Time's up! You lost!");
        System.exit(0);
    }

    private void showHint() {
        // Reveal all cards for 2 seconds
        for (int i = 0; i < TOTAL_CARDS; i++) {
            if (!matched[i])
                buttons[i].setIcon(cardIcons[cardValues[i]]);
        }
        Timer t = new Timer(2000, e -> {
            for (int i = 0; i < TOTAL_CARDS; i++) {
                if (!matched[i])
                    buttons[i].setIcon(backIcon);
            }
        });
        t.setRepeats(false);
        t.start();
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(MemoryGame::new);
    }
}
