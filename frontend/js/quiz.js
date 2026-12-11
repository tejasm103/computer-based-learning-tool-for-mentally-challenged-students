"use strict";

const $ = id => document.getElementById(id);

// ==========================================
// CALM MODE
// ==========================================

const calmToggle = $("calmToggle");

function applyCalmMode() {
    const enabled =
        localStorage.getItem("mindverseSubjectCalm") === "true";

    document.body.classList.toggle("calm-mode", enabled);

    if (calmToggle) {
        calmToggle.textContent =
            enabled ? "Calm Mode: On" : "Calm Mode: Off";

        calmToggle.setAttribute(
            "aria-pressed",
            String(enabled)
        );
    }
}

applyCalmMode();

calmToggle?.addEventListener("click", () => {
    const enabled =
        !document.body.classList.contains("calm-mode");

    localStorage.setItem(
        "mindverseSubjectCalm",
        String(enabled)
    );

    applyCalmMode();
});

// ==========================================
// QUIZ SEARCH
// ==========================================

$("quizSearch")?.addEventListener("input", () => {
    const query =
        $("quizSearch").value.trim().toLowerCase();

    let visible = 0;

    document.querySelectorAll(".quiz-card").forEach(card => {
        const match =
            card.dataset.name.includes(query);

        card.hidden = !match;

        if (match) visible++;
    });

    if ($("searchStatus")) {
        $("searchStatus").textContent =
            `${visible} quizzes found`;
    }
});

// ==========================================
// VOICE ASSISTANCE
// ==========================================

function speak(text) {
    if (!("speechSynthesis" in window)) return;

    speechSynthesis.cancel();

    const voice =
        new SpeechSynthesisUtterance(text);

    if (/[\u0C80-\u0CFF]/.test(text)) {
        voice.lang = "kn-IN";
    } else if (/[\u0900-\u097F]/.test(text)) {
        voice.lang = "hi-IN";
    } else {
        voice.lang = "en-IN";
    }

    voice.rate = 0.8;
    voice.pitch = 1;
    voice.volume = 1;

    speechSynthesis.speak(voice);
}

// ==========================================
// QUIZ PLAYER
// ==========================================

