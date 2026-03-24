/* Document Analysis JavaScript - Display analysis results and Q&A */

const API_BASE_URL = '';
let currentDocId = null;
let currentDocument = null;

// Get document ID from URL
function getDocIdFromUrl() {
    const urlParts = window.location.pathname.split('/');
    return urlParts[urlParts.length - 1];
}

async function loadDocument() {
    currentDocId = getDocIdFromUrl();

    try {
        const response = await fetch(`${API_BASE_URL}/api/documents/${currentDocId}`);
        if (!response.ok) {
            throw new Error('Document not found');
        }

        currentDocument = await response.json();
        displayDocumentInfo();
        displayAnalysis();

    } catch (error) {
        console.error('Error loading document:', error);
        document.querySelector('main').innerHTML = `
            <div style="text-align: center; padding: 40px;">
                <h2>Document Not Found</h2>
                <p>The document you're looking for could not be found.</p>
                <a href="/" class="btn mt-20">Go Back to Dashboard</a>
            </div>
        `;
    }
}

function displayDocumentInfo() {
    document.getElementById('doc-filename').textContent = escapeHtml(currentDocument.filename);
    document.getElementById('upload-date').textContent = formatDate(currentDocument.upload_date);
}

function displayAnalysis() {
    // Summary
    const summaryContent = document.getElementById('summary-content');
    if (currentDocument.summary && Object.keys(currentDocument.summary).length > 0) {
        summaryContent.innerHTML = `
            <div class="summary-display">
                ${currentDocument.summary.one_line_summary ? `
                    <div style="margin-bottom: 20px; padding: 15px; background-color: #e3f2fd; border-radius: 5px; border-left: 4px solid var(--primary-color);">
                        <strong>Quick Summary:</strong> ${escapeHtml(currentDocument.summary.one_line_summary)}
                    </div>
                ` : ''}
                
                ${currentDocument.summary.plain_language_summary ? `
                    <div style="margin-bottom: 20px;">
                        <strong>What This Document Means:</strong>
                        <p>${escapeHtml(currentDocument.summary.plain_language_summary)}</p>
                    </div>
                ` : ''}

                ${currentDocument.summary.key_clause_names && currentDocument.summary.key_clause_names.length > 0 ? `
                    <div style="margin-bottom: 20px;">
                        <strong>Key Clauses:</strong>
                        <ul style="list-style-position: inside;">
                            ${currentDocument.summary.key_clause_names.map(clause => 
                                `<li>${escapeHtml(clause)}</li>`
                            ).join('')}
                        </ul>
                    </div>
                ` : ''}

                ${currentDocument.summary.party_obligations ? `
                    <div>
                        <strong>Obligations:</strong>
                        <p>${escapeHtml(currentDocument.summary.party_obligations)}</p>
                    </div>
                ` : ''}
            </div>
        `;
    } else {
        summaryContent.innerHTML = '<p class="text-center" style="color: #999;">No summary available</p>';
    }

    // Risk Analysis
    const risksContent = document.getElementById('risks-content');
    if (currentDocument.risk_analysis && currentDocument.risk_analysis.identified_risks && currentDocument.risk_analysis.identified_risks.length > 0) {
        risksContent.innerHTML = `
            <div class="risks-display">
                ${currentDocument.risk_analysis.overall_risk_assessment ? `
                    <div style="margin-bottom: 20px; padding: 15px; border-radius: 5px; 
                        ${currentDocument.risk_analysis.overall_risk_assessment === 'high' ? 'background-color: #ffcdd2; border-left: 4px solid var(--danger-color);' : 
                          currentDocument.risk_analysis.overall_risk_assessment === 'medium' ? 'background-color: #ffe0b2; border-left: 4px solid var(--warning-color);' : 
                          'background-color: #c8e6c9; border-left: 4px solid var(--success-color);'}">
                        <strong>Overall Risk Level: </strong>
                        <span class="severity severity-${currentDocument.risk_analysis.overall_risk_assessment}">
                            ${currentDocument.risk_analysis.overall_risk_assessment.toUpperCase()}
                        </span>
                    </div>
                ` : ''}

                <strong>Identified Risks:</strong>
                ${currentDocument.risk_analysis.identified_risks.map(risk => `
                    <div style="margin: 15px 0; padding: 15px; border-radius: 5px; border-left: 4px solid;">
                        <div style="display: flex; justify-content: space-between; align-items: start;">
                            <strong>${escapeHtml(risk.risk || 'Risk')}</strong>
                            ${risk.severity ? `<span class="severity severity-${risk.severity}">${risk.severity.toUpperCase()}</span>` : ''}
                        </div>
                        ${risk.explanation ? `<p style="margin: 10px 0 0 0; color: #666;">${escapeHtml(risk.explanation)}</p>` : ''}
                    </div>
                `).join('')}

                ${currentDocument.risk_analysis.recommendations && currentDocument.risk_analysis.recommendations.length > 0 ? `
                    <div style="margin-top: 20px; padding: 15px; background-color: #e8f5e9; border-radius: 5px;">
                        <strong>Recommendations:</strong>
                        <ul style="list-style-position: inside; margin-top: 10px;">
                            ${currentDocument.risk_analysis.recommendations.map(rec => 
                                `<li>${escapeHtml(rec)}</li>`
                            ).join('')}
                        </ul>
                    </div>
                ` : ''}
            </div>
        `;
    } else {
        risksContent.innerHTML = '<p class="text-center" style="color: #999;">No risks identified</p>';
    }

    // Term Explanations
    const termsContent = document.getElementById('terms-content');
    if (currentDocument.term_explanations && currentDocument.term_explanations.term_explanations && Object.keys(currentDocument.term_explanations.term_explanations).length > 0) {
        const explanations = currentDocument.term_explanations.term_explanations;
        
        let termsHtml = '<div class="terms-display">';
        
        for (const [term, explanation] of Object.entries(explanations)) {
            termsHtml += `
                <div style="margin-bottom: 20px; padding: 15px; background-color: #f9f9f9; border-radius: 5px; border-left: 4px solid var(--secondary-color);">
                    <strong style="color: var(--primary-color); font-size: 16px;">${escapeHtml(term)}</strong>
                    <p style="margin: 10px 0 0 0; line-height: 1.6;">${escapeHtml(explanation)}</p>
                </div>
            `;
        }

        if (currentDocument.term_explanations.common_mistakes_to_avoid && currentDocument.term_explanations.common_mistakes_to_avoid.length > 0) {
            termsHtml += `
                <div style="margin-top: 20px; padding: 15px; background-color: #fff3cd; border-radius: 5px; border-left: 4px solid var(--warning-color);">
                    <strong>Common Mistakes to Avoid:</strong>
                    <ul style="list-style-position: inside; margin-top: 10px;">
                        ${currentDocument.term_explanations.common_mistakes_to_avoid.map(mistake => 
                            `<li>${escapeHtml(mistake)}</li>`
                        ).join('')}
                    </ul>
                </div>
            `;
        }

        termsHtml += '</div>';
        termsContent.innerHTML = termsHtml;
    } else {
        termsContent.innerHTML = '<p class="text-center" style="color: #999;">No term explanations available</p>';
    }

    // Action Items
    const actionsContent = document.getElementById('actions-content');
    if (currentDocument.action_items && currentDocument.action_items.length > 0) {
        actionsContent.innerHTML = `
            <div class="actions-display">
                ${currentDocument.action_items.map(item => `
                    <div style="margin-bottom: 15px; padding: 15px; background-color: #f9f9f9; border-radius: 5px; border-left: 4px solid 
                        ${item.priority === 'high' ? 'var(--danger-color)' : item.priority === 'medium' ? 'var(--warning-color)' : 'var(--success-color)'};
                    ">
                        <div style="display: flex; justify-content: space-between; align-items: start;">
                            <strong>${escapeHtml(item.action || item)}</strong>
                            ${item.priority ? `<span class="severity severity-${item.priority}">${item.priority.toUpperCase()}</span>` : ''}
                        </div>
                        ${item.deadline ? `<p style="margin: 10px 0 0 0; font-size: 13px; color: #666;">Deadline: ${escapeHtml(item.deadline)}</p>` : ''}
                    </div>
                `).join('')}
            </div>
        `;
    } else {
        actionsContent.innerHTML = '<p class="text-center" style="color: #999;">No action items</p>';
    }

    // Chat History
    displayChatHistory();
}

