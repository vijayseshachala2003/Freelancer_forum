"""
Forum - Admin UI Components
Features accessible to admins (full system access)
"""

import streamlit as st
from typing import Dict, List
from data_store import data
from utils import *


def show_admin_panel():
    """Admin-only panel"""
    st.title("⚙️ Admin Panel")
    
    profile = get_current_profile()
    role = profile.get('role')
    
    if role != 'admin':
        st.error("❌ Access denied. Admin only.")
        return
    
    tab1, tab2, tab3 = st.tabs(["👥 Users", "📊 System Stats", "🟡 All Pending Questions"])
    
    with tab1:
        show_users_management()
    
    with tab2:
        show_system_statistics()
    
    with tab3:
        show_all_pending_questions()


def show_users_management():
    """User management section"""
    st.subheader("👥 User Management")
    
    total_users = len(data.users)
    st.write(f"**Total Users:** {total_users}")
    
    # Count by role
    admin_count = len([u for u in data.users.values() if u['role'] == 'admin'])
    manager_count = len([u for u in data.users.values() if u['role'] == 'manager'])
    external_count = len([u for u in data.users.values() if u['role'] == 'external'])
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("👑 Admins", admin_count)
    with col2:
        st.metric("⭐ Managers", manager_count)
    with col3:
        st.metric("👤 External", external_count)
    
    st.divider()
    
    # User list
    for username, user in data.users.items():
        with st.expander(f"{get_display_name(user)} ({user['role'].title()})"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Email:** {user['email']}")
                st.write(f"**Alias:** `{user['alias']}`")
                st.write(f"**Display Name:** {user.get('display_name') or 'Not set'}")
            
            with col2:
                st.write(f"**Role:** {get_role_badge(user['role'])}")
                st.write(f"**Joined:** {format_datetime(user['created_at'])}")
            
            # Show projects
            user_projects = get_user_projects(user['id'], user['role'])
            st.write(f"**Projects ({len(user_projects)}):**")
            if user_projects:
                for proj in user_projects:
                    st.write(f"- {proj['name']}")
            else:
                st.write("No projects assigned")
            
            # Show activity
            user_questions = [q for q in data.questions if q['author_id'] == user['id']]
            user_answers = [a for a in data.answers if a['author_id'] == user['id']]
            st.write(f"**Activity:** {len(user_questions)} questions, {len(user_answers)} answers")


def show_system_statistics():
    """System statistics section"""
    st.subheader("📈 System Statistics")
    
    # Calculate question statistics across ALL projects
    all_questions = data.questions
    total_questions = len(all_questions)
    pending_questions = len([q for q in all_questions if not q['published']])
    published_questions = len([q for q in all_questions if q['published']])
    open_questions = len([q for q in all_questions if q['published'] and q.get('status') == 'open'])
    answered_questions = len([q for q in all_questions if q['published'] and q.get('status') == 'answered'])
    closed_questions = len([q for q in all_questions if q['published'] and q.get('status') == 'closed'])
    
    # Overview metrics
    st.write("**Platform Overview**")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Projects", len(data.projects))
    
    with col2:
        st.metric("Total Questions", total_questions)
    
    with col3:
        st.metric("Total Answers", len(data.answers))
    
    with col4:
        st.metric("Total Tags", len(data.tags))
    
    st.divider()
    
    # Question Status Breakdown
    st.write("**Question Status Overview**")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("🟡 Pending Review", pending_questions)
    
    with col2:
        st.metric("🟢 Open", open_questions)
    
    with col3:
        st.metric("✅ Answered", answered_questions)
    
    with col4:
        st.metric("🔴 Closed", closed_questions)
    
    # Percentages
    if total_questions > 0:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            pending_pct = (pending_questions / total_questions * 100)
            st.caption(f"Pending: {pending_pct:.1f}%")
        
        with col2:
            published_pct = (published_questions / total_questions * 100)
            st.caption(f"Published: {published_pct:.1f}%")
        
        with col3:
            answered_pct = (answered_questions / total_questions * 100) if total_questions > 0 else 0
            st.caption(f"Answered: {answered_pct:.1f}%")
    
    st.divider()
    
    # Projects breakdown
    st.write("**Projects Breakdown**")
    for proj in data.projects.values():
        proj_questions = [q for q in data.questions if q['project_id'] == proj['id']]
        proj_total = len(proj_questions)
        proj_pending = len([q for q in proj_questions if not q['published']])
        proj_open = len([q for q in proj_questions if q['published'] and q.get('status') == 'open'])
        proj_answered = len([q for q in proj_questions if q['published'] and q.get('status') == 'answered'])
        proj_members = len([m for m in data.project_members if m['project_id'] == proj['id']])
        
        with st.expander(f"📁 {proj['name']} - {proj_total} questions", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Questions:**")
                st.write(f"- 🟡 Pending: {proj_pending}")
                st.write(f"- 🟢 Open: {proj_open}")
                st.write(f"- ✅ Answered: {proj_answered}")
            
            with col2:
                st.write(f"**Members:** {proj_members}")
                st.write(f"**Status:** {'Active' if proj.get('is_active') else 'Inactive'}")
                st.write(f"**Created:** {proj['created_at'][:10]}")


def show_all_pending_questions():
    """Show all pending questions across all projects (admin view)"""
    st.subheader("🟡 All Pending Questions")
    st.caption("Review questions pending across all projects")
    
    all_pending = [q for q in data.questions if not q['published']]
    
    if not all_pending:
        st.success("✅ No questions pending review across all projects!")
        return
    
    st.write(f"**{len(all_pending)} question(s) pending review system-wide**")
    
    # Filter by project
    all_projects = list(data.projects.values())
    project_filter = st.selectbox(
        "Filter by Project",
        options=["All Projects"] + [p['name'] for p in all_projects],
        key="admin_pending_filter"
    )
    
    # Apply filter
    filtered = all_pending.copy()
    if project_filter != "All Projects":
        project_id = next((p['id'] for p in all_projects if p['name'] == project_filter), None)
        if project_id:
            filtered = [q for q in filtered if q['project_id'] == project_id]
    
    st.divider()
    
    if not filtered:
        st.info("No pending questions for selected filter.")
        return
    
    # Sort by project and date
    filtered.sort(key=lambda x: (x['project_id'], x['created_at']), reverse=True)
    
    # Display pending questions
    for question in filtered:
        show_admin_pending_question_card(question)


def show_admin_pending_question_card(question: Dict):
    """Show pending question card for admin"""
    project = data.get_project_by_id(question['project_id'])
    author = data.get_user_by_id(question['author_id'])
    tags = data.get_question_tags(question['id'])
    
    with st.container():
        # Header
        st.markdown(f"### 🟡 Pending in {project['name'] if project else 'Unknown Project'}")
        
        # Title
        st.subheader(question['title'])
        
        # Preview body
        body_preview = question.get('body_md', '')[:200]
        if len(question.get('body_md', '')) > 200:
            body_preview += "..."
        st.write(body_preview)
        
        # Tags
        if tags:
            tag_names = " ".join([f"`{tag['name']}`" for tag in tags])
            st.caption(tag_names)
        
        # Author and date
        col1, col2 = st.columns(2)
        with col1:
            st.caption(f"👤 Asked by **{get_display_name(author) if author else 'Unknown'}**")
        with col2:
            st.caption(f"🕒 {format_datetime(question['created_at'])}")
        
        # Action buttons
        col1, col2 = st.columns([2, 2])
        
        with col1:
            if st.button("📖 View Details", key=f"view_admin_pending_{question['id']}", use_container_width=True):
                set_selected_question(question['id'])
                st.rerun()
        
        with col2:
            if st.button("✅ Publish", key=f"publish_admin_{question['id']}", type="primary", use_container_width=True):
                if data.publish_question(question['id']):
                    show_success("Question published successfully!")
                    st.rerun()
                else:
                    show_error("Failed to publish question.")
        
        st.divider()
