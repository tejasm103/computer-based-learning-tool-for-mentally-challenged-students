"use strict";

const $ = id => document.getElementById(id);

const canvas = $("drawingCanvas");
const guide = $("guideCanvas");

const ctx = canvas.getContext("2d");
const gctx = guide.getContext("2d");

const WIDTH = canvas.width;
const HEIGHT = canvas.height;

let mode = "drawing";
let tool = "pencil";
let colour = "#302A25";

let drawing = false;
let dirty = false;
let saving = false;

let exerciseIndex = 0;
let typingIndex = 0;

let startedAt = Date.now();
let sessionId = crypto.randomUUID();

let undoStack = [];
let redoStack = [];

let mathAnswer = 0;
let mathPrompt = "";
let mathSolved = false;
let mathRecords = [];

// ==========================================
// LEARNING CONTENT
// ==========================================

const exercises = {

    english: [

        ..."ABCDEFGHIJKLMNOPQRSTUVWXYZ",

        ..."abcdefghijklmnopqrstuvwxyz"

    ],

    kannada: [

        "ಅ", "ಆ", "ಇ", "ಈ", "ಉ", "ಊ",

        "ಋ", "ಎ", "ಏ", "ಐ", "ಒ", "ಓ",

        "ಔ", "ಅಂ", "ಅಃ",

        "ಕ", "ಖ", "ಗ", "ಘ", "ಙ",

        "ಚ", "ಛ", "ಜ", "ಝ", "ಞ",

        "ಟ", "ಠ", "ಡ", "ಢ", "ಣ",

        "ತ", "ಥ", "ದ", "ಧ", "ನ",

        "ಪ", "ಫ", "ಬ", "ಭ", "ಮ",

        "ಯ", "ರ", "ಲ", "ವ",

        "ಶ", "ಷ", "ಸ", "ಹ", "ಳ"

    ],

    hindi: [

        "अ", "आ", "इ", "ई", "उ", "ऊ",

        "ऋ", "ए", "ऐ", "ओ", "औ",

        "अं", "अः",

        "क", "ख", "ग", "घ", "ङ",

        "च", "छ", "ज", "झ", "ञ",

        "ट", "ठ", "ड", "ढ", "ण",

        "त", "थ", "द", "ध", "न",

        "प", "फ", "ब", "भ", "म",

        "य", "र", "ल", "व",

        "श", "ष", "स", "ह"

    ],

    colouring: [

        "Circle",

        "Square",

        "Triangle",

        "Star",

        "House",

        "Flower",

        "Tree"

    ]

};

const typingExercises = [

    "Apple",

    "Banana",

    "School",

    "Computer",

    "My name is",

    "I like to learn.",

    "The sun is bright.",

    "I wash my hands.",

    "I help my friends.",

    "Today is a good day.",

    "ಅಮ್ಮ",

    "ಮನೆ",

    "ನಮಸ್ಕಾರ",

    "कमल",

    "नमस्ते"

];

const modeTitles = {

    drawing: "Drawing Studio",

    english: "English Handwriting",

    kannada: "Kannada Handwriting",

    hindi: "Hindi Handwriting",

    mathematics: "Mathematics Practice",

    colouring: "Colouring Studio",

    typing: "Keyboard and Typing"

};

const modeInstructions = {

    drawing: "Choose a colour and start drawing.",

    english: "Trace the English letter using your pencil.",

    kannada: "Trace the Kannada letter on the board.",

    hindi: "Trace the Hindi letter on the board.",

    mathematics: "Choose the correct answer.",

    colouring: "Choose a colour and paint inside the picture.",

    typing: "Type the displayed word or sentence."

};


// ==========================================
// VOICE ASSISTANCE
// ==========================================

function speak(text, language = "en-IN") {

    if (!("speechSynthesis" in window)) return;

    speechSynthesis.cancel();

    const voice = new SpeechSynthesisUtterance(text);

    voice.lang = language;
    voice.rate = 0.8;

    speechSynthesis.speak(voice);

}

