// BuddhaMilan - Main JavaScript

$(document).ready(function() {
    // ── Auto-hide alerts after 5 seconds ──
    setTimeout(function() {
        $('.alert').fadeOut('slow');
    }, 5000);

    // ── Profile photo preview ──
    $('#profile_photo_input').on('change', function() {
        const file = this.files[0];
        if (file) {
            const reader = new FileReader();
            reader.onload = function(e) {
                $('#profile_photo_preview').attr('src', e.target.result).show();
            };
            reader.readAsDataURL(file);
        }
    });

    // ── Toggle password visibility ──
    $('.toggle-password').on('click', function() {
        const input = $($(this).data('target'));
        const type = input.attr('type') === 'password' ? 'text' : 'password';
        input.attr('type', type);
        $(this).toggleClass('fa-eye fa-eye-slash');
    });

    // ── Search form submit with enter key ──
    $('#search-input').on('keypress', function(e) {
        if (e.which === 13) {
            e.preventDefault();
            $('#search-form').submit();
        }
    });

    // ── Filter toggle on mobile ──
    $('#filter-toggle').on('click', function() {
        $('#filter-panel').slideToggle();
    });

    // ── Connect request button ──
    $('.connect-btn').on('click', function(e) {
        e.preventDefault();
        const btn = $(this);
        const profileId = btn.data('profile-id');
        const action = btn.data('action');
        
        $.ajax({
            url: '/connect/' + action + '/',
            method: 'POST',
            data: {
                'profile_id': profileId,
                'csrfmiddlewaretoken': $('input[name="csrfmiddlewaretoken"]').val()
            },
            success: function(response) {
                if (response.status === 'success') {
                    btn.text(response.message);
                    btn.prop('disabled', true);
                    btn.removeClass('btn-primary btn-outline-primary');
                    btn.addClass('btn-success');
                    
                    // Update notification count
                    if (response.unread_count !== undefined) {
                        $('#notification-badge').text(response.unread_count);
                    }
                }
            },
            error: function() {
                alert('Something went wrong. Please try again.');
            }
        });
    });

    // ── Mark notification as read ──
    $('.notification-item').on('click', function() {
        const id = $(this).data('id');
        $.ajax({
            url: '/notifications/' + id + '/mark-read/',
            method: 'POST',
            data: {
                'csrfmiddlewaretoken': $('input[name="csrfmiddlewaretoken"]').val()
            },
            success: function() {
                $('.notification-item[data-id="' + id + '"]').removeClass('unread');
                // Update count
                const count = parseInt($('#notification-badge').text()) - 1;
                if (count > 0) {
                    $('#notification-badge').text(count);
                } else {
                    $('#notification-badge').remove();
                }
            }
        });
    });

    // ── Chat message auto-scroll ──
    const chatContainer = document.getElementById('chat-container');
    if (chatContainer) {
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    // ── Chat form submit with enter key ──
    $('#chat-input').on('keypress', function(e) {
        if (e.which === 13 && !e.shiftKey) {
            e.preventDefault();
            $('#chat-form').submit();
        }
    });

    // ── Live search with debounce ──
    let searchTimeout;
    $('#search-input').on('input', function() {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(function() {
            $('#search-form').submit();
        }, 500);
    });

    // ── Image lazy loading ──
    if ('IntersectionObserver' in window) {
        const images = document.querySelectorAll('img[data-src]');
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                    observer.unobserve(img);
                }
            });
        });
        images.forEach(img => observer.observe(img));
    }

    console.log('🙏 BuddhaMilan - Connected with compassion');
});