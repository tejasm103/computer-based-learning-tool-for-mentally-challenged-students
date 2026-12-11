
"use strict";

const $ = id => document.getElementById(id);

const game = document.body.dataset.game;
const imageRoot = document.body.dataset.images;

const POINTS = {
    easy: 10,
    medium: 20,
    hard: 30
};

let level = "easy";
let score = 0;
let completed = 0;
let solved = false;
let current = null;
let questionQueue = [];
let roundLimit = 10;
let generation = 0;

let sessionId = null;
let sessionStarted = Date.now();
let incorrectAttempts = 0;
let hintsUsed = 0;
let resultSaved = false;
let resultSaving = false;


// ==========================================
// SHUFFLE
// ==========================================

function shuffle(items) {

    const result = [...items];

    for (let i = result.length - 1; i > 0; i--) {

        const j = Math.floor(
            Math.random() * (i + 1)
        );

        [result[i], result[j]] =
            [result[j], result[i]];
    }

    return result;
}


// ==========================================
// VOICE ASSISTANCE
// ==========================================

function speak(text) {

    if (!("speechSynthesis" in window)) return;

    speechSynthesis.cancel();

    const voice = new SpeechSynthesisUtterance(text);

    voice.lang = "en-IN";
    voice.rate = 0.8;

    speechSynthesis.speak(voice);
}


// ==========================================
// FEEDBACK
// ==========================================

function feedback(text) {

    $("feedback").textContent = text;
}


// ==========================================
// GAME STATISTICS
// ==========================================

function updateStats() {

    $("points").textContent = `${score} XP`;

    $("progress").textContent =
        `${completed} / ${roundLimit}`;

    $("progressBar").max =
        Math.max(1, roundLimit);

    $("progressBar").value = completed;

    const stars = Math.min(
        3,
        Math.floor(
            completed / Math.max(1, roundLimit) * 3
        )
    );

    $("stars").textContent = `${stars} ⭐`;
}


// ==========================================
// AWARD POINTS
// ==========================================

function award() {

    if (solved) return;

    solved = true;

    completed++;

    score += POINTS[level];

    updateStats();

    feedback(`Well done! +${POINTS[level]} XP`);

    speak("Well done!");

    $("nextButton").disabled = false;

    $("nextButton").textContent =
        completed >= roundLimit
            ? "View Results"
            : "Next →";

    $("hintButton").disabled = true;

    if (completed >= roundLimit) {

        saveGameResult();
    }
}


// ==========================================
// REAL PHOTOGRAPH FINDER
// ==========================================

function findPhoto(value) {

    const name = String(value).toLowerCase();

    for (
        const [folder, items]
        of Object.entries(PHOTO_GROUPS)
    ) {

        if (items.includes(name)) {

            return (
                `${imageRoot}lessons/` +
                `${folder}/${name}.jpg`
            );
        }
    }

    return null;
}


// ==========================================
// CREATE ANSWER OPTIONS
// ==========================================

function createOption(value) {

    const button = document.createElement("button");

    button.type = "button";
    button.className = "option";

    const photo = findPhoto(value);

    if (
        COLOURS[value] &&
        [
            "colour-find",
            "road-safety",
            "odd-one-out"
        ].includes(game)
    ) {

        const swatch = document.createElement("div");

        Object.assign(swatch.style, {

            background: COLOURS[value],
            height: "100px",
            borderRadius: "15px",
            border: "2px solid #999",
            marginBottom: "12px"

        });

        button.append(swatch);

    } else if (

        [
            "Circle",
            "Square",
            "Triangle",
            "Rectangle",
            "Oval"
        ].includes(value)

    ) {

        const shape = document.createElement("div");

        Object.assign(shape.style, {

            background: "#D6536D",
            width: "85px",
            height: "85px",
            margin: "10px auto"

        });

        if (value === "Circle") {

            shape.style.borderRadius = "50%";
        }

        if (value === "Triangle") {

            shape.style.clipPath =
                "polygon(50% 0%, 0% 100%, 100% 100%)";
        }

        if (value === "Rectangle") {

            shape.style.width = "110px";
            shape.style.height = "65px";
        }

        if (value === "Oval") {

            shape.style.width = "110px";
            shape.style.borderRadius = "50%";
        }

        button.append(shape);

    } else if (photo) {

        const image = document.createElement("img");

        image.src = photo;
        image.alt = value;

        image.onerror = () => image.remove();

        button.append(image);
    }

    const label = document.createElement("span");

    label.textContent = value;

    button.append(label);

    return button;
}


