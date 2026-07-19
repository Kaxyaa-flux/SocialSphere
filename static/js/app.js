/**
 * SocialSphere — App Initialization
 * Initializes Lucide icons and auto-dismisses flash messages.
 */

document.addEventListener('DOMContentLoaded', () => {
    // Initialize Lucide Icons
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }

    // Auto-dismiss flash messages after 5 seconds
    const messagesContainer = document.getElementById('messages-container');
    if (messagesContainer) {
        const messages = messagesContainer.querySelectorAll('.message');
        messages.forEach((message, index) => {
            setTimeout(() => {
                message.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
                message.style.opacity = '0';
                message.style.transform = 'translateX(100%)';
                setTimeout(() => message.remove(), 300);
            }, 5000 + index * 500);
        });
    }

    // ── Global Scroll Animations ────────────────────────────────────
    const scrollObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                scrollObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        scrollObserver.observe(el);
    });
});

/**
 * Toggle post options menu dropdown.
 * Called from onclick in post_card.html template.
 */
function togglePostMenu(button) {
    const dropdown = button.nextElementSibling;
    const isActive = dropdown.classList.contains('active');

    // Close all other open dropdowns
    document.querySelectorAll('.post-menu-dropdown.active').forEach(d => {
        d.classList.remove('active');
    });

    if (!isActive) {
        dropdown.classList.add('active');
    }
}

// Close post menus when clicking outside
document.addEventListener('click', (e) => {
    if (!e.target.closest('.post-actions-menu')) {
        document.querySelectorAll('.post-menu-dropdown.active').forEach(d => {
            d.classList.remove('active');
        });
    }
});

/**
 * Get CSRF token from cookie for AJAX requests.
 */
function getCSRFToken() {
    const name = 'csrftoken';
    const cookies = document.cookie.split(';');
    for (let cookie of cookies) {
        cookie = cookie.trim();
        if (cookie.startsWith(name + '=')) {
            return decodeURIComponent(cookie.substring(name.length + 1));
        }
    }
    // Fallback: try getting from the meta tag or hidden input
    const csrfInput = document.querySelector('[name=csrfmiddlewaretoken]');
    return csrfInput ? csrfInput.value : '';
}
