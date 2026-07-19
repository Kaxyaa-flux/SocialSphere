/**
 * SocialSphere — Search Module
 * Handles live search with debounce.
 */

document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('search-page-input');

    if (searchInput) {
        // Focus the search input on page load
        searchInput.focus();

        // Submit search form on Enter
        searchInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.target.closest('form').submit();
            }
        });
    }

    // Navbar search submit on Enter
    const navSearchInput = document.getElementById('search-input');
    if (navSearchInput) {
        navSearchInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.target.closest('form').submit();
            }
        });
    }
});
