"""
Forum - Utility Functions
"""

import streamlit as st
from typing import Optional, Dict, List
from data_store import data


def get_current_user() -> Optional[Dict]:
    """Get current logged-in user"""
    return st.session_state.get('user')


def get_current_profile() -> Optional[Dict]:
    """Get current user profile"""
    return st.session_state.get('profile')


def is_admin() -> bool:
    """Check if current user is admin"""
    profile = get_current_profile()
    return profile and profile.get('role') == 'admin'


def is_manager() -> bool:
    """Check if current user is manager or admin"""
    profile = get_current_profile()
    return profile and profile.get('role') in ['admin', 'manager']


def is_external() -> bool:
    """Check if current user is external"""
    profile = get_current_profile()
    return profile and profile.get('role') == 'external'


def can_answer_questions() -> bool:
    """Check if user can post answers"""
    return is_manager()


def can_publish_questions() -> bool:
    """Check if user can publish questions"""
    return is_manager()


def can_see_pending_questions() -> bool:
    """Check if user can see all pending questions"""
    return is_manager()


def get_user_projects(user_id: str, role: str) -> List[Dict]:
    """Get projects accessible to user"""
    return data.get_user_projects(user_id, role)


def get_project_members(project_id: int) -> List[Dict]:
    """Get members of a project"""
    return data.get_project_members(project_id)


def user_can_access_project(user_id: str, project_id: int, role: str) -> bool:
    """Check if user can access project"""
    return data.user_can_access_project(user_id, project_id, role)


def can_view_question(question: Dict, user_id: str, role: str) -> bool:
    """Check if user can view a specific question"""
    # Check project access first
    if not user_can_access_project(user_id, question['project_id'], role):
        return False
    
    # Admins and managers see everything in their projects
    if role in ['admin', 'manager']:
        return True
    
    # External users see:
    # 1. Published questions
    # 2. Their own questions
    return question['published'] or question['author_id'] == user_id


def get_display_name(user: Dict) -> str:
    """Get user display name or alias"""
    return user.get('display_name') or user.get('alias', 'Unknown User')


def format_datetime(iso_string: str) -> str:
    """Format ISO datetime string to readable format"""
    from datetime import datetime
    try:
        dt = datetime.fromisoformat(iso_string)
        return dt.strftime("%b %d, %Y at %I:%M %p")
    except:
        return iso_string


def get_status_badge(status: str) -> str:
    """Get colored badge for question status"""
    badges = {
        'pending': '🟡 Pending Review',
        'open': '🟢 Open',
        'answered': '✅ Answered',
        'closed': '🔴 Closed'
    }
    return badges.get(status, status.title())


def get_role_badge(role: str) -> str:
    """Get colored badge for user role"""
    badges = {
        'admin': '👑 Admin',
        'manager': '⭐ Manager',
        'external': '👤 External'
    }
    return badges.get(role, role.title())


def show_success(message: str):
    """Show success message"""
    st.success(f"✅ {message}")


def show_error(message: str):
    """Show error message"""
    st.error(f"❌ {message}")


def show_warning(message: str):
    """Show warning message"""
    st.warning(f"⚠️ {message}")


def show_info(message: str):
    """Show info message"""
    st.info(f"ℹ️ {message}")


def init_session_state():
    """Initialize session state variables"""
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'profile' not in st.session_state:
        st.session_state.profile = None
    if 'selected_question' not in st.session_state:
        st.session_state.selected_question = None
    if 'show_ask_question' not in st.session_state:
        st.session_state.show_ask_question = False


def clear_selected_question():
    """Clear selected question from session"""
    st.session_state.selected_question = None


def set_selected_question(question_id: int):
    """Set selected question in session"""
    st.session_state.selected_question = question_id


def logout():
    """Logout user"""
    st.session_state.user = None
    st.session_state.profile = None
    st.session_state.selected_question = None
    st.rerun()
