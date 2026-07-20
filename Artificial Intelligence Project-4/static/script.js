document.addEventListener('DOMContentLoaded', () => {
    // --- State ---
    let activeFile = null;
    let activePath = 'ocr';

    // --- Elements ---
    const uploadZone    = document.getElementById('uploadZone');
    const imageInput    = document.getElementById('imageInput');
    const browseBtn     = document.getElementById('browseBtn');
    const imagePreview  = document.getElementById('imagePreview');
    const previewWrap   = document.getElementById('imagePreviewWrapper');
    const clearBtn      = document.getElementById('clearBtn');
    const runBtn        = document.getElementById('runBtn');
    const resultsArea   = document.getElementById('resultsArea');
    const ocrResults    = document.getElementById('ocrResults');
    const detectResults = document.getElementById('detectResults');
    const guideBtn      = document.getElementById('guideBtn');
    const closeGuideBtn = document.getElementById('closeGuideBtn');
    const guideModal    = document.getElementById('guideModal');
    const pathBtns      = document.querySelectorAll('.path-btn');

    // --- Path Selector ---
    pathBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            pathBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            activePath = btn.dataset.path;
            hideResults();
        });
    });

    // --- Guide Modal ---
    guideBtn.addEventListener('click', () => guideModal.classList.add('open'));
    closeGuideBtn.addEventListener('click', () => guideModal.classList.remove('open'));

    // --- Upload Logic ---
    browseBtn.addEventListener('click', (e) => { e.stopPropagation(); imageInput.click(); });
    uploadZone.addEventListener('click', () => { if (!activeFile) imageInput.click(); });

    uploadZone.addEventListener('dragover', (e) => { e.preventDefault(); uploadZone.classList.add('dragover'); });
    uploadZone.addEventListener('dragleave', () => uploadZone.classList.remove('dragover'));
    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('dragover');
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) setFile(file);
    });

    imageInput.addEventListener('change', () => {
        if (imageInput.files[0]) setFile(imageInput.files[0]);
    });

    clearBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        clearFile();
        hideResults();
    });

    function setFile(file) {
        activeFile = file;
        const reader = new FileReader();
        reader.onload = (e) => {
            imagePreview.src = e.target.result;
            previewWrap.classList.remove('hidden');
        };
        reader.readAsDataURL(file);
        runBtn.disabled = false;
        hideResults();
    }

    function clearFile() {
        activeFile = null;
        imageInput.value = '';
        imagePreview.src = '';
        previewWrap.classList.add('hidden');
        runBtn.disabled = true;
    }

    function hideResults() {
        resultsArea.classList.add('hidden');
        ocrResults.classList.add('hidden');
        detectResults.classList.add('hidden');
    }

    // --- Run Pipeline ---
    runBtn.addEventListener('click', async () => {
        if (!activeFile) return;

        runBtn.disabled = true;
        runBtn.classList.add('loading');
        runBtn.textContent = 'Processing...';
        hideResults();

        const formData = new FormData();
        formData.append('image', activeFile);

        const endpoint = activePath === 'ocr' ? '/ocr' : '/detect';

        try {
            const res = await fetch(endpoint, { method: 'POST', body: formData });
            let data;
            try {
                data = await res.json();
            } catch {
                alert(`Server error (HTTP ${res.status}). Check the terminal for details.`);
                return;
            }

            if (!data.success) {
                alert('Error: ' + (data.error || 'Unknown error'));
            } else {
                activePath === 'ocr' ? renderOcr(data) : renderDetect(data);
                resultsArea.classList.remove('hidden');
                resultsArea.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        } catch (err) {
            alert('Connection error. Make sure the Flask server is running on port 5003.');
        } finally {
            runBtn.disabled = false;
            runBtn.classList.remove('loading');
            runBtn.innerHTML = `<svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg> Run Pipeline`;
        }
    });

    // --- Render OCR ---
    function renderOcr(data) {
        ocrResults.classList.remove('hidden');

        const demoTag = document.getElementById('demoTag');
        data.demo ? demoTag.classList.remove('hidden') : demoTag.classList.add('hidden');

        const stepsList = document.getElementById('stepsList');
        stepsList.innerHTML = '';
        (data.steps || []).forEach(step => {
            const statusClass = step.status.toLowerCase().replace(' ', '_');
            stepsList.innerHTML += `
                <div class="step-item">
                    <span class="step-number">Step ${step.step}</span>
                    <span class="step-label">${step.label}</span>
                    <span class="step-status ${statusClass === 'unavailable' ? 'unavailable' : statusClass}">${step.status}</span>
                </div>
            `;
        });

        document.getElementById('extractedText').textContent = data.text || '[No output]';

        const procWrap = document.getElementById('processedImgWrapper');
        if (data.processed_image) {
            document.getElementById('processedImg').src = 'data:image/png;base64,' + data.processed_image;
            procWrap.classList.remove('hidden');
        } else {
            procWrap.classList.add('hidden');
        }
    }

    // --- Render Detection ---
    function renderDetect(data) {
        detectResults.classList.remove('hidden');

        const demoTag = document.getElementById('demoTagDetect');
        data.demo ? demoTag.classList.remove('hidden') : demoTag.classList.add('hidden');

        const cards = document.getElementById('detectionCards');
        cards.innerHTML = '';

        const allItems = data.all_simulated || data.detections.map(d => ({...d, pass: true}));
        allItems.forEach(item => {
            const pass = item.pass !== false;
            cards.innerHTML += `
                <div class="detection-card ${pass ? '' : 'fail'}">
                    <span class="detection-label">${item.label}</span>
                    <span class="detection-score">${item.confidence}%</span>
                    <span class="detection-verdict ${pass ? 'verdict-pass' : 'verdict-fail'}">${pass ? 'PASS' : 'FAIL'}</span>
                </div>
            `;
        });

        const annWrap = document.getElementById('annotatedImgWrapper');
        if (data.annotated_image) {
            document.getElementById('annotatedImg').src = 'data:image/jpeg;base64,' + data.annotated_image;
            annWrap.classList.remove('hidden');
        } else {
            annWrap.classList.add('hidden');
        }
    }
});
