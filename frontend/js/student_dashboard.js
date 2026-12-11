
document.addEventListener("DOMContentLoaded", () => {

    const calmButton =
        document.getElementById("calmToggle");

    const fontButton =
        document.getElementById("fontToggle");

    function applyPreference(button, className, key) {

        const enabled =
            localStorage.getItem(key) === "true";

        document.body.classList.toggle(
            className, enabled
        );

        button.setAttribute(
            "aria-pressed", String(enabled)
        );

        button.addEventListener("click", () => {

            const active =
                document.body.classList.toggle(className);

            localStorage.setItem(
                key, String(active)
            );

            button.setAttribute(
                "aria-pressed", String(active)
            );

        });
    }

    applyPreference(
        calmButton,
        "calm-mode",
        "mindverseSubjectCalm"
    );

    applyPreference(
        fontButton,
        "large-text",
        "mindverseLargeText"
    );

});
