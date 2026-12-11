
document.addEventListener("DOMContentLoaded", () => {

    "use strict";

    const $ = id => document.getElementById(id);

    const appleGrid = $("appleGrid");
    const answerOptions = $("answerOptions");
    const gamePanel = $("gamePanel");

    const appleImage = gamePanel.dataset.apple;

    const language = $("language");
    const difficulty = $("difficulty");
    const voiceSpeed = $("voiceSpeed");

    let target = 0;
    let counted = new Set();

    let round = 1;
    let completed = 0;
    let stars = 0;

    let solved = false;
    let hintUsed = false;
    let mistakes = 0;

    const translations = {

        "en-IN": {

            question: "Count the apples",

            instruction:
                "Touch each apple to count it.",

            answer:
                "How many apples are there?",

            count:
                "Apples counted",

            success:
                "Excellent! Your answer is correct.",

            retry:
                "Good try. Count the apples again.",

            hint:
                "Touch each remaining apple one at a time.",

            finishCounting:
                "Count all the apples before choosing an answer.",

            allCounted:
                "You counted all the apples. Choose the answer.",

            unavailable:
                "This language voice is not installed.",

            listen: "Listen",
            stop: "Stop Voice",
            hintButton: "Hint",
            reset: "Try Again",
            next: "Next Question"

        },

        "kn-IN": {

            question:
                "ಸೇಬುಗಳನ್ನು ಎಣಿಸಿ",

            instruction:
                "ಎಣಿಸಲು ಪ್ರತಿ ಸೇಬನ್ನು ಒತ್ತಿರಿ.",

            answer:
                "ಒಟ್ಟು ಎಷ್ಟು ಸೇಬುಗಳಿವೆ?",

            count:
                "ಎಣಿಸಿದ ಸೇಬುಗಳು",

            success:
                "ಅದ್ಭುತ! ನಿಮ್ಮ ಉತ್ತರ ಸರಿಯಾಗಿದೆ.",

            retry:
                "ಒಳ್ಳೆಯ ಪ್ರಯತ್ನ. ಮತ್ತೆ ಎಣಿಸಿ.",

            hint:
                "ಉಳಿದ ಸೇಬುಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಒತ್ತಿರಿ.",

            finishCounting:
                "ಉತ್ತರ ಆಯ್ಕೆ ಮಾಡುವ ಮೊದಲು ಎಲ್ಲಾ ಸೇಬುಗಳನ್ನು ಎಣಿಸಿ.",

            allCounted:
                "ಎಲ್ಲಾ ಸೇಬುಗಳನ್ನು ಎಣಿಸಿದ್ದೀರಿ. ಉತ್ತರವನ್ನು ಆಯ್ಕೆ ಮಾಡಿ.",

            unavailable:
                "ಈ ಭಾಷೆಯ ಧ್ವನಿ ಲಭ್ಯವಿಲ್ಲ.",

            listen: "ಆಲಿಸಿ",
            stop: "ಧ್ವನಿ ನಿಲ್ಲಿಸಿ",
            hintButton: "ಸುಳಿವು",
            reset: "ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ",
            next: "ಮುಂದಿನ ಪ್ರಶ್ನೆ"

        },

        "hi-IN": {

            question:
                "सेबों को गिनिए",

            instruction:
                "गिनने के लिए प्रत्येक सेब को छूइए।",

            answer:
                "कुल कितने सेब हैं?",

            count:
                "गिने गए सेब",

            success:
                "बहुत बढ़िया! आपका उत्तर सही है।",

            retry:
                "अच्छा प्रयास। फिर से सेब गिनिए।",

            hint:
                "बाकी सेबों को एक-एक करके छूइए।",

            finishCounting:
                "उत्तर चुनने से पहले सभी सेब गिनिए।",

            allCounted:
                "आपने सभी सेब गिन लिए। उत्तर चुनिए।",

            unavailable:
                "इस भाषा की आवाज उपलब्ध नहीं है।",

            listen: "सुनिए",
            stop: "आवाज रोकें",
            hintButton: "संकेत",
            reset: "फिर कोशिश करें",
            next: "अगला प्रश्न"

        }

    };

    const t = () => translations[language.value];

    function randomNumber(min, max) {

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
                "Voice playback is unavailable.";

            return;

        }

        stopSpeech();

        const voices =
            window.speechSynthesis.getVoices();

        const locale = language.value.toLowerCase();

        const base = locale.split("-")[0];

        const voice = voices.find(
            item => item.lang.toLowerCase() === locale
        ) || voices.find(
            item =>
                item.lang.toLowerCase().split("-")[0]
                === base
        );

        if (!voice) {

            $("voiceStatus").textContent =
                t().unavailable;

            return;

        }

        const utterance =
            new SpeechSynthesisUtterance(text);

        utterance.lang = language.value;

        utterance.voice = voice;

        utterance.rate =
            Number(voiceSpeed.value);

        utterance.pitch = 1;

        $("voiceStatus").textContent = "";

        utterance.onerror = event => {

            if (
                event.error !== "canceled" &&
                event.error !== "interrupted"
            ) {

                $("voiceStatus").textContent =
                    "Voice playback failed. Please try again.";

            }

        };

        window.speechSynthesis.speak(utterance);

    }

    function updateLanguage() {

        document.documentElement.lang =
            language.value.split("-")[0];

        $("questionText").textContent =
            t().question;

        $("instructionText").textContent =
            t().instruction;

        $("answerQuestion").textContent =
            t().answer;

        $("countLabel").textContent =
            t().count;

        $("listenButton").textContent =
            "🔊 " + t().listen;

        $("stopVoice").textContent =
            t().stop;

        $("hintButton").textContent =
            "💡 " + t().hintButton;

        $("resetButton").textContent =
            t().reset;

        $("nextButton").textContent =
            t().next + " →";

        $("feedback").textContent = solved
            ? t().success
            : "";

    }

    function updateStats() {

        $("roundNumber").textContent = round;

        $("completedCount").textContent =
            completed;

        $("starCount").textContent = stars;

        $("currentCount").textContent =
            counted.size;

        $("countProgress").max = target;

        $("countProgress").value =
            counted.size;

    }

    function countApple(index, button, label) {

        if (solved || counted.has(index)) {

            return;

        }

        counted.add(index);

        button.classList.add("counted");

        button.disabled = true;

        label.textContent = counted.size;

        button.setAttribute(
            "aria-label",
            `Counted apple ${counted.size}`
        );

        updateStats();

        if (counted.size === target) {

            $("feedback").textContent =
                t().allCounted;

            speak(
                `${counted.size}. ${t().allCounted}`
            );

            answerOptions.querySelector(
                "button"
            )?.focus();

        } else {

            speak(String(counted.size));

            appleGrid.querySelector(
                "button:not(:disabled)"
            )?.focus();

        }

    }

    function renderApples() {

        appleGrid.replaceChildren();

        for (let i = 0; i < target; i++) {

            const button =
                document.createElement("button");

            button.type = "button";

            button.className = "apple-card";

            button.setAttribute(
                "aria-label",
                `Count apple ${i + 1}`
            );

            const image =
                document.createElement("img");

            image.src = appleImage;

            image.alt = "Apple";

            image.addEventListener("error", () => {

                image.alt = "Apple image unavailable";

                $("feedback").textContent =
                    "The apple photograph is missing.";

            });

            const label =
                document.createElement("span");

            label.className = "apple-number";

            label.textContent = "?";

            button.append(image, label);

            button.addEventListener("click", () => {

                countApple(i, button, label);

            });

            appleGrid.appendChild(button);

        }

    }

    function shuffle(array) {

        for (let i = array.length - 1; i > 0; i--) {

            const j = randomNumber(0, i);

            [array[i], array[j]] =
                [array[j], array[i]];

        }

        return array;

    }

    function renderAnswers() {

        answerOptions.replaceChildren();

        const choices = new Set([target]);

        while (choices.size < 3) {

            choices.add(
                randomNumber(
                    Math.max(0, target - 3),
                    target + 3
                )
            );

        }

        shuffle([...choices]).forEach(number => {

            const button =
                document.createElement("button");

            button.type = "button";

            button.className = "answer-button";

            button.textContent = number;

            button.addEventListener("click", () => {

                checkAnswer(number, button);

            });

            answerOptions.appendChild(button);

        });

    }

    function checkAnswer(number, button) {

        if (solved) return;

        if (counted.size !== target) {

            $("feedback").textContent =
                t().finishCounting;

            speak(t().finishCounting);

            return;

        }

        if (number === target) {

            solved = true;

            completed += 1;

            stars += (
                mistakes === 0 && !hintUsed
            ) ? 3 : 2;

            button.classList.add("correct");

            $("feedback").textContent =
                t().success;

            answerOptions.querySelectorAll(
                "button"
            ).forEach(item => {

                item.disabled = true;

            });

            $("nextButton").disabled = false;

            $("resetButton").disabled = true;

            $("hintButton").disabled = true;

            updateStats();

            speak(t().success);

            $("nextButton").focus();

        } else {

            mistakes += 1;

            button.classList.add("incorrect");

            $("feedback").textContent =
                t().retry;

            speak(t().retry);

        }

    }

    function startQuestion(keepTarget = false) {

        stopSpeech();

        counted = new Set();

        solved = false;

        if (!keepTarget) {

            mistakes = 0;
            hintUsed = false;

            const ranges = {

                foundation: [1, 5],

                basic: [1, 10],

                intermediate: [11, 20]

            };

            const [min, max] =
                ranges[difficulty.value];

            target = randomNumber(min, max);

        }

        $("feedback").textContent = "";

        $("nextButton").disabled = true;

        $("resetButton").disabled = false;

        $("hintButton").disabled = false;

        renderApples();

        renderAnswers();

        updateStats();

    }

    $("listenButton").addEventListener(
        "click",
        () => speak(
            `${t().question}. ${t().instruction}`
        )
    );

    $("stopVoice").addEventListener(
        "click",
        stopSpeech
    );

    $("hintButton").addEventListener("click", () => {

        if (solved) return;

        hintUsed = true;

        const remaining = appleGrid.querySelector(
            "button:not(:disabled)"
        );

        const message = remaining
            ? t().hint
            : t().allCounted;

        $("feedback").textContent = message;

        speak(message);

        remaining?.focus();

    });

    $("resetButton").addEventListener("click", () => {

        if (!solved) {

            startQuestion(true);

        }

    });

    $("nextButton").addEventListener("click", () => {

        if (!solved) return;

        round += 1;

        startQuestion();

        speak(t().instruction);

    });

    language.addEventListener("change", () => {

        stopSpeech();

        updateLanguage();

    });

    difficulty.addEventListener("change", () => {

        if (solved) round += 1;

        startQuestion();

    });

    $("calmButton").addEventListener("click", () => {

        const active = document.body.classList.toggle(
            "calm-mode"
        );

        $("calmButton").setAttribute(
            "aria-pressed",
            String(active)
        );

        $("calmButton").textContent = active
            ? "Calm Mode: On"
            : "Calm Mode: Off";

    });

    window.addEventListener("pagehide", stopSpeech);

    updateLanguage();

    startQuestion();

});