function detectLanguage(text) {

    if (/[\u0C80-\u0CFF]/.test(text)) {

        return "kn-IN";

    }

    if (/[\u0900-\u097F]/.test(text)) {

        return "hi-IN";

    }

    return "en-IN";

}

$("welcomeVoice").addEventListener("click", () => {

    speak(
        "Welcome to MindVerse Practice Lab. " +
        "Choose a learning workspace. " +
        "You can draw, write, colour, type " +
        "or practise mathematics."
    );

});

$("listenInstruction").addEventListener("click", () => {

    if (exercises[mode] && mode !== "colouring") {

        const text = exercises[mode][exerciseIndex];

        speak(text, detectLanguage(text));

    } else if (mode === "typing") {

        const text = typingExercises[typingIndex];

        speak(text, detectLanguage(text));

    } else if (mode === "mathematics") {

        speak(mathPrompt);

    } else {

        speak(modeInstructions[mode]);

    }

});


// ==========================================
// SESSION MANAGEMENT
// ==========================================

function newSession() {

    sessionId = crypto.randomUUID();

    startedAt = Date.now();

    dirty = false;

    $("saveStatus").textContent = "";

}

function confirmDiscard() {

    if (saving) return false;

    return !dirty || window.confirm(

        "You have unsaved practice. Continue without saving?"

    );

}


// ==========================================
// DRAWING HISTORY
// ==========================================

function updateHistoryButtons() {

    $("undoButton").disabled = undoStack.length === 0;

    $("redoButton").disabled = redoStack.length === 0;

}

function snapshot() {

    undoStack.push(

        ctx.getImageData(0, 0, WIDTH, HEIGHT)

    );

    if (undoStack.length > 15) {

        undoStack.shift();

    }

    redoStack = [];

    updateHistoryButtons();

}

$("undoButton").addEventListener("click", () => {

    if (!undoStack.length || saving) return;

    redoStack.push(

        ctx.getImageData(0, 0, WIDTH, HEIGHT)

    );

    ctx.putImageData(undoStack.pop(), 0, 0);

    dirty = true;

    updateHistoryButtons();

});

$("redoButton").addEventListener("click", () => {

    if (!redoStack.length || saving) return;

    undoStack.push(

        ctx.getImageData(0, 0, WIDTH, HEIGHT)

    );

    ctx.putImageData(redoStack.pop(), 0, 0);

    dirty = true;

    updateHistoryButtons();

});

function resetCanvas() {

    ctx.clearRect(0, 0, WIDTH, HEIGHT);

    undoStack = [];

    redoStack = [];

    updateHistoryButtons();

}

$("clearButton").addEventListener("click", () => {

    if (saving) return;

    snapshot();

    ctx.clearRect(0, 0, WIDTH, HEIGHT);

    dirty = true;

});


// ==========================================
// DRAWING TOOLS
// ==========================================

document.querySelectorAll("[data-tool]").forEach(button => {

    button.addEventListener("click", () => {

        tool = button.dataset.tool;

        document.querySelectorAll("[data-tool]").forEach(item => {

            item.classList.toggle(

                "active",

                item === button

            );

        });

    });

});

$("colourPicker").addEventListener("input", event => {

    colour = event.target.value;

});

document.querySelectorAll("[data-colour]").forEach(button => {

    button.addEventListener("click", () => {

        colour = button.dataset.colour;

        $("colourPicker").value = colour;

        if (tool === "eraser") {

            document.querySelector(

                '[data-tool="pencil"]'

            ).click();

        }

    });

});

function getPosition(event) {

    const rect = canvas.getBoundingClientRect();

    return {

        x: (event.clientX - rect.left) *

            WIDTH / rect.width,

        y: (event.clientY - rect.top) *

            HEIGHT / rect.height

    };

}