function displayChatHistory() {
    const qaHistory = document.getElementById('qa-history');
    
    if (currentDocument.chat_history && currentDocument.chat_history.length > 0) {
        qaHistory.innerHTML = currentDocument.chat_history.map(chat => `
            <div class="qa-item">
                <div class="qa-item-question">Q: ${escapeHtml(chat.question)}</div>
                <div class="qa-item-answer">A: ${escapeHtml(chat.answer)}</div>
                <small style="color: #999;">${formatDate(chat.timestamp)}</small>
            </div>
        `).join('');
    } else {
        qaHistory.innerHTML = '<p class="no-questions">No questions asked yet. Ask one above!</p>';
    }
}

async function askQuestion() {
    const input = document.getElementById('question-input');
    const question = input.value.trim();

    if (!question) {
        alert('Please enter a question');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/api/documents/${currentDocId}/ask`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ question })
        });

        if (!response.ok) {
            throw new Error('Failed to get answer');
        }

        const data = await response.json();

        // Add to chat history
        currentDocument.chat_history.push({
            question: question,
            answer: data.answer,
            timestamp: new Date().toISOString()
        });

        input.value = '';
        displayChatHistory();
        document.getElementById('question-input').focus();

    } catch (error) {
        console.error('Error asking question:', error);
        alert('Failed to get answer. Please try again.');
    }
}

function switchTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.style.display = 'none';
    });

    // Remove active class from all buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab
    document.getElementById(tabName).style.display = 'block';

    // Add active class to clicked button
    event.target.classList.add('active');
}

function formatDate(isoDate) {
    const date = new Date(isoDate);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// KeyboardEvent - Submit on Enter
document.addEventListener('DOMContentLoaded', () => {
    loadDocument();

    // Allow submitting question with Enter key
    const questionInput = document.getElementById('question-input');
    if (questionInput) {
        questionInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                askQuestion();
            }
        });
    }
});
