"""
Forum - Shared UI Components
Components used across different roles
"""

import streamlit as st
from typing import Dict, List
from data_store import data
from utils import *


def show_question_detail(question_id: int, user_id: str, role: str):
    """Show detailed question view with answers"""
    question = data.get_question_by_id(question_id)
    
    if not question:
        st.error("Question not found.")
        if st.button("← Back to Questions"):
            clear_selected_question()
            st.rerun()
        return
    
    # Check access
    if not can_view_question(question, user_id, role):
        st.error("❌ You don't have permission to view this question.")
        if st.button("← Back to Questions"):
            clear_selected_question()
            st.rerun()
        return
    
    # Back button
    if st.button("← Back to Questions"):
        clear_selected_question()
        st.rerun()
    
    st.divider()
    
    # Question header
    show_question_header(question, user_id, role)
    
    st.divider()
    
    # Question body
    st.markdown(question.get('body_md', ''))
    
    # Tags
    tags = data.get_question_tags(question_id)
    if tags:
        st.write("")
        tag_names = " ".join([f"`{tag['name']}`" for tag in tags])
        st.caption(f"**Tags:** {tag_names}")
    
    st.divider()
    
    # Answers section
    show_answers_section(question, user_id, role)


def show_question_header(question: Dict, user_id: str, role: str):
    """Show question header with metadata and actions"""
    project = data.get_project_by_id(question['project_id'])
    author = data.get_user_by_id(question['author_id'])
    
    # Title
    st.title(question['title'])
    
    # Status and publish badge
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Show pending or published status
        if not question['published']:
            st.warning("🟡 **Pending Review** - This question is only visible to you and managers")
        else:
            status_badge = get_status_badge(question['status'])
            st.caption(f"{status_badge} • Published {format_datetime(question['published_at'])}")
    
    with col2:
        # Publish button for managers/admins if not yet published
        if not question['published'] and can_publish_questions():
            if st.button("✅ Publish Question", type="primary", use_container_width=True):
                if data.publish_question(question['id']):
                    show_success("Question published successfully! It is now visible to all project members.")
                    st.rerun()
                else:
                    show_error("Failed to publish question.")
    
    # Metadata
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.caption(f"**Project:** {project['name'] if project else 'Unknown'}")
    
    with col2:
        st.caption(f"**Asked by:** {get_display_name(author) if author else 'Unknown'}")
    
    with col3:
        st.caption(f"**Created:** {format_datetime(question['created_at'])}")


def show_answers_section(question: Dict, user_id: str, role: str):
    """Show answers section with ability to add answer for managers"""
    answers = data.get_question_answers(question['id'])
    
    # Check if current user is the question author
    is_question_author = question['author_id'] == user_id
    
    # Determine if answers should be visible
    # Answers are visible if:
    # 1. Question is published (visible to all), OR
    # 2. User is the question author (can see answers even if not published)
    answers_visible = question['published'] or is_question_author
    
    # Show acknowledgement if answer was just posted
    answer_posted_key = f"answer_posted_{question['id']}"
    if st.session_state.get(answer_posted_key, False):
        st.success("✅ **Answer has been posted successfully!**")
        # Clear the flag after showing
        st.session_state[answer_posted_key] = False
    
    # Section title
    st.subheader(f"💬 Answers ({len(answers)})")
    
    # Show answers based on visibility rules
    if not answers_visible:
        # Question not published and user is not the author
        st.info("ℹ️ Answers will be visible once this question is published.")
        
        # Manager can still add answer before publishing
        if can_answer_questions():
            st.write("")
            show_add_answer_form(question['id'], user_id)
        
        return
    
    # Show existing answers (either published or user is author)
    if answers:
        # Show info message if question is not published but user is author
        if not question['published'] and is_question_author:
            st.info("ℹ️ This question is pending review. You can see answers here, but they won't be visible to other project members until the question is published.")
        
        for answer in answers:
            show_answer_card(answer, question, user_id, role)
    else:
        st.info("No answers yet. Be the first to answer!")
    
    # Add answer form for managers/admins
    if can_answer_questions():
        st.divider()
        st.subheader("✍️ Post an Answer")
        show_add_answer_form(question['id'], user_id)


