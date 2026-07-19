/**
 * SocialSphere — Feed Module
 * Handles feed-specific interactions.
 */

document.addEventListener('DOMContentLoaded', () => {
    // Auto-expand create post textarea on focus
    const createTextarea = document.querySelector('.create-post-input-wrapper .form-textarea');
    if (createTextarea) {
        createTextarea.addEventListener('focus', () => {
            createTextarea.style.minHeight = '80px';
        });

        createTextarea.addEventListener('blur', () => {
            if (!createTextarea.value.trim()) {
                createTextarea.style.minHeight = '60px';
            }
        });
    }
});
