/**
 * SocialSphere — Likes Module
 * Handles AJAX like/unlike toggle on post cards.
 */

document.addEventListener('DOMContentLoaded', () => {
    document.addEventListener('click', async (e) => {
        const likeBtn = e.target.closest('.like-btn');
        if (!likeBtn) return;

        e.preventDefault();
        const postId = likeBtn.dataset.postId;
        if (!postId) return;

        try {
            const response = await fetch(`/like/toggle/${postId}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCSRFToken(),
                    'X-Requested-With': 'XMLHttpRequest',
                },
            });

            if (!response.ok) throw new Error('Failed to toggle like');

            const data = await response.json();

            if (data.success) {
                // Update all like buttons for this post (in case post appears multiple times)
                document.querySelectorAll(`.like-btn[data-post-id="${postId}"]`).forEach(btn => {
                    const icon = btn.querySelector('.icon-sm');
                    const count = btn.querySelector('.like-count');

                    if (data.liked) {
                        btn.classList.add('liked');
                        btn.setAttribute('aria-label', 'Unlike this post');
                        if (icon) icon.classList.add('icon-filled');
                    } else {
                        btn.classList.remove('liked');
                        btn.setAttribute('aria-label', 'Like this post');
                        if (icon) icon.classList.remove('icon-filled');
                    }

                    if (count) count.textContent = data.likes_count;
                });

                // Micro-animation
                likeBtn.style.transform = 'scale(1.2)';
                setTimeout(() => {
                    likeBtn.style.transform = 'scale(1)';
                }, 200);
            }
        } catch (error) {
            console.error('Like toggle error:', error);
        }
    });
});
