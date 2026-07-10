document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chatForm');
    const userInput = document.getElementById('userInput');
    const chatBox = document.getElementById('chatBox');
    const typingIndicator = document.getElementById('typingIndicator');
    const submitBtn = chatForm.querySelector('button');
    const suggestionChips = document.querySelectorAll('.suggestion-chip');

    // Handle suggestion chip clicks
    suggestionChips.forEach(chip => {
        chip.addEventListener('click', () => {
            // Remove the emoji and whitespace
            const text = chip.textContent.replace('✨', '').trim();
            userInput.value = text;
            chatForm.dispatchEvent(new Event('submit', { cancelable: true }));
        });
    });

    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const message = userInput.value.trim();
        if (!message) return;

        // Append user message
        appendMessage('user', message);
        userInput.value = '';
        
        // Disable input while waiting
        userInput.disabled = true;
        submitBtn.disabled = true;
        
        // Show typing indicator
        typingIndicator.classList.remove('hidden');
        typingIndicator.classList.add('flex');
        chatBox.scrollTop = chatBox.scrollHeight;

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ message: message })
            });

            if (!response.ok) throw new Error("Network error");
            const data = await response.json();
            
            // Artificial delay to make it feel "conversational"
            setTimeout(() => {
                typingIndicator.classList.add('hidden');
                typingIndicator.classList.remove('flex');
                appendMessage('bot', data.response);
                
                // Re-enable input
                userInput.disabled = false;
                submitBtn.disabled = false;
                userInput.focus();
            }, 500);

        } catch (err) {
            typingIndicator.classList.add('hidden');
            typingIndicator.classList.remove('flex');
            appendMessage('bot', "Connection lost to Logic Engine.");
            userInput.disabled = false;
            submitBtn.disabled = false;
        }
    });

    function appendMessage(sender, text) {
        const wrapper = document.createElement('div');
        wrapper.className = `flex items-start chat-message ${sender === 'user' ? 'justify-end' : ''}`;
        
        if (sender === 'bot') {
            wrapper.innerHTML = `
                <div class="w-8 h-8 bg-surface border border-borderLight rounded-full flex-shrink-0 flex items-center justify-center mt-1">
                    <svg class="w-4 h-4 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
                </div>
                <div class="ml-3 bg-botBubble p-4 rounded-2xl rounded-tl-none shadow-sm border border-borderLight text-textMain max-w-[80%] leading-relaxed text-sm">
                    ${text}
                </div>
            `;
        } else {
            wrapper.innerHTML = `
                <div class="mr-3 bg-userBubble p-4 rounded-2xl rounded-tr-none border border-slate-200 text-textMain max-w-[80%] leading-relaxed text-sm">
                    ${text}
                </div>
            `;
        }
        
        chatBox.appendChild(wrapper);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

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
