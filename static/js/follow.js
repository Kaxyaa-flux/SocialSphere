/**
 * SocialSphere — Follow Module
 * Handles AJAX follow/unfollow toggle on user cards and profile pages.
 */

document.addEventListener('DOMContentLoaded', () => {
    document.addEventListener('click', async (e) => {
        const followBtn = e.target.closest('.follow-btn');
        if (!followBtn) return;

        e.preventDefault();
        const userId = followBtn.dataset.userId;
        if (!userId) return;

        try {
            const response = await fetch(`/follow/toggle/${userId}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCSRFToken(),
                    'X-Requested-With': 'XMLHttpRequest',
                },
            });

            if (!response.ok) throw new Error('Failed to toggle follow');

            const data = await response.json();

            if (data.success) {
                // Update all follow buttons for this user
                document.querySelectorAll(`.follow-btn[data-user-id="${userId}"]`).forEach(btn => {
                    if (data.is_following) {
                        btn.textContent = 'Following';
                        btn.classList.remove('btn-primary');
                        btn.classList.add('btn-outline');
                    } else {
                        btn.textContent = 'Follow';
                        btn.classList.remove('btn-outline');
                        btn.classList.add('btn-primary');
                    }
                });

                // Update followers count on profile page
                const followersCount = document.getElementById('followers-count');
                if (followersCount) {
                    followersCount.textContent = data.followers_count;
                }
            }
        } catch (error) {
            console.error('Follow toggle error:', error);
        }
    });
});
