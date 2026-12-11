(() => {

    "use strict";

    let reminderTimer = null;

    let preferences = {};

    function applyPreferences(data) {

        preferences = data;

        document.body.classList.toggle(
            "calm-mode",
            Boolean(data.calm_mode)
        );

        document.body.classList.toggle(
            "large-text",
            Boolean(data.large_text)
        );

        document.body.classList.toggle(
            "high-contrast",
            Boolean(data.high_contrast)
        );

        document.body.classList.toggle(
            "no-animations",
            data.animations === false
        );

        localStorage.setItem(
            "mindverseSubjectCalm",
            String(Boolean(data.calm_mode))
        );

        localStorage.setItem(
            "mindverseLargeText",
            String(Boolean(data.large_text))
        );

        clearTimeout(reminderTimer);

        if (data.break_reminder) {

            const minutes = Number(data.break_minutes);

            if (minutes >= 10 && minutes <= 60) {

                reminderTimer = setTimeout(

                    showBreakReminder,

                    minutes * 60000

                );

            }

        }

    }

    function showBreakReminder() {

        if (document.getElementById("mindverseBreak")) {

            return;

        }

        const reminder = document.createElement("aside");

        reminder.id = "mindverseBreak";

        reminder.setAttribute("role", "status");

        reminder.className = "mindverse-break";

        const heading = document.createElement("strong");

        heading.textContent = "Time for an optional break";

        const message = document.createElement("p");

        message.textContent =
            "You can rest for a moment or continue learning.";

        const button = document.createElement("button");

        button.textContent = "Continue Learning";

        button.addEventListener("click", () => {

            reminder.remove();

            applyPreferences(preferences);

        });

        reminder.append(heading, message, button);

        document.body.appendChild(reminder);

    }

    window.MindVerseVoice = function(text, language) {

        if (preferences.voice_enabled === false) return;

        if (!("speechSynthesis" in window)) return;

        speechSynthesis.cancel();

        const utterance =
            new SpeechSynthesisUtterance(text);

        utterance.lang =

            language ||

            preferences.voice_language ||

            "en-IN";

        utterance.rate =

            Number(preferences.voice_speed) || 0.8;

        speechSynthesis.speak(utterance);

    };

    async function initialize() {

        try {

            const response = await fetch(

                "/settings/preferences/",

                {

                    credentials: "same-origin",

                    cache: "no-store"

                }

            );

            if (!response.ok) return;

            const result = await response.json();

            if (result.success) {

                localStorage.setItem(

                    "mindversePreferences",

                    JSON.stringify(result.preferences)

                );

                applyPreferences(result.preferences);

            }

        } catch (error) {

            console.warn(

                "Unable to load accessibility preferences."

            );

        }

    }

    if (document.readyState === "loading") {

        document.addEventListener(

            "DOMContentLoaded",

            initialize

        );

    } else {

        initialize();

    }

    window.addEventListener("pagehide", () => {

        clearTimeout(reminderTimer);

    });

})();