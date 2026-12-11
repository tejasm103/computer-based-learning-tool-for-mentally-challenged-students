
"use strict";

/* =========================================
   MINDVERSE 3D BOOKSHELF ENGINE
========================================= */

/* 01 — COLOUR PALETTE */

const palette = [
    "#E43D12",
    "#D6536D",
    "#EFB11D",
    "#FFA2B6"
];

/* 02 — LEARNING BOOKS */

const books = [
    {
        title: "Dashboard",
        icon: "🏠",
        description: "Your personal learning space.",
        url: "/dashboard/"
    },
    {
        title: "Class and Subjects",
        icon: "📚",
        description: "Choose your class and favourite subject.",
        url: null
    },
    {
        title: "Syllabus",
        icon: "📋",
        description: "Discover what you will learn.",
        url: null
    },
    {
        title: "Lessons",
        icon: "📖",
        description: "Explore lessons at your own pace.",
        url: null
    },
    {
        title: "Learning Videos",
        icon: "🎬",
        description: "Watch, listen and discover new things.",
        url: null
    },
    {
        title: "Study Notes",
        icon: "📝",
        description: "Read and revise your learning materials.",
        url: null
    },
    {
        title: "Educational Games",
        icon: "🧩",
        description: "Learn through fun and interactive games.",
        url: null
    },
    {
        title: "Assignments",
        icon: "✏️",
        description: "Complete your learning activities.",
        url: null
    },
    {
        title: "Quizzes",
        icon: "💡",
        description: "Practise and test your knowledge.",
        url: null
    },
    {
        title: "Results",
        icon: "🏆",
        description: "Discover your learning progress.",
        url: null
    },
    {
        title: "Practice Lab",
        icon: "🎨",
        description: "Practise real-world skills and activities.",
        url: null
    },
    {
        title: "Settings",
        icon: "⚙️",
        description: "Personalise your learning experience.",
        url: null
    }
];

/* 03 — DOM ELEMENTS */

const shelf = document.getElementById("bookshelf");
const stage = document.getElementById("shelfStage");

const navigation =
    document.getElementById("bookNavigation");

const titleElement =
    document.getElementById("bookTitle");

const descriptionElement =
    document.getElementById("description");

const counterElement =
    document.getElementById("counter");

const message =
    document.getElementById("message");

const previousButton =
    document.getElementById("prev");

const nextButton =
    document.getElementById("next");

const openButton =
    document.getElementById("openBook");

const motionToggle =
    document.getElementById("motionToggle");

/* 04 — APPLICATION STATE */

let activeIndex = 0;

let wheelAccumulator = 0;
let lastWheelTime = 0;
let lastWheelEvent = 0;

let touchStartX = null;
let touchStartY = null;
let suppressClickUntil = 0;

const bookElements = [];
const navigationElements = [];

/* 05 — CREATE THE PHYSICAL BOOKS */

function createBooks() {

    books.forEach((book, index) => {

        const element =
            document.createElement("button");

        element.type = "button";
        element.className = "book";

        element.style.setProperty(
            "--book-color",
            palette[index % palette.length]
        );

        element.setAttribute(
            "aria-label",
            book.title
        );

        element.innerHTML = `
            <span class="book-shadow"
                  aria-hidden="true">
            </span>

            <span class="book-face book-front">

                <span class="book-brand">
                    MINDVERSE
                </span>

                <span class="book-icon"
                      aria-hidden="true">
                    ${book.icon}
                </span>

                <strong class="book-title">
                    ${book.title}
                </strong>

                <span class="book-edition">
                    LEARNING LIBRARY
                </span>

            </span>

            <span class="book-face book-back">
            </span>

            <span class="book-face book-spine">
                <span class="spine-title">
                    ${book.title}
                </span>
            </span>

            <span class="book-face book-pages">
            </span>

            <span class="book-face book-top">
            </span>

            <span class="book-face book-bottom">
            </span>
        `;

        element.addEventListener("click", () => {

            if (performance.now() < suppressClickUntil) {
                return;
            }

            if (activeIndex === index) {
                openActivity();
            } else {
                selectBook(index);
            }

        });

        shelf.appendChild(element);
        bookElements.push(element);

    });

}

