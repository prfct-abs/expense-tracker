// Basic JavaScript for Expense Tracker

document.addEventListener('DOMContentLoaded', function() {
    console.log('Expense Tracker loaded successfully!');
    
    // Add event listeners to buttons
    const addExpenseBtn = document.querySelector('.btn-primary');
    const viewAnalyticsBtn = document.querySelector('.btn-secondary');
    
    if (addExpenseBtn) {
        addExpenseBtn.addEventListener('click', function() {
            alert('Add Expense feature coming soon! Check /docs for API endpoints.');
        });
    }
    
    if (viewAnalyticsBtn) {
        viewAnalyticsBtn.addEventListener('click', function() {
            alert('Analytics feature coming soon! Check /docs for API endpoints.');
        });
    }
    
    // Add some animation to the welcome card
    const welcomeCard = document.querySelector('.welcome-card');
    if (welcomeCard) {
        welcomeCard.style.opacity = '0';
        welcomeCard.style.transform = 'translateY(20px)';
        
        setTimeout(() => {
            welcomeCard.style.transition = 'all 0.6s ease';
            welcomeCard.style.opacity = '1';
            welcomeCard.style.transform = 'translateY(0)';
        }, 200);
    }
});
