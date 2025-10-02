// Booking management functionality
document.addEventListener('DOMContentLoaded', function() {
    const cancelButtons = document.querySelectorAll('.btn-cancel');
    cancelButtons.forEach(button => {
        button.addEventListener('click', function() {
            const bookingItem = this.closest('.booking-item');
            bookingItem.style.opacity = '0';
            setTimeout(() => {
                bookingItem.remove();
            }, 300);
        });
    });

    // Upload option selection
    const uploadOptions = document.querySelectorAll('.upload-option');
    uploadOptions.forEach(option => {
        option.addEventListener('click', function() {
            uploadOptions.forEach(opt => opt.style.border = 'none');
            this.style.border = `2px solid ${getComputedStyle(document.documentElement).getPropertyValue('--primary')}`;
        });
    });
});