let questions = [];
let currentQuestionIndex = 0;
let score = 0;

const progressEl = document.getElementById('progress');
const chapterTitleEl = document.getElementById('chapter-title');
const questionTextEl = document.getElementById('question-text');
const optionsContainerEl = document.getElementById('options-container');
const submitBtn = document.getElementById('submit-btn');

const feedbackCard = document.getElementById('feedback-card');
const feedbackTitle = document.getElementById('feedback-title');
const feedbackText = document.getElementById('feedback-text');
const nextBtn = document.getElementById('next-btn');

const quizContainer = document.getElementById('quiz-container');
const resultContainer = document.getElementById('result-container');
const scoreEl = document.getElementById('score');
const totalEl = document.getElementById('total');
const restartBtn = document.getElementById('restart-btn');

let selectedOptionIndex = null;

// Fetch questions
fetch('questions.json')
    .then(response => response.json())
    .then(data => {
        questions = data;
        initQuiz();
    })
    .catch(err => {
        progressEl.innerText = "Error loading questions. Check console.";
        console.error("Failed to load questions:", err);
    });

function initQuiz() {
    currentQuestionIndex = 0;
    score = 0;
    quizContainer.classList.remove('hidden');
    resultContainer.classList.add('hidden');
    loadQuestion();
}

function loadQuestion() {
    selectedOptionIndex = null;
    submitBtn.disabled = true;
    feedbackCard.classList.add('hidden');
    
    const q = questions[currentQuestionIndex];
    progressEl.innerText = `Question ${currentQuestionIndex + 1} of ${questions.length}`;
    chapterTitleEl.innerText = `Chapter ${q.chapter}: ${q.chapter_title}`;
    questionTextEl.innerText = q.question;
    
    optionsContainerEl.innerHTML = '';
    
    q.options.forEach((opt, index) => {
        const label = document.createElement('label');
        label.className = 'option-label';
        
        const radio = document.createElement('input');
        radio.type = 'radio';
        radio.name = 'option';
        radio.value = index;
        radio.addEventListener('change', () => selectOption(index, label));
        
        label.appendChild(radio);
        label.appendChild(document.createTextNode(opt));
        optionsContainerEl.appendChild(label);
    });
}

function selectOption(index, labelElement) {
    selectedOptionIndex = index;
    submitBtn.disabled = false;
    
    document.querySelectorAll('.option-label').forEach(lbl => {
        lbl.classList.remove('selected');
    });
    labelElement.classList.add('selected');
}

submitBtn.addEventListener('click', () => {
    if (selectedOptionIndex === null) return;
    
    submitBtn.disabled = true;
    
    const q = questions[currentQuestionIndex];
    const isCorrect = selectedOptionIndex === q.correct_index;
    
    // Disable inputs
    const labels = document.querySelectorAll('.option-label');
    labels.forEach((lbl, idx) => {
        lbl.querySelector('input').disabled = true;
        if (idx === q.correct_index) {
            lbl.classList.add('correct');
        } else if (idx === selectedOptionIndex && !isCorrect) {
            lbl.classList.add('wrong');
        }
    });
    
    if (isCorrect) {
        score++;
        feedbackTitle.innerText = "Correct!";
        feedbackCard.classList.remove('incorrect');
    } else {
        feedbackTitle.innerText = "Incorrect!";
        feedbackCard.classList.add('incorrect');
    }
    
    feedbackText.innerText = q.explanation;
    feedbackCard.classList.remove('hidden');
});

nextBtn.addEventListener('click', () => {
    currentQuestionIndex++;
    if (currentQuestionIndex < questions.length) {
        loadQuestion();
    } else {
        showResults();
    }
});

function showResults() {
    quizContainer.classList.add('hidden');
    resultContainer.classList.remove('hidden');
    progressEl.innerText = "Test Complete";
    scoreEl.innerText = score;
    totalEl.innerText = questions.length;
}

restartBtn.addEventListener('click', initQuiz);