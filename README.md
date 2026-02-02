# Forum - Improved with Publish/Review Workflow

A fully functional Q&A platform with **question review and publishing workflow**. Questions are private between user and managers until published.

## 🆕 What's New

### Publish/Review Workflow
- **Private Questions**: When users ask questions, they are initially **pending review** and only visible to:
  - The question author
  - Project managers
  - Admins
- **Manager Review**: Managers can review pending questions and publish them
- **Public After Publishing**: Once published, questions become visible to all project members
- **Status Tracking**: Questions have clear status indicators (Pending, Open, Answered, Closed)

### Modular Architecture
The application is now split into separate, maintainable modules:
- `data_store.py` - Data models and mock data
- `utils.py` - Utility functions and access control
- `ui_shared.py` - Shared UI components (login, question detail, sidebar)
- `ui_external.py` - External user specific features
- `ui_manager.py` - Manager specific features (includes publishing)
- `ui_admin.py` - Admin specific features
- `app.py` - Main application and routing

## 📋 Quick Start

### 1. Install Dependencies

```bash
pip install streamlit
```

### 2. Run the Application

```bash
cd forum_improved
streamlit run app.py
```

The application will open automatically in your browser at `http://localhost:8501`

## 👥 Demo Accounts

### Admin Account
- **Email:** `admin@company.com`
- **Password:** `admin123`
- **Access:** Full system access, all projects, can publish any question

### Manager Accounts

**Sarah Johnson** (Manages: Action Extension, Blue Bird, Apex)
- **Email:** `sarah.manager@company.com`
- **Password:** `manager123`
- **Access:** Can see and publish pending questions in managed projects

**Mike Chen** (Manages: Agent Mode, UI Control)
- **Email:** `mike.lead@company.com`
- **Password:** `manager123`
- **Access:** Can see and publish pending questions in managed projects

### External User Accounts

**John Developer** (Projects: Action Extension, Blue Bird, UI Control)
- **Email:** `john.dev@company.com`
- **Password:** `demo123`
- **Access:** Can ask questions, see published questions in their projects

**Emma Wilson** (Projects: Action Extension, Agent Mode, Apex)
- **Email:** `emma.qa@company.com`
- **Password:** `demo123`
- **Access:** Can ask questions, see published questions in their projects

**Alex Support** (Projects: Blue Bird, Agent Mode, Apex)
- **Email:** `alex.support@company.com`
- **Password:** `demo123`
- **Access:** Can ask questions, see published questions in their projects

## 🎯 Features by Role

### External Users
✅ View published questions in their projects  
✅ Ask new questions (starts as pending)  
✅ View their own pending questions  
✅ See status of their questions  
✅ Accept answers to their questions  
❌ Cannot see other users' pending questions  
❌ Cannot post answers  
❌ Cannot publish questions

### Managers
✅ All external user features  
✅ **See all pending questions** in managed projects  
✅ **Publish pending questions** to make them visible  
✅ Post answers to questions  
✅ View project dashboard  
✅ See project members  
✅ Manage their projects

### Admins
✅ All manager features  
✅ Full system access  
✅ View all projects  
✅ See all pending questions system-wide  
✅ Access admin panel  
✅ View all users and statistics

## 🔄 Question Lifecycle

1. **User Asks Question**
   - Question created with `published = false`
   - Status: `pending`
   - Visible to: Author, Managers, Admins

2. **Manager Reviews**
   - Manager sees question in "Pending Review" tab
   - Can read full question details
   - Can post answer before publishing

3. **Manager Publishes**
   - Manager clicks "Publish" button
   - Question `published = true`, status changes to `open`
   - Now visible to all project members

4. **Community Engagement**
   - Members see published question
   - Managers can answer
   - Author can accept best answer
   - Status changes to `answered` when answered

## 📊 Mock Data

### Projects (5)
1. **Action Extension** - Chrome extension for task execution
2. **Blue Bird** - Real-time collaboration platform
3. **Agent Mode** - AI-powered autonomous agent system
4. **UI Control** - Design system and component library
5. **Apex** - High-performance data processing engine

### Questions (10)
- **5 Published**: Visible to all project members
- **5 Pending**: Only visible to authors and managers

Examples:
- Chrome extension permissions (Published, Answered)
- Background script optimization (Pending)
- WebRTC connection issues (Published, Answered)
- Screen sharing quality (Pending)
- Agent logging implementation (Published, Answered)
- Rate limiting patterns (Pending)
- And more...

