"""
Forum - Project Q&A Platform
Improved Version with Publish/Review Workflow

Main application entry point
"""

import streamlit as st
from utils import *
from ui_shared import *
from ui_external import *
from ui_manager import *
from ui_admin import *

# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Forum - Project Q&A",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# INITIALIZE SESSION STATE
# ============================================

init_session_state()

# ============================================
# MAIN ROUTING
# ============================================

def main():
    """Main application router"""
    
    # Check authentication
    if not st.session_state.user or not st.session_state.profile:
        show_login_page()
        return
    
    profile = get_current_profile()
    user_id = profile['id']
    role = profile['role']
    
    # Check if viewing a specific question
    if st.session_state.get('selected_question'):
        from ui_shared import show_question_detail
        show_question_detail(st.session_state.selected_question, user_id, role)
        return
    
    # Render sidebar and get selected page
    selected_page = render_sidebar()
    
    # Route to appropriate page based on role and selection
    route_to_page(selected_page, user_id, role)


def route_to_page(page_name: str, user_id: str, role: str):
    """Route to appropriate page based on selection"""
    
    # Clear ask question state when navigating to different pages
    if page_name != "Questions Feed" and page_name != "My Questions":
        if 'show_ask_question' in st.session_state:
            st.session_state.show_ask_question = False
    
    if page_name == "Questions Feed":
        show_questions_feed(user_id, role)
    
    elif page_name == "My Questions":
        if is_external():
            show_external_my_questions(user_id)
        else:
            st.error("This page is only for external users.")
    
    elif page_name == "My Profile":
        show_profile_page(user_id, role)
    
    elif page_name == "Dashboard":
        if is_manager():
            show_manager_dashboard(user_id, role)
        else:
            st.error("This page is only for managers and admins.")
    
    elif page_name == "Admin Panel":
        if is_admin():
            show_admin_panel()
        else:
            st.error("This page is only for admins.")
    
    else:
        st.error(f"Unknown page: {page_name}")


def show_questions_feed(user_id: str, role: str):
    """Show questions feed based on user role"""
    if role in ['admin', 'manager']:
        # Managers and admins see pending review tab
        show_manager_questions_feed(user_id, role)
    else:
        # External users see only published questions (and their own)
        show_external_questions_feed(user_id, role)


def show_profile_page(user_id: str, role: str):
    """Show profile page based on user role"""
    profile = get_current_profile()
    
    if role == 'external':
        show_external_profile(profile)
    else:
        # Manager/Admin profile (can be similar to external for now)
        show_manager_admin_profile(profile)


def show_manager_admin_profile(profile: Dict):
    """Show profile page for managers and admins"""
    st.title("👤 My Profile")
    
    # User info
    st.subheader("Account Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**Alias:** `{profile['alias']}`")
        st.write(f"**Display Name:** {profile.get('display_name') or 'Not set'}")
        st.write(f"**Email:** {profile['email']}")
    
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
                from data_store import data
                proj_questions = [q for q in data.questions if q['project_id'] == project['id']]
                pending = len([q for q in proj_questions if not q['published']])
                published = len([q for q in proj_questions if q['published']])
                
                st.write(f"**Questions:**")
                st.write(f"- 🟡 Pending: {pending}")
                st.write(f"- ✅ Published: {published}")
                
                # Members
                members = get_project_members(project['id'])
                st.write(f"**Members:** {len(members)}")
    else:
        st.info("You are not assigned to any projects yet.")
    
    st.divider()
    
    # Activity summary
    st.subheader("📊 My Activity")
    
    from data_store import data
    user_questions = [q for q in data.questions if q['author_id'] == profile['id']]
    user_answers = [a for a in data.answers if a['author_id'] == profile['id']]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Questions Asked", len(user_questions))
    
    with col2:
        st.metric("Answers Posted", len(user_answers))


# ============================================
# RUN APPLICATION
# ============================================

if __name__ == "__main__":
    main()
