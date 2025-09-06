/**
 * DebugMentor - Client-side JavaScript
 * Handles interactive elements and form enhancements
 */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all components
    initializeComponents();
});

/**
 * Initialize all JavaScript components
 */
function initializeComponents() {
    // Auto-hide alerts after 5 seconds
    autoHideAlerts();
    
    // Add loading states to forms
    addFormLoadingStates();
    
    // Add confirmation dialogs
    addConfirmationDialogs();
    
    // Add keyboard shortcuts
    addKeyboardShortcuts();
    
    // Add form validation enhancements
    enhanceFormValidation();
    
    // Add responsive table handling
    handleResponsiveTables();
}

/**
 * Auto-hide alert messages after a delay
 */
function autoHideAlerts() {
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    
    alerts.forEach(alert => {
        // Don't auto-hide error messages
        if (alert.classList.contains('alert-danger')) {
            return;
        }
        
        setTimeout(() => {
            if (alert && alert.parentNode) {
                alert.style.transition = 'opacity 0.5s ease-out';
                alert.style.opacity = '0';
                
                setTimeout(() => {
                    if (alert.parentNode) {
                        alert.remove();
                    }
                }, 500);
            }
        }, 5000);
    });
}

/**
 * Add loading states to form submissions
 */
function addFormLoadingStates() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('input[type="submit"], button[type="submit"]');
            
            if (submitBtn && !submitBtn.disabled) {
                const originalText = submitBtn.value || submitBtn.textContent;
                
                submitBtn.disabled = true;
                
                if (submitBtn.tagName === 'INPUT') {
                    submitBtn.value = 'Processando...';
                } else {
                    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Processando...';
                }
                
                // Re-enable after 10 seconds as fallback
                setTimeout(() => {
                    submitBtn.disabled = false;
                    if (submitBtn.tagName === 'INPUT') {
                        submitBtn.value = originalText;
                    } else {
                        submitBtn.textContent = originalText;
                    }
                }, 10000);
            }
        });
    });
}

/**
 * Add confirmation dialogs for destructive actions
 */
function addConfirmationDialogs() {
    // Delete buttons
    const deleteButtons = document.querySelectorAll('button[onclick*="delete"], form[action*="delete"] button[type="submit"]');
    
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            const confirmed = confirm('Tem certeza que deseja excluir este item? Esta ação não pode ser desfeita.');
            
            if (!confirmed) {
                e.preventDefault();
                return false;
            }
        });
    });
    
    // Logout confirmation (only if user has unsaved data)
    const logoutLinks = document.querySelectorAll('a[href*="logout"]');
    
    logoutLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const hasUnsavedData = document.querySelector('form.dirty') !== null;
            
            if (hasUnsavedData) {
                const confirmed = confirm('Você tem alterações não salvas. Tem certeza que deseja sair?');
                
                if (!confirmed) {
                    e.preventDefault();
                    return false;
                }
            }
        });
    });
}

/**
 * Add keyboard shortcuts
 */
function addKeyboardShortcuts() {
    document.addEventListener('keydown', function(e) {
        // Ctrl+Enter to submit forms
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            const activeForm = document.querySelector('form:focus-within');
            if (activeForm) {
                const submitBtn = activeForm.querySelector('input[type="submit"], button[type="submit"]');
                if (submitBtn && !submitBtn.disabled) {
                    submitBtn.click();
                }
            }
        }
        
        // Escape to close modals/forms
        if (e.key === 'Escape') {
            const cancelBtn = document.querySelector('button[onclick*="hide"], a[href*="dashboard"]');
            if (cancelBtn) {
                cancelBtn.click();
            }
        }
        
        // Ctrl+/ for help (show shortcuts)
        if ((e.ctrlKey || e.metaKey) && e.key === '/') {
            e.preventDefault();
            showKeyboardShortcuts();
        }
    });
}

/**
 * Show keyboard shortcuts modal
 */
function showKeyboardShortcuts() {
    const shortcuts = [
        { key: 'Ctrl+Enter', description: 'Enviar formulário' },
        { key: 'Escape', description: 'Cancelar/Voltar' },
        { key: 'Ctrl+/', description: 'Mostrar atalhos' }
    ];
    
    let html = '<div class="keyboard-shortcuts-modal" style="position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);background:white;padding:2rem;border-radius:10px;box-shadow:0 4px 20px rgba(0,0,0,0.3);z-index:1050;min-width:300px;">';
    html += '<h5><i class="fas fa-keyboard"></i> Atalhos de Teclado</h5>';
    html += '<div style="margin:1rem 0;">';
    
    shortcuts.forEach(shortcut => {
        html += `<div style="display:flex;justify-content:space-between;margin:0.5rem 0;"><kbd style="background:#f8f9fa;padding:0.25rem 0.5rem;border-radius:3px;font-size:0.8rem;">${shortcut.key}</kbd><span>${shortcut.description}</span></div>`;
    });
    
    html += '</div>';
    html += '<button onclick="this.parentElement.remove()" class="btn btn-primary btn-sm">Fechar</button>';
    html += '</div>';
    
    // Add backdrop
    const backdrop = document.createElement('div');
    backdrop.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,0.5);z-index:1040;';
    backdrop.onclick = () => backdrop.remove();
    
    document.body.appendChild(backdrop);
    backdrop.innerHTML = html;
}