### Answers (4)
High-quality answers with:
- Code examples
- Step-by-step solutions
- Best practices
- Trade-off discussions

## 🎨 UI Highlights

### For External Users
- **Questions Feed**: See published questions + own pending questions
- **My Questions Tab**: Dedicated view of own questions with pending/published breakdown
- **Status Indicators**: Clear badges showing question status
- **Pending Alerts**: Visual indicators when questions are awaiting review

### For Managers
- **Pending Review Tab**: Prominent tab showing all questions awaiting review
- **Publish Button**: One-click publishing of reviewed questions
- **Dashboard**: Overview of pending questions across projects
- **Statistics**: Track pending vs published questions

### For Admins
- **System-wide Pending View**: See all pending questions across all projects
- **User Management**: Full user directory with activity stats
- **System Statistics**: Complete platform metrics
- **Project Breakdown**: Detailed stats per project

## 🚀 Demo Walkthrough

### 1. Start as External User (John)
```
Login: john.dev@company.com / demo123
```
- See published questions only
- Notice you have some pending questions
- View "My Questions" to see pending/published breakdown
- Pending questions show 🟡 badge

### 2. Switch to Manager (Sarah)
```
Login: sarah.manager@company.com / manager123
```
- See **"Pending Review"** tab with count
- View pending questions from John and Emma
- Click "Publish" to make a question visible
- See it move to "Published Questions" tab
- View dashboard showing pending stats

### 3. Switch to Admin
```
Login: admin@company.com / admin123
```
- Access "Admin Panel"
- View "All Pending Questions" tab
- See pending questions across all projects
- Publish questions from any project
- View system-wide statistics

## 📁 File Structure

```
forum_improved/
├── app.py              # Main application and routing
├── data_store.py       # Data models and mock data
├── utils.py            # Utility functions
├── ui_shared.py        # Shared components (login, question detail)
├── ui_external.py      # External user UI
├── ui_manager.py       # Manager UI (with publishing)
├── ui_admin.py         # Admin UI
└── README.md           # This file
```

## 🎯 Key Improvements

1. **Privacy Control**: Questions private until reviewed
2. **Quality Gate**: Managers review before publishing
3. **Clear Workflow**: Pending → Published → Answered
4. **Modular Code**: Easy to maintain and extend
5. **Role Separation**: Clear feature boundaries
6. **Better UX**: Status indicators and dedicated views

## 💡 Usage Tips

### For External Users
- When you ask a question, it goes to pending review
- Check "My Questions" to see review status
- Managers will review and publish your question
- Once published, all project members can see it

### For Managers
- Check "Pending Review" tab regularly
- Review questions before publishing
- You can answer before publishing
- Publishing makes question visible to all

### For Admins
- Use "All Pending Questions" tab to see system-wide pending items
- Monitor publishing activity per project
- Review user activity in admin panel

## 🔧 Customization

### Adding Mock Data
Edit `data_store.py`:
- Add users to `self.users`
- Add projects to `self.projects`
- Add questions to `self.questions` (set `published` field)
- Add answers to `self.answers`
- Update project memberships

### Modifying Permissions
Edit `utils.py`:
- Modify access control functions
- Add new permission checks
- Customize role-based features

### Extending UI
- External features: Edit `ui_external.py`
- Manager features: Edit `ui_manager.py`
- Admin features: Edit `ui_admin.py`
- Shared components: Edit `ui_shared.py`

## 🎓 Learning Resources

### Understanding the Workflow
1. Questions start as `published=false`
2. Only visible to author + managers + admins
3. Manager reviews and clicks "Publish"
4. Question becomes `published=true`
5. Now visible to all project members

### Code Organization
- **Separation of Concerns**: Each role has its own UI file
- **Access Control**: Centralized in `utils.py`
- **Data Layer**: Isolated in `data_store.py`
- **Routing**: Main app handles page routing

## 📝 Notes

- This is a **frontend demo** with mock data
- All data resets when you refresh
- No backend or database required
- Perfect for testing workflows and UI
- Easy to extend with real backend later

## 🚧 Future Enhancements

Ideas for full production version:
- [ ] Real database (Supabase/PostgreSQL)
- [ ] Email notifications on publish
- [ ] Rich text editor for questions/answers
- [ ] File attachments
- [ ] Comment threads
- [ ] Question editing
- [ ] Tagging system improvements
- [ ] Search improvements
- [ ] Activity feed
- [ ] Reputation system

---

**Enjoy the improved Forum!** 💬✨

For the full production version with database and authentication, see the main delivery files.