def show_answer_card(answer: Dict, question: Dict, user_id: str, role: str):
    """Show individual answer card"""
    author = data.get_user_by_id(answer['author_id'])
    
    with st.container():
        # Answer body
        st.markdown(answer['body_md'])
        
        # Answer footer
        col1, col2 = st.columns([2, 1])
        
        with col1:
            author_name = get_display_name(author) if author else 'Unknown'
            author_role = author.get('role', 'external') if author else 'external'
            st.caption(f"👤 {author_name} ({get_role_badge(author_role)})")
        
        with col2:
            st.caption(f"🕒 {format_datetime(answer['created_at'])}")
        
        st.divider()


def show_add_answer_form(question_id: int, user_id: str):
    """Show form to add new answer (managers/admins only)"""
    with st.form(key=f"answer_form_{question_id}"):
        answer_body = st.text_area(
            "Your Answer",
            placeholder="Write your answer here... (supports Markdown)",
            height=200,
            help="You can use Markdown formatting"
        )
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            submitted = st.form_submit_button("Post Answer", type="primary", use_container_width=True)
        
        if submitted:
            if not answer_body.strip():
                show_error("Answer cannot be empty.")
            else:
                # Add answer
                answer = data.add_answer(question_id, user_id, answer_body)
                if answer:
                    # Set flag to show acknowledgement after rerun
                    answer_posted_key = f"answer_posted_{question_id}"
                    st.session_state[answer_posted_key] = True
                    # Show immediate acknowledgement
                    st.success("✅ **Answer has been posted successfully!**")
                    st.balloons()  # Visual celebration
                    st.rerun()
                else:
                    show_error("Failed to post answer.")


def render_sidebar():
    """Render sidebar navigation"""
    profile = get_current_profile()
    
    with st.sidebar:
        # User info
        st.title("💬 Forum")
        
        display_name = get_display_name(profile)
        st.write(f"**{display_name}**")
        st.caption(get_role_badge(profile['role']))
        
        st.divider()
        
        # Navigation
        st.subheader("Navigation")
        
        # Common pages
        pages = ["Questions Feed"]
        
        # Role-specific pages
        if is_manager():
            pages.append("Dashboard")
        
        if is_external():
            pages.append("My Questions")
        
        pages.append("My Profile")
        
        if is_admin():
            pages.append("Admin Panel")
        
        selected_page = st.radio("Go to:", pages, label_visibility="collapsed")
        
        st.divider()
        
        # Logout
        if st.button("🚪 Logout", use_container_width=True):
            logout()
        
        # Demo info
        st.divider()
        st.caption("📝 **Demo Mode**")
        st.caption("This is a standalone demo with mock data.")
    
    return selected_page


def show_login_page():
    """Show login page"""
    st.title("💬 Forum - Project Q&A")
    st.subheader("Welcome! Please login to continue.")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="user@company.com")
            password = st.text_input("Password", type="password", placeholder="Enter password")
            
            submitted = st.form_submit_button("Login", type="primary", use_container_width=True)
            
            if submitted:
                user = data.authenticate(email, password)
                if user:
                    st.session_state.user = email
                    st.session_state.profile = user
                    show_success("Login successful!")
                    st.rerun()
                else:
                    show_error("Invalid credentials. Please try again.")
        
        st.divider()
        
        # Demo accounts info
        with st.expander("📋 Demo Accounts", expanded=True):
            st.write("**Admin Account:**")
            st.code("admin@company.com / admin123")
            
            st.write("**Manager Accounts:**")
            st.code("sarah.manager@company.com / manager123")
            st.code("mike.lead@company.com / manager123")
            
            st.write("**External User Accounts:**")
            st.code("john.dev@company.com / demo123")
            st.code("emma.qa@company.com / demo123")
            st.code("alex.support@company.com / demo123")