function configureBrush() {

    const size = Number($("brushSize").value);

    ctx.lineCap = "round";

    ctx.lineJoin = "round";

    ctx.strokeStyle = colour;

    ctx.fillStyle = colour;

    ctx.globalCompositeOperation =

        tool === "eraser"

            ? "destination-out"

            : "source-over";

    ctx.lineWidth =

        tool === "brush"

            ? size * 2

            : tool === "eraser"

                ? size * 3

                : size;

}

canvas.addEventListener("pointerdown", event => {

    if (drawing || saving) return;

    if (event.button !== 0) return;

    snapshot();

    drawing = true;

    dirty = true;

    canvas.setPointerCapture(event.pointerId);

    configureBrush();

    const position = getPosition(event);

    ctx.beginPath();

    ctx.arc(

        position.x,

        position.y,

        ctx.lineWidth / 2,

        0,

        Math.PI * 2

    );

    ctx.fill();

    ctx.beginPath();

    ctx.moveTo(position.x, position.y);

});

canvas.addEventListener("pointermove", event => {

    if (!drawing) return;

    const position = getPosition(event);

    ctx.lineTo(position.x, position.y);

    ctx.stroke();

    ctx.beginPath();

    ctx.moveTo(position.x, position.y);

});

function stopDrawing() {

    drawing = false;

    ctx.beginPath();

    ctx.globalCompositeOperation = "source-over";

}

canvas.addEventListener("pointerup", stopDrawing);

canvas.addEventListener("pointercancel", stopDrawing);

canvas.addEventListener("lostpointercapture", stopDrawing);


// ==========================================
// HANDWRITING GUIDELINES
// ==========================================

function drawGuide() {

    gctx.clearRect(0, 0, WIDTH, HEIGHT);

    gctx.fillStyle = "#FFFFFF";

    gctx.fillRect(0, 0, WIDTH, HEIGHT);

    if (mode === "drawing") return;

    if (mode === "colouring") {

        drawColouringPicture(

            exercises.colouring[exerciseIndex]

        );

        return;

    }

    if (!exercises[mode]) return;

    gctx.strokeStyle = "#DADADA";

    gctx.lineWidth = 2;

    gctx.setLineDash([12, 10]);

    [100, 280, 460].forEach(y => {

        gctx.beginPath();

        gctx.moveTo(20, y);

        gctx.lineTo(WIDTH - 20, y);

        gctx.stroke();

    });

    gctx.setLineDash([]);

    const letter = exercises[mode][exerciseIndex];

    gctx.font =

        'bold 350px "Nirmala UI", "Segoe UI", sans-serif';

    gctx.fillStyle = "#D8D8D8";

    gctx.textAlign = "center";

    gctx.textBaseline = "middle";

    gctx.fillText(letter, WIDTH / 2, HEIGHT / 2);

}


// ==========================================
// COLOURING PICTURES
// ==========================================

function drawColouringPicture(shape) {

    gctx.strokeStyle = "#302A25";

    gctx.lineWidth = 7;

    gctx.lineJoin = "round";

    gctx.beginPath();

    if (shape === "Circle") {

        gctx.arc(500, 280, 200, 0, Math.PI * 2);

    } else if (shape === "Square") {

        gctx.rect(300, 80, 400, 400);

    } else if (shape === "Triangle") {

        gctx.moveTo(500, 60);

        gctx.lineTo(760, 480);

        gctx.lineTo(240, 480);

        gctx.closePath();

    } else if (shape === "Star") {

        for (let i = 0; i < 10; i++) {

            const radius = i % 2 === 0 ? 220 : 100;

            const angle = i * Math.PI / 5 - Math.PI / 2;

            const x = 500 + Math.cos(angle) * radius;

            const y = 280 + Math.sin(angle) * radius;

            if (i === 0) {

                gctx.moveTo(x, y);

            } else {

                gctx.lineTo(x, y);

            }

        }

        gctx.closePath();

    } else if (shape === "House") {

        gctx.rect(300, 240, 400, 260);

        gctx.moveTo(250, 240);

        gctx.lineTo(500, 50);

        gctx.lineTo(750, 240);

        gctx.closePath();

        gctx.rect(450, 360, 100, 140);

        gctx.rect(330, 280, 90, 90);

        gctx.rect(580, 280, 90, 90);

    } else if (shape === "Flower") {

        for (let i = 0; i < 6; i++) {

            const angle = i * Math.PI / 3;

            const x = 500 + Math.cos(angle) * 110;

            const y = 220 + Math.sin(angle) * 110;

            gctx.moveTo(x + 70, y);

            gctx.arc(x, y, 70, 0, Math.PI * 2);

        }

        gctx.moveTo(560, 220);

        gctx.arc(500, 220, 60, 0, Math.PI * 2);

        gctx.moveTo(500, 400);

        gctx.lineTo(500, 520);

    } else if (shape === "Tree") {

        gctx.rect(460, 350, 80, 160);

        gctx.moveTo(700, 220);

        gctx.arc(500, 220, 200, 0, Math.PI * 2);

    }

    gctx.stroke();

}


