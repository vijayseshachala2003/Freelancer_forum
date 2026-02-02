# Quick Setup Guide - Forum Improved

## Installation

```bash
# 1. Navigate to the forum_improved directory
cd forum_improved

# 2. Install Streamlit (if not already installed)
pip install streamlit

# 3. Run the application
streamlit run app.py
```

## Quick Test Workflow

### Test 1: External User Experience
1. Login as: `john.dev@company.com` / `demo123`
2. Notice you see some pending questions (marked with 🟡)
3. Click "My Questions" to see your pending vs published questions
4. Try viewing a pending question - see the "Pending Review" warning

### Test 2: Manager Publishing Workflow
1. Logout and login as: `sarah.manager@company.com` / `manager123`
2. Notice the "Pending Review (X)" tab with pending questions
3. Click on a pending question
4. See the detailed view with "Publish" button
5. Click "✅ Publish" - question becomes visible to all
6. Check the "Published Questions" tab - the question is now there

### Test 3: Admin System Overview
1. Logout and login as: `admin@company.com` / `admin123`
2. Go to "Admin Panel"
3. Check "All Pending Questions" tab
4. See pending questions across all projects
5. View "System Stats" to see platform-wide metrics

## File Structure

```
forum_improved/
├── app.py              # Main app - START HERE
├── data_store.py       # All mock data
├── utils.py            # Helper functions
├── ui_shared.py        # Login, sidebar, question detail
├── ui_external.py      # External user pages
├── ui_manager.py       # Manager pages (with publish)
├── ui_admin.py         # Admin panel
└── README.md           # Full documentation
```

## Key Features to Test

### ✅ Question Privacy
- External users only see published questions + their own pending ones
- Managers see all questions in their projects
- Pending questions have clear 🟡 badges

### ✅ Publishing Workflow
- Managers can publish pending questions
- After publishing, questions become visible to all project members
- Status changes from "pending" to "open"

### ✅ Role-Based Views
- Each role sees appropriate features
- External: Limited view
- Manager: Can publish + answer
- Admin: Full system access

## Mock Data Summary

- **Users**: 6 (1 admin, 2 managers, 3 external)
- **Projects**: 5 (Action Extension, Blue Bird, Agent Mode, UI Control, Apex)
- **Questions**: 10 (5 published, 5 pending)
- **Answers**: 4 (all on published questions)

## Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Import Errors
Make sure you're in the `forum_improved` directory when running the app.

### Session State Issues
Refresh the browser page to reset session state.

## Next Steps

1. Test all three user roles
2. Try the publishing workflow
3. Explore the modular code structure
4. Customize mock data in `data_store.py`
5. Add features to role-specific UI files

## Support

For issues or questions:
- Check README.md for full documentation
- Review code comments in each module
- Test with different user accounts
- Check browser console for errors

---

Happy testing! 🚀
