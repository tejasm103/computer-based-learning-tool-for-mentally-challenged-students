
document.addEventListener("DOMContentLoaded", () => {

    const get = id => document.getElementById(id);

    const body = document.body;

    const voiceStatus = get("voiceStatus");

    const completionStatus = get("completionStatus");

    let navigating = false;


    // ACCESSIBILITY SETTINGS

    function setupToggle(id, className, key) {

        const button = get(id);

        if (!button) return;

        function apply(enabled) {

            body.classList.toggle(
                className,
                enabled
            );

            button.setAttribute(
                "aria-pressed",
                String(enabled)
            );

            try {

                localStorage.setItem(
                    key,
                    String(enabled)
                );

            } catch (error) {}

        }

        let enabled = false;

        try {

            enabled =
                localStorage.getItem(key) === "true";

        } catch (error) {}

        apply(enabled);

        button.addEventListener("click", () => {

            apply(
                !body.classList.contains(className)
            );

        });

    }

    setupToggle(
        "fontToggle",
        "large-text",
        "mindverseLargeText"
    );

    setupToggle(
        "readingToggle",
        "reading-mode",
        "mindverseReadingMode"
    );

    setupToggle(
        "calmToggle",
        "calm-mode",
        "mindverseSubjectCalm"
    );


    // FULLSCREEN MODE

    get("fullscreenToggle").addEventListener(
        "click",
        async () => {

            try {

                if (!document.fullscreenElement) {

                    await document.documentElement
                        .requestFullscreen();

                } else {

                    await document.exitFullscreen();

                }

            } catch (error) {

                voiceStatus.textContent =
                    "Fullscreen is unavailable.";

            }

        }
    );


    // VOICE ASSISTANCE

    function stopVoice() {

        if ("speechSynthesis" in window) {

            window.speechSynthesis.cancel();

        }

    }

    get("listenButton")?.addEventListener(
        "click",
        () => {

            if (!("speechSynthesis" in window)) {

                voiceStatus.textContent =
                    "Voice is not supported.";

                return;

            }

            stopVoice();

            const text = Array.from(
                document.querySelectorAll(".readable")
            ).map(
                element => element.innerText
            ).join(". ");

            if (!text.trim()) {

                voiceStatus.textContent =
                    "No lesson text available.";

                return;

            }

            const speech =
                new SpeechSynthesisUtterance(text);

            speech.lang = "en-IN";
            speech.rate = 0.8;
            speech.pitch = 1;
            speech.volume = 1;

            speech.onstart = () => {

                voiceStatus.textContent =
                    "Reading the lesson...";

            };

            speech.onend = () => {

                voiceStatus.textContent =
                    "Reading completed.";

            };

            speech.onerror = () => {

                voiceStatus.textContent =
                    "Voice playback stopped or unavailable.";

            };

            window.speechSynthesis.speak(speech);

        }
    );

    get("stopVoice")?.addEventListener(
        "click",
        () => {

            stopVoice();

            voiceStatus.textContent =
                "Reading stopped.";

        }
    );


    // ANIMATED LESSON NAVIGATION

    function turnPage(url) {

        if (navigating) return;

        navigating = true;

        stopVoice();

        const reducedMotion = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        if (
            reducedMotion ||
            body.classList.contains("calm-mode")
        ) {

            window.location.href = url;

            return;

        }

        get("bookStage").classList.add("page-turn");

        setTimeout(() => {

            window.location.href = url;

        }, 300);

    }

    ["previousLesson", "nextLesson"].forEach(id => {

        const link = get(id);

        if (!link) return;

        link.addEventListener("click", event => {

            if (
                event.ctrlKey ||
                event.metaKey ||
                event.shiftKey ||
                event.altKey
            ) return;

            event.preventDefault();

            turnPage(link.href);

        });

    });


    // KEYBOARD NAVIGATION

    document.addEventListener("keydown", event => {

        if (
            event.target.closest(
                "input, textarea, select, button, audio, video, [contenteditable]"
            ) ||
            event.ctrlKey ||
            event.altKey ||
            event.metaKey ||
            event.shiftKey
        ) return;

        if (event.key === "ArrowRight") {

            const next = get("nextLesson");

            if (next) {

                event.preventDefault();

                turnPage(next.href);

            }

        }

        if (event.key === "ArrowLeft") {

            const previous = get("previousLesson");

            if (previous) {

                event.preventDefault();

                turnPage(previous.href);

            }

        }

    });


    // DATABASE COMPLETION

    const form = get("completeForm");

    const completeButton = get("completeButton");

    form.addEventListener("submit", async event => {

        event.preventDefault();

        if (completeButton.disabled) return;

        completeButton.disabled = true;

        completeButton.textContent = "Saving...";

        try {

            const response = await fetch(
                form.action,
                {
                    method: "POST",
                    body: new FormData(form),
                    credentials: "same-origin"
                }
            );

            if (!response.ok) {

                throw new Error("Request failed");

            }

            const result = await response.json();

            if (!result.success) {

                throw new Error("Unable to save");

            }

            completeButton.textContent =
                "✓ Lesson Completed";

            completionStatus.textContent =
                "Your progress has been saved.";

        } catch (error) {

            completeButton.disabled = false;

            completeButton.textContent =
                "✓ Mark Lesson Complete";

            completionStatus.textContent =
                "Unable to save. Please try again.";

        }

    });


    // STOP AUDIO WHEN LEAVING

    window.addEventListener("pagehide", stopVoice);

    window.addEventListener("pageshow", event => {

        if (event.persisted) {

            navigating = false;

            get("bookStage").classList.remove(
                "page-turn"
            );

        }

    });

});