// ==========================================
// QUESTION-BASED GAMES
// ==========================================

function renderQuestion(data) {

    const [question, correct, ...wrong] = data;

    current = {
        question,
        correct
    };

    $("question").textContent = question;

    const answers = shuffle([
        correct,
        ...wrong
    ]);

    answers.forEach(value => {

        const button = createOption(value);

        button.addEventListener("click", () => {

            if (solved) return;

            if (value === correct) {

                button.classList.add("correct");

                award();

                $("options")
                    .querySelectorAll("button")
                    .forEach(item => {

                        item.disabled = true;

                    });

            } else {

                incorrectAttempts++;

                button.classList.add("retry");

                feedback("Try again. You can do it!");

                speak("Try again.");
            }
        });

        $("options").append(button);
    });
}


// ==========================================
// UNIQUE MATHEMATICS QUESTIONS
// ==========================================

function buildMathQueue() {

    const tasks = [];

    if (level === "easy") {

        for (let n = 1; n <= 10; n++) {

            tasks.push([
                "How many apples can you count?",
                n
            ]);
        }

    } else if (level === "medium") {

        for (let a = 1; a <= 15; a++) {

            for (let b = 1; b <= 10; b++) {

                tasks.push([
                    `${a} + ${b} = ?`,
                    a + b
                ]);

                tasks.push([
                    `${a + b} − ${b} = ?`,
                    a
                ]);
            }
        }

    } else {

        for (
            let quantity = 2;
            quantity <= 5;
            quantity++
        ) {

            for (
                let price = 10;
                price <= 50;
                price += 5
            ) {

                tasks.push([

                    `One apple costs ₹${price}. ` +
                    `How much do ${quantity} apples cost?`,

                    quantity * price
                ]);
            }
        }
    }

    return shuffle(tasks).slice(0, 10);
}


// ==========================================
// MATHEMATICS GAME
// ==========================================

function mathematics(task) {

    const [question, answer] = task;

    if (level === "easy") {

        for (let i = 0; i < answer; i++) {

            const image = document.createElement("img");

            image.src =
                `${imageRoot}lessons/fruits/apple.jpg`;

            image.alt = "Apple";

            Object.assign(image.style, {

                width: "65px",
                height: "65px",
                objectFit: "contain"

            });

            image.onerror = () => {

                const fallback =
                    document.createElement("span");

                fallback.textContent = "🍎";

                fallback.style.fontSize = "40px";

                image.replaceWith(fallback);
            };

            $("activity").append(image);
        }
    }

    const candidates = [];

    for (

        let number = Math.max(0, answer - 5);

        number <= answer + 5;

        number++

    ) {

        if (number !== answer) {

            candidates.push(number);
        }
    }

    const wrong = shuffle(candidates)

        .slice(
            0,
            level === "easy" ? 2 : 3
        )

        .map(String);

    renderQuestion([

        question,
        String(answer),
        ...wrong

    ]);
}


// ==========================================
// UNIQUE MEMORY CARD COMBINATIONS
// ==========================================

function buildMemoryQueue() {

    const names = [

        "Apple",
        "Banana",
        "Mango",
        "Orange",
        "Dog",
        "Cat",
        "Elephant",
        "Lion"

    ];

    const count = {

        easy: 2,
        medium: 4,
        hard: 6

    }[level];

    const sets = [];

    for (

        let mask = 1;

        mask < (1 << names.length);

        mask++

    ) {

        const group = names.filter(

            (_, i) => mask & (1 << i)

        );

        if (group.length === count) {

            sets.push(group);
        }
    }

    return shuffle(sets).slice(0, 10);
}


// ==========================================
// PICTURE MEMORY GAME
// ==========================================

