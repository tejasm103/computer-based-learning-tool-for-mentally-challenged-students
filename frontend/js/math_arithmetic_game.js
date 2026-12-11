
document.addEventListener("DOMContentLoaded", () => {

    "use strict";

    const $ = id => document.getElementById(id);

    const imagePath = $("gamePanel").dataset.apple;

    let mode = "addition";

    let a = 0;
    let b = 0;
    let correctAnswer = 0;

    let removed = new Set();

    let round = 1;
    let completed = 0;
    let stars = 0;

    let solved = false;
    let hintUsed = false;
    let mistakes = 0;

    const translations = {

        "en-IN": {

            addition: "Add the apples",
            subtraction: "Remove the apples",

            addInstruction:
                "Count both groups of apples together.",

            subtractInstruction:
                "Touch the apples you need to remove.",

            choose: "Choose the correct answer",

            success:
                "Excellent! Your answer is correct.",

            retry:
                "Good try. Count the apples again.",

            removeFirst:
                "Remove the required number of apples first.",

            hintAdd:
                "Count the first group and then the second group.",

            hintSubtract:
                "Remove the apples and count those remaining.",

            removed: "Removed",

            listen: "Listen",
            stop: "Stop Voice",
            hint: "Hint",
            reset: "Try Again",
            next: "Next Question",

            unavailable:
                "This language voice is unavailable."

        },

        "kn-IN": {

            addition: "ಸೇಬುಗಳನ್ನು ಕೂಡಿಸಿ",
            subtraction: "ಸೇಬುಗಳನ್ನು ಕಳೆಯಿರಿ",

            addInstruction:
                "ಎರಡೂ ಗುಂಪಿನ ಸೇಬುಗಳನ್ನು ಒಟ್ಟಿಗೆ ಎಣಿಸಿ.",

            subtractInstruction:
                "ತೆಗೆಯಬೇಕಾದ ಸೇಬುಗಳನ್ನು ಒತ್ತಿರಿ.",

            choose: "ಸರಿಯಾದ ಉತ್ತರವನ್ನು ಆಯ್ಕೆ ಮಾಡಿ",

            success:
                "ಅದ್ಭುತ! ನಿಮ್ಮ ಉತ್ತರ ಸರಿಯಾಗಿದೆ.",

            retry:
                "ಒಳ್ಳೆಯ ಪ್ರಯತ್ನ. ಮತ್ತೆ ಎಣಿಸಿ.",

            removeFirst:
                "ಮೊದಲು ಬೇಕಾದಷ್ಟು ಸೇಬುಗಳನ್ನು ತೆಗೆಯಿರಿ.",

            hintAdd:
                "ಮೊದಲ ಗುಂಪನ್ನು ಮತ್ತು ಎರಡನೇ ಗುಂಪನ್ನು ಎಣಿಸಿ.",

            hintSubtract:
                "ಸೇಬುಗಳನ್ನು ತೆಗೆದು ಉಳಿದವುಗಳನ್ನು ಎಣಿಸಿ.",

            removed: "ತೆಗೆದ ಸೇಬುಗಳು",

            listen: "ಆಲಿಸಿ",
            stop: "ಧ್ವನಿ ನಿಲ್ಲಿಸಿ",
            hint: "ಸುಳಿವು",
            reset: "ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ",
            next: "ಮುಂದಿನ ಪ್ರಶ್ನೆ",

            unavailable:
                "ಈ ಭಾಷೆಯ ಧ್ವನಿ ಲಭ್ಯವಿಲ್ಲ."

        },

        "hi-IN": {

            addition: "सेबों को जोड़िए",
            subtraction: "सेबों को घटाइए",

            addInstruction:
                "दोनों समूहों के सेब एक साथ गिनिए।",

            subtractInstruction:
                "जिन सेबों को हटाना है उन्हें छूइए।",

            choose: "सही उत्तर चुनिए",

            success:
                "बहुत बढ़िया! आपका उत्तर सही है।",

            retry:
                "अच्छा प्रयास। फिर से गिनिए।",

            removeFirst:
                "पहले आवश्यक संख्या में सेब हटाइए।",

            hintAdd:
                "पहले समूह और फिर दूसरे समूह को गिनिए।",

            hintSubtract:
                "सेब हटाकर बाकी सेबों को गिनिए।",

            removed: "हटाए गए सेब",

            listen: "सुनिए",
            stop: "आवाज रोकें",
            hint: "संकेत",
            reset: "फिर कोशिश करें",
            next: "अगला प्रश्न",

            unavailable:
                "इस भाषा की आवाज उपलब्ध नहीं है।"

        }

    };

    const t = () => translations[$("language").value];

    function random(min, max) {

        return Math.floor(
            Math.random() * (max - min + 1)
        ) + min;

    }

    function stopSpeech() {

        if ("speechSynthesis" in window) {

            window.speechSynthesis.cancel();

        }

    }

    function speak(text) {

        if (!("speechSynthesis" in window)) {

            $("voiceStatus").textContent =
                t().unavailable;

            return;

        }

        stopSpeech();

        const lang = $("language").value;

        const voices =
            window.speechSynthesis.getVoices();

        const voice = voices.find(
            v => v.lang.toLowerCase() === lang.toLowerCase()
        ) || voices.find(
            v => v.lang.split("-")[0] === lang.split("-")[0]
        );

        if (!voice) {

            $("voiceStatus").textContent =
                t().unavailable;

            return;

        }

        const utterance =
            new SpeechSynthesisUtterance(text);

        utterance.lang = lang;
        utterance.voice = voice;

        utterance.rate =
            Number($("voiceSpeed").value);

        $("voiceStatus").textContent = "";

        utterance.onerror = event => {

            if (
                event.error !== "canceled" &&
                event.error !== "interrupted"
            ) {

                $("voiceStatus").textContent =
                    t().unavailable;

            }

        };

        window.speechSynthesis.speak(utterance);

    }

    function updateStats() {

        $("roundNumber").textContent = round;
        $("completedCount").textContent = completed;
        $("stars").textContent = stars;

    }

    function updateLanguage() {

        document.documentElement.lang =
            $("language").value.split("-")[0];

        $("questionText").textContent =
            mode === "addition"
                ? t().addition
                : t().subtraction;

        $("instructionText").textContent =
            mode === "addition"
                ? t().addInstruction
                : t().subtractInstruction + " (" + b + ")";

        $("answerHeading").textContent = t().choose;

        $("listenButton").textContent = "🔊 " + t().listen;

        $("stopVoice").textContent = t().stop;

        $("hintButton").textContent = "💡 " + t().hint;

        $("resetButton").textContent = t().reset;

        $("nextButton").textContent = t().next + " →";

        updateObjectStatus();

    }

    function updateObjectStatus() {

        $("objectStatus").textContent =
            mode === "subtraction"
                ? `${t().removed}: ${removed.size} / ${b}`
                : "";

    }

    function createApple(index, interactive) {

        const card = document.createElement(
            interactive ? "button" : "div"
        );

        card.className = "object-card";

        const img = document.createElement("img");

        img.src = imagePath;
        img.alt = "Apple";

        img.onerror = () => {

            $("feedback").textContent =
                "Apple photograph is missing.";

        };

        card.appendChild(img);

        if (interactive) {

            card.type = "button";

            card.setAttribute(
                "aria-label",
                `Remove or restore apple ${index + 1}`
            );

            card.setAttribute("aria-pressed", "false");

            card.addEventListener("click", () => {

                if (solved) return;

                if (removed.has(index)) {

                    removed.delete(index);

                    card.classList.remove("removed");

                    card.setAttribute(
                        "aria-pressed",
                        "false"
                    );

                } else {

                    if (removed.size >= b) return;

                    removed.add(index);

                    card.classList.add("removed");

                    card.setAttribute(
                        "aria-pressed",
                        "true"
                    );

                }

                updateObjectStatus();

                speak(String(removed.size));

            });

        }

        return card;

    }

    function renderObjects() {

        $("groupA").replaceChildren();
        $("groupB").replaceChildren();

        for (let i = 0; i < a; i++) {

            $("groupA").appendChild(
                createApple(i, mode === "subtraction")
            );

        }

        if (mode === "addition") {

            $("operator").hidden = false;
            $("groupB").hidden = false;

            for (let i = 0; i < b; i++) {

                $("groupB").appendChild(
                    createApple(i, false)
                );

            }

        } else {

            $("operator").hidden = true;
            $("groupB").hidden = true;

        }

    }

    function renderAnswers() {

        $("answerOptions").replaceChildren();

        const answers = new Set([correctAnswer]);

        while (answers.size < 3) {

            answers.add(
                random(
                    Math.max(0, correctAnswer - 3),
                    correctAnswer + 3
                )
            );

        }

        const choices = [...answers];

        for (let i = choices.length - 1; i > 0; i--) {

            const j = random(0, i);

            [choices[i], choices[j]] =
                [choices[j], choices[i]];

        }

        choices.forEach(value => {

            const button =
                document.createElement("button");

            button.type = "button";

            button.className = "answer-button";

            button.textContent = value;

            button.addEventListener("click", () => {

                checkAnswer(value, button);

            });

            $("answerOptions").appendChild(button);

        });

    }

    function checkAnswer(value, button) {

        if (solved) return;

        if (
            mode === "subtraction" &&
            removed.size !== b
        ) {

            $("feedback").textContent =
                t().removeFirst;

            speak(t().removeFirst);

            return;

        }

        if (value === correctAnswer) {

            solved = true;

            completed++;

            stars += (
                mistakes === 0 && !hintUsed
            ) ? 3 : 2;

            button.classList.add("correct");

            $("feedback").textContent = t().success;

            $("equation").textContent =
                `${a} ${mode === "addition" ? "+" : "−"} ${b} = ${correctAnswer}`;

            document.querySelectorAll(
                ".answer-button, .object-card[type='button']"
            ).forEach(item => {

                item.disabled = true;

            });

            $("nextButton").disabled = false;

            $("hintButton").disabled = true;

            $("resetButton").disabled = true;

            updateStats();

            speak(t().success);

            $("nextButton").focus();

        } else {

            mistakes++;

            button.classList.add("incorrect");

            $("feedback").textContent = t().retry;

            speak(t().retry);

        }

    }

    function startQuestion(keepNumbers = false) {

        stopSpeech();

        removed = new Set();

        solved = false;

        if (!keepNumbers) {

            hintUsed = false;
            mistakes = 0;

            const max = Number($("difficulty").value);

            if (mode === "addition") {

                a = random(1, max - 1);
                b = random(1, max - a);

                correctAnswer = a + b;

            } else {

                a = random(2, max);
                b = random(1, a);

                correctAnswer = a - b;

            }

        }

        $("equation").textContent =
            `${a} ${mode === "addition" ? "+" : "−"} ${b} = ?`;

        $("feedback").textContent = "";

        $("nextButton").disabled = true;
        $("hintButton").disabled = false;
        $("resetButton").disabled = false;

        renderObjects();

        renderAnswers();

        updateLanguage();

        updateStats();

    }

    function changeMode(newMode) {

        if (mode === newMode) return;

        if (solved) round++;

        mode = newMode;

        $("additionMode").classList.toggle(
            "active",
            mode === "addition"
        );

        $("subtractionMode").classList.toggle(
            "active",
            mode === "subtraction"
        );

        $("additionMode").setAttribute(
            "aria-pressed",
            String(mode === "addition")
        );

        $("subtractionMode").setAttribute(
            "aria-pressed",
            String(mode === "subtraction")
        );

        startQuestion();

    }

    $("additionMode").addEventListener(
        "click",
        () => changeMode("addition")
    );

    $("subtractionMode").addEventListener(
        "click",
        () => changeMode("subtraction")
    );

    $("nextButton").addEventListener("click", () => {

        if (!solved) return;

        round++;

        startQuestion();

    });

    $("resetButton").addEventListener("click", () => {

        if (!solved) startQuestion(true);

    });

    $("hintButton").addEventListener("click", () => {

        if (solved) return;

        hintUsed = true;

        const message =
            mode === "addition"
                ? t().hintAdd
                : t().hintSubtract;

        $("feedback").textContent = message;

        speak(message);

    });

    $("listenButton").addEventListener("click", () => {

        const instruction =
            $("instructionText").textContent;

        speak(instruction);

    });

    $("stopVoice").addEventListener(
        "click",
        stopSpeech
    );

    $("language").addEventListener("change", () => {

        stopSpeech();

        $("feedback").textContent =
            solved ? t().success : "";

        updateLanguage();

    });

    $("difficulty").addEventListener("change", () => {

        if (solved) round++;

        startQuestion();

    });

    $("calmButton").addEventListener("click", () => {

        const active =
            document.body.classList.toggle("calm-mode");

        $("calmButton").textContent =
            active ? "Calm Mode: On" : "Calm Mode: Off";

        $("calmButton").setAttribute(
            "aria-pressed",
            String(active)
        );

    });

    window.addEventListener("pagehide", stopSpeech);

    startQuestion();

});
