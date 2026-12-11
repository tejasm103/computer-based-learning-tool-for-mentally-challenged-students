
"use strict";

const search = document.getElementById(
    "assignmentSearch"
);

const filter = document.getElementById(
    "statusFilter"
);

const cards = document.querySelectorAll(
    ".assignment-card"
);

function filterAssignments() {

    if (!search || !filter) return;

    const query = search.value
        .trim()
        .toLowerCase();

    const selected = filter.value;

    let visible = 0;

    cards.forEach(card => {

        const matchesSearch =
            card.dataset.name.includes(query);

        const matchesStatus =
            !selected ||
            card.dataset.status === selected;

        card.hidden = !(
            matchesSearch &&
            matchesStatus
        );

        if (!card.hidden) visible++;
    });

    document.getElementById(
        "searchStatus"
    ).textContent =
        `${visible} assignments found`;
}

search?.addEventListener(
    "input",
    filterAssignments
);

filter?.addEventListener(
    "change",
    filterAssignments
);


// VOICE ASSISTANCE

document.querySelectorAll("[data-speak]")

    .forEach(button => {

        button.addEventListener("click", () => {

            if (!("speechSynthesis" in window)) {

                button.textContent =
                    "Voice unavailable";

                return;
            }

            speechSynthesis.cancel();

            const voice =
                new SpeechSynthesisUtterance(
                    button.dataset.speak
                );

            voice.lang = "en-IN";
            voice.rate = 0.8;

            speechSynthesis.speak(voice);
        });
    });


// CALM MODE

const calmButton = document.getElementById(
    "calmToggle"
);

let calm = false;

try {

    calm = localStorage.getItem(
        "mindverseSubjectCalm"
    ) === "true";

} catch (error) {

    console.warn("Preferences unavailable.");
}

function applyCalm() {

    document.body.classList.toggle(
        "calm",
        calm
    );

    if (!calmButton) return;

    calmButton.setAttribute(
        "aria-pressed",
        String(calm)
    );

    calmButton.textContent = calm

        ? "Calm Mode On"

        : "Calm Mode";
}

applyCalm();

calmButton?.addEventListener("click", () => {

    calm = !calm;

    try {

        localStorage.setItem(
            "mindverseSubjectCalm",
            String(calm)
        );

    } catch (error) {

        console.warn("Preference not saved.");
    }

    applyCalm();
});
