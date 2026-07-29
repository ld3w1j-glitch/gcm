document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".js-check-question").forEach((button) => {
        button.addEventListener("click", () => {
            const card = button.closest(".question-card");
            if (!card) return;

            const selected = card.querySelector("input[type='radio']:checked");
            const feedback = card.querySelector(".js-feedback");
            const explanation = card.querySelector(".js-explanation")?.innerHTML || "";
            const correct = (card.dataset.correct || "").toLowerCase();

            if (!feedback) return;

            if (!selected) {
                feedback.hidden = false;
                feedback.className = "answer-box wrong js-feedback";
                feedback.innerHTML = "<strong>Escolha uma alternativa.</strong><p>Marque uma opção antes de conferir.</p>";
                return;
            }

            const answer = selected.value.toLowerCase();
            if (answer === correct) {
                feedback.hidden = false;
                feedback.className = "answer-box ok js-feedback";
                feedback.innerHTML = `<strong>Acertou.</strong><p>${explanation}</p>`;
            } else {
                feedback.hidden = false;
                feedback.className = "answer-box wrong js-feedback";
                feedback.innerHTML = `<strong>Errou.</strong><p>${explanation}</p>`;
            }
        });
    });

    document.querySelectorAll(".js-show-answer").forEach((button) => {
        button.addEventListener("click", () => {
            const card = button.closest(".question-card");
            if (!card) return;

            const feedback = card.querySelector(".js-feedback");
            const explanation = card.querySelector(".js-explanation")?.innerHTML || "";
            const correct = (card.dataset.correct || "").toUpperCase();

            if (!feedback) return;
            feedback.hidden = false;
            feedback.className = "answer-box ok js-feedback";
            feedback.innerHTML = `<strong>Gabarito: ${correct}</strong><p>${explanation}</p>`;
        });
    });

    document.querySelectorAll(".option-item input[type='radio']").forEach((input) => {
        input.addEventListener("change", () => {
            const groupName = input.name;
            document.querySelectorAll(`input[name='${groupName}']`).forEach((item) => {
                item.closest(".option-item")?.classList.remove("selected");
            });
            input.closest(".option-item")?.classList.add("selected");
        });
    });

    document.querySelectorAll("form[data-confirm]").forEach((form) => {
        form.addEventListener("submit", (event) => {
            const message = form.getAttribute("data-confirm") || "Tem certeza?";
            if (!window.confirm(message)) {
                event.preventDefault();
            }
        });
    });

    const timerDisplay = document.getElementById("quizTimer");
    const elapsedField = document.getElementById("elapsedSeconds");
    if (timerDisplay && elapsedField) {
        const startedAt = Date.now();
        const timerBox = document.querySelector("[data-quiz-timer]");
        const limitSeconds = Number(timerBox?.dataset.limitSeconds || 0);
        const tick = () => {
            const elapsed = Math.floor((Date.now() - startedAt) / 1000);
            elapsedField.value = String(elapsed);
            if (limitSeconds > 0) {
                const remaining = Math.max(0, limitSeconds - elapsed);
                const hours = String(Math.floor(remaining / 3600)).padStart(2, "0");
                const minutes = String(Math.floor((remaining % 3600) / 60)).padStart(2, "0");
                const seconds = String(remaining % 60).padStart(2, "0");
                timerDisplay.textContent = `${hours}:${minutes}:${seconds}`;
                if (remaining === 0) timerBox?.classList.add("time-over");
            } else {
                const minutes = String(Math.floor(elapsed / 60)).padStart(2, "0");
                const seconds = String(elapsed % 60).padStart(2, "0");
                timerDisplay.textContent = `${minutes}:${seconds}`;
            }
        };
        tick();
        setInterval(tick, 1000);
    }

    const quizForm = document.getElementById("quizForm");
    if (quizForm) {
        quizForm.addEventListener("submit", (event) => {
            const names = new Set(
                Array.from(quizForm.querySelectorAll(".question-card input[type='radio']")).map((input) => input.name)
            );
            const unanswered = Array.from(names).filter(
                (name) => !quizForm.querySelector(`input[type='radio'][name='${CSS.escape(name)}']:checked`)
            );
            if (unanswered.length && !window.confirm(`Ainda há ${unanswered.length} questão(ões) sem resposta. Deseja corrigir assim mesmo?`)) {
                event.preventDefault();
            }
        });
    }
});