function initializeQuiz() {

    const dataElement = $("quizData");

    if (!dataElement) return;

    const questions =
        JSON.parse(dataElement.textContent);

    const csrfToken =
        document.querySelector(
            "[name=csrfmiddlewaretoken]"
        ).value;

    const checkURL =
        document.body.dataset.checkUrl;

    const submitURL =
        document.body.dataset.submitUrl;

    let index = 0;
    let score = 0;
    let answered = false;
    let busy = false;
    let generation = 0;
    let answers = {};
    let sessionId = null;

    // ======================================
    // BACKEND API
    // ======================================

    async function postJSON(url, data) {

        const response = await fetch(url, {
            method: "POST",
            credentials: "same-origin",

            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": csrfToken
            },

            body: JSON.stringify(data)
        });

        if (!response.ok) {
            throw new Error("Request failed.");
        }

        const result = await response.json();

        if (!result.success) {
            throw new Error(
                result.message || "Request failed."
            );
        }

        return result;
    }

    // ======================================
    // DISPLAY QUESTION
    // ======================================

    function renderQuestion() {

        generation++;
        answered = false;
        busy = false;

        const question = questions[index];

        $("feedback").textContent = "";
        $("nextButton").disabled = true;

        $("nextButton").textContent =
            "Next Question →";

        $("questionNumber").textContent =
            `QUESTION ${index + 1} OF ${questions.length}`;

        $("questionText").textContent =
            question.question;

        $("questionText").focus();

        $("progressText").textContent =
            `${index} / ${questions.length}`;

        $("scoreText").textContent = score;

        $("quizProgress").value = index;

        $("passage").hidden = !question.passage;

        $("passage").textContent =
            question.passage || "";

        // Question image

        const image = $("questionImage");

        image.hidden = true;
        image.removeAttribute("src");

        image.onerror = () => {
            image.hidden = true;
        };

        if (question.image) {

            const root =
                document.body.dataset.static;

            const path =
                question.image.replace(
                    /^\/?static\//,
                    ""
                );

            if (
                !path.includes("..") &&
                !path.includes(":") &&
                !path.includes("\\") &&
                !path.startsWith("/")
            ) {
                image.src = root + path;
                image.hidden = false;
            }
        }

        // Answer options

        const options = $("answerOptions");

        options.replaceChildren();

        question.options.forEach((option, optionIndex) => {

            const button =
                document.createElement("button");

            button.type = "button";
            button.className = "answer-option";

            button.textContent =
                `${String.fromCharCode(65 + optionIndex)}. ${option}`;

            button.addEventListener("click", () => {
                checkAnswer(optionIndex, button);
            });

            options.appendChild(button);
        });
    }

    // ======================================
    // CHECK ANSWER
    // ======================================

    async function checkAnswer(selectedIndex, button) {

        if (answered || busy) return;

        busy = true;

        const currentGeneration = generation;
        const question = questions[index];

        const buttons =
            document.querySelectorAll(".answer-option");

        buttons.forEach(item => {
            item.disabled = true;
        });

        try {

            const result = await postJSON(checkURL, {
                question_id: question.id,
                selected_index: selectedIndex
            });

            if (currentGeneration !== generation) return;

            const firstAttempt =
                !Object.prototype.hasOwnProperty.call(
                    answers,
                    question.id
                );

            if (firstAttempt) {
                answers[question.id] = selectedIndex;
            }

            if (result.correct) {

                answered = true;

                if (firstAttempt) score++;

                button.classList.add("correct");

                $("scoreText").textContent = score;

                $("feedback").textContent =
                    result.message + " " +
                    (result.explanation || "");

                $("quizProgress").value = index + 1;

                $("progressText").textContent =
                    `${index + 1} / ${questions.length}`;

                $("nextButton").disabled = false;

                $("nextButton").textContent =
                    index === questions.length - 1
                        ? "View Results"
                        : "Next Question →";

                speak(result.message);

            } else {

                button.classList.add("retry");

                $("feedback").textContent =
                    "Good effort! Try another answer.";

                speak(
                    "Good effort. Try another answer."
                );

                buttons.forEach(item => {
                    item.disabled =
                        item.classList.contains("retry");
                });
            }

        } catch (error) {

            if (currentGeneration !== generation) return;

            console.error(error);

            $("feedback").textContent =
                "Unable to check your answer. Please try again.";

            buttons.forEach(item => {
                item.disabled =
                    item.classList.contains("retry");
            });

        } finally {

            if (currentGeneration === generation) {
                busy = false;
            }
        }
    }

    // ======================================
    // PERMANENT RESULT SAVING
    // ======================================

    async function showResults() {

        if (busy) return;

        busy = true;

        const currentGeneration = generation;

        $("nextButton").disabled = true;
        $("restartButton").disabled = true;

        $("feedback").textContent =
            "Saving your learning progress...";

        try {

            const result = await postJSON(submitURL, {
                session_id: sessionId,
                answers: answers
            });

            if (currentGeneration !== generation) return;

            if (!result.saved) {
                throw new Error("Result was not saved.");
            }

            $("quizPlayer").hidden = true;
            $("resultPanel").hidden = false;

            $("resultStars").textContent =
                "⭐".repeat(result.stars);

            $("resultScore").textContent =
                `${result.score} / ${result.total}`;

            $("resultPercentage").textContent =
                `First-attempt accuracy: ${result.percentage}%`;

            $("resultXP").textContent =
                `Earned XP: ${result.xp}`;

            $("scoreText").textContent =
                result.score;

            $("quizProgress").value =
                questions.length;

            $("progressText").textContent =
                `${questions.length} / ${questions.length}`;

            const saveStatus = $("quizSaveStatus");

            if (saveStatus) {

                saveStatus.textContent =
                    "Your learning progress has been saved.";

            } else {

                $("resultXP").textContent += " — Saved";
            }

            speak(
                "Quiz completed. Well done for practising. Your progress has been saved."
            );

        } catch (error) {

            if (currentGeneration !== generation) return;

            console.error(error);

            $("feedback").textContent =
                "Could not save your results. Please try again.";

            $("nextButton").disabled = false;

            $("nextButton").textContent =
                "Retry Saving Results";

        } finally {

            if (currentGeneration === generation) {

                busy = false;

                $("restartButton").disabled = false;
            }
        }
    }

    // ======================================
    // RESTART QUIZ
    // ======================================

    function restart() {

        if ("speechSynthesis" in window) {
            speechSynthesis.cancel();
        }

        generation++;

        index = 0;
        score = 0;
        answers = {};
        busy = false;
        answered = false;

        sessionId = crypto.randomUUID();

        $("resultPanel").hidden = true;
        $("quizPlayer").hidden = false;

        $("restartButton").disabled = false;

        $("nextButton").textContent =
            "Next Question →";

        $("feedback").textContent = "";

        const saveStatus = $("quizSaveStatus");

        if (saveStatus) {
            saveStatus.textContent = "";
        }

        if (questions.length === 0) {

            $("questionText").textContent =
                "No questions are available.";

            $("nextButton").disabled = true;
            $("listenButton").disabled = true;

            return;
        }

        renderQuestion();
    }

    // ======================================
    // BUTTON EVENTS
    // ======================================

    $("nextButton").addEventListener("click", () => {

        if (!answered || busy) return;

        if (index + 1 >= questions.length) {

            showResults();

        } else {

            index++;
            renderQuestion();
        }
    });

    $("listenButton").addEventListener("click", () => {

        const question = questions[index];

        if (!question) return;

        speak(
            [
                question.passage,
                question.question,
                ...question.options
            ].filter(Boolean).join(". ")
        );
    });

    $("restartButton").addEventListener(
        "click",
        restart
    );

    $("playAgain").addEventListener(
        "click",
        restart
    );

    window.addEventListener("pagehide", () => {

        if ("speechSynthesis" in window) {
            speechSynthesis.cancel();
        }
    });

    restart();
}

initializeQuiz();