/**
 * SmartFit Planner - Main JavaScript File
 * Handles dynamic interactions, charisma scoring, and confidence-building animations
 */

// Charisma Engine Frontend
class CharismaUI {
    constructor() {
        this.initializeEventListeners();
        this.animateOnLoad();
        this.setupIntersectionObserver();
    }

    initializeEventListeners() {
        // Smooth scrolling for anchor links
        document.addEventListener('DOMContentLoaded', () => {
            this.setupSmoothScrolling();
            this.setupFormValidation();
            this.setupDynamicTooltips();
            this.setupConfidenceAnimations();
        });

        // Navbar scroll effect
        window.addEventListener('scroll', () => {
            this.handleNavbarScroll();
        });

        // Responsive navigation
        this.setupMobileNavigation();
    }

    setupSmoothScrolling() {
        const links = document.querySelectorAll('a[href^="#"]');
        links.forEach(link => {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const target = document.querySelector(link.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }

    handleNavbarScroll() {
        const navbar = document.querySelector('.navbar');
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }

    setupMobileNavigation() {
        const navbarToggler = document.querySelector('.navbar-toggler');
        const navbarCollapse = document.querySelector('.navbar-collapse');

        if (navbarToggler && navbarCollapse) {
            navbarToggler.addEventListener('click', () => {
                navbarCollapse.classList.toggle('show');
            });

            // Close mobile menu when clicking outside
            document.addEventListener('click', (e) => {
                if (!navbarToggler.contains(e.target) && !navbarCollapse.contains(e.target)) {
                    navbarCollapse.classList.remove('show');
                }
            });
        }
    }

    animateOnLoad() {
        // Animate stat cards with staggered entrance
        const statCards = document.querySelectorAll('.stat-card');
        statCards.forEach((card, index) => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(20px)';
            
            setTimeout(() => {
                card.style.transition = 'all 0.6s ease-out';
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, index * 100);
        });

        // Animate action cards
        const actionCards = document.querySelectorAll('.action-card');
        actionCards.forEach((card, index) => {
            card.style.opacity = '0';
            card.style.transform = 'scale(0.9)';
            
            setTimeout(() => {
                card.style.transition = 'all 0.6s ease-out';
                card.style.opacity = '1';
                card.style.transform = 'scale(1)';
            }, 200 + (index * 150));
        });

        // Animate confidence meter
        this.animateConfidenceMeter();
    }

    animateConfidenceMeter() {
        const progressBars = document.querySelectorAll('.progress-bar');
        progressBars.forEach(bar => {
            const width = bar.style.width;
            bar.style.width = '0%';
            
            setTimeout(() => {
                bar.style.transition = 'width 2s ease-out';
                bar.style.width = width;
            }, 500);
        });
    }

    setupIntersectionObserver() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('fade-in');
                    
                    // Animate metric bars when they come into view
                    const metricFills = entry.target.querySelectorAll('.metric-fill');
                    metricFills.forEach((fill, index) => {
                        setTimeout(() => {
                            fill.style.transform = 'scaleX(1)';
                        }, index * 100);
                    });
                }
            });
        }, observerOptions);

        // Observe elements that should animate on scroll
        const animateElements = document.querySelectorAll(
            '.outfit-card, .wardrobe-item-card, .day-card, .tip-card, .stats-section'
        );
        animateElements.forEach(el => observer.observe(el));
    }

    setupFormValidation() {
        const forms = document.querySelectorAll('form');
        forms.forEach(form => {
            form.addEventListener('submit', (e) => {
                if (!this.validateForm(form)) {
                    e.preventDefault();
                }
            });

            // Real-time validation
            const inputs = form.querySelectorAll('input, select, textarea');
            inputs.forEach(input => {
                input.addEventListener('blur', () => {
                    this.validateField(input);
                });
            });
        });
    }

    validateForm(form) {
        let isValid = true;
        const requiredFields = form.querySelectorAll('[required]');
        
        requiredFields.forEach(field => {
            if (!field.value.trim()) {
                this.showFieldError(field, 'This field is required');
                isValid = false;
            } else {
                this.clearFieldError(field);
            }
        });

        return isValid;
    }

    validateField(field) {
        if (field.hasAttribute('required') && !field.value.trim()) {
            this.showFieldError(field, 'This field is required');
            return false;
        }

        // Email validation
        if (field.type === 'email' && field.value) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(field.value)) {
                this.showFieldError(field, 'Please enter a valid email address');
                return false;
            }
        }

        this.clearFieldError(field);
        return true;
    }

    showFieldError(field, message) {
        field.classList.add('is-invalid');
        
        let errorDiv = field.parentNode.querySelector('.invalid-feedback');
        if (!errorDiv) {
            errorDiv = document.createElement('div');
            errorDiv.className = 'invalid-feedback';
            field.parentNode.appendChild(errorDiv);
        }
        errorDiv.textContent = message;
    }

    clearFieldError(field) {
        field.classList.remove('is-invalid');
        const errorDiv = field.parentNode.querySelector('.invalid-feedback');
        if (errorDiv) {
            errorDiv.remove();
        }
    }

    setupDynamicTooltips() {
        // Initialize Bootstrap tooltips
        const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
        tooltipTriggerList.map(function (tooltipTriggerEl) {
            return new bootstrap.Tooltip(tooltipTriggerEl);
        });

        // Custom confidence level tooltips
        this.setupConfidenceTooltips();
    }

    setupConfidenceTooltips() {
        const confidenceLevels = document.querySelectorAll('.confidence-level, .confidence-badge, .charisma-badge');
        
        confidenceLevels.forEach(element => {
            const level = this.extractConfidenceLevel(element);
            const tooltip = this.getConfidenceTooltip(level);
            
            if (tooltip) {
                element.setAttribute('data-bs-toggle', 'tooltip');
                element.setAttribute('data-bs-placement', 'top');
                element.setAttribute('title', tooltip);
                new bootstrap.Tooltip(element);
            }
        });
    }

    extractConfidenceLevel(element) {
        const classList = Array.from(element.classList);
        const confidenceClass = classList.find(cls => cls.startsWith('confidence-'));
        return confidenceClass ? confidenceClass.replace('confidence-', '') : null;
    }

    getConfidenceTooltip(level) {
        const tooltips = {
            'low': 'Building confidence - Focus on fit and color coordination',
            'medium': 'Good foundation - Add strategic accessories for enhancement',
            'high': 'Strong presence - You\'ll command attention and respect',
            'elite': 'Maximum charisma - Prepare for compliments and influence'
        };
        return tooltips[level] || null;
    }

    setupConfidenceAnimations() {
        // Animate confidence meters and scores
        const confidenceElements = document.querySelectorAll('.confidence-badge, .charisma-badge, .score-circle');
        
        confidenceElements.forEach(element => {
            element.addEventListener('mouseenter', () => {
                element.style.transform = 'scale(1.1)';
                element.style.transition = 'transform 0.3s ease';
            });
            
            element.addEventListener('mouseleave', () => {
                element.style.transform = 'scale(1)';
            });
        });

        // Pulsing effect for high confidence items
        const eliteItems = document.querySelectorAll('.confidence-elite');
        eliteItems.forEach(item => {
            item.style.animation = 'pulse 2s infinite';
        });
    }
}

