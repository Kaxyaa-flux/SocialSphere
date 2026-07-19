/**
 * SocialSphere — Navbar Module
 * Handles mobile menu toggle and active link highlighting.
 */

document.addEventListener('DOMContentLoaded', () => {
    const navbarToggle = document.getElementById('navbar-toggle');
    const navbarLinks = document.getElementById('navbar-links');
    const toggleIconMenu = document.getElementById('toggle-icon-menu');
    const toggleIconClose = document.getElementById('toggle-icon-close');

    if (navbarToggle && navbarLinks) {
        navbarToggle.addEventListener('click', () => {
            const isOpen = navbarLinks.classList.toggle('active');
            navbarToggle.setAttribute('aria-expanded', isOpen);

            if (toggleIconMenu && toggleIconClose) {
                toggleIconMenu.classList.toggle('toggle-icon-hidden', isOpen);
                toggleIconClose.classList.toggle('toggle-icon-hidden', !isOpen);
            }
        });

        // Close mobile menu when clicking a nav link
        navbarLinks.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', () => {
                navbarLinks.classList.remove('active');
                navbarToggle.setAttribute('aria-expanded', 'false');
                if (toggleIconMenu && toggleIconClose) {
                    toggleIconMenu.classList.remove('toggle-icon-hidden');
                    toggleIconClose.classList.add('toggle-icon-hidden');
                }
            });
        });
    }

    // Highlight active nav link based on current URL
    const currentPath = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(link => {
        const href = link.getAttribute('href');
        if (href === currentPath || (href === '/' && currentPath === '/')) {
            link.classList.add('active');
        }
    });

    // Disappearing Scrolling Header Logic
    const navbar = document.getElementById('navbar');
    let lastScrollY = window.scrollY;

    if (navbar) {
        window.addEventListener('scroll', () => {
            // Only hide header on screens where it's not opened as a mobile menu
            if (navbarLinks && navbarLinks.classList.contains('active')) {
                return;
            }
            
            const currentScrollY = window.scrollY;
            
            if (currentScrollY > lastScrollY && currentScrollY > 50) {
                // Scrolling down - hide navbar
                navbar.classList.add('navbar--hidden');
            } else {
                // Scrolling up - show navbar
                navbar.classList.remove('navbar--hidden');
            }
            
            lastScrollY = currentScrollY;
        }, { passive: true });
    }
});
