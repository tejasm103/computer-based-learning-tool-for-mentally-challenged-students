"use strict";

const $ = id => document.getElementById(id);

// ==========================================
// CALM MODE
// ==========================================

const calmToggle = $("calmToggle");

function applyCalmMode() {

    const enabled =
        localStorage.getItem(
            "mindverseSubjectCalm"
        ) === "true";

    document.body.classList.toggle(
        "calm-mode",
        enabled
    );

    if (calmToggle) {

        calmToggle.textContent =
            enabled
                ? "Calm Mode: On"
                : "Calm Mode: Off";

        calmToggle.setAttribute(
            "aria-pressed",
            String(enabled)
        );

    }

}

applyCalmMode();

calmToggle?.addEventListener("click", () => {

    const enabled =
        !document.body.classList.contains(
            "calm-mode"
        );

    localStorage.setItem(
        "mindverseSubjectCalm",
        String(enabled)
    );

    applyCalmMode();

});


// ==========================================
// SUBJECT SEARCH
// ==========================================

const subjectSearch = $("subjectSearch");

subjectSearch?.addEventListener("input", () => {

    const query =
        subjectSearch.value.trim().toLowerCase();

    let visible = 0;

    document.querySelectorAll(
        ".subject-card"
    ).forEach(card => {

        const name =
            card.dataset.name || "";

        const match =
            name.includes(query);

        card.hidden = !match;

        if (match) visible++;

    });

    if ($("searchStatus")) {

        $("searchStatus").textContent =
            `${visible} subjects found`;

    }

});


// ==========================================
// VOICE PROGRESS SUMMARY
// ==========================================

function getValue(id) {

    return $(id)?.textContent.trim() || "0";

}

function speak(text) {

    if (!("speechSynthesis" in window)) {

        alert(
            "Voice assistance is unavailable in this browser."
        );

        return;

    }

    speechSynthesis.cancel();

    const message =
        new SpeechSynthesisUtterance(text);

    message.lang = "en-IN";
    message.rate = 0.8;
    message.pitch = 1;
    message.volume = 1;

    speechSynthesis.speak(message);

}

$("listenSummary")?.addEventListener("click", () => {

    const xp = getValue("totalXP");

    const stars = getValue("totalStars");

    const games = getValue("completedGames");

    const lessons = getValue("completedLessons");

    const quizzes = getValue("completedQuizzes");

    const message = `
        Welcome to your learning results.

        You have earned ${xp} experience points.

        You have collected ${stars} stars.

        You have completed ${games} game sessions.

        You have completed ${lessons} lessons.

        You have completed ${quizzes} quizzes.

        Keep learning at your own pace.
    `;

    speak(message);

});


// ==========================================
// PRINT OR SAVE AS PDF
// ==========================================

$("printResults")?.addEventListener("click", () => {

    window.print();

});


// ==========================================
// STOP VOICE WHEN LEAVING
// ==========================================

window.addEventListener("pagehide", () => {

    if ("speechSynthesis" in window) {

        speechSynthesis.cancel();

    }

});

console.log(
    "MindVerse Results Dashboard initialized."
);