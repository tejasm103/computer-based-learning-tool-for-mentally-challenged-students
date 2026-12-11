
"use strict";

const search = document.getElementById("subjectSearch");

const cards = [
    ...document.querySelectorAll(".subject-card")
];

const categoryButtons = [
    ...document.querySelectorAll(".category-button")
];

const resultCount =
    document.getElementById("resultCount");

const emptyState =
    document.getElementById("emptyState");

const menuToggle =
    document.getElementById("menuToggle");

const calmToggle =
    document.getElementById("calmToggle");

const sidebarCalm =
    document.getElementById("sidebarCalm");

const levelSelect =
    document.getElementById("levelSelect");

const classSelect =
    document.getElementById("classSelect");

const dialog =
    document.getElementById("subjectDialog");

let activeCategory = "all";


/* REAL-TIME SUBJECT SEARCH */

function filterSubjects() {

    const query = search.value
        .trim()
        .toLowerCase();

    let visibleCount = 0;

    cards.forEach(card => {

        const matchesSearch =
            card.dataset.name.includes(query);

        const matchesCategory =
            activeCategory === "all" ||
            card.dataset.category === activeCategory;

        const visible =
            matchesSearch && matchesCategory;

        card.hidden = !visible;

        if (visible) {
            visibleCount++;
        }

    });

    resultCount.textContent =
        `${visibleCount} subjects available`;

    emptyState.hidden = visibleCount !== 0;
}

search.addEventListener(
    "input",
    filterSubjects
);


/* CATEGORY FILTERING */

function selectCategory(category) {

    activeCategory = category;

    categoryButtons.forEach(button => {

        const selected =
            button.dataset.category === category;

        button.classList.toggle(
            "active",
            selected
        );

        button.setAttribute(
            "aria-pressed",
            String(selected)
        );

    });

    filterSubjects();
}

categoryButtons.forEach(button => {

    button.addEventListener("click", () => {

        selectCategory(
            button.dataset.category
        );

    });

});


/* FLOATING CARD NAVIGATION */

document.querySelectorAll(
    "[data-featured]"
).forEach(button => {

    button.addEventListener("click", () => {

        search.value = "";

        selectCategory("all");

        const target = document.getElementById(
            `subject-${button.dataset.featured}`
        );

        if (!target) return;

        cards.forEach(card => {
            card.classList.remove("highlight");
        });

        target.classList.add("highlight");

        target.scrollIntoView({
            block: "center",
            behavior: effectiveCalm()
                ? "instant"
                : "smooth"
        });

        target.querySelector(
            ".explore-button"
        )?.focus({
            preventScroll: true
        });

    });

});


/* IMAGE FALLBACK */

document.querySelectorAll(
    "[data-subject-image]"
).forEach(image => {

    function hideMissingImage() {
        image.hidden = true;
    }

    image.addEventListener(
        "error",
        hideMissingImage
    );

    if (
        image.complete &&
        image.naturalWidth === 0
    ) {
        hideMissingImage();
    }

});


/* RESPONSIVE SIDEBAR */

const mobile = window.matchMedia(
    "(max-width: 1000px)"
);

function updateSidebar() {

    const open = mobile.matches

        ? document.body.classList.contains(
            "sidebar-open"
        )

        : !document.body.classList.contains(
            "sidebar-closed"
        );

    menuToggle.setAttribute(
        "aria-expanded",
        String(open)
    );

    document.getElementById(
        "sidebar"
    ).inert = !open;
}

menuToggle.addEventListener("click", () => {

    if (mobile.matches) {

        document.body.classList.toggle(
            "sidebar-open"
        );

    } else {

        document.body.classList.toggle(
            "sidebar-closed"
        );

    }

    updateSidebar();
});

mobile.addEventListener(
    "change",
    updateSidebar
);

document.addEventListener("keydown", event => {

    if (
        event.key === "Escape" &&
        mobile.matches
    ) {

        document.body.classList.remove(
            "sidebar-open"
        );

        updateSidebar();
    }

});


/* CALM MODE */

const systemMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
);

let calmMode = false;

try {

    calmMode =
        localStorage.getItem(
            "mindverse-reduced-motion"
        ) === "true";

} catch (error) {
    calmMode = false;
}

function effectiveCalm() {
    return calmMode || systemMotion.matches;
}

function applyCalmMode() {

    const enabled = effectiveCalm();

    document.body.classList.toggle(
        "calm-mode",
        enabled
    );

    calmToggle.textContent = enabled
        ? "Calm Mode: On"
        : "Calm Mode";

    calmToggle.setAttribute(
        "aria-pressed",
        String(enabled)
    );

    sidebarCalm.setAttribute(
        "aria-pressed",
        String(enabled)
    );

    calmToggle.disabled = systemMotion.matches;
    sidebarCalm.disabled = systemMotion.matches;
}

function toggleCalmMode() {

    calmMode = !calmMode;

    try {

        localStorage.setItem(
            "mindverse-reduced-motion",
            String(calmMode)
        );

    } catch (error) {
        // Continue without saving preferences.
    }

    applyCalmMode();
}

calmToggle.addEventListener(
    "click",
    toggleCalmMode
);

sidebarCalm.addEventListener(
    "click",
    toggleCalmMode
);

systemMotion.addEventListener(
    "change",
    applyCalmMode
);


/* SCROLL REVEAL ANIMATION */

if ("IntersectionObserver" in window) {

    const observer = new IntersectionObserver(

        entries => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    if (!effectiveCalm()) {

                        entry.target.classList.add(
                            "revealed"
                        );

                    }

                    observer.unobserve(
                        entry.target
                    );

                }

            });

        },

        {
            threshold: 0.12
        }

    );

    cards.forEach(card => {
        observer.observe(card);
    });
}


/* SUBJECT PREVIEW */

document.querySelectorAll(
    "[data-open-subject]"
).forEach(button => {

    button.addEventListener("click", () => {

        document.getElementById(
            "dialogTitle"
        ).textContent =
            button.dataset.openSubject;

        const selectedClass =
            classSelect.selectedOptions[0]
                ?.textContent.trim();

        document.getElementById(
            "dialogLevel"
        ).textContent =
            `${selectedClass} · ${levelSelect.value}`;

        dialog.showModal();

    });

});

document.getElementById(
    "closeDialog"
).addEventListener("click", () => {

    dialog.close();

});


/* INITIALISE APPLICATION */

applyCalmMode();

updateSidebar();

filterSubjects();

console.log(
    "MindVerse Learning Universe ready:",
    cards.length,
    "subjects"
);