// Color Psychology Helper
class ColorPsychologyUI {
    constructor() {
        this.colorMeanings = {
            'black': 'Power & Authority - Commands respect and sophistication',
            'navy': 'Trust & Professionalism - Perfect for business confidence',
            'red': 'Passion & Leadership - Demands attention and shows boldness',
            'white': 'Purity & Clarity - Projects honesty and sophistication',
            'grey': 'Balance & Wisdom - Versatile and professional',
            'blue': 'Trust & Calm - Builds rapport and reliability',
            'green': 'Growth & Stability - Suggests success and balance',
            'brown': 'Reliability & Warmth - Conveys dependability',
            'burgundy': 'Luxury & Maturity - Shows refined taste',
            'purple': 'Creativity & Royalty - Unique and imaginative'
        };
    }

    getColorMeaning(color) {
        return this.colorMeanings[color.toLowerCase()] || 'Strategic color choice for confidence building';
    }

    showColorPsychology(colorElement) {
        const color = colorElement.value;
        const meaning = this.getColorMeaning(color);
        
        const infoDiv = document.getElementById('color_psychology');
        if (infoDiv) {
            infoDiv.innerHTML = `<i class="fas fa-brain text-primary me-1"></i> ${meaning}`;
            infoDiv.className = 'form-text mt-2 text-primary fw-semibold';
        }
    }
}