// ==========================================
// CHANGE EXERCISE
// ==========================================

function updateExercise() {

    const items = exercises[mode];

    $("exerciseControls").hidden = !items;

    if (items) {

        $("exerciseNumber").textContent =

            `${exerciseIndex + 1} / ${items.length}`;

    }

    resetCanvas();

    drawGuide();

}

function changeExercise(direction) {

    if (!confirmDiscard()) return;

    const items = exercises[mode];

    if (!items) return;

    exerciseIndex =

        (exerciseIndex + direction + items.length) %

        items.length;

    newSession();

    updateExercise();

}

$("previousExercise").addEventListener("click", () => {

    changeExercise(-1);

});

$("nextExercise").addEventListener("click", () => {

    changeExercise(1);

});


// ==========================================
// TYPING PRACTICE
// ==========================================

function renderTyping() {

    $("typingTarget").textContent =

        typingExercises[typingIndex];

    $("typingInput").value = "";

    $("typingAccuracy").textContent = "0%";

    $("correctCharacters").textContent = "0";

}

function calculateTyping() {

    const target = Array.from(

        typingExercises[typingIndex].normalize("NFC")

    );

    const typed = Array.from(

        $("typingInput").value.normalize("NFC")

    );

    let correct = 0;

    typed.forEach((character, index) => {

        if (character === target[index]) {

            correct++;

        }

    });

    const accuracy = typed.length

        ? Math.round(correct / typed.length * 100)

        : 0;

    $("typingAccuracy").textContent =

        `${accuracy}%`;

    $("correctCharacters").textContent = correct;

    return { correct, accuracy };

}

$("typingInput").addEventListener("input", () => {

    dirty = true;

    calculateTyping();

});

$("nextTyping").addEventListener("click", () => {

    if (!confirmDiscard()) return;

    typingIndex =

        (typingIndex + 1) % typingExercises.length;

    newSession();

    renderTyping();

});


// ==========================================
// MATHEMATICS PRACTICE
// ==========================================

function randomInt(min, max) {

    return Math.floor(

        Math.random() * (max - min + 1)

    ) + min;

}

