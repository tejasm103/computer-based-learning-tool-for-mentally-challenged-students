
"use strict";

document.addEventListener("DOMContentLoaded", () => {

    const search =
        document.getElementById("gameSearch");

    const status =
        document.getElementById("searchStatus");

    const cards =
        document.querySelectorAll(".game-card");

    const calmToggle =
        document.getElementById("calmToggle");

    search.addEventListener("input", () => {

        const query =
            search.value.trim().toLowerCase();

        let count = 0;

        cards.forEach(card => {

            const visible =
                card.dataset.name.includes(query);

            card.hidden = !visible;

            if (visible) {
                count++;
            }

        });

        status.textContent = count === 0
            ? "No games found."
            : `${count} games found`;

    });

    let calmMode = false;

    try {
        calmMode = localStorage.getItem(
            "mindverseSubjectCalm"
        ) === "true";
    } catch (error) {
        calmMode = false;
    }

    function updateCalmMode() {

        document.body.classList.toggle(
            "calm-mode",
            calmMode
        );

        calmToggle.setAttribute(
            "aria-pressed",
            String(calmMode)
        );

        calmToggle.textContent = calmMode
            ? "🌿 Calm Mode On"
            : "🌿 Calm Mode";

    }

    calmToggle.addEventListener("click", () => {

        calmMode = !calmMode;

        try {
            localStorage.setItem(
                "mindverseSubjectCalm",
                String(calmMode)
            );
        } catch (error) {
            // Keep preference for this page.
        }

        updateCalmMode();

    });

    updateCalmMode();

});
document.addEventListener("DOMContentLoaded", () => {

    document.querySelectorAll(".game-cover")
        .forEach(image => {

            function showFallback() {

                image.hidden = true;

                const fallback = image.parentElement
                    .querySelector(".game-fallback");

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

});