function memoryGame(names) {

    const question = "Find the matching pictures";

    $("question").textContent = question;

    current = {

        question,
        correct: null

    };

    const cards = shuffle([
        ...names,
        ...names
    ]);

    let opened = [];
    let matched = 0;
    let locked = false;

    const roundGeneration = generation;

    cards.forEach(name => {

        const button = document.createElement("button");

        button.type = "button";

        button.className = "memory-card";

        button.textContent = "?";

        button.setAttribute(
            "aria-label",
            "Hidden picture"
        );

        button.addEventListener("click", () => {

            if (

                solved ||
                locked ||
                button.disabled ||
                opened.some(
                    item => item.button === button
                )

            ) return;

            button.textContent = "";

            const image = document.createElement("img");

            image.src = findPhoto(name);

            image.alt = name;

            Object.assign(image.style, {

                width: "100%",
                height: "70px",
                objectFit: "contain"

            });

            image.onerror = () => {

                if (!button.contains(image)) return;

                button.textContent = name;

                button.style.fontSize = "15px";
            };

            button.append(image);

            button.setAttribute(
                "aria-label",
                name
            );

            opened.push({

                name,
                button

            });

            if (opened.length !== 2) return;

            const [first, second] = opened;

            if (first.name === second.name) {

                first.button.classList.add("matched");

                second.button.classList.add("matched");

                first.button.disabled = true;

                second.button.disabled = true;

                matched++;

                opened = [];

                feedback("Great match!");

                if (matched === names.length) {

                    award();
                }

            } else {

                incorrectAttempts++;

                locked = true;

                setTimeout(() => {

                    if (
                        generation !== roundGeneration
                    ) return;

                    [first, second].forEach(item => {

                        item.button.textContent = "?";

                        item.button.style.fontSize =
                            "36px";

                        item.button.setAttribute(

                            "aria-label",
                            "Hidden picture"

                        );
                    });

                    opened = [];

                    locked = false;

                    feedback("Try another pair.");

                }, 1200);
            }
        });

        $("activity").append(button);
    });
}


// ==========================================
// UNIQUE JIGSAW PHOTOGRAPHS
// ==========================================

function buildPuzzleQueue() {

    return shuffle([

        "animals/elephant.jpg",
        "animals/lion.jpg",
        "fruits/apple.jpg",
        "fruits/mango.jpg"

    ]);
}


// ==========================================
// JIGSAW PUZZLE GAME
// ==========================================

function jigsawGame(path) {

    const size = {

        easy: 2,
        medium: 3,
        hard: 4

    }[level];

    const question =
        "Tap two picture pieces to swap them";

    $("question").textContent = question;

    current = {

        question,
        correct: null

    };

    const photo =
        `${imageRoot}lessons/${path}`;

    const reference =
        document.createElement("img");

    reference.src = photo;

    reference.alt =
        "Complete picture reference";

    Object.assign(reference.style, {

        width: "130px",
        height: "130px",
        objectFit: "fill",
        borderRadius: "15px"

    });

    $("activity").append(reference);

    let puzzle = shuffle(

        Array.from(

            {length: size * size},

            (_, i) => i

        )
    );

    if (

        puzzle.every(
            (value, i) => value === i
        )

    ) {

        [puzzle[0], puzzle[1]] =

            [puzzle[1], puzzle[0]];
    }

    let selected = null;

    const board = document.createElement("div");

    board.className = "puzzle-board";

    board.style.gridTemplateColumns =
        `repeat(${size}, 1fr)`;

    board.style.gridTemplateRows =
        `repeat(${size}, 1fr)`;

    $("activity").append(board);

    const puzzleGeneration = generation;

    reference.onerror = () => {

        if (
            generation !== puzzleGeneration ||
            solved
        ) return;

        reference.remove();

        board.remove();

        feedback(

            "This photograph is missing. " +
            "Select Next to continue."

        );

        $("nextButton").disabled = false;

        $("nextButton").textContent = "Skip →";

        $("hintButton").disabled = true;
    };

    function draw() {

        board.innerHTML = "";

        puzzle.forEach((piece, index) => {

            const tile =
                document.createElement("button");

            tile.type = "button";

            tile.className = "puzzle-tile";

            tile.setAttribute(

                "aria-label",

                `Picture piece ${piece + 1}, ` +
                `position ${index + 1}`

            );

            tile.style.backgroundImage =
                `url("${photo}")`;

            tile.style.backgroundSize =
                `${size * 100}% ${size * 100}%`;

            const x = piece % size;

            const y = Math.floor(piece / size);

            tile.style.backgroundPosition =

                `${x * 100 / (size - 1)}% ` +

                `${y * 100 / (size - 1)}%`;

            if (selected === index) {

                tile.classList.add("selected");
            }

            tile.addEventListener("click", () => {

                if (solved) return;

                if (selected === null) {

                    selected = index;

                } else {

                    [puzzle[selected], puzzle[index]] =

                        [puzzle[index], puzzle[selected]];

                    selected = null;

                    if (

                        puzzle.every(
                            (value, i) => value === i
                        )

                    ) {

                        award();
                    }
                }

                draw();
            });

            board.append(tile);
        });
    }

    draw();
}