function renderMath() {

    mathSolved = false;

    let a = randomInt(1, 12);

    let b = randomInt(1, 10);

    const operation = randomInt(0, 2);

    if (operation === 0) {

        mathAnswer = a + b;

        mathPrompt = `${a} + ${b} = ?`;

    } else if (operation === 1) {

        if (a < b) [a, b] = [b, a];

        mathAnswer = a - b;

        mathPrompt = `${a} − ${b} = ?`;

    } else {

        mathAnswer = a * b;

        mathPrompt = `${a} × ${b} = ?`;

    }

    $("mathQuestion").textContent = mathPrompt;

    $("mathFeedback").textContent = "";

    $("nextMath").disabled = true;

    const options = new Set([mathAnswer]);

    while (options.size < 3) {

        options.add(

            Math.max(0, mathAnswer + randomInt(-5, 5))

        );

    }

    const values = [...options];

    for (let i = values.length - 1; i > 0; i--) {

        const j = randomInt(0, i);

        [values[i], values[j]] = [values[j], values[i]];

    }

    $("mathOptions").replaceChildren();

    values.forEach(value => {

        const button = document.createElement("button");

        button.textContent = value;

        button.addEventListener("click", () => {

            if (mathSolved || saving) return;

            if (value === mathAnswer) {

                mathSolved = true;

                dirty = true;

                mathRecords.push(

                    `${mathPrompt} ${value}`

                );

                button.classList.add("correct");

                $("mathFeedback").textContent =

                    "Well done! Correct answer.";

                speak("Well done. Correct answer.");

                $("nextMath").disabled = false;

                $("mathOptions")

                    .querySelectorAll("button")

                    .forEach(item => item.disabled = true);

            } else {

                button.classList.add("retry");

                button.disabled = true;

                $("mathFeedback").textContent =

                    "Good effort. Try another answer.";

                speak("Try another answer.");

            }

        });

        $("mathOptions").appendChild(button);

    });

}

$("nextMath").addEventListener("click", () => {

    if (mathSolved && !saving) {

        renderMath();

    }

});


// ==========================================
// SWITCH WORKSPACE
// ==========================================

function selectMode(nextMode) {

    if (mode === nextMode) return;

    if (!confirmDiscard()) return;

    mode = nextMode;

    exerciseIndex = 0;

    mathRecords = [];

    newSession();

    document.querySelectorAll("[data-mode]").forEach(button => {

        button.classList.toggle(

            "active",

            button.dataset.mode === mode

        );

        button.setAttribute(

            "aria-pressed",

            String(button.dataset.mode === mode)

        );

    });

    $("workspaceTitle").textContent = modeTitles[mode];

    $("instructions").textContent = modeInstructions[mode];

    $("drawingWorkspace").hidden =

        mode === "typing" || mode === "mathematics";

    $("typingWorkspace").hidden = mode !== "typing";

    $("mathWorkspace").hidden = mode !== "mathematics";

    if (mode === "typing") {

        renderTyping();

    } else if (mode === "mathematics") {

        renderMath();

    } else {

        updateExercise();

    }

}

document.querySelectorAll("[data-mode]").forEach(button => {

    button.addEventListener("click", () => {

        selectMode(button.dataset.mode);

    });

});


// ==========================================
// EXPORT DRAWING
// ==========================================

function exportDrawing() {

    const output = document.createElement("canvas");

    output.width = WIDTH;

    output.height = HEIGHT;

    const outputContext = output.getContext("2d");

    outputContext.drawImage(guide, 0, 0);

    outputContext.drawImage(canvas, 0, 0);

    return output.toDataURL("image/png");

}

$("downloadDrawing").addEventListener("click", () => {

    const link = document.createElement("a");

    link.download =

        `mindverse-${mode}-${Date.now()}.png`;

    link.href = exportDrawing();

    link.click();

});


// ==========================================
// SAVE TO DJANGO DATABASE
// ==========================================

