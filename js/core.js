/**
 * THE LOGGING CAMP - Core Application Module
 * RoboJacks FRC Team 4674
 * Centralized state management and initialization
 */

export const AppState = {
    currentUser: null,
    posts: [],
    roster: [],
    scoutingRecords: [],
    calendarEvents: [],
    clockoutLogs: [],
    shoutouts: [],
    settings: {
        forumTitle: 'THE LOGGING CAMP',
        forumSubtitle: 'Where Everyone Has A Job To Do.',
        adminPin: '1234',
        nexusTeam: '4028',
        nexusEvent: '2026mnmi2',
        nexusMode: 'simulator',
        googleCalendarId: '',
        theme: 'dark' // 'dark' or 'light'
    },
    notifications: [],
    searchResults: []
};

export const AppConstants = {
    ACTIVE_LOCAL_USER_KEY: 'logging_camp_active_user',
    OFFLINE_SCOUT_VAULT: 'logging_camp_scout_vault',
    SETTINGS_KEY: 'logging_camp_settings',
    DB_VERSION: '1.0.0',
    MAX_POST_LENGTH: 2000,
    MAX_FILE_SIZE: 5242880 // 5MB
};

export function initializeApp() {
    console.log('🏕️ Initializing The Logging Camp...');
    loadOfflineData();
    setupEventListeners();
    renderUI();
}

function loadOfflineData() {
    // Load from localStorage
    const savedUser = localStorage.getItem(AppConstants.ACTIVE_LOCAL_USER_KEY);
    if (savedUser) {
        try {
            AppState.currentUser = JSON.parse(savedUser);
        } catch (e) {
            console.warn('Failed to load saved user:', e);
        }
    }

    const savedSettings = localStorage.getItem(AppConstants.SETTINGS_KEY);
    if (savedSettings) {
        try {
            AppState.settings = {
                ...AppState.settings,
                ...JSON.parse(savedSettings)
            };
        } catch (e) {
            console.warn('Failed to load settings:', e);
        }
    }

    applyTheme(AppState.settings.theme);
}

function setupEventListeners() {
    // Add global event listeners here
    document.addEventListener('keydown', handleGlobalKeydown);
}

function handleGlobalKeydown(e) {
    // ESC to close modals
    if (e.key === 'Escape') {
        const openModals = document.querySelectorAll('.modal:not(.hidden)');
        if (openModals.length) {
            openModals[openModals.length - 1].classList.add('hidden');
            openModals[openModals.length - 1].classList.remove('flex');
        }
    }

    // CMD/CTRL+K for search
    if ((e.metaKey || e.ctrlKey) && e.key === 'k') {
        e.preventDefault();
        openSearchModal();
    }
}

function renderUI() {
    // Will be called by other modules
    console.log('🎨 Rendering UI...');
}

export function applyTheme(theme) {
    const root = document.documentElement;
    if (theme === 'light') {
        document.body.classList.add('light-mode');
        root.style.colorScheme = 'light';
    } else {
        document.body.classList.remove('light-mode');
        root.style.colorScheme = 'dark';
    }
    AppState.settings.theme = theme;
    localStorage.setItem(AppConstants.SETTINGS_KEY, JSON.stringify(AppState.settings));
}

export function saveUserData(user) {
    AppState.currentUser = user;
    localStorage.setItem(AppConstants.ACTIVE_LOCAL_USER_KEY, JSON.stringify(user));
}

export function clearUserData() {
    AppState.currentUser = null;
    localStorage.removeItem(AppConstants.ACTIVE_LOCAL_USER_KEY);
}

export function addNotification(message, type = 'info', duration = 3000) {
    const notification = {
        id: Date.now(),
        message,
        type, // 'info', 'success', 'error', 'warning'
        timestamp: new Date()
    };
    AppState.notifications.push(notification);
    showNotification(notification);

    if (duration > 0) {
        setTimeout(() => {
            removeNotification(notification.id);
        }, duration);
    }

    return notification.id;
}

function showNotification(notification) {
    const container = document.getElementById('notification-container') || createNotificationContainer();
    const element = document.createElement('div');
    element.className = `notification notification-${notification.type} fade-in`;
    element.id = `notif-${notification.id}`;
    element.innerHTML = `
        <div class="flex items-center gap-3">
            <span>${getNotificationIcon(notification.type)}</span>
            <span>${notification.message}</span>
        </div>
    `;
    container.appendChild(element);
}

function removeNotification(id) {
    const element = document.getElementById(`notif-${id}`);
    if (element) {
        element.classList.add('opacity-0');
        setTimeout(() => element.remove(), 300);
    }
    AppState.notifications = AppState.notifications.filter(n => n.id !== id);
}

function createNotificationContainer() {
    const container = document.createElement('div');
    container.id = 'notification-container';
    container.className = 'fixed top-4 right-4 z-50 space-y-2 max-w-sm';
    document.body.appendChild(container);
    return container;
}

function getNotificationIcon(type) {
    const icons = {
        'success': '✓',
        'error': '✕',
        'warning': '⚠',
        'info': 'ℹ'
    };
    return icons[type] || '•';
}

export function openSearchModal() {
    const modal = document.getElementById('search-modal');
    if (modal) {
        modal.classList.remove('hidden');
        modal.classList.add('flex');
        document.getElementById('search-input')?.focus();
    }
}

export function closeSearchModal() {
    const modal = document.getElementById('search-modal');
    if (modal) {
        modal.classList.add('hidden');
        modal.classList.remove('flex');
    }
}

console.log('✅ Core module loaded');