/* 06 — CREATE BOTTOM NAVIGATION */

function createNavigation() {

    books.forEach((book, index) => {

        const button =
            document.createElement("button");

        button.type = "button";
        button.className = "nav-item";

        button.textContent = index + 1;
        button.title = book.title;

        button.setAttribute(
            "aria-label",
            `Select ${book.title}`
        );

        button.addEventListener("click", () => {
            selectBook(index);
        });

        navigation.appendChild(button);
        navigationElements.push(button);

    });

}

/* 07 — CIRCULAR BOOK POSITION */

function getOffset(index) {

    const total = books.length;

    return (
        (index - activeIndex + total +
        Math.floor(total / 2)) % total
    ) - Math.floor(total / 2);

}

/* 08 — PREMIUM 3D ANIMATION */

function renderBooks() {

    const mobile = window.innerWidth <= 600;

    const visibleBooks = mobile ? 3 : 5;

    const firstGap = mobile ? 103 : 160;
    const sideGap = mobile ? 34 : 62;

    bookElements.forEach((element, index) => {

        const offset = getOffset(index);

        const distance = Math.abs(offset);

        const direction = Math.sign(offset);

        let x = 0;
        let y = 0;
        let z = 0;
        let rotateY = 90;
        let rotateX = 0;
        let rotateZ = 0;
        let scale = 1;

        if (offset === 0) {

            x = 0;
            y = -7;
            z = 65;

            rotateY = -9;
            rotateX = 4;
            rotateZ = 0;

            scale = 1;

        } else {

            x = direction * (
                firstGap +
                (distance - 1) * sideGap
            );

            y = distance * 5;

            z = -distance * 45;

            rotateY = direction * 79;

            rotateX = 0;

            rotateZ = direction *
                Math.min(distance * 1.5, 5);

            scale = Math.max(
                0.52,
                0.96 - distance * 0.085
            );

        }

        const visible =
            distance <= visibleBooks;

        element.style.transform = `
            translate3d(${x}px, ${y}px, ${z}px)
            rotateY(${rotateY}deg)
            rotateX(${rotateX}deg)
            rotateZ(${rotateZ}deg)
            scale(${scale})
        `;

        element.style.opacity =
            visible ? "1" : "0";

        element.style.pointerEvents =
            visible ? "auto" : "none";

        element.style.zIndex =
            String(100 - distance);

        element.setAttribute(
            "aria-hidden",
            String(!visible)
        );

        element.setAttribute(
            "aria-pressed",
            String(index === activeIndex)
        );

        element.tabIndex =
            visible ? 0 : -1;

    });

    updateInformation();

}

/* 09 — UPDATE ACTIVE BOOK DETAILS */

function updateInformation() {

    const book = books[activeIndex];

    titleElement.textContent = book.title;

    descriptionElement.textContent =
        book.description;

    counterElement.textContent =
        `STUDY AREA ${activeIndex + 1} OF ${books.length}`;

    navigationElements.forEach((button, index) => {

        const selected = index === activeIndex;

        button.classList.toggle(
            "active",
            selected
        );

        if (selected) {
            button.setAttribute(
                "aria-current",
                "true"
            );
        } else {
            button.removeAttribute(
                "aria-current"
            );
        }

    });

}

/* 10 — SELECT A BOOK */

function selectBook(index) {

    activeIndex =
        (index + books.length) % books.length;

    message.textContent = "";

    renderBooks();

}

function nextBook() {
    selectBook(activeIndex + 1);
}

function previousBook() {
    selectBook(activeIndex - 1);
}

/* 11 — ARROW BUTTONS */

previousButton.addEventListener(
    "click",
    previousBook
);

nextButton.addEventListener(
    "click",
    nextBook
);

/* 12 — MOUSE WHEEL AND TRACKPAD */

