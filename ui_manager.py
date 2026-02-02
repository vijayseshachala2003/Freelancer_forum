"""
Forum - Manager UI Components
Features accessible to managers (includes external features + publishing)
"""

import streamlit as st
from typing import Dict, List
from data_store import data
from utils import *
from ui_external import show_question_card_external


def show_manager_questions_feed(user_id: str, role: str):
    """Show questions feed for managers with pending questions tab"""
    st.title("💬 Questions Feed")
    
    # Get accessible questions (includes pending questions)
    all_questions = data.get_questions_for_user(user_id, role)
    
    if not all_questions:
        st.info("📭 No questions yet.")
        return
    
    # Count pending questions
    pending_count = len([q for q in all_questions if not q['published']])
    
    # Tabs
    if pending_count > 0:
        tab1, tab2 = st.tabs([
            f"🟡 Pending Review ({pending_count})",
            "✅ Published Questions"
        ])
    else:
        tab1, tab2 = st.tabs([
            "🟡 Pending Review",
            "✅ Published Questions"
        ])
    
    # Get user's projects for filtering
    projects = get_user_projects(user_id, role)
    
    with tab1:
        show_pending_questions_tab(all_questions, projects, user_id)
    
    with tab2:
        show_published_questions_tab(all_questions, projects, user_id)


def show_pending_questions_tab(all_questions: List[Dict], projects: List[Dict], user_id: str):
    """Show pending questions requiring review"""
    pending_questions = [q for q in all_questions if not q['published']]
    
    if not pending_questions:
        st.info("✅ No questions pending review. Great job!")
        return
    
    st.write(f"**{len(pending_questions)} question(s) awaiting your review**")
    st.caption("These questions are private until you review and publish them.")
    
    # Filters for pending
    col1, col2 = st.columns([3, 4])
    
    with col1:
        project_filter = st.selectbox(
            "Filter by Project",
            options=["All Projects"] + [p['name'] for p in projects],
            key="mgr_pending_project_filter"
        )
    
    with col2:
        search_query = st.text_input("🔍 Search...", key="mgr_pending_search")
    
    # Apply filters
    filtered = pending_questions.copy()
    
    if project_filter != "All Projects":
        project_id = next((p['id'] for p in projects if p['name'] == project_filter), None)
        if project_id:
            filtered = [q for q in filtered if q['project_id'] == project_id]
    
    if search_query:
        search_lower = search_query.lower()
        filtered = [
            q for q in filtered 
            if search_lower in q['title'].lower() or search_lower in q.get('body_md', '').lower()
        ]
    
    st.divider()
    
    if not filtered:
        st.info("No pending questions match your filters.")
        return
    
    # Sort by recent
    filtered.sort(key=lambda x: x['created_at'], reverse=True)
    
    # Display pending questions
    for question in filtered:
        show_pending_question_card(question, user_id)


def show_pending_question_card(question: Dict, manager_id: str):
    """Show pending question card with publish action"""
    project = data.get_project_by_id(question['project_id'])
    author = data.get_user_by_id(question['author_id'])
    tags = data.get_question_tags(question['id'])
    
    with st.container():
        # Header with prominent pending badge
        st.markdown(f"### 🟡 Pending Review")
        st.caption(f"**Project:** {project['name'] if project else 'Unknown'}")
        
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
        col1, col2, col3 = st.columns([2, 2, 3])
        
        with col1:
            if st.button("📖 View Details", key=f"view_pending_{question['id']}", use_container_width=True):
                set_selected_question(question['id'])
                st.rerun()
        
        with col2:
            if st.button("✅ Publish", key=f"publish_{question['id']}", type="primary", use_container_width=True):
                if data.publish_question(question['id']):
                    show_success("Question published successfully! It is now visible to all project members.")
                    st.rerun()
                else:
                    show_error("Failed to publish question.")
        
        st.divider()


def show_published_questions_tab(all_questions: List[Dict], projects: List[Dict], user_id: str):
    """Show published questions"""
    published_questions = [q for q in all_questions if q['published']]
    
    if not published_questions:
        st.info("No published questions yet.")
        return
    
    # Filters
    col1, col2, col3 = st.columns([2, 2, 3])
    
    with col1:
        project_filter = st.selectbox(
            "Filter by Project",
            options=["All Projects"] + [p['name'] for p in projects],
            key="mgr_published_project_filter"
        )
    
    with col2:
        status_filter = st.selectbox(
            "Filter by Status",
            options=["All Status", "Open", "Answered", "Closed"],
            key="mgr_published_status_filter"
        )
    
    with col3:
        search_query = st.text_input("🔍 Search...", key="mgr_published_search")
    
    # Apply filters
    filtered = published_questions.copy()
    
    if project_filter != "All Projects":
        project_id = next((p['id'] for p in projects if p['name'] == project_filter), None)
        if project_id:
            filtered = [q for q in filtered if q['project_id'] == project_id]
    
    if status_filter != "All Status":
        status_map = {"Open": "open", "Answered": "answered", "Closed": "closed"}
        filtered = [q for q in filtered if q['status'] == status_map[status_filter]]
    
    if search_query:
        search_lower = search_query.lower()
        filtered = [
            q for q in filtered 
            if search_lower in q['title'].lower() or search_lower in q.get('body_md', '').lower()
        ]
    
    # Display count
    st.write(f"**Showing {len(filtered)} of {len(published_questions)} published questions**")
    
    if not filtered:
        st.info("No questions match your filters.")
        return
    
    st.divider()
    
    # Sort by recent
    filtered.sort(key=lambda x: x['updated_at'], reverse=True)
    
    # Display questions
    for question in filtered:
        show_manager_question_card(question, user_id)


