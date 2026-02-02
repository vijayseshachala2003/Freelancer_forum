"""
Forum - External User UI Components
Features accessible to external users
"""

import streamlit as st
from typing import Dict, List
from data_store import data
from utils import *


def show_external_questions_feed(user_id: str, role: str):
    """Show questions feed for external users"""
    st.title("💬 Questions Feed")
    
    # Ask a question button at the top
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("❓ Ask a Question", type="primary", use_container_width=True):
            st.session_state.show_ask_question = True
            st.rerun()
    
    # Check if we should show the ask question form
    if st.session_state.get('show_ask_question', False):
        show_ask_question_form(user_id, role)
        return
    
    # Get accessible questions
    all_questions = data.get_questions_for_user(user_id, role)
    
    if not all_questions:
        st.info("📭 No questions yet. Be the first to ask!")
        return
    
    # Get user's projects for filtering
    projects = get_user_projects(user_id, role)
    
    # Filters
    col1, col2, col3 = st.columns([2, 2, 3])
    
    with col1:
        project_filter = st.selectbox(
            "Filter by Project",
            options=["All Projects"] + [p['name'] for p in projects],
            key="ext_project_filter"
        )
    
    with col2:
        status_filter = st.selectbox(
            "Filter by Status",
            options=["All Status", "Open", "Answered", "Closed"],
            key="ext_status_filter"
        )
    
    with col3:
        search_query = st.text_input("🔍 Search questions...", key="ext_search")
    
    # Apply filters
    filtered_questions = all_questions.copy()
    
    if project_filter != "All Projects":
        project_id = next((p['id'] for p in projects if p['name'] == project_filter), None)
        if project_id:
            filtered_questions = [q for q in filtered_questions if q['project_id'] == project_id]
    
    if status_filter != "All Status":
        status_map = {"Open": "open", "Answered": "answered", "Closed": "closed"}
        filtered_questions = [q for q in filtered_questions if q['status'] == status_map[status_filter]]
    
    if search_query:
        search_lower = search_query.lower()
        filtered_questions = [
            q for q in filtered_questions 
            if search_lower in q['title'].lower() or search_lower in q.get('body_md', '').lower()
        ]
    
    # Display count
    st.write(f"**Showing {len(filtered_questions)} of {len(all_questions)} questions**")
    
    if not filtered_questions:
        st.info("No questions match your filters.")
        return
    
    # Sort by recent
    filtered_questions.sort(key=lambda x: x['updated_at'], reverse=True)
    
    # Display questions
    for question in filtered_questions:
        show_question_card_external(question, user_id)


def show_question_card_external(question: Dict, user_id: str):
    """Show question card for external users"""
    project = data.get_project_by_id(question['project_id'])
    author = data.get_user_by_id(question['author_id'])
    tags = data.get_question_tags(question['id'])
    
    with st.container():
        # Header
        col1, col2 = st.columns([4, 1])
        
        with col1:
            # Show pending badge if it's user's own pending question
            if not question['published'] and question['author_id'] == user_id:
                st.caption(f"🟡 **Pending Review** • {project['name'] if project else 'Unknown'}")
            else:
                st.caption(f"{get_status_badge(question['status'])} • {project['name'] if project else 'Unknown'}")
        
        with col2:
            if st.button("View", key=f"view_ext_{question['id']}", use_container_width=True):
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


def show_external_profile(profile: Dict):
    """Show profile page for external users"""
    st.title("👤 My Profile")
    
    # User info
    st.subheader("Account Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**Alias:** `{profile['alias']}`")
        st.write(f"**Display Name:** {profile.get('display_name') or 'Not set'}")
    
    with col2:
        st.write(f"**Role:** {get_role_badge(profile['role'])}")
        st.write(f"**Member since:** {format_datetime(profile['created_at'])}")
    
    st.divider()
    
    # Projects
    st.subheader("📁 My Projects")
    
    projects = get_user_projects(profile['id'], profile['role'])
    
    if projects:
        for project in projects:
            with st.expander(f"📁 {project['name']}", expanded=False):
                st.write(f"**Description:** {project.get('description', 'N/A')}")
                st.write(f"**Status:** {'✅ Active' if project.get('is_active') else '❌ Inactive'}")
                
                # Question stats
                user_questions = [
                    q for q in data.questions 
                    if q['project_id'] == project['id'] and q['author_id'] == profile['id']
                ]
                st.write(f"**My Questions:** {len(user_questions)}")
    else:
        st.info("You are not assigned to any projects yet.")
    
    st.divider()
    
    # Activity summary
    st.subheader("📊 My Activity")
    
    user_questions = [q for q in data.questions if q['author_id'] == profile['id']]
    pending_questions = [q for q in user_questions if not q['published']]
    published_questions = [q for q in user_questions if q['published']]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Questions", len(user_questions))
    
    with col2:
        st.metric("Pending Review", len(pending_questions))
    
    with col3:
        st.metric("Published", len(published_questions))
    
    st.divider()
    
    st.info("💡 **Tip:** Questions pending review are only visible to you and project managers. Once reviewed and published, they will be visible to all project members.")


