
document.addEventListener("DOMContentLoaded", () => {

    "use strict";

    const language = document.getElementById("voiceLanguage");
    const speed = document.getElementById("voiceSpeed");

    const playButton = document.getElementById("voicePlay");
    const pauseButton = document.getElementById("voicePause");
    const resumeButton = document.getElementById("voiceResume");
    const stopButton = document.getElementById("voiceStop");
    const repeatButton = document.getElementById("voiceRepeat");

    const status = document.getElementById("voiceStatus");

    if (
        !language || !speed || !playButton ||
        !pauseButton || !resumeButton ||
        !stopButton || !repeatButton || !status
    ) {
        return;
    }

    const speechEngine = window.speechSynthesis;

    let currentAudio = null;
    let currentSpeech = null;

    let audioQueue = [];
    let audioIndex = 0;

    let generation = 0;

    const pageLanguage = document.documentElement.lang;

    const defaultLanguage = (
        pageLanguage === "kn" ? "kn-IN" :
        pageLanguage === "hi" ? "hi-IN" :
        "en-IN"
    );

    const audioSelectors = {

        "kn-IN": ".local-kannada-audio",

        "hi-IN": ".local-hindi-audio",

        "en-IN": ".local-english-audio"

    };

    // Restore preferences separately for each lesson language.

    const preferenceKey =
        `mindverseVoiceLanguage-${pageLanguage}`;

    try {

        const savedLanguage =
            localStorage.getItem(preferenceKey);

        const savedSpeed =
            localStorage.getItem("mindverseVoiceSpeed");

        language.value = (
            ["en-IN", "kn-IN", "hi-IN"]
                .includes(savedLanguage)
                ? savedLanguage
                : defaultLanguage
        );

        if (["0.6", "0.8", "1"].includes(savedSpeed)) {
            speed.value = savedSpeed;
        }

    } catch {

        language.value = defaultLanguage;

    }

    function setStatus(message) {

        status.textContent = message;

    }

    function setState(state) {

        playButton.disabled = state !== "idle";

        pauseButton.disabled = state !== "playing";

        resumeButton.disabled = state !== "paused";

        stopButton.disabled = state === "idle";

    }

    function stopAll(showStatus = true) {

        generation += 1;

        if (speechEngine) {

            speechEngine.cancel();

            if (speechEngine.paused) {
                speechEngine.resume();
            }

        }

        document.querySelectorAll(
            ".local-kannada-audio, " +
            ".local-hindi-audio, " +
            ".local-english-audio"
        ).forEach(audio => {

            audio.onended = null;
            audio.onerror = null;

            audio.pause();

            try {
                audio.currentTime = 0;
            } catch {}

        });

        currentAudio = null;
        currentSpeech = null;

        audioQueue = [];
        audioIndex = 0;

        setState("idle");

        if (showStatus) {
            setStatus("Audio stopped.");
        }

    }

    function getText(selectedLanguage) {

        return Array.from(

            document.querySelectorAll(
                "#multilingualContent " +
                `[data-language="${selectedLanguage}"]`
            )

        ).map(element =>

            element.textContent.trim()

        ).filter(Boolean).join(". ");

    }

    function findVoice(selectedLanguage) {

        if (!speechEngine) {
            return null;
        }

        const voices = speechEngine.getVoices();

        const requested =
            selectedLanguage.toLowerCase();

        const base =
            requested.split("-")[0];

        return voices.find(voice =>

            voice.lang.toLowerCase() === requested

        ) || voices.find(voice =>

            voice.lang.toLowerCase().split("-")[0] === base

        ) || null;

    }

    function finish() {

        currentAudio = null;
        currentSpeech = null;

        setState("idle");

        setStatus("Pronunciation completed.");

    }

    function speakText(selectedLanguage, token) {

        if (token !== generation) {
            return;
        }

        const text = getText(selectedLanguage);

        if (!text) {

            setState("idle");

            setStatus(
                "Translation is not available for this lesson."
            );

            return;

        }

        if (
            !speechEngine ||
            typeof SpeechSynthesisUtterance === "undefined"
        ) {

            setState("idle");

            setStatus(
                "Speech playback is unavailable in this browser."
            );

            return;

        }

        const voice = findVoice(selectedLanguage);

        if (!voice) {

            setState("idle");

            setStatus(
                "No matching voice installed. " +
                "Generate the local audio files first."
            );

            return;

        }

        currentSpeech =
            new SpeechSynthesisUtterance(text);

        currentSpeech.lang = selectedLanguage;

        currentSpeech.voice = voice;

        currentSpeech.rate = Number(speed.value);

        currentSpeech.pitch = 1;

        currentSpeech.volume = 1;

        currentSpeech.onstart = () => {

            if (token !== generation) return;

            setState("playing");

            setStatus("Listening to pronunciation...");

        };

        currentSpeech.onend = () => {

            if (token === generation) {
                finish();
            }

        };

        currentSpeech.onerror = () => {

            if (token !== generation) return;

            setState("idle");

            setStatus("Unable to play browser pronunciation.");

        };

        setState("playing");

        speechEngine.speak(currentSpeech);

    }

    async function playLocalAudio(token) {

        if (token !== generation) {
            return;
        }

        if (audioIndex >= audioQueue.length) {

            finish();
            return;

        }

        currentAudio = audioQueue[audioIndex];

        currentAudio.playbackRate =
            Number(speed.value);

        currentAudio.volume = 1;

        currentAudio.onended = () => {

            if (token !== generation) return;

            audioIndex += 1;

            playLocalAudio(token);

        };

        currentAudio.onerror = () => {

            if (token !== generation) return;

            stopAll(false);

            setStatus(
                "Local audio could not be loaded. " +
                "Check the generated MP3 file."
            );

        };

        try {

            await currentAudio.play();

            if (token !== generation) return;

            setState("playing");

            setStatus(
                "Playing local pronunciation " +
                `(${audioIndex + 1}/${audioQueue.length})`
            );

        } catch {

            if (token !== generation) return;

            stopAll(false);

            setStatus(
                "Audio playback failed. Please try again."
            );

        }

    }

    function playLesson() {

        stopAll(false);

        const token = generation;

        const selectedLanguage = language.value;

        const selector =
            audioSelectors[selectedLanguage];

        audioQueue = selector
            ? Array.from(
                document.querySelectorAll(selector)
            )
            : [];

        audioIndex = 0;

        // Prefer local audio over browser speech.

        if (audioQueue.length > 0) {

            setState("playing");

            playLocalAudio(token);

        } else {

            speakText(selectedLanguage, token);

        }

    }

    playButton.addEventListener(
        "click",
        playLesson
    );

    repeatButton.addEventListener(
        "click",
        playLesson
    );

    pauseButton.addEventListener("click", () => {

        if (currentAudio) {

            currentAudio.pause();

        } else if (speechEngine && currentSpeech) {

            speechEngine.pause();

        } else {

            return;

        }

        setState("paused");

        setStatus("Pronunciation paused.");

    });

    resumeButton.addEventListener("click", async () => {

        try {

            if (currentAudio) {

                await currentAudio.play();

            } else if (
                speechEngine && currentSpeech
            ) {

                speechEngine.resume();

            } else {

                return;

            }

            setState("playing");

            setStatus("Pronunciation resumed.");

        } catch {

            stopAll(false);

            setStatus("Unable to resume audio.");

        }

    });

    stopButton.addEventListener("click", () => {

        stopAll();

    });

    language.addEventListener("change", () => {

        stopAll(false);

        try {

            localStorage.setItem(
                preferenceKey,
                language.value
            );

        } catch {}

        setStatus("Language changed. Ready to listen.");

    });

    speed.addEventListener("change", () => {

        stopAll(false);

        try {

            localStorage.setItem(
                "mindverseVoiceSpeed",
                speed.value
            );

        } catch {}

        setStatus("Reading speed updated.");

    });

    window.addEventListener("pagehide", () => {

        stopAll(false);

    });

    setState("idle");

    setStatus("Ready to listen.");

});