// Wardrobe Manager
class WardrobeUI {
    constructor() {
        this.setupFilterAnimations();
        this.setupItemHoverEffects();
        this.setupSortingFeatures();
    }

    setupFilterAnimations() {
        const filterInputs = document.querySelectorAll('.filter-section select');
        filterInputs.forEach(input => {
            input.addEventListener('change', () => {
                this.animateFilterResults();
            });
        });
    }

    animateFilterResults() {
        const items = document.querySelectorAll('.wardrobe-item-card');
        items.forEach((item, index) => {
            item.style.opacity = '0';
            item.style.transform = 'translateY(20px)';
            
            setTimeout(() => {
                item.style.transition = 'all 0.4s ease-out';
                item.style.opacity = '1';
                item.style.transform = 'translateY(0)';
            }, index * 50);
        });
    }

    setupItemHoverEffects() {
        const itemCards = document.querySelectorAll('.wardrobe-item-card');
        itemCards.forEach(card => {
            const image = card.querySelector('.item-image');
            const badge = card.querySelector('.confidence-badge');
            
            card.addEventListener('mouseenter', () => {
                if (image) {
                    image.style.transform = 'scale(1.1)';
                }
                if (badge) {
                    badge.style.transform = 'scale(1.2)';
                    badge.style.boxShadow = '0 5px 20px rgba(255, 215, 0, 0.5)';
                }
            });
            
            card.addEventListener('mouseleave', () => {
                if (image) {
                    image.style.transform = 'scale(1)';
                }
                if (badge) {
                    badge.style.transform = 'scale(1)';
                    badge.style.boxShadow = '0 2px 8px rgba(0, 0, 0, 0.1)';
                }
            });
        });
    }

    setupSortingFeatures() {
        // Add sorting functionality if needed
        const sortButtons = document.querySelectorAll('[data-sort]');
        sortButtons.forEach(button => {
            button.addEventListener('click', () => {
                const sortBy = button.getAttribute('data-sort');
                this.sortItems(sortBy);
            });
        });
    }

    sortItems(criteria) {
        const container = document.querySelector('.row');
        const items = Array.from(container.querySelectorAll('.wardrobe-item-card')).map(item => item.parentElement);
        
        items.sort((a, b) => {
            // Implement sorting logic based on criteria
            const aValue = this.getSortValue(a, criteria);
            const bValue = this.getSortValue(b, criteria);
            return bValue - aValue; // Descending order
        });
        
        // Re-append sorted items
        items.forEach(item => container.appendChild(item));
        this.animateFilterResults();
    }

    getSortValue(item, criteria) {
        switch (criteria) {
            case 'confidence':
                const badge = item.querySelector('.confidence-score');
                return badge ? parseInt(badge.textContent) : 0;
            case 'date':
                const dateText = item.querySelector('.item-footer small');
                return dateText ? new Date(dateText.textContent.split('📅 ')[1]) : new Date(0);
            default:
                return 0;
        }
    }
}

