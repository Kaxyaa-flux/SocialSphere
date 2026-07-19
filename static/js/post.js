/**
 * SocialSphere — Post Module
 * Handles image preview, character counter, and file upload interactions.
 */

document.addEventListener('DOMContentLoaded', () => {
    // ── Caption Character Counter ───────────────────────────────
    const captionTextarea = document.getElementById('post-caption');
    const captionCount = document.getElementById('caption-count');

    if (captionTextarea && captionCount) {
        const updateCount = () => {
            captionCount.textContent = captionTextarea.value.length;
        };
        captionTextarea.addEventListener('input', updateCount);
        updateCount(); // Initial count
    }

    // ── Create/Edit Page Image Upload ───────────────────────────
    const postImageUpload = document.getElementById('post-image-upload');
    const postImageInput = document.getElementById('post-image');
    const postImagePreview = document.getElementById('post-image-preview');
    const postUploadContent = document.getElementById('post-upload-content');
    const postImageRemove = document.getElementById('post-image-remove');

    if (postImageInput && postImagePreview) {
        postImageInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file) {
                showImagePreview(file, postImagePreview, postUploadContent, postImageRemove);
            }
        });

        if (postImageRemove) {
            postImageRemove.addEventListener('click', (e) => {
                e.stopPropagation();
                clearImagePreview(postImageInput, postImagePreview, postUploadContent, postImageRemove);
            });
        }
    }

    // ── Quick Post Image Upload (Home Feed) ─────────────────────
    const quickPostImage = document.getElementById('quick-post-image');
    const quickImagePreview = document.getElementById('quick-image-preview');
    const quickImagePreviewImg = document.getElementById('quick-image-preview-img');
    const quickImageRemove = document.getElementById('quick-image-remove');

    if (quickPostImage && quickImagePreview) {
        quickPostImage.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file && quickImagePreviewImg) {
                const reader = new FileReader();
                reader.onload = (event) => {
                    quickImagePreviewImg.src = event.target.result;
                    quickImagePreview.style.display = 'block';
                };
                reader.readAsDataURL(file);
            }
        });

        if (quickImageRemove) {
            quickImageRemove.addEventListener('click', () => {
                quickPostImage.value = '';
                quickImagePreview.style.display = 'none';
                quickImagePreviewImg.src = '';
            });
        }
    }
});

/**
 * Show image preview from a file input.
 */
function showImagePreview(file, previewImg, uploadContent, removeBtn) {
    const reader = new FileReader();
    reader.onload = (event) => {
        previewImg.src = event.target.result;
        previewImg.style.display = 'block';
        if (uploadContent) uploadContent.style.display = 'none';
        if (removeBtn) removeBtn.style.display = 'flex';
    };
    reader.readAsDataURL(file);
}

/**
 * Clear image preview and reset file input.
 */
function clearImagePreview(input, previewImg, uploadContent, removeBtn) {
    input.value = '';
    previewImg.src = '';
    previewImg.style.display = 'none';
    if (uploadContent) uploadContent.style.display = 'flex';
    if (removeBtn) removeBtn.style.display = 'none';
}
