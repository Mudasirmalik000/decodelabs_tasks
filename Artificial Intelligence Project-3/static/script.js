document.addEventListener('DOMContentLoaded', () => {
    // Initialize Choices.js
    const selectElement = document.getElementById('skillsSelect');
    const choices = new Choices(selectElement, {
        removeItemButton: true,
        placeholder: true,
        placeholderValue: "Search and select skills...",
        searchPlaceholderValue: "Search catalog...",
        itemSelectText: '',
        shouldSort: false
    });

    const analyzeBtn = document.getElementById('analyzeBtn');
    const errorMsg = document.getElementById('errorMsg');
    const cardsContainer = document.getElementById('cardsContainer');
    const resultsHeader = document.getElementById('resultsHeader');

    const fetchRecommendations = async () => {
        // Get selected values from Choices.js and join them as a comma-separated string
        const selectedValues = choices.getValue(true);
        
        if (!selectedValues || selectedValues.length === 0) {
            errorMsg.textContent = "Please select at least one skill from the catalog.";
            return;
        }
        
        const skillsString = selectedValues.join(', ');
        
        errorMsg.textContent = "";
        analyzeBtn.textContent = "Analyzing...";
        analyzeBtn.disabled = true;

        try {
            const response = await fetch('/recommend', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ skills: skillsString })
            });

            if (!response.ok) {
                throw new Error("Failed to fetch recommendations.");
            }

            const data = await response.json();
            displayResults(data.recommendations);
        } catch (error) {
            errorMsg.textContent = "An error occurred while connecting to the AI Engine.";
        } finally {
            analyzeBtn.textContent = "Analyze";
            analyzeBtn.disabled = false;
        }
    };

    const displayResults = (recommendations) => {
        cardsContainer.innerHTML = '';
        resultsHeader.classList.remove('hidden');

        recommendations.forEach((rec, index) => {
            const card = document.createElement('div');
            card.className = 'card';
            // Staggered animation
            card.style.animationDelay = `${index * 0.15}s`;

            card.innerHTML = `
                <div class="card-info">
                    <h3>${rec.role}</h3>
                    <p>Matched against: ${rec.matched_skills}</p>
                </div>
                <div class="card-score">
                    <span class="score-circle">${rec.score}%</span>
                    <span class="score-label">Alignment</span>
                </div>
            `;
            cardsContainer.appendChild(card);
        });
    };

    analyzeBtn.addEventListener('click', fetchRecommendations);

    // Guide Modal Logic
    const guideBtn = document.getElementById('guideBtn');
    const closeGuideBtn = document.getElementById('closeGuideBtn');
    const guideModal = document.getElementById('guideModal');

    guideBtn.addEventListener('click', () => {
        guideModal.style.transform = 'translateX(0)';
    });

    closeGuideBtn.addEventListener('click', () => {
        guideModal.style.transform = 'translateX(-120%)';
    });
});
