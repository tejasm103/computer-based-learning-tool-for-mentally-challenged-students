
(() => {

    "use strict";

    let turning = false;

    const cache = new Map();

    // Load the destination lesson before turning.

    async function loadLesson(url) {

        if (cache.has(url)) {
            return cache.get(url);
        }

        const response = await fetch(url, {
            credentials: "same-origin"
        });

        if (!response.ok) {
            throw new Error("Unable to load lesson.");
        }

        const html = await response.text();

        const documentData = new DOMParser()
            .parseFromString(html, "text/html");

        if (
            !documentData.querySelector(".left-page") ||
            !documentData.querySelector(".right-page")
        ) {
            throw new Error("Lesson pages not found.");
        }

        cache.set(url, documentData);

        return documentData;
    }


    // Stop all lesson audio.

    function stopAudio() {

        if ("speechSynthesis" in window) {
            window.speechSynthesis.cancel();
        }

        document.querySelectorAll("audio, video")
            .forEach(media => {
                media.pause();
            });
    }


    // Create a non-interactive page copy.

    function clonePage(page) {

        const copy = page.cloneNode(true);

        copy.removeAttribute("id");

        copy.querySelectorAll("[id]")
            .forEach(element => {
                element.removeAttribute("id");
            });

        copy.querySelectorAll(
            "audio, video, script"
        ).forEach(element => {
            element.remove();
        });

        copy.setAttribute("aria-hidden", "true");
        copy.inert = true;

        return copy;
    }


    // Respect accessibility preferences.

    function skipAnimation() {

        return (
            document.body.classList.contains(
                "calm-mode"
            ) ||
            window.matchMedia(
                "(prefers-reduced-motion: reduce)"
            ).matches ||
            window.innerWidth <= 750
        );
    }


    // Main realistic page-turn function.

    async function turnBook(url, direction) {

        if (turning) return;

        turning = true;

        stopAudio();

        if (skipAnimation()) {

            window.location.assign(url);

            return;
        }

        const book = document.querySelector(".book");

        const left = document.querySelector(
            ".left-page"
        );

        const right = document.querySelector(
            ".right-page"
        );

        if (!book || !left || !right) {

            window.location.assign(url);

            return;
        }

        document.body.classList.add("book-turning");

        try {

            const nextDocument = await loadLesson(url);

            const nextLeft = nextDocument.querySelector(
                ".left-page"
            );

            const nextRight = nextDocument.querySelector(
                ".right-page"
            );

            const forward = direction === "forward";

            const currentPage = forward ? right : left;

            const frontPage = clonePage(currentPage);

            const backPage = clonePage(
                forward ? nextLeft : nextRight
            );

            const pageWidth = currentPage.offsetWidth;

            const pageHeight = currentPage.offsetHeight;

            const pageTop = currentPage.offsetTop;

            const pageLeft = currentPage.offsetLeft;


            // Create moving paper.

            const paper = document.createElement("div");

            paper.className =
                `realistic-page ${direction}`;

            paper.style.width = `${pageWidth}px`;

            paper.style.height = `${pageHeight}px`;

            paper.style.top = `${pageTop}px`;

            paper.style.left = `${pageLeft}px`;

            paper.setAttribute("aria-hidden", "true");

            paper.inert = true;


            // Front surface.

            const front = document.createElement("div");

            front.className = "realistic-face front";

            front.appendChild(frontPage);


            // Back surface.

            const back = document.createElement("div");

            back.className = "realistic-face back";

            back.appendChild(backPage);


            // Paper shading.

            const shadow = document.createElement("div");

            shadow.className = "paper-shadow";

            front.appendChild(shadow);

            back.appendChild(shadow.cloneNode(true));

            paper.append(front, back);


            // Reveal the next lesson underneath.

            const underneath = clonePage(
                forward ? nextRight : nextLeft
            );

            underneath.style.height =
                `${pageHeight}px`;

            underneath.style.overflow = "hidden";

            currentPage.replaceWith(underneath);


            // Preload the images on the moving page.

            const images = [
                ...paper.querySelectorAll("img"),
                ...underneath.querySelectorAll("img")
            ];

            await Promise.race([

                Promise.allSettled(
                    images.map(image => image.decode())
                ),

                new Promise(resolve =>
                    setTimeout(resolve, 400)
                )

            ]);


            // Start animation.

            book.appendChild(paper);

            let finished = false;

            function finish() {

                if (finished) return;

                finished = true;

                window.location.assign(url);
            }

            paper.addEventListener(
                "animationend",
                finish,
                { once: true }
            );

            // Fallback if animation is interrupted.

            setTimeout(finish, 1100);

        } catch (error) {

            console.warn(
                "Page animation unavailable:",
                error
            );

            window.location.assign(url);
        }
    }


    // Capture navigation before the old animation.

    document.addEventListener("click", event => {

        const link = event.target.closest(
            "#nextLesson, #previousLesson"
        );

        if (!link || !link.href) return;

        if (
            event.ctrlKey ||
            event.metaKey ||
            event.shiftKey ||
            event.altKey ||
            event.button !== 0
        ) return;

        event.preventDefault();

        event.stopImmediatePropagation();

        turnBook(

            link.href,

            link.id === "nextLesson"
                ? "forward"
                : "backward"

        );

    }, true);


    // Keyboard navigation.

    document.addEventListener("keydown", event => {

        if (
            event.target.closest(
                "input, textarea, select, button, " +
                "audio, video, [contenteditable='true']"
            ) ||
            event.ctrlKey ||
            event.altKey ||
            event.metaKey ||
            event.shiftKey
        ) return;

        if (
            event.key !== "ArrowRight" &&
            event.key !== "ArrowLeft"
        ) return;

        const forward = event.key === "ArrowRight";

        const link = document.getElementById(
            forward ? "nextLesson" : "previousLesson"
        );

        if (!link || !link.href) return;

        event.preventDefault();

        event.stopImmediatePropagation();

        if (event.repeat) return;

        turnBook(
            link.href,
            forward ? "forward" : "backward"
        );

    }, true);


    // Preload adjacent lessons for smoother animation.

    document.addEventListener("DOMContentLoaded", () => {

        if (skipAnimation()) return;

        [
            "nextLesson",
            "previousLesson"
        ].forEach(id => {

            const link = document.getElementById(id);

            if (link && link.href) {

                loadLesson(link.href).catch(() => {});

            }
        });

    });


    // Restore navigation after browser Back.

    window.addEventListener("pageshow", event => {

        if (event.persisted && turning) {

            window.location.reload();

        }

    });

})();