// ==========================================
// NON-REPEATING QUESTION QUEUE
// ==========================================

function buildQueue() {

    if (game === "mathematics") {

        return buildMathQueue();
    }

    if (game === "picture-memory") {

        return buildMemoryQueue();
    }

    if (game === "jigsaw-puzzle") {

        return buildPuzzleQueue();
    }

    const bank = GAME_DATA[game]?.[level] || [];

    const unique = [

        ...new Map(

            bank.map(item => [

                item[0].trim().toLowerCase(),

                item

            ])

        ).values()

    ];

    return shuffle(unique).slice(0, 10);
}


// ==========================================
// AUTOMATIC DATABASE RESULT SAVING
// ==========================================

async function saveGameResult() {

    if (

        resultSaved ||
        resultSaving ||
        !roundLimit ||
        !sessionId

    ) return;

    const status = $("saveStatus");

    const token = document.querySelector(

        '[name="csrfmiddlewaretoken"]'

    )?.value;

    if (!token) {

        if (status) {

            status.textContent =
                "Security token unavailable.";
        }

        return;
    }

    const savingSession = sessionId;

    resultSaving = true;

    if (status) {

        status.textContent =
            "Saving your progress...";
    }

    const payload = {

        session_id: savingSession,

        game_slug: game,

        level: level,

        total_activities: roundLimit,

        completed_activities: completed,

        incorrect_attempts: incorrectAttempts,

        hints_used: hintsUsed,

        time_spent_seconds: Math.max(

            0,

            Math.min(

                86400,

                Math.floor(

                    (Date.now() - sessionStarted) / 1000

                )
            )
        )
    };

    try {

        const response = await fetch(

            "/learning-games/save-result/",

            {

                method: "POST",

                credentials: "same-origin",

                headers: {

                    "Content-Type": "application/json",

                    "X-CSRFToken": token

                },

                body: JSON.stringify(payload)

            }
        );

        const data = await response.json();

        if (savingSession !== sessionId) return;

        if (!response.ok || !data.success) {

            throw new Error(

                data.message || "Unable to save"

            );
        }

        resultSaved = true;

        if (status) {

            status.textContent =

                `Progress saved! ` +

                `${data.points} XP and ` +

                `${data.stars} stars.`;

        }

    } catch (error) {

        if (savingSession !== sessionId) return;

        console.error(error);

        if (status) {

            status.textContent =
                "Progress could not be saved. ";

            const retry =
                document.createElement("button");

            retry.type = "button";

            retry.textContent = "Retry Save";

            retry.addEventListener(

                "click",

                saveGameResult

            );

            status.append(retry);
        }

    } finally {

        if (savingSession === sessionId) {

            resultSaving = false;
        }
    }
}


// ==========================================
// FINAL GAME RESULTS
// ==========================================

function showResults() {

    solved = true;

    $("question").textContent =
        "Adventure completed!";

    $("activity").innerHTML = "";

    $("options").innerHTML = "";

    $("roundLabel").textContent = "COMPLETED";

    feedback(

        `You earned ${score} XP. ` +

        `Completed ${completed} of ` +

        `${roundLimit} activities!`

    );

    $("nextButton").disabled = true;

    $("hintButton").disabled = true;

    current = {

        question:

            `Great work! You earned ${score} points.`

    };

    speak(current.question);

    saveGameResult();
}