document.addEventListener("DOMContentLoaded", () => {
    const keyInput = document.getElementById("agentApiKey");
    const providerSelect = document.getElementById("agentProvider");
    const modelSelect = document.getElementById("agentModel");
    const rememberCheck = document.getElementById("rememberAgentConfig");
    const messageBox = document.getElementById("agentMessage");

    if (keyInput && providerSelect && modelSelect && rememberCheck) {
        const savedKey = window.localStorage.getItem("gcm_agent_api_key") || "";
        const savedProvider = window.localStorage.getItem("gcm_agent_provider") || "";
        const savedModel = window.localStorage.getItem("gcm_agent_model") || "";

        const syncModelWithProvider = () => {
            const provider = providerSelect.value || "gemini";
            const selectedOption = modelSelect.options[modelSelect.selectedIndex];
            if (!selectedOption || selectedOption.dataset.provider !== provider) {
                const firstForProvider = Array.from(modelSelect.options).find((option) => option.dataset.provider === provider);
                if (firstForProvider) modelSelect.value = firstForProvider.value;
            }
        };

        if (savedKey) {
            keyInput.value = savedKey;
            rememberCheck.checked = true;
        }
        if (savedProvider) {
            providerSelect.value = savedProvider;
        }
        if (savedModel) {
            modelSelect.value = savedModel;
        }
        syncModelWithProvider();

        const persistConfig = () => {
            syncModelWithProvider();
            if (rememberCheck.checked) {
                window.localStorage.setItem("gcm_agent_api_key", keyInput.value);
                window.localStorage.setItem("gcm_agent_provider", providerSelect.value);
                window.localStorage.setItem("gcm_agent_model", modelSelect.value);
            } else {
                window.localStorage.removeItem("gcm_agent_api_key");
                window.localStorage.removeItem("gcm_agent_provider");
                window.localStorage.removeItem("gcm_agent_model");
            }
        };

        keyInput.addEventListener("input", persistConfig);
        providerSelect.addEventListener("change", persistConfig);
        modelSelect.addEventListener("change", persistConfig);
        rememberCheck.addEventListener("change", persistConfig);
    }

    document.querySelectorAll(".js-prompt-fill").forEach((button) => {
        button.addEventListener("click", () => {
            if (messageBox) {
                messageBox.value = button.dataset.prompt || "";
                messageBox.focus();
            }
        });
    });
});


document.addEventListener("DOMContentLoaded", () => {
    const geminiConfigForm = document.getElementById("geminiConfigForm");
    if (!geminiConfigForm) return;

    geminiConfigForm.addEventListener("submit", (event) => {
        event.preventDefault();
        const keyInput = document.getElementById("agentApiKey");
        const providerSelect = document.getElementById("agentProvider");
        const modelSelect = document.getElementById("agentModel");
        const rememberCheck = document.getElementById("rememberAgentConfig");

        if (!keyInput || !providerSelect || !modelSelect || !rememberCheck) return;
        if (rememberCheck.checked) {
            window.localStorage.setItem("gcm_agent_api_key", keyInput.value);
            window.localStorage.setItem("gcm_agent_provider", providerSelect.value);
            window.localStorage.setItem("gcm_agent_model", modelSelect.value);
            window.alert("Configuração salva neste navegador.");
        } else {
            window.localStorage.removeItem("gcm_agent_api_key");
            window.localStorage.removeItem("gcm_agent_provider");
            window.localStorage.removeItem("gcm_agent_model");
            window.alert("Configuração removida deste navegador.");
        }
    });
});
