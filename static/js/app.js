// Research Assistant Frontend JavaScript

class ResearchAssistant {
    constructor() {
        this.initializeEventListeners();
        this.isResearching = false;
    }

    initializeEventListeners() {
        // Form submission
        document.getElementById('researchForm').addEventListener('submit', (e) => {
            e.preventDefault();
            this.startResearch();
        });

        // Clear button
        document.getElementById('clearBtn').addEventListener('click', () => {
            this.clearResults();
        });
    }

    async startResearch() {
        if (this.isResearching) return;

        const topic = document.getElementById('topic').value.trim();
        const depth = document.getElementById('depth').value;

        if (!topic) {
            this.showError('Please enter a research topic');
            return;
        }

        this.isResearching = true;
        this.showStatus('Initializing research workflow...');
        this.updateSubmitButton(true);

        try {
            const response = await fetch('/research', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    topic: topic,
                    depth: depth
                })
            });

            const data = await response.json();

            if (data.status === 'success') {
                this.showResults(data.result, topic, depth);
                this.showStatus('Research completed successfully!', 'success');
            } else {
                this.showError(data.error || 'An error occurred during research');
            }
        } catch (error) {
            console.error('Research error:', error);
            this.showError('Failed to connect to the research service');
        } finally {
            this.isResearching = false;
            this.updateSubmitButton(false);
        }
    }

    showStatus(message, type = 'info') {
        const statusCard = document.getElementById('statusCard');
        const statusText = document.getElementById('statusText');
        
        statusCard.style.display = 'block';
        statusText.textContent = message;
        
        // Update status styling
        statusText.className = '';
        if (type === 'success') {
            statusText.classList.add('status-success');
        } else if (type === 'error') {
            statusText.classList.add('status-error');
        } else if (type === 'warning') {
            statusText.classList.add('status-warning');
        }
    }

    showError(message) {
        this.showStatus(message, 'error');
        this.updateResultsContent(`
            <div class="alert alert-danger" role="alert">
                <i class="fas fa-exclamation-triangle"></i> ${message}
            </div>
        `);
    }

    showResults(result, topic, depth) {
        const formattedResult = this.formatResearchResult(result);
        
        this.updateResultsContent(`
            <div class="result-section">
                <h6><i class="fas fa-search"></i> Research Results</h6>
                <p><strong>Topic:</strong> ${topic}</p>
                <p><strong>Depth:</strong> ${depth}</p>
                <hr>
                <div class="research-content">
                    ${formattedResult}
                </div>
            </div>
        `);

        document.getElementById('clearBtn').style.display = 'block';
    }

    formatResearchResult(result) {
        // Convert plain text to formatted HTML
        let formatted = result
            .replace(/\n\n/g, '</p><p>')
            .replace(/\n/g, '<br>');
        
        // Add paragraph tags
        formatted = `<p>${formatted}</p>`;
        
        // Format headers (lines that end with :)
        formatted = formatted.replace(/^(.+):$/gm, '<h6>$1</h6>');
        
        // Format numbered lists
        formatted = formatted.replace(/^\d+\.\s+(.+)$/gm, '<li>$1</li>');
        formatted = formatted.replace(/(<li>.*<\/li>)/s, '<ol>$1</ol>');
        
        // Format bullet points
        formatted = formatted.replace(/^[-*]\s+(.+)$/gm, '<li>$1</li>');
        formatted = formatted.replace(/(<li>.*<\/li>)/s, '<ul>$1</ul>');
        
        return formatted;
    }

    updateResultsContent(content) {
        const resultsContent = document.getElementById('resultsContent');
        resultsContent.innerHTML = content;
    }

    updateSubmitButton(isLoading) {
        const submitBtn = document.getElementById('submitBtn');
        const icon = submitBtn.querySelector('i');
        const text = submitBtn.querySelector('span') || document.createElement('span');
        
        if (isLoading) {
            submitBtn.disabled = true;
            icon.className = 'fas fa-spinner fa-spin';
            text.textContent = ' Researching...';
            if (!submitBtn.querySelector('span')) {
                submitBtn.appendChild(text);
            }
        } else {
            submitBtn.disabled = false;
            icon.className = 'fas fa-search';
            text.textContent = ' Start Research';
        }
    }

    clearResults() {
        document.getElementById('resultsContent').innerHTML = `
            <div class="text-center text-muted">
                <i class="fas fa-search fa-3x mb-3"></i>
                <p>Enter a research topic to get started</p>
                <small>This assistant uses LangGraph for workflow orchestration and CrewAI for multi-agent research</small>
            </div>
        `;
        document.getElementById('clearBtn').style.display = 'none';
        document.getElementById('statusCard').style.display = 'none';
        document.getElementById('researchForm').reset();
    }

    // Utility method to show progress
    showProgress(steps) {
        const progressHtml = steps.map((step, index) => {
            const status = step.completed ? 'completed' : (step.active ? 'active' : '');
            return `<span class="progress-step ${status}">${index + 1}</span>`;
        }).join('');
        
        this.updateResultsContent(`
            <div class="text-center">
                <h6>Research Progress</h6>
                <div class="mb-3">
                    ${progressHtml}
                </div>
                <p class="text-muted">${steps.find(s => s.active)?.description || 'Processing...'}</p>
            </div>
        `);
    }
}

// Initialize the application when the page loads
document.addEventListener('DOMContentLoaded', () => {
    window.researchAssistant = new ResearchAssistant();
    
    // Add some helpful tips
    const topicInput = document.getElementById('topic');
    topicInput.addEventListener('focus', () => {
        if (!topicInput.value) {
            topicInput.placeholder = 'e.g., "Artificial Intelligence trends 2024"';
        }
    });
    
    topicInput.addEventListener('blur', () => {
        if (!topicInput.value) {
            topicInput.placeholder = 'Enter your research topic...';
        }
    });
});

// Add keyboard shortcuts
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to submit research
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        if (window.researchAssistant && !window.researchAssistant.isResearching) {
            window.researchAssistant.startResearch();
        }
    }
    
    // Escape to clear results
    if (e.key === 'Escape') {
        if (window.researchAssistant) {
            window.researchAssistant.clearResults();
        }
    }
});
