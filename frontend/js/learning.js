
"use strict";

document.addEventListener("DOMContentLoaded", () => {

    const get = id => document.getElementById(id);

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
            // Preferences remain available for this page.
        }
    }

    // CALM MODE

    const calmToggle = get("calmToggle");

    function setCalm(enabled) {

        document.body.classList.toggle(
            "calm-mode",
            enabled
        );

        if (calmToggle) {

            calmToggle.textContent = enabled
                ? "🌿 Calm Mode: On"
                : "🌿 Calm Mode: Off";

            calmToggle.setAttribute(
                "aria-pressed",
                String(enabled)
            );
        }

        savePreference(
            "mindverseSubjectCalm",
            String(enabled)
        );
    }

    setCalm(
        readPreference("mindverseSubjectCalm") === "true"
    );

    calmToggle?.addEventListener("click", () => {

        setCalm(
            !document.body.classList.contains("calm-mode")
        );

    });

    // LARGE TEXT

    const fontToggle = get("fontToggle");

    function setFont(enabled) {

        document.documentElement.classList.toggle(
            "large-text",
            enabled
        );

        if (fontToggle) {

            fontToggle.textContent = enabled
                ? "Aa Normal Text"
                : "Aa Large Text";

            fontToggle.setAttribute(
                "aria-pressed",
                String(enabled)
            );

        }

        savePreference(
            "mindverseLargeText",
            String(enabled)
        );
    }

    setFont(
        readPreference("mindverseLargeText") === "true"
    );

    fontToggle?.addEventListener("click", () => {

        setFont(
            !document.documentElement.classList.contains(
                "large-text"
            )
        );

    });

    // LESSON SEARCH

    const search = get("lessonSearch");

    const cards = Array.from(
        document.querySelectorAll(".lesson-card")
    );

    search?.addEventListener("input", () => {

        const query = search.value.trim().toLowerCase();

        let count = 0;

        cards.forEach(card => {

            const matches =
                card.dataset.title.includes(query);

            card.hidden = !matches;

            if (matches) count++;

        });

        get("searchStatus").textContent =
            `${count} lessons found`;

    });

    // VOICE ASSISTANCE

    const listen = get("listenButton");
    const stop = get("stopVoice");
    const voiceStatus = get("voiceStatus");

    if (
        listen &&
        "speechSynthesis" in window &&
        "SpeechSynthesisUtterance" in window
    ) {

        const speech = window.speechSynthesis;

        listen.addEventListener("click", () => {

            speech.cancel();

            const text = Array.from(
                document.querySelectorAll(".readable")
            ).map(element => element.innerText).join(". ");

            if (!text.trim()) {
                voiceStatus.textContent =
                    "No lesson text is available.";
                return;
            }

            const utterance =
                new SpeechSynthesisUtterance(text);

            utterance.lang = "en-IN";
            utterance.rate = 0.8;
            utterance.pitch = 1;

            utterance.onstart = () => {
                voiceStatus.textContent =
                    "Reading your lesson...";
            };

            utterance.onend = () => {
                voiceStatus.textContent =
                    "Reading completed.";
            };

            utterance.onerror = event => {

                if (
                    event.error !== "canceled" &&
                    event.error !== "interrupted"
                ) {
                    voiceStatus.textContent =
                        "Voice is currently unavailable.";
                }
            };

            speech.speak(utterance);

        });

        stop?.addEventListener("click", () => {

            speech.cancel();

            voiceStatus.textContent = "Voice stopped.";

        });

        window.addEventListener("pagehide", () => {
            speech.cancel();
        });

    } else if (listen) {

        listen.disabled = true;

        if (stop) stop.disabled = true;

        voiceStatus.textContent =
            "Voice is not supported by this browser.";

    }

    // DATABASE LESSON COMPLETION

    const form = get("completeForm");

    form?.addEventListener("submit", async event => {

        event.preventDefault();

        const button = get("completeButton");
        const status = get("completionStatus");

        button.disabled = true;
        status.textContent = "Saving your progress...";

        try {

            const response = await fetch(form.action, {

                method: "POST",

                body: new FormData(form),

                credentials: "same-origin",

                headers: {
                    "Accept": "application/json"
                }

            });

            if (!response.ok) {
                throw new Error("Unable to save progress");
            }

            const data = await response.json();

            if (!data.success) {
                throw new Error("Progress was not saved");
            }

            button.textContent = "✓ Lesson Completed";

            status.textContent =
                "Your learning progress has been saved.";

        } catch (error) {

            button.disabled = false;

            status.textContent =
                "Progress could not be saved. Please try again.";

        }

    });

});
document.addEventListener("DOMContentLoaded", () => {

    document.querySelectorAll(".lesson-card")
        .forEach(card => {

            const link = card.querySelector("a[href]");

            if (!link) return;

            card.addEventListener("click", event => {

                if (
                    event.target.closest(
                        "a, button, input, select, audio, video"
                    )
                ) return;

                if (
                    event.ctrlKey ||
                    event.metaKey ||
                    event.shiftKey ||
                    event.altKey
                ) return;

                window.location.href = link.href;

            });

        });

});