// Outfit Generator UI
class OutfitGeneratorUI {
    constructor() {
        this.setupGenerationAnimation();
        this.setupRatingSystem();
    }

    setupGenerationAnimation() {
        const generateButtons = document.querySelectorAll('[href*="generate_outfit"]');
        generateButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                this.showGenerationLoader(button);
            });
        });
    }

    showGenerationLoader(button) {
        const originalText = button.innerHTML;
        button.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Generating...';
        button.disabled = true;
        
        // Re-enable after a delay (form submission will handle the redirect)
        setTimeout(() => {
            button.innerHTML = originalText;
            button.disabled = false;
        }, 3000);
    }

    setupRatingSystem() {
        const ratingInputs = document.querySelectorAll('input[type="range"]');
        ratingInputs.forEach(input => {
            input.addEventListener('input', () => {
                this.updateRatingDisplay(input);
                this.animateRatingChange(input);
            });
        });
    }

    updateRatingDisplay(input) {
        const valueDisplay = document.getElementById(input.id.replace('_rating', '_value').replace('_felt', '_value'));
        if (valueDisplay) {
            valueDisplay.textContent = input.value;
            
            // Color code the value based on rating
            const value = parseInt(input.value);
            if (value >= 8) {
                valueDisplay.className = 'fw-semibold text-success';
            } else if (value >= 6) {
                valueDisplay.className = 'fw-semibold text-warning';
            } else {
                valueDisplay.className = 'fw-semibold text-danger';
            }
        }
    }

    animateRatingChange(input) {
        input.style.transform = 'scale(1.05)';
        setTimeout(() => {
            input.style.transform = 'scale(1)';
        }, 200);
    }
}

// Weekly Planner UI
class WeeklyPlannerUI {
    constructor() {
        this.setupDayCardAnimations();
        this.setupWeatherIntegration();
        this.highlightCurrentDay();
    }

    setupDayCardAnimations() {
        const dayCards = document.querySelectorAll('.day-card');
        dayCards.forEach((card, index) => {
            // Staggered entrance animation
            card.style.opacity = '0';
            card.style.transform = 'translateY(30px)';
            
            setTimeout(() => {
                card.style.transition = 'all 0.6s ease-out';
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, index * 100);
            
            // Hover effects
            card.addEventListener('mouseenter', () => {
                if (!card.classList.contains('today')) {
                    card.style.transform = 'translateY(-5px) scale(1.02)';
                }
            });
            
            card.addEventListener('mouseleave', () => {
                if (!card.classList.contains('today')) {
                    card.style.transform = 'translateY(0) scale(1)';
                }
            });
        });
    }

    highlightCurrentDay() {
        const today = new Date();
        const dayNames = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'];
        const currentDay = dayNames[today.getDay()];
        
        const dayCards = document.querySelectorAll('.day-card');
        dayCards.forEach(card => {
            const dayName = card.querySelector('.day-name');
            if (dayName && dayName.textContent.toLowerCase() === currentDay) {
                card.classList.add('today');
                card.style.boxShadow = '0 15px 35px rgba(255, 215, 0, 0.3)';
            }
        });
    }

    setupWeatherIntegration() {
        const weatherIcons = document.querySelectorAll('.weather-icon i');
        weatherIcons.forEach(icon => {
            icon.addEventListener('mouseenter', () => {
                icon.style.transform = 'scale(1.2) rotate(10deg)';
                icon.style.color = '#FFD700';
            });
            
            icon.addEventListener('mouseleave', () => {
                icon.style.transform = 'scale(1) rotate(0deg)';
                icon.style.color = '';
            });
        });
    }
}

// Utility Functions
class Utils {
    static debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }

    static throttle(func, limit) {
        let inThrottle;
        return function() {
            const args = arguments;
            const context = this;
            if (!inThrottle) {
                func.apply(context, args);
                inThrottle = true;
                setTimeout(() => inThrottle = false, limit);
            }
        }
    }

