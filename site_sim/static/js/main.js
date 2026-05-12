/* Can I Use Mock - Main JavaScript */

document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('searchInput');
    const searchForm = document.getElementById('searchForm');

    // Auto-submit search on Enter
    if (searchInput) {
        searchInput.addEventListener('keydown', function(e) {
            if (e.key === 'Enter') {
                e.preventDefault();
                searchForm.submit();
            }
        });

        // Focus search input on page load if on home
        if (!searchInput.value) {
            searchInput.focus();
        }
    }

    // Reset button on compare page
    const resetBtn = document.getElementById('resetBtn');
    if (resetBtn) {
        resetBtn.addEventListener('click', function() {
            document.querySelectorAll('.ver-check input[type="checkbox"]').forEach(cb => {
                cb.checked = false;
            });
        });
    }
});
