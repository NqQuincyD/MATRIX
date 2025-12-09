// Main JavaScript for Resource Intelligence Matrix

document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize smooth scrolling
    initializeSmoothScrolling();
    
    // Initialize form validation
    initializeFormValidation();
    
    // Initialize animations
    initializeAnimations();
    
    // Initialize charts if on dashboard
    if (document.getElementById('dashboard')) {
        initializeDashboardCharts();
    }
}

function initializeTooltips() {
    // Initialize Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

function initializeSmoothScrolling() {
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

function initializeFormValidation() {
    // Custom form validation
    const forms = document.querySelectorAll('.needs-validation');
    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

function initializeAnimations() {
    // Intersection Observer for animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // Observe elements for animation
    document.querySelectorAll('.feature-card, .objective-item, .stat-item').forEach(el => {
        observer.observe(el);
    });
}

// API Helper Functions
async function fetchData(url, options = {}) {
    try {
        const response = await fetch(url, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error fetching data:', error);
        throw error;
    }
}

// Chart Helper Functions
function createChart(ctx, config) {
    return new Chart(ctx, {
        ...config,
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 20,
                        usePointStyle: true
                    }
                }
            },
            ...config.options
        }
    });
}

function getChartColors() {
    return {
        primary: 'rgba(0, 123, 255, 0.8)',
        secondary: 'rgba(108, 117, 125, 0.8)',
        success: 'rgba(40, 167, 69, 0.8)',
        warning: 'rgba(255, 193, 7, 0.8)',
        danger: 'rgba(220, 53, 69, 0.8)',
        info: 'rgba(23, 162, 184, 0.8)',
        light: 'rgba(248, 249, 250, 0.8)',
        dark: 'rgba(52, 58, 64, 0.8)'
    };
}

// Dashboard Functions
function initializeDashboardCharts() {
    // This will be called by the dashboard page
    console.log('Dashboard charts initialized');
}

// Prediction Functions
function validatePredictionForm(formData) {
    const requiredFields = [
        'province', 'location_type', 'school_type', 'enrollment',
        'teacher_count', 'classroom_count', 'annual_budget',
        'equipment_availability_percent', 'internet_availability_percent',
        'distance_to_town_km', 'population_growth_rate',
        'local_economic_index', 'infrastructure_score', 'dropout_rate'
    ];
    
    const errors = [];
    
    requiredFields.forEach(field => {
        if (!formData[field] || formData[field] === '') {
            errors.push(`${field.replace(/_/g, ' ')} is required`);
        }
    });
    
    // Validate numeric ranges
    if (formData.equipment_availability_percent < 0 || formData.equipment_availability_percent > 100) {
        errors.push('Equipment availability must be between 0 and 100');
    }
    
    if (formData.internet_availability_percent < 0 || formData.internet_availability_percent > 100) {
        errors.push('Internet availability must be between 0 and 100');
    }
    
    if (formData.local_economic_index < 0 || formData.local_economic_index > 1) {
        errors.push('Local economic index must be between 0 and 1');
    }
    
    if (formData.dropout_rate < 0 || formData.dropout_rate > 100) {
        errors.push('Dropout rate must be between 0 and 100');
    }
    
    return errors;
}

function formatPredictionResults(results) {
    return {
        resource_availability: results.resource_availability,
        predicted_performance: parseFloat(results.predicted_performance).toFixed(1),
        future_enrollment: Math.round(results.future_enrollment),
        cluster_assignment: results.cluster_assignment
    };
}

// Optimization Functions
function validateOptimizationForm(formData) {
    const errors = [];
    
    if (!formData.budget || formData.budget < 100000) {
        errors.push('Budget must be at least $100,000');
    }
    
    if (!formData.optimization_goal) {
        errors.push('Optimization goal is required');
    }
    
    return errors;
}

function formatOptimizationResults(results, budget) {
    const totalAllocated = results.top_allocations.reduce((sum, alloc) => sum + alloc.allocation, 0);
    const efficiency = (results.total_benefit / totalAllocated * 100).toFixed(1);
    
    return {
        ...results,
        total_allocated: totalAllocated,
        efficiency_score: efficiency,
        budget_utilization: ((totalAllocated / budget) * 100).toFixed(1)
    };
}

