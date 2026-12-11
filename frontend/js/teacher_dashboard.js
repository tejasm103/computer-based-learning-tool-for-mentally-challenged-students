"use strict";

// ==========================================
// STUDENT SEARCH
// ==========================================

const searchInput = document.getElementById(
    "studentSearch"
);

const studentRows = document.querySelectorAll(
    ".student-row"
);

const searchMessage = document.getElementById(
    "searchMessage"
);

searchInput.addEventListener("input", () => {

    const query = searchInput.value
        .trim()
        .toLowerCase();

    let visibleStudents = 0;

    studentRows.forEach(row => {

        const name = row.dataset.name.toLowerCase();

        const matches = name.includes(query);

        row.hidden = !matches;

        if (matches) {

            visibleStudents++;

        }

    });

    searchMessage.hidden =

        visibleStudents > 0 || query === "";

});


// ==========================================
// VIEW INDIVIDUAL STUDENT
// ==========================================

document.querySelectorAll(
    ".details-button"
).forEach(button => {

    button.addEventListener("click", () => {

        const dialog = document.getElementById(
            button.dataset.target
        );

        if (dialog) {

            dialog.showModal();

        }

    });

});


// ==========================================
// CLOSE STUDENT DETAILS
// ==========================================

document.querySelectorAll(
    ".close-dialog"
).forEach(button => {

    button.addEventListener("click", () => {

        button.closest("dialog").close();

    });

});


// ==========================================
// REFRESH STUDENT DATA
// ==========================================

document.getElementById(
    "refreshButton"
).addEventListener("click", () => {

    window.location.reload();

});

console.log(
    "MindVerse Teacher Dashboard initialized."
);