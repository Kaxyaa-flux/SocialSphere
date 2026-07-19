/**
 * SocialSphere — Settings Module
 * Handles tab switching and image preview on settings page.
 */

document.addEventListener('DOMContentLoaded', () => {
    // ── Tab Switching ───────────────────────────────────────────
    const tabs = document.querySelectorAll('.settings-tab');
    const panels = document.querySelectorAll('.settings-panel');

    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const targetTab = tab.dataset.tab;

            // Update tabs
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            // Update panels
            panels.forEach(panel => {
                panel.classList.remove('active');
                if (panel.id === `${targetTab}-panel`) {
                    panel.classList.add('active');
                }
            });
        });
    });

    // ── Profile Image Preview ───────────────────────────────────
    const profileImageInput = document.getElementById('edit-profile-image');
    const profileImagePreview = document.getElementById('profile-image-preview');

    if (profileImageInput && profileImagePreview) {
        profileImageInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (event) => {
                    profileImagePreview.src = event.target.result;
                };
                reader.readAsDataURL(file);
            }
        });
    }

    // ── Banner Image Preview ────────────────────────────────────
    const bannerImageInput = document.getElementById('edit-banner-image');
    const bannerImagePreview = document.getElementById('banner-image-preview');

    if (bannerImageInput && bannerImagePreview) {
        bannerImageInput.addEventListener('change', (e) => {
            const file = e.target.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = (event) => {
                    bannerImagePreview.src = event.target.result;
                };
                reader.readAsDataURL(file);
            }
        });
    }
});