// Utility Functions
function formatNumber(num) {
    return new Intl.NumberFormat().format(num);
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(amount);
}

function formatPercentage(value) {
    return `${parseFloat(value).toFixed(1)}%`;
}

function getPriorityColor(priority) {
    switch (priority.toLowerCase()) {
        case 'high': return 'danger';
        case 'medium': return 'warning';
        case 'low': return 'success';
        default: return 'secondary';
    }
}

function getResourceColor(resource) {
    switch (resource) {
        case 'Adequate': return 'success';
        case 'Insufficient': return 'warning';
        case 'Critical': return 'danger';
        default: return 'secondary';
    }
}

function getPerformanceColor(performance) {
    if (performance >= 80) return 'success';
    if (performance >= 60) return 'warning';
    return 'danger';
}

// Error Handling
function showError(message, container) {
    const errorHtml = `
        <div class="alert alert-danger alert-dismissible fade show" role="alert">
            <i class="fas fa-exclamation-triangle me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    if (container) {
        container.innerHTML = errorHtml;
    } else {
        // Show as toast notification
        showToast(message, 'error');
    }
}

function showSuccess(message, container) {
    const successHtml = `
        <div class="alert alert-success alert-dismissible fade show" role="alert">
            <i class="fas fa-check-circle me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    if (container) {
        container.innerHTML = successHtml;
    } else {
        showToast(message, 'success');
    }
}

function showToast(message, type = 'info') {
    // Create toast element
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type === 'error' ? 'danger' : type} border-0`;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                <i class="fas fa-${type === 'error' ? 'exclamation-triangle' : type === 'success' ? 'check-circle' : 'info-circle'} me-2"></i>
                ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    // Add to toast container
    let toastContainer = document.getElementById('toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.id = 'toast-container';
        toastContainer.className = 'toast-container position-fixed top-0 end-0 p-3';
        toastContainer.style.zIndex = '9999';
        document.body.appendChild(toastContainer);
    }
    
    toastContainer.appendChild(toast);
    
    // Initialize and show toast
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    // Remove toast element after it's hidden
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

// Loading States
function showLoading(container, message = 'Loading...') {
    const loadingHtml = `
        <div class="text-center py-4">
            <div class="spinner-border text-primary mb-3" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <p class="text-muted">${message}</p>
        </div>
    `;
    
    if (container) {
        container.innerHTML = loadingHtml;
    }
}

function hideLoading(container) {
    if (container) {
        container.innerHTML = '';
    }
}

// Data Processing Functions
function processSchoolData(data) {
    return data.map(school => ({
        ...school,
        formatted_enrollment: formatNumber(school.enrollment),
        formatted_budget: formatCurrency(school.annual_budget),
        formatted_pass_rate: formatPercentage(school.pass_rate),
        formatted_dropout_rate: formatPercentage(school.dropout_rate),
        resource_color: getResourceColor(school.resource_availability),
        performance_color: getPerformanceColor(school.pass_rate)
    }));
}

function calculateStatistics(data) {
    const stats = {
        total_schools: data.length,
        urban_schools: data.filter(s => s.location_type === 'Urban').length,
        rural_schools: data.filter(s => s.location_type === 'Rural').length,
        average_pass_rate: data.reduce((sum, s) => sum + s.pass_rate, 0) / data.length,
        average_enrollment: data.reduce((sum, s) => sum + s.enrollment, 0) / data.length,
        resource_distribution: {
            adequate: data.filter(s => s.resource_availability === 'Adequate').length,
            insufficient: data.filter(s => s.resource_availability === 'Insufficient').length,
            critical: data.filter(s => s.resource_availability === 'Critical').length
        }
    };
    
    return stats;
}

// Export functions for use in other scripts
window.ResourceMatrix = {
    fetchData,
    createChart,
    getChartColors,
    validatePredictionForm,
    formatPredictionResults,
    validateOptimizationForm,
    formatOptimizationResults,
    formatNumber,
    formatCurrency,
    formatPercentage,
    getPriorityColor,
    getResourceColor,
    getPerformanceColor,
    showError,
    showSuccess,
    showToast,
    showLoading,
    hideLoading,
    processSchoolData,
    calculateStatistics
};
