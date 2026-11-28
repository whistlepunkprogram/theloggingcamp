/**
 * User Profiles Module
 * Handles user avatars, profiles, and user management
 */

import { AppState, AppConstants } from './core.js';

export class UserProfile {
    constructor(id, name, role, tier = 'Student') {
        this.id = id;
        this.name = name;
        this.role = role;
        this.tier = tier;
        this.avatar = this.generateAvatar();
        this.joinDate = new Date();
        this.bio = '';
        this.achievements = [];
        this.stats = {
            postsCount: 0,
            scoutingCount: 0,
            reputationScore: 0
        };
    }

    generateAvatar() {
        // Generate a gradient avatar based on user initials
        const initials = this.name
            .split(' ')
            .map(n => n[0])
            .join('')
            .toUpperCase()
            .slice(0, 2);
        return initials;
    }

    addAchievement(badge) {
        if (!this.achievements.find(a => a.id === badge.id)) {
            this.achievements.push({
                ...badge,
                earnedAt: new Date()
            });
        }
    }

    updateStats(type) {
        if (type === 'post') this.stats.postsCount++;
        if (type === 'scouting') this.stats.scoutingCount++;
        this.updateReputationScore();
    }

    updateReputationScore() {
        this.stats.reputationScore = 
            this.stats.postsCount * 10 + 
            this.stats.scoutingCount * 15 + 
            this.achievements.length * 50;
    }

    toJSON() {
        return {
            id: this.id,
            name: this.name,
            role: this.role,
            tier: this.tier,
            avatar: this.avatar,
            joinDate: this.joinDate,
            bio: this.bio,
            achievements: this.achievements,
            stats: this.stats
        };
    }
}

export const AchievementBadges = {
    FIRST_POST: {
        id: 'first_post',
        name: 'First Post',
        description: 'Made your first post',
        icon: '📝',
        color: 'blue'
    },
    SCOUT_MASTER: {
        id: 'scout_master',
        name: 'Scout Master',
        description: 'Completed 50 scouting reports',
        icon: '🔭',
        color: 'gold'
    },
    TEAM_PLAYER: {
        id: 'team_player',
        name: 'Team Player',
        description: 'Earned 100+ reputation points',
        icon: '👥',
        color: 'green'
    },
    QUICK_RESPONDER: {
        id: 'quick_responder',
        name: 'Quick Responder',
        description: 'Replied to 5 posts within 1 hour',
        icon: '⚡',
        color: 'gold'
    },
    NIGHT_OWL: {
        id: 'night_owl',
        name: 'Night Owl',
        description: 'Posted between midnight and 5 AM',
        icon: '🦉',
        color: 'blue'
    },
    MODERATOR: {
        id: 'moderator',
        name: 'Moderator',
        description: 'Trusted team member',
        icon: '👮',
        color: 'purple'
    }
};

export function createUserProfile(name, role, tier) {
    const profile = new UserProfile(`user_${Date.now()}`, name, role, tier);
    return profile;
}

export function renderUserProfile(user) {
    const element = document.createElement('div');
    element.className = 'cabin-card p-6 card-hover';
    element.innerHTML = `
        <div class="flex items-start gap-4">
            <div class="avatar text-lg font-bold">${user.avatar}</div>
            <div class="flex-1">
                <h3 class="text-lg font-bold text-white">${user.name}</h3>
                <p class="text-sm text-blue-200">${user.role}</p>
                <span class="inline-block mt-2 badge ${getBadgeColor(user.tier)}">${user.tier}</span>
                
                <div class="mt-4 grid grid-cols-3 gap-2 text-center">
                    <div class="text-sm">
                        <div class="text-lg font-bold text-amber-300">${user.stats.postsCount}</div>
                        <div class="text-xs text-blue-300">Posts</div>
                    </div>
                    <div class="text-sm">
                        <div class="text-lg font-bold text-amber-300">${user.stats.scoutingCount}</div>
                        <div class="text-xs text-blue-300">Scouting</div>
                    </div>
                    <div class="text-sm">
                        <div class="text-lg font-bold text-amber-300">${user.stats.reputationScore}</div>
                        <div class="text-xs text-blue-300">Rep</div>
                    </div>
                </div>

                ${user.bio ? `<p class="mt-3 text-sm text-blue-100">${user.bio}</p>` : ''}

                ${user.achievements.length > 0 ? `
                    <div class="mt-4">
                        <h4 class="text-xs font-bold text-amber-300 mb-2">Achievements</h4>
                        <div class="flex flex-wrap gap-2">
                            ${user.achievements.map(a => `
                                <div class="text-xl" title="${a.name}">${a.icon}</div>
                            `).join('')}
                        </div>
                    </div>
                ` : ''}
            </div>
        </div>
    `;
    return element;
}

function getBadgeColor(tier) {
    const colors = {
        'Student': 'badge-blue',
        'Mentor': 'badge-gold',
        'Lead': 'badge-green',
        'Admin': 'badge-gold'
    };
    return colors[tier] || 'badge-blue';
}

console.log('✅ User Profiles module loaded');
