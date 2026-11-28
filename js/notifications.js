/**
 * Notifications Module
 * Real-time notifications and event subscriptions
 */

import { AppState } from './core.js';

export class NotificationManager {
    constructor() {
        this.subscribers = new Map();
        this.notificationQueue = [];
    }

    subscribe(event, callback) {
        if (!this.subscribers.has(event)) {
            this.subscribers.set(event, []);
        }
        this.subscribers.get(event).push(callback);
    }

    unsubscribe(event, callback) {
        if (this.subscribers.has(event)) {
            const callbacks = this.subscribers.get(event);
            const index = callbacks.indexOf(callback);
            if (index > -1) {
                callbacks.splice(index, 1);
            }
        }
    }

    emit(event, data) {
        const callbacks = this.subscribers.get(event) || [];
        callbacks.forEach(callback => {
            try {
                callback(data);
            } catch (e) {
                console.error(`Error in notification callback for ${event}:`, e);
            }
        });
    }

    notify(title, message, options = {}) {
        const notification = {
            id: Date.now(),
            title,
            message,
            type: options.type || 'info',
            timestamp: new Date(),
            icon: options.icon,
            clickAction: options.clickAction
        };

        AppState.notifications.push(notification);
        this.emit('notification', notification);

        if (options.duration !== false) {
            setTimeout(() => {
                AppState.notifications = AppState.notifications.filter(n => n.id !== notification.id);
                this.emit('notification:dismiss', notification);
            }, options.duration || 3000);
        }

        // Try to show browser notification if supported
        if ('Notification' in window && Notification.permission === 'granted') {
            new Notification(title, {
                body: message,
                icon: options.icon,
                badge: options.icon
            });
        }

        return notification;
    }
}

export const notificationManager = new NotificationManager();

export const NotificationEvents = {
    NEW_POST: 'new_post',
    NEW_REPLY: 'new_reply',
    NEW_MESSAGE: 'new_message',
    MEMBER_JOINED: 'member_joined',
    MEMBER_LEFT: 'member_left',
    POST_LIKED: 'post_liked',
    POST_PINNED: 'post_pinned',
    ACHIEVEMENT_EARNED: 'achievement_earned',
    ALERT: 'alert'
};

export function requestNotificationPermission() {
    if ('Notification' in window && Notification.permission === 'default') {
        Notification.requestPermission().then(permission => {
            console.log('Notification permission:', permission);
        });
    }
}

export function notifyNewPost(author, preview) {
    return notificationManager.notify(
        'New Post',
        `${author}: ${preview.substring(0, 50)}...`,
        {
            type: 'info',
            icon: '📝',
            duration: 5000
        }
    );
}

export function notifyNewReply(author, preview) {
    return notificationManager.notify(
        'New Reply',
        `${author} replied: ${preview.substring(0, 40)}...`,
        {
            type: 'info',
            icon: '💬',
            duration: 5000
        }
    );
}

export function notifyMemberActivity(member, action) {
    const messages = {
        'joined': `${member} joined the camp!`,
        'left': `${member} left the camp`,
        'online': `${member} is online`,
        'offline': `${member} went offline`
    };

    return notificationManager.notify(
        'Team Activity',
        messages[action] || `${member} ${action}`,
        {
            type: 'info',
            icon: '👥',
            duration: 3000
        }
    );
}

export function notifyAchievementEarned(user, badge) {
    return notificationManager.notify(
        'Achievement Unlocked!',
        `${user} earned "${badge.name}" badge!`,
        {
            type: 'success',
            icon: badge.icon,
            duration: 5000
        }
    );
}

export function notifyAlert(title, message, options = {}) {
    return notificationManager.notify(title, message, {
        type: 'warning',
        icon: '⚠️',
        duration: 5000,
        ...options
    });
}

export function renderNotification(notification) {
    const typeColors = {
        'success': 'bg-green-900 border-green-500',
        'error': 'bg-red-900 border-red-500',
        'warning': 'bg-yellow-900 border-yellow-500',
        'info': 'bg-blue-900 border-blue-500'
    };

    const typeIcons = {
        'success': '✓',
        'error': '✕',
        'warning': '⚠',
        'info': 'ℹ'
    };

    const colorClass = typeColors[notification.type] || typeColors['info'];
    const icon = notification.icon || typeIcons[notification.type];

    return `
        <div class="cabin-card border ${colorClass} p-4 flex items-start gap-3">
            <span class="text-2xl">${icon}</span>
            <div class="flex-1">
                <h4 class="font-bold text-white">${notification.title}</h4>
                <p class="text-sm text-blue-200">${notification.message}</p>
                <div class="text-xs text-blue-400 mt-1">
                    ${new Date(notification.timestamp).toLocaleTimeString()}
                </div>
            </div>
        </div>
    `;
}

console.log('✅ Notifications module loaded');
