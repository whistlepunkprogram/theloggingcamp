/**
 * Reactions Module
 * Post reactions with emojis and engagement tracking
 */

import { AppState } from './core.js';

export const ReactionEmojis = {
    THUMBS_UP: '👍',
    HEART: '❤️',
    FIRE: '🔥',
    LAUGH: '😂',
    THINKING: '🤔',
    ROCKET: '🚀',
    PARTY: '🎉',
    AWARD: '🏆'
};

export class PostReaction {
    constructor(postId, emoji) {
        this.postId = postId;
        this.emoji = emoji;
        this.users = [];
        this.timestamp = new Date();
    }

    addUser(userId) {
        if (!this.users.includes(userId)) {
            this.users.push(userId);
            return true;
        }
        return false;
    }

    removeUser(userId) {
        const index = this.users.indexOf(userId);
        if (index > -1) {
            this.users.splice(index, 1);
            return true;
        }
        return false;
    }

    hasUserReacted(userId) {
        return this.users.includes(userId);
    }

    getCount() {
        return this.users.length;
    }
}

export function addReactionToPost(postId, emoji, userId) {
    const post = AppState.posts.find(p => p.id === postId);
    if (!post) return false;

    if (!post.reactions) post.reactions = [];

    let reaction = post.reactions.find(r => r.emoji === emoji);
    if (!reaction) {
        reaction = new PostReaction(postId, emoji);
        post.reactions.push(reaction);
    }

    if (reaction.addUser(userId)) {
        updatePostEngagement(postId);
        return true;
    }
    return false;
}

export function removeReactionFromPost(postId, emoji, userId) {
    const post = AppState.posts.find(p => p.id === postId);
    if (!post || !post.reactions) return false;

    const reaction = post.reactions.find(r => r.emoji === emoji);
    if (reaction && reaction.removeUser(userId)) {
        if (reaction.getCount() === 0) {
            post.reactions = post.reactions.filter(r => r.emoji !== emoji);
        }
        updatePostEngagement(postId);
        return true;
    }
    return false;
}

export function getPostReactions(postId) {
    const post = AppState.posts.find(p => p.id === postId);
    return post?.reactions || [];
}

export function renderReactionButtons(postId, currentUserId) {
    const reactions = getPostReactions(postId);
    const buttons = Object.entries(ReactionEmojis).map(([name, emoji]) => {
        const reaction = reactions.find(r => r.emoji === emoji);
        const count = reaction?.getCount() || 0;
        const hasReacted = reaction?.hasUserReacted(currentUserId) || false;

        return `
            <button class="reaction-button ${hasReacted ? 'active' : ''}" 
                    data-emoji="${emoji}"
                    data-post-id="${postId}">
                <span>${emoji}</span>
                <span class="text-xs">${count > 0 ? count : ''}</span>
            </button>
        `;
    }).join('');

    return `<div class="flex flex-wrap gap-2 mt-3">${buttons}</div>`;
}

function updatePostEngagement(postId) {
    const post = AppState.posts.find(p => p.id === postId);
    if (post) {
        const totalReactions = post.reactions?.reduce((sum, r) => sum + r.getCount(), 0) || 0;
        post.engagementScore = (post.replies?.length || 0) * 10 + totalReactions * 5;
    }
}

console.log('✅ Reactions module loaded');
