
"use strict";

document.addEventListener("DOMContentLoaded", () => {

    const cards = Array.from(
        document.querySelectorAll(".video-card")
    );

    const filters = document.querySelectorAll(
        ".filter-button"
    );

    const search = document.getElementById(
        "videoSearch"
    );

    const resultCount = document.getElementById(
        "resultCount"
    );

    const emptyState = document.getElementById(
        "emptyState"
    );

    const playerSection = document.getElementById(
        "playerSection"
    );

    const playerArea = document.getElementById(
        "playerArea"
    );

    const playerTitle = document.getElementById(
        "playerTitle"
    );

    const playerStatus = document.getElementById(
        "playerStatus"
    );

    const externalLink = document.getElementById(
        "externalLink"
    );

    const closePlayer = document.getElementById(
        "closePlayer"
    );

    const calmToggle = document.getElementById(
        "calmToggle"
    );

    const placeholder = document.getElementById(
        "playerPlaceholder"
    );

    let activeFilter = "all";
    let lastPlayButton = null;

    /* FILTERING */

    function filterVideos() {

        const query = search.value
            .trim()
            .toLowerCase();

        let visibleCount = 0;

        cards.forEach(card => {

            const category = card.dataset.category;
            const title = card.dataset.title;

            const categoryMatches =
                activeFilter === "all" ||
                activeFilter === category;

            const searchMatches =
                title.includes(query) ||
                card.textContent.toLowerCase()
                    .includes(query);

            const visible =
                categoryMatches && searchMatches;

            card.hidden = !visible;

            if (visible) {
                visibleCount++;
            }

        });

        resultCount.textContent =
            `${visibleCount} videos`;

        emptyState.hidden = visibleCount !== 0;

    }

    filters.forEach(button => {

        button.addEventListener("click", () => {

            activeFilter = button.dataset.filter;

            filters.forEach(item => {

                const selected = item === button;

                item.classList.toggle(
                    "active", selected
                );

                item.setAttribute(
                    "aria-pressed",
                    String(selected)
                );

            });

            filterVideos();

        });

    });

    search.addEventListener(
        "input",
        filterVideos
    );

    /* VIDEO PLAYER */

    function playVideo(button) {

        const id = button.dataset.id;
        const title = button.dataset.title;
        const category = button.dataset.category;
        const url = button.dataset.url;

        if (!/^[A-Za-z0-9_-]{11}$/.test(id)) {
            playerStatus.textContent =
                "This video link is invalid.";
            return;
        }

        lastPlayButton = button;

        playerArea.replaceChildren();

        playerArea.classList.toggle(
            "short-player",
            category === "short"
        );

        const iframe = document.createElement(
            "iframe"
        );

        iframe.src =
            `https://www.youtube-nocookie.com/embed/${id}` +
            "?autoplay=0&rel=0&playsinline=1";

        iframe.title = title;

        iframe.allow =
            "accelerometer; encrypted-media; " +
            "gyroscope; picture-in-picture; fullscreen";

        iframe.allowFullscreen = true;

        iframe.referrerPolicy =
            "strict-origin-when-cross-origin";

        playerArea.appendChild(iframe);

        playerTitle.textContent = title;

        externalLink.href = url;
        externalLink.hidden = false;

        closePlayer.hidden = false;

        playerStatus.textContent =
            "Press play to begin. If the embedded " +
            "video is unavailable, use Watch on YouTube.";

        const reducedMotion =
            document.body.classList.contains(
                "calm-mode"
            ) ||
            window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            ).matches;

        playerSection.scrollIntoView({
            behavior: reducedMotion ? "instant" : "smooth",
            block: "start"
        });

        closePlayer.focus({
            preventScroll: true
        });

    }

    document.querySelectorAll(
        ".play-video"
    ).forEach(button => {

        button.addEventListener("click", () => {
            playVideo(button);
        });

    });

    /* CLOSE PLAYER */

    closePlayer.addEventListener("click", () => {

        playerArea.replaceChildren(placeholder);

        playerArea.classList.remove(
            "short-player"
        );

        playerTitle.textContent =
            "Choose a video";

        playerStatus.textContent =
            "Videos require an internet connection.";

        externalLink.hidden = true;

        closePlayer.hidden = true;

        if (lastPlayButton) {
            lastPlayButton.focus();
        }

    });

    /* THUMBNAIL FALLBACK */

    document.querySelectorAll(
        ".thumbnail-button img"
    ).forEach(img => {

        function hideBrokenImage() {
            img.hidden = true;
        }

        img.addEventListener(
            "error",
            hideBrokenImage
        );

        if (img.complete && img.naturalWidth === 0) {
            hideBrokenImage();
        }

    });

    /* CALM MODE */

    let calmMode = false;

    try {
        calmMode =
            localStorage.getItem(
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
            // Preference remains active for this page.
        }

        updateCalmMode();

    });

    updateCalmMode();
    filterVideos();

});
