
"use strict";

document.addEventListener("DOMContentLoaded", () => {

    const get = id => document.getElementById(id);

    // ======================================
    // SIDEBAR
    // ======================================

    const sidebar = get("sidebar");
    const menuToggle = get("menuToggle");

    menuToggle?.addEventListener("click", () => {

        const collapsed = document.body.classList.toggle(
            "sidebar-collapsed"
        );

        menuToggle.setAttribute(
            "aria-expanded",
            String(!collapsed)
        );

    });


    // ======================================
    // LOCAL PREFERENCES
    // ======================================

    function readPreference(key) {

        try {
            return localStorage.getItem(key);
        } catch {
            return null;
        }

    }

    function savePreference(key, value) {

        try {
            localStorage.setItem(key, value);
        } catch {
            // Continue without persistent preferences.
        }

    }


    // ======================================
    // CALM MODE
    // ======================================

    const calmToggle = get("calmToggle");
    const sidebarCalm = get("sidebarCalm");

    function setCalm(enabled) {

        document.body.classList.toggle(
            "calm-mode",
            enabled
        );

        [calmToggle, sidebarCalm].forEach(button => {

            if (!button) return;

            button.textContent = enabled
                ? "🌿 Calm Mode: On"
                : "🌿 Calm Mode: Off";

            button.setAttribute(
                "aria-pressed",
                String(enabled)
            );

        });

        savePreference(
            "mindverseSubjectCalm",
            String(enabled)
        );

    }

    setCalm(
        readPreference("mindverseSubjectCalm") === "true"
    );

    function toggleCalm() {

        setCalm(
            !document.body.classList.contains("calm-mode")
        );

    }

    calmToggle?.addEventListener("click", toggleCalm);

    sidebarCalm?.addEventListener("click", toggleCalm);


    // ======================================
    // CHAPTER SEARCH AND LEVEL FILTER
    // ======================================

    const search = get("chapterSearch");
    const levelFilter = get("levelFilter");
    const chapterCount = get("chapterCount");
    const emptyState = get("emptyState");

    const cards = Array.from(
        document.querySelectorAll(".chapter-card")
    );

    function filterChapters() {

        const query = (
            search?.value || ""
        ).trim().toLowerCase();

        const selectedLevel =
            levelFilter?.value || "all";

        let visibleCount = 0;

        cards.forEach(card => {

            const title =
                card.dataset.title || "";

            const level =
                card.dataset.level || "";

            const matchesSearch =
                title.includes(query);

            const matchesLevel =
                selectedLevel === "all" ||
                selectedLevel === level;

            const visible =
                matchesSearch && matchesLevel;

            card.hidden = !visible;

            if (visible) {
                visibleCount++;
            }

        });

        if (chapterCount) {

            chapterCount.textContent =
                `${visibleCount} chapters available`;

        }

        if (emptyState) {

            emptyState.hidden =
                visibleCount !== 0 ||
                cards.length === 0;

        }

    }

    search?.addEventListener(
        "input",
        filterChapters
    );

    levelFilter?.addEventListener(
        "change",
        filterChapters
    );

    filterChapters();


    // ======================================
    // VOICE ASSISTANCE
    // ======================================

    const listenButton = get("listenButton");
    const voiceStatus = get("voiceStatus");

    let speaking = false;

    if (
        listenButton &&
        "speechSynthesis" in window &&
        "SpeechSynthesisUtterance" in window
    ) {

        const speech = window.speechSynthesis;

        function resetVoice(message) {

            speaking = false;

            listenButton.textContent = "🔊 Listen";

            if (voiceStatus) {
                voiceStatus.textContent = message;
            }

        }

        listenButton.addEventListener("click", () => {

            if (speaking) {

                speech.cancel();

                resetVoice("Voice stopped.");

                return;

            }

            speech.cancel();

            const heading =
                document.querySelector(".hero h1")
                    ?.innerText || "";

            const description =
                get("subjectDescription")
                    ?.innerText || "";

            const text =
                `${heading}. ${description}. ` +
                "Choose a chapter to start learning.";

            const utterance =
                new SpeechSynthesisUtterance(text);

            utterance.lang = "en-IN";
            utterance.rate = 0.8;
            utterance.pitch = 1;

            speaking = true;

            listenButton.textContent = "⏹ Stop Voice";

            utterance.onstart = () => {

                if (voiceStatus) {

                    voiceStatus.textContent =
                        "Reading subject information...";

                }

            };

            utterance.onend = () => {

                resetVoice("Reading completed.");

            };

            utterance.onerror = event => {

                if (
                    event.error !== "canceled" &&
                    event.error !== "interrupted"
                ) {

                    resetVoice(
                        "Voice is currently unavailable."
                    );

                }

            };

            speech.speak(utterance);

        });

        window.addEventListener("pagehide", () => {

            speech.cancel();

        });

    } else if (listenButton) {

        listenButton.disabled = true;

        if (voiceStatus) {

            voiceStatus.textContent =
                "Voice is not supported by this browser.";

        }

    }


    // ======================================
    // SIDEBAR ACTIVE NAVIGATION
    // ======================================

    const navigationLinks =
        document.querySelectorAll(
            '.sidebar nav a[href^="#"]'
        );

    navigationLinks.forEach(link => {

        link.addEventListener("click", () => {

            navigationLinks.forEach(item => {

                item.classList.remove("active");

            });

            link.classList.add("active");

        });

    });

});
