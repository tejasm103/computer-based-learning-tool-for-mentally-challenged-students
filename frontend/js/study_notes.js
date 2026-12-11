
"use strict";

const search = document.getElementById(
    "noteSearch"
);

const category = document.getElementById(
    "categoryFilter"
);

const cards = document.querySelectorAll(
    ".note-card"
);

const status = document.getElementById(
    "searchStatus"
);

function filterNotes() {

    const query = search.value
        .trim()
        .toLowerCase();

    const selected = category.value;

    let visible = 0;

    cards.forEach(card => {

        const matchesSearch =
            card.dataset.name.includes(query);

        const matchesCategory =
            !selected ||
            card.dataset.category === selected;

        card.hidden = !(
            matchesSearch &&
            matchesCategory
        );

        if (!card.hidden) visible++;
    });

    status.textContent =
        `${visible} study notes found`;
}

search.addEventListener(
    "input",
    filterNotes
);

category.addEventListener(
    "change",
    filterNotes
);

document.querySelectorAll(".note-art img")

    .forEach(image => {

        function showFallback() {

            image.hidden = true;

            const fallback =
                image.parentElement.querySelector(
                    ".fallback"
                );

            if (fallback) {

                fallback.hidden = false;
            }
        }

        image.addEventListener(
            "error",
            showFallback
        );

        if (
            image.complete &&
            image.naturalWidth === 0
        ) {

            showFallback();
        }
    });

const calmButton = document.getElementById(
    "calmToggle"
);

let calm = false;

try {

    calm = localStorage.getItem(
        "mindverseSubjectCalm"
    ) === "true";

} catch (error) {

    console.warn(
        "Preferences unavailable."
    );
}

function applyCalm() {

    document.body.classList.toggle(
        "calm",
        calm
    );

    calmButton.setAttribute(
        "aria-pressed",
        String(calm)
    );

    calmButton.textContent = calm

        ? "Calm Mode On"

        : "Calm Mode";
}

applyCalm();

calmButton.addEventListener("click", () => {

    calm = !calm;

    try {

        localStorage.setItem(

            "mindverseSubjectCalm",

            String(calm)

        );

    } catch (error) {

        console.warn(
            "Preference not saved."
        );
    }

    applyCalm();
});