def show_manager_question_card(question: Dict, user_id: str):
    """Show published question card for managers"""
    project = data.get_project_by_id(question['project_id'])
    author = data.get_user_by_id(question['author_id'])
    tags = data.get_question_tags(question['id'])
    
    with st.container():
        # Header
        col1, col2 = st.columns([4, 1])
        
        with col1:
            st.caption(f"{get_status_badge(question['status'])} • {project['name'] if project else 'Unknown'}")
        
        with col2:
            if st.button("View", key=f"view_mgr_{question['id']}", use_container_width=True):
                set_selected_question(question['id'])
                st.rerun()
        
        # Title
        st.subheader(question['title'])
        
        # Preview body
        body_preview = question.get('body_md', '')[:150]
        if len(question.get('body_md', '')) > 150:
            body_preview += "..."
        st.write(body_preview)
        
        # Tags
        if tags:
            tag_names = " ".join([f"`{tag['name']}`" for tag in tags])
            st.caption(tag_names)
        
        # Footer
        col1, col2 = st.columns(2)
        with col1:
            st.caption(f"Asked by {get_display_name(author) if author else 'Unknown'}")
        with col2:
            st.caption(f"Updated {format_datetime(question['updated_at'])}")
        
        st.divider()


def show_manager_dashboard(user_id: str, role: str):
    """Show dashboard for managers"""
    st.title("📊 Manager Dashboard")
    
    # Get manager's projects
    projects = get_user_projects(user_id, role)
    
    if not projects:
        st.info("You are not managing any projects yet.")
        return
    
    # Calculate statistics
    all_questions = data.get_questions_for_user(user_id, role)
    pending_questions = [q for q in all_questions if not q['published']]
    published_questions = [q for q in all_questions if q['published']]
    open_questions = [q for q in published_questions if q.get('status') == 'open']
    answered_questions = [q for q in published_questions if q.get('status') == 'answered']
    
    # Overview metrics
    st.subheader("Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("My Projects", len(projects))
    
    with col2:
        st.metric("🟡 Pending Review", len(pending_questions))
    
    with col3:
        st.metric("🟢 Open Questions", len(open_questions))
    
    with col4:
        st.metric("✅ Answered Questions", len(answered_questions))
    
    st.divider()
    
    # Projects breakdown
    st.subheader("📁 My Projects")
    
    for proj in projects:
        with st.expander(f"📁 {proj['name']}", expanded=False):
            st.write(f"**Description:** {proj.get('description') or 'N/A'}")
            st.write(f"**Status:** {'Active' if proj.get('is_active') else 'Inactive'}")
            st.write(f"**Created:** {proj['created_at'][:10]}")
            
            # Project question breakdown
            proj_questions = [q for q in all_questions if q['project_id'] == proj['id']]
            proj_pending = len([q for q in proj_questions if not q['published']])
            proj_open = len([q for q in proj_questions if q['published'] and q.get('status') == 'open'])
            proj_answered = len([q for q in proj_questions if q['published'] and q.get('status') == 'answered'])
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Questions:**")
                st.write(f"- 🟡 Pending: {proj_pending}")
                st.write(f"- 🟢 Open: {proj_open}")
                st.write(f"- ✅ Answered: {proj_answered}")
            
            with col2:
                # Members
                members = get_project_members(proj['id'])
                st.write(f"**Members ({len(members)}):**")
                for member in members[:5]:  # Show first 5
                    user = member.get('user')
                    if user:
                        name = get_display_name(user)
                        member_role = member.get('role', 'external')
                        st.write(f"- {name} ({member_role})")
                if len(members) > 5:
                    st.write(f"... and {len(members) - 5} more")
    
    st.divider()
    
    # Pending questions alert
    if pending_questions:
        st.warning(f"⚠️ You have **{len(pending_questions)} question(s)** pending review. Visit the Questions Feed to review and publish them.")
