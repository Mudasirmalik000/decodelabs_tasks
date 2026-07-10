document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const submitBtn = document.getElementById('submitBtn');
    const resultArea = document.getElementById('resultArea');
    const resultText = document.getElementById('resultText');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const data = {
            sepal_length: document.getElementById('sl').value,
            sepal_width: document.getElementById('sw').value,
            petal_length: document.getElementById('pl').value,
            petal_width: document.getElementById('pw').value,
        };

        submitBtn.textContent = 'ANALYZING...';
        submitBtn.disabled = true;
        resultArea.classList.add('hidden');

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });

            const result = await response.json();
            
            // Artificial delay to feel like "thinking"
            setTimeout(() => {
                if(result.success) {
                    resultText.textContent = result.prediction;
                    resultArea.classList.remove('hidden');
                } else {
                    resultText.textContent = "Error";
                    resultText.classList.replace('text-brandBlue', 'text-red-500');
                    resultArea.classList.remove('hidden');
                }
                submitBtn.textContent = 'RUN CLASSIFICATION';
                submitBtn.disabled = false;
            }, 500);

        } catch (err) {
            submitBtn.textContent = 'RUN CLASSIFICATION';
            submitBtn.disabled = false;
            alert('Failed to connect to the AI model.');
        }
    });

    // Guide Modal Logic
    const guideBtn = document.getElementById('guideBtn');
    const closeGuideBtn = document.getElementById('closeGuideBtn');
    const guideModal = document.getElementById('guideModal');

    guideBtn.addEventListener('click', () => {
        guideModal.classList.remove('-translate-x-[120%]');
        guideModal.classList.add('translate-x-0');
    });

    closeGuideBtn.addEventListener('click', () => {
        guideModal.classList.remove('translate-x-0');
        guideModal.classList.add('-translate-x-[120%]');
    });
});