// ==========================================
// NEXT UNIQUE ACTIVITY
// ==========================================

function newRound() {

    generation++;

    if (questionQueue.length === 0) {

        showResults();

        return;
    }

    solved = false;

    current = null;

    $("activity").innerHTML = "";

    $("options").innerHTML = "";

    const roundNumber =

        roundLimit - questionQueue.length + 1;

    $("roundLabel").textContent =

        `ACTIVITY ${roundNumber} OF ${roundLimit}`;

    $("nextButton").disabled = true;

    $("nextButton").textContent = "Next →";

    $("hintButton").disabled = false;

    feedback("");

    const task = questionQueue.shift();

    if (game === "mathematics") {

        mathematics(task);

    } else if (game === "picture-memory") {

        memoryGame(task);

    } else if (game === "jigsaw-puzzle") {

        jigsawGame(task);

    } else {

        renderQuestion(task);
    }
}


// ==========================================
// RESTART GAME AND INITIALIZE SESSION
// ==========================================

function restart() {

    sessionId = crypto.randomUUID();

    sessionStarted = Date.now();

    incorrectAttempts = 0;

    hintsUsed = 0;

    resultSaved = false;

    resultSaving = false;

    if ($("saveStatus")) {

        $("saveStatus").textContent = "";
    }

    if ("speechSynthesis" in window) {

        speechSynthesis.cancel();
    }

    score = 0;

    completed = 0;

    questionQueue = buildQueue();

    roundLimit = questionQueue.length;

    updateStats();

    if (!roundLimit) {

        generation++;

        solved = true;

        current = null;

        $("activity").innerHTML = "";

        $("options").innerHTML = "";

        $("question").textContent =

            "Game content is unavailable.";

        $("roundLabel").textContent =

            "NO ACTIVITIES";

        $("nextButton").disabled = true;

        $("hintButton").disabled = true;

        feedback("");

        return;
    }

    newRound();
}


// ==========================================
// DIFFICULTY LEVEL SELECTION
// ==========================================

document.querySelectorAll(".level")

    .forEach(button => {

        button.addEventListener("click", () => {

            const selected = button.dataset.level;

            if (

                !Object.hasOwn(POINTS, selected)

            ) return;

            if (selected === level) return;

            level = selected;

            document.querySelectorAll(".level")

                .forEach(item => {

                    item.classList.toggle(

                        "active",

                        item === button

                    );

                    item.setAttribute(

                        "aria-pressed",

                        item === button

                    );
                });

            restart();
        });
    });


// ==========================================
// HINTS AND HINT TRACKING
// ==========================================

$("hintButton").addEventListener("click", () => {

    if (solved || !current) return;

    hintsUsed++;

    let hint;

    if (game === "picture-memory") {

        hint =

            "Remember where each picture appears.";

    } else if (game === "jigsaw-puzzle") {

        hint =

            "Look at the complete reference picture.";

    } else {

        hint =

            `Hint: Look for ${current.correct}.`;

    }

    feedback(hint);

    speak(hint);
});


// ==========================================
// LISTEN BUTTON
// ==========================================

$("listenButton").addEventListener("click", () => {

    if (current) {

        speak(current.question);
    }
});


// ==========================================
// NEXT ACTIVITY BUTTON
// ==========================================

$("nextButton").addEventListener(

    "click",

    newRound

);


// ==========================================
// RESTART BUTTON
// ==========================================

$("restartButton").addEventListener(

    "click",

    restart

);


// ==========================================
// CALM MODE
// ==========================================

$("calmButton").addEventListener("click", () => {

    const enabled =

        document.body.classList.toggle("calm");

    $("calmButton").setAttribute(

        "aria-pressed",

        enabled

    );

    $("calmButton").textContent =

        enabled

            ? "Calm Mode On"

            : "Calm Mode";
});


// ==========================================
// START GAME ENGINE
// ==========================================

restart();
