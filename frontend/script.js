// ============================================
// Cloud Resume - Visitor Counter
// JavaScript for API Integration
// ============================================

// API Gateway endpoint URL - Replace with your actual API Gateway URL after deployment
const API_ENDPOINT = 'https://YOUR_API_GATEWAY_URL/prod/visitor';

// Function to update visitor count
async function updateVisitorCount() {
    const visitorCountElement = document.getElementById('visitor-count');
    
    try {
        // Call the API Gateway endpoint
        const response = await fetch(API_ENDPOINT, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        
        // Update the visitor count display with animation
        animateCounter(visitorCountElement, data.visitor_count);
        
    } catch (error) {
        console.error('Error fetching visitor count:', error);
        visitorCountElement.textContent = 'N/A';
        
        // Fallback: Show local storage count for demo
        showLocalCount(visitorCountElement);
    }
}

// Animate counter from 0 to final value
function animateCounter(element, finalValue) {
    const duration = 1000; // 1 second
    const start = 0;
    const startTime = performance.now();
    
    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        
        // Easing function for smooth animation
        const easeOutQuart = 1 - Math.pow(1 - progress, 4);
        const currentValue = Math.floor(start + (finalValue - start) * easeOutQuart);
        
        element.textContent = currentValue.toLocaleString();
        
        if (progress < 1) {
            requestAnimationFrame(update);
        }
    }
    
    requestAnimationFrame(update);
}

// Fallback: Local storage counter for demo/testing
function showLocalCount(element) {
    let count = localStorage.getItem('visitorCount') || 0;
    count = parseInt(count) + 1;
    localStorage.setItem('visitorCount', count);
    element.textContent = count + ' (local)';
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    updateVisitorCount();
    
    // Add smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });
});

// Console Easter Egg
console.log('%c🚀 Cloud Resume Challenge', 'font-size: 24px; font-weight: bold; color: #00d4aa;');
console.log('%c Built with AWS Serverless Architecture', 'font-size: 14px; color: #00a8e8;');
console.log('%c by Madupa Dilshan', 'font-size: 12px; color: #667eea;');
