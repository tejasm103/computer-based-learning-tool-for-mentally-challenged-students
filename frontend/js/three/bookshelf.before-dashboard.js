
"use strict";

/* ==========================================
   MINDVERSE — REALISTIC 3D BOOKSHELF ENGINE
========================================== */

/* 01 — COLOUR PALETTE */

const palette = [
    "#E43D12",
    "#D6536D",
    "#EFB11D",
    "#FFA2B6"
];

/* ==========================================
   02 — COMPLETE LEARNING LIBRARY
========================================== */

const books = [
    {
        title: "Dashboard",
        icon: "🏠",
        description:
            "Your personal learning space.",
        url: "/dashboard/"
    },
   {
    title: "Class and Subjects",
    icon: "📚",
    description:
        "Explore 60 subjects across eight learning worlds.",
    url: "/subjects/"
    },
    {
        title: "Syllabus",
        icon: "📋",
        description:
            "Discover what you will learn.",
        url: null
    },
    {
        title: "Lessons",
        icon: "📖",
        description:
            "Explore lessons at your own pace.",
        url: null
    },
    {
        title: "Learning Videos",
        icon: "🎬",
        description:
            "Watch, listen and discover new things.",
        url: null
    },
    {
        title: "Study Notes",
        icon: "📝",
        description:
            "Read and revise your learning materials.",
        url: null
    },
    {
        title: "Educational Games",
        icon: "🧩",
        description:
            "Learn through fun and interactive games.",
        url: null
    },
    {
        title: "Assignments",
        icon: "✏️",
        description:
            "Complete your learning activities.",
        url: null
    },
    {
        title: "Quizzes",
        icon: "💡",
        description:
            "Practise and test your knowledge.",
        url: null
    },
    {
        title: "Results",
        icon: "🏆",
        description:
            "Discover your learning progress.",
        url: null
    },
    {
        title: "Practice Lab",
        icon: "🎨",
        description:
            "Practise real-world skills and activities.",
        url: null
    },
    {
        title: "Settings",
        icon: "⚙️",
        description:
            "Personalise your learning experience.",
        url: null
    }
];

/* ==========================================
   03 — DOM ELEMENTS
========================================== */

const shelf =
    document.getElementById("bookshelf");

const stage =
    document.getElementById("shelfStage");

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

/* ==========================================
   04 — APPLICATION STATE
========================================== */

let activeIndex = 0;

let wheelAccumulator = 0;
let lastWheelTime = 0;
let lastWheelEvent = 0;

let touchStartX = null;
let touchStartY = null;

let suppressClickUntil = 0;

const bookElements = [];
const contactShadows = [];
const navigationElements = [];

/* ==========================================
   05 — CREATE PHYSICAL 3D BOOKS
========================================== */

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

            <span class="book-face book-front">

                <span class="book-brand">
                    MINDVERSE
                </span>

                <span
                    class="book-icon"
                    aria-hidden="true"
                >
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

        element.addEventListener(
            "click",
            () => {

                if (
                    performance.now() <
                    suppressClickUntil
                ) {
                    return;
                }

                if (activeIndex === index) {

                    openActivity();

                } else {

                    selectBook(index);

                }
            }
        );

        shelf.appendChild(element);

        bookElements.push(element);

        /* Independent physical contact shadow */

        const shadow =
            document.createElement("span");

        shadow.className = "contact-shadow";

        shadow.setAttribute(
            "aria-hidden",
            "true"
        );

        stage.appendChild(shadow);

        contactShadows.push(shadow);

    });

}

/* ==========================================
   06 — CREATE NUMBERED NAVIGATION
========================================== */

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

        button.addEventListener(
            "click",
            () => {

                selectBook(index);

            }
        );

        navigation.appendChild(button);

        navigationElements.push(button);

    });

}

/* ==========================================
   07 — INFINITE CIRCULAR POSITION
========================================== */

function getOffset(index) {

    const total = books.length;

    return (

        (
            index -
            activeIndex +
            total +
            Math.floor(total / 2)
        ) % total

    ) - Math.floor(total / 2);

}

/* ==========================================
   08 — REALISTIC STRAIGHT 3D BOOK MOVEMENT
========================================== */

function renderBooks() {

    const width = stage.clientWidth;

    const mobile = width <= 600;

    const bookWidth =
        bookElements[0].offsetWidth;

    const depth = parseFloat(

        getComputedStyle(
            document.documentElement
        ).getPropertyValue("--book-depth")

    );

    const visibleBooks = mobile

        ? (width < 380 ? 1 : 2)

        : width < 900
            ? 3
            : 5;

    const firstGap =

        bookWidth / 2 +

        depth / 2 +

        10;

    const sideGap = Math.max(

        22,

        Math.min(

            62,

            (
                width / 2 -
                firstGap -
                depth / 2 -
                12
            ) /

            Math.max(
                1,
                visibleBooks - 1
            )

        )

    );

    bookElements.forEach(
        (element, index) => {

            const offset =
                getOffset(index);

            const distance =
                Math.abs(offset);

            const direction =
                Math.sign(offset);

            const visible =
                distance <= visibleBooks;

            /* Horizontal book position */

            const x = distance

                ? direction * (

                    firstGap +

                    (distance - 1) * sideGap

                )

                : 0;

            /* Progressive book height */

            const scale = distance

                ? Math.max(
                    .48,
                    .96 - distance * .085
                )

                : 1;

            /* Both sides show the book spine */

            const angle =
                distance ? 90 : 0;

            /*
               No vertical tilt.
               No sideways leaning.
               All books share a bottom origin.
            */

            element.style.transform = `

                translate3d(${x}px, 0px, 0px)

                rotateY(${angle}deg)

                scale(${scale})

            `;

            /* Independent contact shadow */

            const shadow =
                contactShadows[index];

            const shadowWidth =

                (
                    distance
                        ? depth
                        : bookWidth
                ) * scale + 8;

            shadow.style.width =
                `${shadowWidth}px`;

            shadow.style.transform = `

                translateX(-50%)

                translateX(${x}px)

            `;

            shadow.style.opacity =
                visible ? "1" : "0";

            /* Visibility */

            element.style.opacity =
                visible ? "1" : "0";

            element.style.pointerEvents =
                visible ? "auto" : "none";

            element.style.zIndex =
                String(100 - distance);

            /* Accessibility */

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

        }
    );

    updateInformation();

}