/**
 * Enhance form validation with real-time feedback
 */
function enhanceFormValidation() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        const inputs = form.querySelectorAll('input, textarea, select');
        
        inputs.forEach(input => {
            // Track if form has been modified
            input.addEventListener('input', function() {
                form.classList.add('dirty');
            });
            
            // Real-time validation
            input.addEventListener('blur', function() {
                validateField(input);
            });
            
            // Clear validation on focus
            input.addEventListener('focus', function() {
                clearFieldValidation(input);
            });
        });
    });
}

/**
 * Validate individual form field
 */
function validateField(field) {
    const value = field.value.trim();
    const type = field.type;
    const required = field.hasAttribute('required');
    
    let isValid = true;
    let errorMessage = '';
    
    // Check if required field is empty
    if (required && !value) {
        isValid = false;
        errorMessage = 'Este campo é obrigatório.';
    }
    
    // Email validation
    if (type === 'email' && value && !isValidEmail(value)) {
        isValid = false;
        errorMessage = 'Por favor, insira um email válido.';
    }
    
    // URL validation
    if (type === 'url' && value && !isValidUrl(value)) {
        isValid = false;
        errorMessage = 'Por favor, insira uma URL válida.';
    }
    
    // Password validation
    if (type === 'password' && value && value.length < 6) {
        isValid = false;
        errorMessage = 'A senha deve ter pelo menos 6 caracteres.';
    }
    
    // Update field appearance
    if (isValid) {
        field.classList.remove('is-invalid');
        field.classList.add('is-valid');
    } else {
        field.classList.remove('is-valid');
        field.classList.add('is-invalid');
        
        // Show error message
        let errorElement = field.parentElement.querySelector('.field-error');
        if (!errorElement) {
            errorElement = document.createElement('div');
            errorElement.className = 'field-error invalid-feedback';
            field.parentElement.appendChild(errorElement);
        }
        errorElement.textContent = errorMessage;
        errorElement.style.display = 'block';
    }
}

/**
 * Clear field validation
 */
function clearFieldValidation(field) {
    field.classList.remove('is-valid', 'is-invalid');
    const errorElement = field.parentElement.querySelector('.field-error');
    if (errorElement) {
        errorElement.style.display = 'none';
    }
}

/**
 * Validate email format
 */
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

/**
 * Validate URL format
 */
function isValidUrl(url) {
    try {
        new URL(url);
        return true;
    } catch {
        return false;
    }
}

/**
 * Handle responsive table layouts
 */
function handleResponsiveTables() {
    const tables = document.querySelectorAll('.table-responsive');
    
    tables.forEach(table => {
        if (table.scrollWidth > table.clientWidth) {
            table.classList.add('has-scroll');
        }
    });
}

/**
 * Utility function to create toast notifications
 */
function showToast(message, type = 'info', duration = 3000) {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} toast-notification`;
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 1060;
        min-width: 300px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.2);
        animation: slideInRight 0.3s ease-out;
    `;
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" onclick="this.parentElement.remove()"></button>
    `;
    
    document.body.appendChild(toast);
    
    // Auto-remove after duration
    setTimeout(() => {
        if (toast.parentNode) {
            toast.style.animation = 'slideOutRight 0.3s ease-in';
            setTimeout(() => {
                if (toast.parentNode) {
                    toast.remove();
                }
            }, 300);
        }
    }, duration);
}

/**
 * Add CSS animations for toasts
 */
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
    
    .toast-notification {
        animation: slideInRight 0.3s ease-out;
    }
`;
document.head.appendChild(style);

/**
 * Handle bug checkbox changes with visual feedback
 */
function handleBugToggle(checkbox) {
    const bugItem = checkbox.closest('.bug-item');
    if (bugItem) {
        // Add loading state
        checkbox.disabled = true;
        
        // Visual feedback
        if (checkbox.checked) {
            bugItem.style.transition = 'all 0.3s ease';
            bugItem.style.opacity = '0.7';
        }
        
        // Re-enable after form submission (fallback)
        setTimeout(() => {
            checkbox.disabled = false;
        }, 2000);
    }
}

// Add event listeners for bug toggles when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    const bugCheckboxes = document.querySelectorAll('.bug-item input[type="checkbox"]');
    
    bugCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', function() {
            handleBugToggle(this);
        });
    });
});

// Global error handler
window.addEventListener('error', function(e) {
    console.error('JavaScript Error:', e.error);
    
    // Show user-friendly error message
    if (!document.querySelector('.error-toast')) {
        showToast('Ocorreu um erro inesperado. Por favor, recarregue a página.', 'danger', 5000);
    }
});

// Service Worker registration for offline functionality (optional)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        // Only register if we have a service worker file
        navigator.serviceWorker.register('/sw.js')
            .then(function(registration) {
                console.log('ServiceWorker registered successfully');
            })
            .catch(function(error) {
                console.log('ServiceWorker registration failed');
            });
    });
}