stage.addEventListener("wheel", (event) => {

    if (event.ctrlKey) {
        return;
    }

    const now = performance.now();

    const delta =
        Math.abs(event.deltaX) >
        Math.abs(event.deltaY)
            ? event.deltaX
            : event.deltaY;

    if (delta === 0) {
        return;
    }

    event.preventDefault();

    if (now - lastWheelEvent > 180) {
        wheelAccumulator = 0;
    }

    lastWheelEvent = now;

    if (now - lastWheelTime < 650) {
        wheelAccumulator = 0;
        return;
    }

    const multiplier =
        event.deltaMode === 1 ? 16 :
        event.deltaMode === 2 ? 300 : 1;

    wheelAccumulator += delta * multiplier;

    if (Math.abs(wheelAccumulator) < 40) {
        return;
    }

    if (wheelAccumulator > 0) {
        nextBook();
    } else {
        previousBook();
    }

    lastWheelTime = now;
    wheelAccumulator = 0;

}, { passive: false });

/* 13 — KEYBOARD NAVIGATION */

document.addEventListener("keydown", (event) => {

    if (
        event.target.matches(
            "input, textarea, select, [contenteditable]"
        )
    ) {
        return;
    }

    if (event.altKey || event.ctrlKey || event.metaKey) {
        return;
    }

    if (event.key === "ArrowRight") {

        event.preventDefault();
        nextBook();

    }

    if (event.key === "ArrowLeft") {

        event.preventDefault();
        previousBook();

    }

});

/* 14 — MOBILE SWIPE */

stage.addEventListener("touchstart", (event) => {

    touchStartX = event.changedTouches[0].clientX;
    touchStartY = event.changedTouches[0].clientY;

}, { passive: true });

stage.addEventListener("touchend", (event) => {

    if (touchStartX === null) {
        return;
    }

    const endX = event.changedTouches[0].clientX;
    const endY = event.changedTouches[0].clientY;

    const differenceX = touchStartX - endX;
    const differenceY = touchStartY - endY;

    if (
        Math.abs(differenceX) > 45 &&
        Math.abs(differenceX) > Math.abs(differenceY)
    ) {

        suppressClickUntil = performance.now() + 400;

        if (differenceX > 0) {
            nextBook();
        } else {
            previousBook();
        }

    }

    touchStartX = null;
    touchStartY = null;

}, { passive: true });

stage.addEventListener("touchcancel", () => {
    touchStartX = null;
    touchStartY = null;
});

/* 15 — OPEN LEARNING ACTIVITY */

function openActivity() {

    const book = books[activeIndex];

    if (book.url) {

        window.location.assign(book.url);

    } else {

        message.textContent =
            `${book.title} will be available once its learning page is connected.`;

    }

}

openButton.addEventListener(
    "click",
    openActivity
);

/* 16 — REDUCED MOTION MODE */

const systemMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
);

let savedMotion = false;

try {
    savedMotion =
        localStorage.getItem("mindverse-reduced-motion")
        === "true";
} catch (error) {
    savedMotion = false;
}

let reducedMotion =
    savedMotion || systemMotion.matches;

function applyMotionPreference() {

    const effectiveMotion =
        reducedMotion || systemMotion.matches;

    document.body.classList.toggle(
        "reduce-motion",
        effectiveMotion
    );

    motionToggle.setAttribute(
        "aria-pressed",
        String(effectiveMotion)
    );

    motionToggle.textContent =
        effectiveMotion
            ? "Reduced motion: On"
            : "Reduce motion";

    motionToggle.disabled = systemMotion.matches;

}

motionToggle.addEventListener("click", () => {

    reducedMotion = !reducedMotion;

    try {

        localStorage.setItem(
            "mindverse-reduced-motion",
            String(reducedMotion)
        );

    } catch (error) {
        // Continue without persistent preferences.
    }

    applyMotionPreference();

});

systemMotion.addEventListener(
    "change",
    applyMotionPreference
);

/* 17 — RESPONSIVE RESIZING */

window.addEventListener("resize", renderBooks);

/* 18 — INITIALISE BOOKSHELF */

createBooks();
createNavigation();
applyMotionPreference();
renderBooks();

console.log(
    "MindVerse 3D Bookshelf initialized:",
    books.length,
    "books"
);
