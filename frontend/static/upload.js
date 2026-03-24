/* Upload JavaScript - Handle document upload and processing */

const API_BASE_URL = '';
let selectedFile = null;

const uploadBox = document.getElementById('upload-box');
const fileInput = document.getElementById('file-input');
const fileInputBtn = document.getElementById('file-input-btn');
const uploadBtn = document.getElementById('upload-btn');
const fileName = document.getElementById('file-name');
const fileSize = document.getElementById('file-size');
const uploadInfo = document.getElementById('upload-info');
const progressContainer = document.getElementById('progress-container');
const resultContainer = document.getElementById('result-container');
const errorContainer = document.getElementById('error-container');
const errorMessage = document.getElementById('error-message');

// File input handling
fileInputBtn.addEventListener('click', () => fileInput.click());

fileInput.addEventListener('change', (e) => {
    selectedFile = e.target.files[0];
    if (selectedFile) {
        displayFileInfo();
    }
});

// Drag and drop
uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.classList.add('drag-over');
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.classList.remove('drag-over');
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.classList.remove('drag-over');
    selectedFile = e.dataTransfer.files[0];
    if (selectedFile) {
        displayFileInfo();
    }
});

function displayFileInfo() {
    fileName.textContent = selectedFile.name;
    fileSize.textContent = formatFileSize(selectedFile.size);
    uploadBox.style.display = 'none';
    uploadInfo.style.display = 'block';
}

uploadBtn.addEventListener('click', uploadDocument);

async function uploadDocument() {
    if (!selectedFile) {
        alert('Please select a file');
        return;
    }

    uploadInfo.style.display = 'none';
    progressContainer.style.display = 'block';
    errorContainer.style.display = 'none';
    resultContainer.style.display = 'none';

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        const xhr = new XMLHttpRequest();

        xhr.upload.addEventListener('progress', (e) => {
            if (e.lengthComputable) {
                const percentComplete = (e.loaded / e.total) * 100;
                document.getElementById('progress-fill').style.width = percentComplete + '%';
            }
        });

        xhr.addEventListener('load', () => {
            if (xhr.status === 200) {
                const response = JSON.parse(xhr.responseText);
                handleUploadSuccess(response);
            } else {
                const error = JSON.parse(xhr.responseText);
                handleUploadError(error.error || 'Upload failed');
            }
        });

        xhr.addEventListener('error', () => {
            handleUploadError('Upload failed. Please try again.');
        });

        xhr.open('POST', `${API_BASE_URL}/api/documents/upload`);
        xhr.send(formData);

    } catch (error) {
        handleUploadError(error.message);
    }
}

function handleUploadSuccess(response) {
    progressContainer.style.display = 'none';
    resultContainer.style.display = 'block';

    const viewBtn = document.getElementById('view-analysis-btn');
    viewBtn.href = `/document/${response.document_id}`;

    // Store document ID for reference
    sessionStorage.setItem('lastDocumentId', response.document_id);
}

function handleUploadError(error) {
    progressContainer.style.display = 'none';
    errorContainer.style.display = 'block';
    errorMessage.textContent = error;
}

function resetUploadForm() {
    selectedFile = null;
    fileInput.value = '';
    uploadBox.style.display = 'block';
    uploadInfo.style.display = 'none';
    errorContainer.style.display = 'none';
    progressContainer.style.display = 'none';
    resultContainer.style.display = 'none';
    document.getElementById('progress-fill').style.width = '0%';
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}
