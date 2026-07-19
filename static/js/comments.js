/**
 * SocialSphere — Comments Module
 * Handles AJAX comment submission and deletion.
 */

document.addEventListener('DOMContentLoaded', () => {
    // ── Add Comment ─────────────────────────────────────────────
    const commentForm = document.getElementById('comment-form');

    if (commentForm) {
        commentForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            const postId = commentForm.dataset.postId;
            const contentInput = commentForm.querySelector('.comment-input');
            const content = contentInput.value.trim();

            if (!content) return;

            try {
                const formData = new FormData();
                formData.append('content', content);
                formData.append('csrfmiddlewaretoken', getCSRFToken());

                const response = await fetch(`/comment/add/${postId}/`, {
                    method: 'POST',
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                    },
                    body: formData,
                });

                if (!response.ok) throw new Error('Failed to add comment');

                const data = await response.json();

                if (data.success) {
                    // Remove "no comments" placeholder
                    const noComments = document.getElementById('no-comments');
                    if (noComments) noComments.remove();

                    // Create comment element
                    const commentHTML = createCommentHTML(data.comment);
                    const commentsList = document.getElementById('comments-list');
                    commentsList.insertAdjacentHTML('afterbegin', commentHTML);

                    // Update comment count
                    updateCommentCount(data.comments_count);

                    // Clear input
                    contentInput.value = '';

                    // Re-init Lucide icons for the new element
                    if (typeof lucide !== 'undefined') {
                        lucide.createIcons();
                    }
                }
            } catch (error) {
                console.error('Comment add error:', error);
            }
        });
    }

    // ── Delete Comment ──────────────────────────────────────────
    document.addEventListener('click', async (e) => {
        const deleteBtn = e.target.closest('.comment-delete-btn');
        if (!deleteBtn) return;

        const commentId = deleteBtn.dataset.commentId;
        if (!commentId) return;

        if (!confirm('Delete this comment?')) return;

        try {
            const response = await fetch(`/comment/delete/${commentId}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCSRFToken(),
                    'X-Requested-With': 'XMLHttpRequest',
                },
            });

            if (!response.ok) throw new Error('Failed to delete comment');

            const data = await response.json();

            if (data.success) {
                const commentEl = document.getElementById(`comment-${commentId}`);
                if (commentEl) {
                    commentEl.style.transition = 'opacity 0.3s ease, max-height 0.3s ease';
                    commentEl.style.opacity = '0';
                    commentEl.style.maxHeight = '0';
                    commentEl.style.overflow = 'hidden';
                    setTimeout(() => commentEl.remove(), 300);
                }

                updateCommentCount(data.comments_count);
            }
        } catch (error) {
            console.error('Comment delete error:', error);
        }
    });
});

/**
 * Create HTML string for a new comment.
 */
function createCommentHTML(comment) {
    return `
        <div class="comment-item" id="comment-${comment.id}">
            <a href="/profile/${comment.author}/" class="comment-author-link">
                <img src="${comment.profile_image}" alt="${comment.author}" class="comment-avatar" loading="lazy">
            </a>
            <div class="comment-body">
                <div class="comment-header">
                    <a href="/profile/${comment.author}/" class="comment-username">${comment.author}</a>
                    <time class="comment-timestamp">${comment.created_at}</time>
                </div>
                <p class="comment-text">${escapeHTML(comment.content)}</p>
            </div>
            ${comment.is_owner ? `
                <button class="comment-delete-btn" data-comment-id="${comment.id}" aria-label="Delete comment">
                    <i data-lucide="x" class="icon-xs"></i>
                </button>
            ` : ''}
        </div>
    `;
}

/**
 * Update comment count displays on the page.
 */
function updateCommentCount(count) {
    const countElements = document.querySelectorAll('.comment-count-total, .comment-count');
    countElements.forEach(el => {
        el.textContent = count;
    });
}

/**
 * Escape HTML to prevent XSS.
 */
function escapeHTML(str) {
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
}