/* ==========================================
   09 — UPDATE SELECTED BOOK INFORMATION
========================================== */

function updateInformation() {

    const book = books[activeIndex];

    titleElement.textContent =
        book.title;

    descriptionElement.textContent =
        book.description;

    counterElement.textContent =

        `STUDY AREA ${activeIndex + 1} OF ${books.length}`;

    navigationElements.forEach(
        (button, index) => {

            const selected =
                index === activeIndex;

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

        }
    );

}

/* ==========================================
   10 — SELECT A BOOK
========================================== */

function selectBook(index) {

    activeIndex =

        (index + books.length) %

        books.length;

    message.textContent = "";

    renderBooks();

}

/* ==========================================
   11 — NEXT AND PREVIOUS
========================================== */

function nextBook() {

    selectBook(activeIndex + 1);

}

function previousBook() {

    selectBook(activeIndex - 1);

}

previousButton.addEventListener(

    "click",

    previousBook

);

nextButton.addEventListener(

    "click",

    nextBook

);

/* ==========================================
   12 — MOUSE WHEEL AND TRACKPAD
========================================== */

stage.addEventListener(

    "wheel",

    (event) => {

        if (event.ctrlKey) {

            return;

        }

        const now =
            performance.now();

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

            event.deltaMode === 1

                ? 16

                : event.deltaMode === 2

                    ? 300

                    : 1;

        wheelAccumulator +=

            delta * multiplier;

        if (

            Math.abs(wheelAccumulator) < 40

        ) {

            return;

        }

        if (wheelAccumulator > 0) {

            nextBook();

        } else {

            previousBook();

        }

        lastWheelTime = now;

        wheelAccumulator = 0;

    },

    { passive: false }

);

/* ==========================================
   13 — KEYBOARD NAVIGATION
========================================== */

document.addEventListener(

    "keydown",

    (event) => {

        if (

            event.target.matches(

                "input, textarea, select, [contenteditable]"

            )

        ) {

            return;

        }

        if (

            event.altKey ||

            event.ctrlKey ||

            event.metaKey

        ) {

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

    }

);

/* ==========================================
   14 — MOBILE SWIPE NAVIGATION
========================================== */

stage.addEventListener(

    "touchstart",

    (event) => {

        touchStartX =

            event.changedTouches[0].clientX;

        touchStartY =

            event.changedTouches[0].clientY;

    },

    { passive: true }

);

stage.addEventListener(

    "touchend",

    (event) => {

        if (touchStartX === null) {

            return;

        }

        const endX =

            event.changedTouches[0].clientX;

        const endY =

            event.changedTouches[0].clientY;

        const differenceX =

            touchStartX - endX;

        const differenceY =

            touchStartY - endY;

        if (

            Math.abs(differenceX) > 45 &&

            Math.abs(differenceX) >

            Math.abs(differenceY)

        ) {

            suppressClickUntil =

                performance.now() + 400;

            if (differenceX > 0) {

                nextBook();

            } else {

                previousBook();

            }

        }

        touchStartX = null;

        touchStartY = null;

    },

    { passive: true }

);

stage.addEventListener(

    "touchcancel",

    () => {

        touchStartX = null;

        touchStartY = null;

    }

);

/* ==========================================
   15 — OPEN LEARNING ACTIVITY
========================================== */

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

/* ==========================================
   16 — REDUCED MOTION MODE
========================================== */

const systemMotion = window.matchMedia(

    "(prefers-reduced-motion: reduce)"

);

let savedMotion = false;

try {

    savedMotion =

        localStorage.getItem(

            "mindverse-reduced-motion"

        ) === "true";

} catch (error) {

    savedMotion = false;

}

let reducedMotion = savedMotion;

function applyMotionPreference() {

    const effectiveMotion =

        reducedMotion ||

        systemMotion.matches;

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

    motionToggle.disabled =

        systemMotion.matches;

}

motionToggle.addEventListener(

    "click",

    () => {

        reducedMotion = !reducedMotion;

        try {

            localStorage.setItem(

                "mindverse-reduced-motion",

                String(reducedMotion)

            );

        } catch (error) {

            // Continue without saved preferences.

        }

        applyMotionPreference();

    }

);

systemMotion.addEventListener(

    "change",

    applyMotionPreference

);

/* ==========================================
   17 — RESPONSIVE RESIZING
========================================== */

window.addEventListener(

    "resize",

    renderBooks

);

/* ==========================================
   18 — INITIALISE BOOKSHELF
========================================== */

createBooks();

createNavigation();

applyMotionPreference();

renderBooks();

console.log(

    "MindVerse 3D Bookshelf initialized:",

    books.length,

    "books"

);

/* ==========================================
   END OF MINDVERSE BOOKSHELF ENGINE
========================================== */
