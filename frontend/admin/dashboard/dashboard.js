/**
 * Admin Dashboard JavaScript
 */

const API_BASE_URL = 'http://localhost:8000/api';

class AdminDashboard {
    constructor() {
        this.currentSection = 'overview';
        this.initializeEventListeners();
        this.loadSystemStatus();
        this.loadIntents();
        this.loadTools();
    }

    initializeEventListeners() {
        // Navigation
        document.querySelectorAll('.nav-item').forEach(item => {
            item.addEventListener('click', (e) => {
                e.preventDefault();
                const section = item.getAttribute('data-section');
                this.switchSection(section);
            });
        });

        // Intent testing
        document.getElementById('testIntentBtn').addEventListener('click', () => {
            this.testIntent();
        });

        // RAG ingestion
        document.getElementById('ingestBtn').addEventListener('click', () => {
            this.ingestDocument();
        });

        // RAG search
        document.getElementById('searchBtn').addEventListener('click', () => {
            this.searchDocuments();
        });
    }

    switchSection(section) {
        // Update navigation
        document.querySelectorAll('.nav-item').forEach(item => {
            item.classList.remove('active');
        });
        document.querySelector(`[data-section="${section}"]`).classList.add('active');

        // Update content
        document.querySelectorAll('.section').forEach(sec => {
            sec.classList.remove('active');
        });
        document.getElementById(section).classList.add('active');

        // Update title
        document.getElementById('sectionTitle').textContent =
            section.charAt(0).toUpperCase() + section.slice(1);

        this.currentSection = section;
    }

    async loadSystemStatus() {
        try {
            // Check Intent service
            const intentHealth = await fetch(`${API_BASE_URL}/intent/health`);
            const intentData = await intentHealth.json();
            this.updateStatus('intentStatus', intentData.status === 'healthy');

            // Check RAG service
            const ragHealth = await fetch(`${API_BASE_URL}/rag/health`);
            const ragData = await ragHealth.json();
            this.updateStatus('ragStatus', ragData.status === 'healthy');

            // Check Tools service
            const toolsHealth = await fetch(`${API_BASE_URL}/tools/health`);
            const toolsData = await toolsHealth.json();
            this.updateStatus('toolsStatus', toolsData.status === 'healthy');

            // Check Chat/LLM service
            const chatHealth = await fetch(`${API_BASE_URL}/chat/health`);
            const chatData = await chatHealth.json();
            this.updateStatus('llmStatus', chatData.status === 'healthy');

        } catch (error) {
            console.error('Error loading system status:', error);
        }
    }

    updateStatus(elementId, isHealthy) {
        const element = document.getElementById(elementId);
        element.textContent = isHealthy ? 'Healthy' : 'Unhealthy';
        element.className = `status-badge ${isHealthy ? 'healthy' : 'unhealthy'}`;
    }

    async loadIntents() {
        try {
            const response = await fetch(`${API_BASE_URL}/intent/intents`);
            const data = await response.json();

            document.getElementById('totalIntents').textContent = data.count;

            const intentsList = document.getElementById('intentsList');
            intentsList.innerHTML = '';

            data.intents.forEach(intent => {
                const tag = document.createElement('div');
                tag.className = 'intent-tag';
                tag.textContent = intent.replace(/_/g, ' ');
                intentsList.appendChild(tag);
            });
        } catch (error) {
            console.error('Error loading intents:', error);
        }
    }

    async loadTools() {
        try {
            const response = await fetch(`${API_BASE_URL}/tools/list`);
            const data = await response.json();

            document.getElementById('totalTools').textContent = data.count;

            const toolsList = document.getElementById('toolsList');
            toolsList.innerHTML = '';

            data.tools.forEach(tool => {
                const tag = document.createElement('div');
                tag.className = 'tool-tag';
                tag.textContent = tool.replace(/_/g, ' ');
                toolsList.appendChild(tag);
            });
        } catch (error) {
            console.error('Error loading tools:', error);
        }
    }

    async testIntent() {
        const input = document.getElementById('intentTestInput');
        const text = input.value.trim();

        if (!text) return;

        try {
            const response = await fetch(`${API_BASE_URL}/intent/classify`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ text })
            });

            const data = await response.json();

            const resultDiv = document.getElementById('intentResult');
            resultDiv.innerHTML = `
                <h4>Classification Result:</h4>
                <p><strong>Intent:</strong> ${data.intent.replace(/_/g, ' ')}</p>
                <p><strong>Confidence:</strong> ${(data.confidence * 100).toFixed(2)}%</p>
            `;
        } catch (error) {
            console.error('Error testing intent:', error);
            document.getElementById('intentResult').innerHTML =
                `<p style="color: var(--danger);">Error: ${error.message}</p>`;
        }
    }

    async ingestDocument() {
        const textarea = document.getElementById('documentText');
        const text = textarea.value.trim();

        if (!text) return;

        try {
            const response = await fetch(`${API_BASE_URL}/rag/ingest`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    documents: [text],
                    collection_name: 'knowledge_base'
                })
            });

            const data = await response.json();

            const resultDiv = document.getElementById('ingestResult');
            if (data.success) {
                resultDiv.innerHTML = `
                    <p style="color: var(--success);">✓ Successfully ingested ${data.num_documents} document(s)</p>
                `;
                textarea.value = '';
            } else {
                resultDiv.innerHTML = `
                    <p style="color: var(--danger);">✗ ${data.message}</p>
                `;
            }
        } catch (error) {
            console.error('Error ingesting document:', error);
            document.getElementById('ingestResult').innerHTML =
                `<p style="color: var(--danger);">Error: ${error.message}</p>`;
        }
    }

    async searchDocuments() {
        const input = document.getElementById('searchQuery');
        const query = input.value.trim();

        if (!query) return;

        try {
            const response = await fetch(
                `${API_BASE_URL}/rag/search?query=${encodeURIComponent(query)}&limit=5`
            );

            const data = await response.json();

            const resultsDiv = document.getElementById('searchResults');

            if (data.documents && data.documents.length > 0) {
                resultsDiv.innerHTML = '<h4>Search Results:</h4>';
                data.documents.forEach((doc, index) => {
                    const score = data.relevance_scores[index];
                    resultsDiv.innerHTML += `
                        <div style="margin: 12px 0; padding: 12px; background: var(--background); border-radius: 8px;">
                            <p><strong>Score:</strong> ${score.toFixed(4)}</p>
                            <p>${doc}</p>
                        </div>
                    `;
                });
            } else {
                resultsDiv.innerHTML = '<p>No results found.</p>';
            }
        } catch (error) {
            console.error('Error searching documents:', error);
            document.getElementById('searchResults').innerHTML =
                `<p style="color: var(--danger);">Error: ${error.message}</p>`;
        }
    }
}

// Initialize dashboard
document.addEventListener('DOMContentLoaded', () => {
    new AdminDashboard();
});