def show_external_my_questions(user_id: str):
    """Show user's own questions"""
    st.title("📝 My Questions")
    
    # Ask a question button at the top
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("❓ Ask a Question", type="primary", use_container_width=True, key="ask_btn_my_questions"):
            st.session_state.show_ask_question = True
            st.rerun()
    
    # Check if we should show the ask question form
    if st.session_state.get('show_ask_question', False):
        profile = get_current_profile()
        show_ask_question_form(user_id, profile.get('role') if profile else 'external')
        return
    
    user_questions = [q for q in data.questions if q['author_id'] == user_id]
    
    if not user_questions:
        st.info("You haven't asked any questions yet.")
        return
    
    # Tabs for pending and published
    tab1, tab2 = st.tabs(["🟡 Pending Review", "✅ Published"])
    
    with tab1:
        pending = [q for q in user_questions if not q['published']]
        if pending:
            st.write(f"**{len(pending)} question(s) awaiting manager review**")
            st.caption("These questions are only visible to you and project managers until they are reviewed and published.")
            st.divider()
            for q in pending:
                show_question_card_external(q, user_id)
        else:
            st.info("No questions pending review.")
    
    with tab2:
        published = [q for q in user_questions if q['published']]
        if published:
            st.write(f"**{len(published)} published question(s)**")
            st.divider()
            for q in published:
                show_question_card_external(q, user_id)
        else:
            st.info("No published questions yet.")


def show_ask_question_form(user_id: str, role: str):
    """Show form for asking a new question"""
    st.title("❓ Ask a Question")
    
    # Get user's projects
    projects = get_user_projects(user_id, role)
    
    if not projects:
        st.error("You are not assigned to any projects. Please contact an administrator.")
        if st.button("← Back to Questions"):
            st.session_state.show_ask_question = False
            st.rerun()
        return
    
    # Back button
    if st.button("← Back to Questions"):
        st.session_state.show_ask_question = False
        st.rerun()
    
    st.divider()
    
    # Form
    with st.form("ask_question_form", clear_on_submit=True):
        st.subheader("New Question")
        
        # Project selection
        project_options = {p['name']: p['id'] for p in projects}
        selected_project_name = st.selectbox(
            "Select Project *",
            options=list(project_options.keys()),
            help="Choose the project this question relates to"
        )
        
        # Title
        question_title = st.text_input(
            "Question Title *",
            placeholder="e.g., How to handle Chrome extension permissions?",
            help="Enter a clear, descriptive title for your question"
        )
        
        # Body
        question_body = st.text_area(
            "Question Details *",
            placeholder="Describe your question in detail... (supports Markdown)",
            height=300,
            help="Provide as much detail as possible. You can use Markdown formatting."
        )
        
        # Tags (optional)
        all_tags = data.tags
        tag_options = {tag['name']: tag['id'] for tag in all_tags}
        selected_tags = st.multiselect(
            "Tags (optional)",
            options=list(tag_options.keys()),
            help="Select relevant tags to help categorize your question"
        )
        
        # Info message
        st.info("ℹ️ Your question will be submitted for review. It will be visible to you and project managers until it is reviewed and published.")
        
        # Submit button
        col1, col2 = st.columns([3, 1])
        with col2:
            submitted = st.form_submit_button("Submit Question", type="primary", use_container_width=True)
        
        if submitted:
            # Validation
            if not question_title.strip():
                show_error("Question title is required.")
            elif not question_body.strip():
                show_error("Question details are required.")
            else:
                # Get selected project ID
                project_id = project_options[selected_project_name]
                
                # Get selected tag IDs
                tag_ids = [tag_options[tag_name] for tag_name in selected_tags]
                
                # Create question
                new_question = data.add_question(
                    project_id=project_id,
                    author_id=user_id,
                    title=question_title.strip(),
                    body_md=question_body.strip(),
                    tag_ids=tag_ids
                )
                
                if new_question:
                    show_success("Question submitted successfully! It is now pending review and will be visible to project managers.")
                    st.session_state.show_ask_question = False
                    # Optionally navigate to the new question
                    from utils import set_selected_question
                    set_selected_question(new_question['id'])
                    st.rerun()
                else:
                    show_error("Failed to submit question. Please try again.")
