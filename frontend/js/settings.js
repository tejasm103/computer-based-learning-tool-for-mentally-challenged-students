"use strict";

const $ = id => document.getElementById(id);

const booleanFields = [

    "calm_mode",

    "large_text",

    "high_contrast",

    "animations",

    "voice_enabled",

    "break_reminder"

];

const preferenceData = JSON.parse(

    $("preferenceData").textContent

);

const csrfToken = document.querySelector(

    "[name=csrfmiddlewaretoken]"

).value;

let busy = false;

// ==========================================
// READ SETTINGS
// ==========================================

function readSettings() {

    const data = {};

    booleanFields.forEach(field => {

        data[field] = $(field).checked;

    });

    data.voice_language =

        $("voice_language").value;

    data.voice_speed =

        Number($("voice_speed").value);

    data.preferred_level =

        $("preferred_level").value;

    data.break_minutes =

        Number($("break_minutes").value);

    return data;

}


// ==========================================
// POPULATE SAVED SETTINGS
// ==========================================

function populateSettings(data) {

    booleanFields.forEach(field => {

        $(field).checked = Boolean(data[field]);

    });

    $("voice_language").value =

        data.voice_language;

    $("voice_speed").value =

        data.voice_speed;

    $("preferred_level").value =

        data.preferred_level;

    $("break_minutes").value =

        data.break_minutes;

    applyPreview();

}


// ==========================================
// LIVE ACCESSIBILITY PREVIEW
// ==========================================

function applyPreview() {

    const data = readSettings();

    document.body.classList.toggle(

        "calm-mode",

        data.calm_mode

    );

    document.body.classList.toggle(

        "large-text",

        data.large_text

    );

    document.body.classList.toggle(

        "high-contrast",

        data.high_contrast

    );

    document.body.classList.toggle(

        "no-animations",

        !data.animations

    );

    $("speedValue").textContent =

        `${data.voice_speed.toFixed(1)}×`;

    $("testVoice").disabled =

        !data.voice_enabled;

    $("previewVoice").disabled =

        !data.voice_enabled;

    $("break_minutes").disabled =

        !data.break_reminder;

    if (

        !data.voice_enabled &&

        "speechSynthesis" in window

    ) {

        speechSynthesis.cancel();

    }

}

document.querySelectorAll(

    "input, select"

).forEach(element => {

    element.addEventListener(

        "input",

        applyPreview

    );

});


// ==========================================
// MULTILINGUAL VOICE TEST
// ==========================================

function testVoice() {

    const data = readSettings();

    if (!data.voice_enabled) return;

    if (!("speechSynthesis" in window)) {

        $("saveStatus").textContent =

            "Voice is unavailable in this browser.";

        return;

    }

    const messages = {

        "en-IN":

            "Welcome to MindVerse. Learn at your own pace.",

        "kn-IN":

            "ಮೈಂಡ್‌ವರ್ಸ್‌ಗೆ ಸ್ವಾಗತ. ನಿಮ್ಮ ವೇಗದಲ್ಲಿ ಕಲಿಯಿರಿ.",

        "hi-IN":

            "माइंडवर्स में आपका स्वागत है। अपनी गति से सीखें।"

    };

    speechSynthesis.cancel();

    const utterance =

        new SpeechSynthesisUtterance(

            messages[data.voice_language]

        );

    utterance.lang = data.voice_language;

    utterance.rate = data.voice_speed;

    utterance.pitch = 1;

    const voices = speechSynthesis.getVoices();

    const selectedVoice = voices.find(voice =>

        voice.lang.toLowerCase() ===

        data.voice_language.toLowerCase()

    );

    if (selectedVoice) {

        utterance.voice = selectedVoice;

    }

    utterance.onerror = () => {

        $("saveStatus").textContent =

            "The selected voice may not be installed.";

    };

    speechSynthesis.speak(utterance);

}

$("testVoice").addEventListener(

    "click",

    testVoice

);

$("previewVoice").addEventListener(

    "click",

    testVoice

);


// ==========================================
// BROWSER PREFERENCE STORAGE
// ==========================================

function storePreferences(data) {

    localStorage.setItem(

        "mindversePreferences",

        JSON.stringify(data)

    );

    localStorage.setItem(

        "mindverseSubjectCalm",

        String(data.calm_mode)

    );

    localStorage.setItem(

        "mindverseLargeText",

        String(data.large_text)

    );

}


// ==========================================
// DJANGO API CONNECTION
// ==========================================

async function postJSON(url, data) {

    const response = await fetch(url, {

        method: "POST",

        credentials: "same-origin",

        headers: {

            "Content-Type": "application/json",

            "X-CSRFToken": csrfToken

        },

        body: JSON.stringify(data)

    });

    const result = await response.json();

    if (!response.ok || !result.success) {

        throw new Error(

            result.message || "Request failed."

        );

    }

    return result;

}


// ==========================================
// SAVE SETTINGS
// ==========================================

$("saveSettings").addEventListener(

    "click",

    async () => {

        if (busy) return;

        busy = true;

        $("saveSettings").disabled = true;

        $("resetSettings").disabled = true;

        $("saveStatus").textContent =

            "Saving your preferences...";

        try {

            const result = await postJSON(

                document.body.dataset.saveUrl,

                readSettings()

            );

            populateSettings(result.preferences);

            storePreferences(result.preferences);

            $("saveStatus").textContent =

                "Your settings have been saved successfully!";

        } catch (error) {

            console.error(error);

            $("saveStatus").textContent =

                "Unable to save. Please try again.";

        } finally {

            busy = false;

            $("saveSettings").disabled = false;

            $("resetSettings").disabled = false;

        }

    }

);


// ==========================================
// RESET DEFAULT SETTINGS
// ==========================================

$("resetSettings").addEventListener(

    "click",

    async () => {

        if (busy) return;

        const confirmed = window.confirm(

            "Restore the default learning preferences?"

        );

        if (!confirmed) return;

        busy = true;

        $("saveSettings").disabled = true;

        $("resetSettings").disabled = true;

        try {

            const result = await postJSON(

                document.body.dataset.resetUrl,

                {}

            );

            populateSettings(result.preferences);

            storePreferences(result.preferences);

            $("saveStatus").textContent =

                "Default settings restored.";

        } catch (error) {

            $("saveStatus").textContent =

                "Unable to reset your preferences.";

        } finally {

            busy = false;

            $("saveSettings").disabled = false;

            $("resetSettings").disabled = false;

        }

    }

);


// ==========================================
// STOP VOICE WHEN LEAVING
// ==========================================

window.addEventListener("pagehide", () => {

    if ("speechSynthesis" in window) {

        speechSynthesis.cancel();

    }

});


// ==========================================
// INITIALIZE SETTINGS
// ==========================================

populateSettings(preferenceData);

storePreferences(preferenceData);

console.log("MindVerse Student Settings initialized.");