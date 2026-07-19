/**
 * SocialSphere — Profile Module
 * Handles tab switching on the profile page.
 */

document.addEventListener('DOMContentLoaded', () => {
    const profileTabs = document.querySelectorAll('.profile-tab');

    profileTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // Remove active from all tabs
            profileTabs.forEach(t => t.classList.remove('active'));
            // Add active to clicked tab
            tab.classList.add('active');
        });
    });
});