    static showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
        notification.style.cssText = 'top: 100px; right: 20px; z-index: 9999; min-width: 300px;';
        notification.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        document.body.appendChild(notification);
        
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            if (notification.parentNode) {
                notification.remove();
            }
        }, 5000);
    }

    static animateNumber(element, start, end, duration = 1000) {
        const range = end - start;
        const increment = range / (duration / 16);
        let current = start;
        
        const timer = setInterval(() => {
            current += increment;
            element.textContent = Math.round(current);
            
            if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
                element.textContent = end;
                clearInterval(timer);
            }
        }, 16);
    }
}

// Initialize all UI components when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    // Initialize main components
    new CharismaUI();
    new ColorPsychologyUI();
    new WardrobeUI();
    new OutfitGeneratorUI();
    new WeeklyPlannerUI();
    
    // Add global event listeners
    window.showColorPsychology = function() {
        const colorSelect = document.getElementById('color');
        const colorPsychology = new ColorPsychologyUI();
        colorPsychology.showColorPsychology(colorSelect);
    };
    
    // Global form helpers
    window.updateFitDisplay = function() {
        const fitRange = document.getElementById('fit_rating');
        const fitValue = document.getElementById('fit_value');
        if (fitRange && fitValue) {
            fitValue.textContent = fitRange.value;
            
            // Add color coding
            const value = parseInt(fitRange.value);
            if (value >= 8) {
                fitValue.className = 'fw-semibold text-success';
            } else if (value >= 6) {
                fitValue.className = 'fw-semibold text-warning';
            } else {
                fitValue.className = 'fw-semibold text-danger';
            }
        }
    };
    
    window.updateRatingDisplay = function() {
        const ratingRange = document.getElementById('user_rating');
        const ratingValue = document.getElementById('rating_value');
        if (ratingRange && ratingValue) {
            ratingValue.textContent = ratingRange.value;
        }
    };
    
    window.updateConfidenceDisplay = function() {
        const confidenceRange = document.getElementById('confidence_felt');
        const confidenceValue = document.getElementById('confidence_value');
        if (confidenceRange && confidenceValue) {
            confidenceValue.textContent = confidenceRange.value;
        }
    };
    
    window.toggleAccessoryType = function() {
        const typeSelect = document.getElementById('type');
        const accessoryGroup = document.getElementById('accessory_type_group');
        
        if (typeSelect && accessoryGroup) {
            if (typeSelect.value === 'accessory') {
                accessoryGroup.style.display = 'block';
            } else {
                accessoryGroup.style.display = 'none';
            }
        }
    };
    
    window.previewImage = function() {
        const input = document.getElementById('image');
        const preview = document.getElementById('image_preview');
        const img = document.getElementById('preview_img');
        
        if (input && input.files && input.files[0] && preview && img) {
            const reader = new FileReader();
            
            reader.onload = function(e) {
                img.src = e.target.result;
                preview.style.display = 'block';
                
                // Add animation
                preview.style.opacity = '0';
                preview.style.transform = 'scale(0.8)';
                setTimeout(() => {
                    preview.style.transition = 'all 0.3s ease';
                    preview.style.opacity = '1';
                    preview.style.transform = 'scale(1)';
                }, 100);
            };
            
            reader.readAsDataURL(input.files[0]);
        }
    };
    
    // Console welcome message
    console.log('%c🎭 SmartFit Planner - Charisma Engine Loaded', 'color: #FFD700; font-size: 16px; font-weight: bold;');
    console.log('%cBuilding confidence through sophisticated style...', 'color: #1F2937; font-size: 12px;');
});

// Export for potential module usage
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        CharismaUI,
        ColorPsychologyUI,
        WardrobeUI,
        OutfitGeneratorUI,
        WeeklyPlannerUI,
        Utils
    };
}
