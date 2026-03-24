/* Dashboard JavaScript - Load and display documents */

const API_BASE_URL = '';

async function loadDocuments() {
    try {
        const response = await fetch(`${API_BASE_URL}/api/documents/list`);
        const data = await response.json();

        const documentList = document.getElementById('document-list');

        if (!data.documents || data.documents.length === 0) {
            documentList.innerHTML = `
                <div style="grid-column: 1 / -1; text-align: center; padding: 40px;">
                    <p style="color: #999; font-size: 16px;">No documents uploaded yet</p>
                    <a href="/upload" class="btn mt-20">Upload Your First Document</a>
                </div>
            `;
            return;
        }

        documentList.innerHTML = data.documents.map(doc => `
            <div class="document-card" onclick="viewDocument('${doc.id}')">
                <h4>📄 ${escapeHtml(doc.filename)}</h4>
                <p>Uploaded: ${formatDate(doc.upload_date)}</p>
                <p>Size: ${formatFileSize(doc.file_size)}</p>
                <div class="document-card-actions">
                    <button class="btn btn-primary" onclick="event.stopPropagation(); viewDocument('${doc.id}')">View</button>
                    <button class="btn btn-danger" onclick="event.stopPropagation(); deleteDocument('${doc.id}', '${escapeHtml(doc.filename)}')">Delete</button>
                </div>
            </div>
        `).join('');

    } catch (error) {
        console.error('Error loading documents:', error);
        document.getElementById('document-list').innerHTML = `<p class="error">Failed to load documents. Please refresh the page.</p>`;
    }
}

function viewDocument(docId) {
    window.location.href = `/document/${docId}`;
}

async function deleteDocument(docId, filename) {
    if (!confirm(`Are you sure you want to delete "${filename}"?`)) {
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/api/documents/${docId}/delete`, {
            method: 'DELETE'
        });

        if (response.ok) {
            alert('Document deleted successfully');
            loadDocuments();
        } else {
            alert('Failed to delete document');
        }
    } catch (error) {
        console.error('Error deleting document:', error);
        alert('Error deleting document');
    }
}

function formatDate(isoDate) {
    const date = new Date(isoDate);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString();
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Load documents when page loads
document.addEventListener('DOMContentLoaded', loadDocuments);
