// Simple animations for the dashboard
document.addEventListener('DOMContentLoaded', function() {
    // Animate stat cards on scroll
    const statCards = document.querySelectorAll('.stat-card');
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = 1;
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, { threshold: 0.1 });
    
    statCards.forEach(card => {
        card.style.opacity = 0;
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        setTimeout(() => {
            observer.observe(card);
        }, 300);
    });
    
    // Health alerts animation
    const healthAlerts = document.querySelectorAll('.health-alert');
    healthAlerts.forEach((alert, index) => {
        alert.style.opacity = 0;
        alert.style.transform = 'translateX(20px)';
        setTimeout(() => {
            alert.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
            alert.style.opacity = 1;
            alert.style.transform = 'translateX(0)';
        }, 300 + (index * 150));
    });
    
    // Timeline items animation
    const timelineItems = document.querySelectorAll('.timeline-item');
    timelineItems.forEach((item, index) => {
        item.style.opacity = 0;
        item.style.transform = 'translateX(20px)';
        setTimeout(() => {
            item.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
            item.style.opacity = 1;
            item.style.transform = 'translateX(0)';
        }, 400 + (index * 100));
    });
});