async function savePractice(content = "", image = "") {

    if (saving || drawing) return;

    if (!dirty) {

        $("saveStatus").textContent =

            "Complete an activity before saving.";

        return;

    }

    saving = true;

    const buttons = [

        $("saveDrawing"),

        $("saveTyping"),

        $("saveMath")

    ];

    buttons.forEach(button => button.disabled = true);

    const currentSession = sessionId;

    const title = exercises[mode]

        ? `${modeTitles[mode]} - ${exercises[mode][exerciseIndex]}`

        : modeTitles[mode];

    const csrf = document.querySelector(

        "[name=csrfmiddlewaretoken]"

    ).value;

    $("saveStatus").textContent = "Saving your practice...";

    try {

        const response = await fetch(

            document.body.dataset.saveUrl,

            {

                method: "POST",

                credentials: "same-origin",

                headers: {

                    "Content-Type": "application/json",

                    "X-CSRFToken": csrf

                },

                body: JSON.stringify({

                    session_id: currentSession,

                    practice_type: mode,

                    title: title,

                    content: content,

                    drawing_data: image,

                    duration_seconds: Math.min(

                        86400,

                        Math.floor(

                            (Date.now() - startedAt) / 1000

                        )

                    )

                })

            }

        );

        const result = await response.json();

        if (!response.ok || !result.success) {

            throw new Error(

                result.message || "Unable to save."

            );

        }

        if (result.created) {

            $("practiceCount").textContent =

                Number($("practiceCount").textContent) + 1;

        }

        newSession();

        if (mode === "mathematics") {

            mathRecords = [];

        }

        $("saveStatus").textContent =

            "Your practice has been saved successfully!";

        speak("Your practice has been saved.");

    } catch (error) {

        console.error(error);

        $("saveStatus").textContent =

            "Unable to save. Please try again.";

    } finally {

        saving = false;

        buttons.forEach(button => button.disabled = false);

    }

}

$("saveDrawing").addEventListener("click", () => {

    savePractice("", exportDrawing());

});

$("saveTyping").addEventListener("click", () => {

    const typed = $("typingInput").value.trim();

    if (!typed) {

        $("saveStatus").textContent =

            "Please type something first.";

        return;

    }

    const result = calculateTyping();

    savePractice(

        `Target: ${typingExercises[typingIndex]}\n` +

        `Typed: ${typed}\n` +

        `Accuracy: ${result.accuracy}%`

    );

});

$("saveMath").addEventListener("click", () => {

    if (!mathRecords.length) {

        $("saveStatus").textContent =

            "Complete a mathematics problem first.";

        return;

    }

    savePractice(mathRecords.join("\n"));

});


// ==========================================
// VIEW SAVED PRACTICE
// ==========================================

document.querySelectorAll(".open-history").forEach(button => {

    button.addEventListener("click", async () => {

        try {

            const response = await fetch(

                button.dataset.url,

                { credentials: "same-origin" }

            );

            const result = await response.json();

            if (!response.ok || !result.success) {

                throw new Error("Unable to open practice.");

            }

            $("historyTitle").textContent = result.title;

            $("historyContent").textContent = result.content;

            const image = $("historyImage");

            image.hidden = true;

            image.removeAttribute("src");

            if (

                result.drawing_data &&

                result.drawing_data.startsWith(

                    "data:image/png;base64,"

                )

            ) {

                image.src = result.drawing_data;

                image.hidden = false;

            }

            $("historyDialog").showModal();

        } catch (error) {

            $("saveStatus").textContent =

                "Unable to open the saved activity.";

        }

    });

});

$("closeHistory").addEventListener("click", () => {

    $("historyDialog").close();

});


// ==========================================
// CALM MODE
// ==========================================

function applyCalmMode() {

    const enabled =

        localStorage.getItem("mindverseSubjectCalm") === "true";

    document.body.classList.toggle("calm-mode", enabled);

    $("calmToggle").textContent =

        enabled ? "Calm Mode: On" : "Calm Mode: Off";

    $("calmToggle").setAttribute(

        "aria-pressed",

        String(enabled)

    );

}

$("calmToggle").addEventListener("click", () => {

    localStorage.setItem(

        "mindverseSubjectCalm",

        String(!document.body.classList.contains("calm-mode"))

    );

    applyCalmMode();

});

window.addEventListener("beforeunload", event => {

    if (dirty || saving) {

        event.preventDefault();

        event.returnValue = "";

    }

});

window.addEventListener("pagehide", () => {

    if ("speechSynthesis" in window) {

        speechSynthesis.cancel();

    }

});


// ==========================================
// INITIALIZE PRACTICE LAB
// ==========================================

applyCalmMode();

updateExercise();

console.log("MindVerse Practice Lab initialized.");