const ROWS = 4;
const COLS = 4;
const PAIRS = 8;
const TOTAL_CARDS = ROWS * COLS;
const INITIAL_TIME = 60;

let cardValues = [];
let matched = [];
let firstIndex = -1;
let secondIndex = -1;
let timeLeft = INITIAL_TIME;
let gameTimer = null;
let hintActive = false;

const gameBoard = document.getElementById('gameBoard');
const timerDisplay = document.getElementById('timer');
const hintBtn = document.getElementById('hintBtn');
const restartBtn = document.getElementById('restartBtn');
const messageDiv = document.getElementById('message');

// Initialize game
function initGame() {
    setupCards();
    createBoard();
    startCountdown();
    showAllCardsBriefly();
    messageDiv.textContent = '';
    messageDiv.className = 'message';
}

function setupCards() {
    // Reset arrays
    cardValues = [];
    matched = [];
    firstIndex = -1;
    secondIndex = -1;
    timeLeft = INITIAL_TIME;
    
    // Create pairs
    for (let i = 0; i < PAIRS; i++) {
        cardValues.push(i);
        cardValues.push(i);
    }
    
    // Shuffle
    for (let i = cardValues.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [cardValues[i], cardValues[j]] = [cardValues[j], cardValues[i]];
    }
    
    // Initialize matched array
    matched = new Array(TOTAL_CARDS).fill(false);
}

function createBoard() {
    gameBoard.innerHTML = '';
    
    for (let i = 0; i < TOTAL_CARDS; i++) {
        const card = document.createElement('div');
        card.className = 'card';
        card.dataset.index = i;
        
        const cardBack = document.createElement('div');
        cardBack.className = 'card-back';
        cardBack.innerHTML = '🎀';
        
        const cardFront = document.createElement('img');
        cardFront.src = `images/img${cardValues[i] + 1}.png`;
        cardFront.alt = `Card ${cardValues[i] + 1}`;
        cardFront.style.display = 'none';
        
        card.appendChild(cardBack);
        card.appendChild(cardFront);
        
        card.addEventListener('click', () => cardClicked(i));
        
        gameBoard.appendChild(card);
    }
}

function cardClicked(index) {
    if (matched[index] || index === firstIndex || secondIndex !== -1 || hintActive) {
        return;
    }
    
    const card = gameBoard.children[index];
    if (card.classList.contains('flipped')) {
        return;
    }
    
    // Flip card
    card.classList.add('flipped');
    card.querySelector('.card-back').style.display = 'none';
    card.querySelector('img').style.display = 'block';
    
    if (firstIndex === -1) {
        firstIndex = index;
    } else {
        secondIndex = index;
        setTimeout(checkMatch, 500);
    }
}

function checkMatch() {
    const firstCard = gameBoard.children[firstIndex];
    const secondCard = gameBoard.children[secondIndex];
    
    if (cardValues[firstIndex] === cardValues[secondIndex]) {
        // Match found!
        matched[firstIndex] = true;
        matched[secondIndex] = true;
        firstCard.classList.add('matched');
        secondCard.classList.add('matched');
    } else {
        // No match - flip back
        firstCard.classList.remove('flipped');
        secondCard.classList.remove('flipped');
        firstCard.querySelector('.card-back').style.display = 'flex';
        secondCard.querySelector('.card-back').style.display = 'flex';
        firstCard.querySelector('img').style.display = 'none';
        secondCard.querySelector('img').style.display = 'none';
    }
    
    firstIndex = -1;
    secondIndex = -1;
    checkWin();
}

function checkWin() {
    if (matched.every(m => m)) {
        if (gameTimer) {
            clearInterval(gameTimer);
        }
        messageDiv.textContent = '🎉 Congratulations! You won! 🎉';
        messageDiv.className = 'message win-message';
    }
}

function startCountdown() {
    if (gameTimer) {
        clearInterval(gameTimer);
    }
    
    timerDisplay.textContent = timeLeft;
    
    gameTimer = setInterval(() => {
        timeLeft--;
        timerDisplay.textContent = timeLeft;
        
        if (timeLeft <= 0) {
            clearInterval(gameTimer);
            showLoseScreen();
        }
    }, 1000);
}

function showLoseScreen() {
    messageDiv.textContent = '⏰ Time\'s up! You lost! ⏰';
    messageDiv.className = 'message lose-message';
    
    // Disable all cards
    for (let i = 0; i < TOTAL_CARDS; i++) {
        gameBoard.children[i].style.pointerEvents = 'none';
    }
}

function showAllCardsBriefly() {
    // Show all cards
    for (let i = 0; i < TOTAL_CARDS; i++) {
        const card = gameBoard.children[i];
        card.classList.add('flipped');
        card.querySelector('.card-back').style.display = 'none';
        card.querySelector('img').style.display = 'block';
    }
    
    // Hide after 3 seconds
    setTimeout(() => {
        for (let i = 0; i < TOTAL_CARDS; i++) {
            const card = gameBoard.children[i];
            card.classList.remove('flipped');
            card.querySelector('.card-back').style.display = 'flex';
            card.querySelector('img').style.display = 'none';
        }
    }, 3000);
}

function showHint() {
    if (hintActive) return;
    
    hintActive = true;
    hintBtn.disabled = true;
    
    // Show all unmatched cards
    for (let i = 0; i < TOTAL_CARDS; i++) {
        if (!matched[i]) {
            const card = gameBoard.children[i];
            card.classList.add('flipped');
            card.querySelector('.card-back').style.display = 'none';
            card.querySelector('img').style.display = 'block';
        }
    }
    
    // Hide after 2 seconds
    setTimeout(() => {
        for (let i = 0; i < TOTAL_CARDS; i++) {
            if (!matched[i]) {
                const card = gameBoard.children[i];
                if (firstIndex !== i && secondIndex !== i) {
                    card.classList.remove('flipped');
                    card.querySelector('.card-back').style.display = 'flex';
                    card.querySelector('img').style.display = 'none';
                }
            }
        }
        hintActive = false;
        hintBtn.disabled = false;
    }, 2000);
}

// Event listeners
hintBtn.addEventListener('click', showHint);
restartBtn.addEventListener('click', () => {
    if (gameTimer) {
        clearInterval(gameTimer);
    }
    initGame();
});

// Initialize on load
initGame();

