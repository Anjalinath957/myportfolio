
document.addEventListener("DOMContentLoaded", function () {

    // =========================
    // MOBILE NAVIGATION
    // =========================

    const menuBtn = document.getElementById("menuBtn");
    const navLinks = document.getElementById("navLinks");

    if (menuBtn && navLinks) {
        menuBtn.addEventListener("click", () => {
            navLinks.classList.toggle("active");
        });

        document.querySelectorAll(".nav-links a").forEach(link => {
            link.addEventListener("click", () => {
                navLinks.classList.remove("active");
            });
        });
    }

    // =========================
    // TYPING ANIMATION
    // =========================

    const typingElement = document.getElementById("typing");

    if (typingElement) {
        const words = [
            "Web Developer",
            "Python Programmer",
            "Tech Enthusiast",
            "Creative Learner"
        ];

        let wordIndex = 0;
        let charIndex = 0;
        let deleting = false;

        function typeEffect() {
            const currentWord = words[wordIndex];

            if (deleting) {
                charIndex--;
            } else {
                charIndex++;
            }

            typingElement.textContent =
                currentWord.substring(0, charIndex);

            let speed = deleting ? 60 : 110;

            if (!deleting && charIndex === currentWord.length) {
                deleting = true;
                speed = 1200;
            } else if (deleting && charIndex === 0) {
                deleting = false;
                wordIndex = (wordIndex + 1) % words.length;
                speed = 400;
            }

            setTimeout(typeEffect, speed);
        }

        typeEffect();
    }

    // =========================
    // CHATBOT
    // =========================

    const toggle = document.getElementById("chatbot-toggle");
    const box = document.getElementById("chatbot-box");
    const close = document.getElementById("chatbot-close");
    const send = document.getElementById("send-message");
    const input = document.getElementById("user-message");
    const messages = document.getElementById("chatbot-messages");

    if (!toggle || !box || !close || !send || !input || !messages) {
        console.error("Chatbot HTML elements are missing!");
        return;
    }

    const BACKEND_URL =
"https://myportfolio-74h8.onrender.com/api/chat";

    toggle.addEventListener("click", () => {
        box.classList.add("active");
    });

    close.addEventListener("click", () => {
        box.classList.remove("active");
    });

    async function sendMessage() {

        const message = input.value.trim();

        if (!message) return;

        // Display user message
        const userMsg = document.createElement("div");
        userMsg.className = "user-message";
        userMsg.textContent = message;
        messages.appendChild(userMsg);

        input.value = "";
        send.disabled = true;

        // Loading message
        const loading = document.createElement("div");
        loading.className = "bot-message";
        loading.textContent = "Please wait...";
        messages.appendChild(loading);

        messages.scrollTop = messages.scrollHeight;

        try {

           const response = await fetch(BACKEND_URL, {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        message: message
    })
});

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.reply || "Server error");
            }

            loading.textContent = data.reply ||
                "Sorry, I could not generate a response.";

        } catch (error) {

            console.error("Chatbot error:", error);

            loading.textContent =
                "Unable to connect. Please try again.";

        } finally {

            send.disabled = false;
            messages.scrollTop = messages.scrollHeight;
            input.focus();

        }
    }

    send.addEventListener("click", sendMessage);

    input.addEventListener("keydown", function (event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });

});
