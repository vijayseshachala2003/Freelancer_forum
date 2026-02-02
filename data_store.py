"""
Forum - Data Models and Mock Data Store
"""

from datetime import datetime, timedelta
from typing import Optional, Dict, List, Any
import uuid


class MockDataStore:
    """In-memory data store with mock data"""
    
    def __init__(self):
        self.users = {
            'admin': {
                'id': 'user-admin-001',
                'email': 'admin@company.com',
                'password': 'admin123',
                'alias': 'user_a1b2c3d4',
                'display_name': 'Admin User',
                'role': 'admin',
                'created_at': (datetime.now() - timedelta(days=90)).isoformat()
            },
            'manager1': {
                'id': 'user-manager-001',
                'email': 'sarah.manager@company.com',
                'password': 'manager123',
                'alias': 'user_e5f6g7h8',
                'display_name': 'Sarah Johnson',
                'role': 'manager',
                'created_at': (datetime.now() - timedelta(days=60)).isoformat()
            },
            'manager2': {
                'id': 'user-manager-002',
                'email': 'mike.lead@company.com',
                'password': 'manager123',
                'alias': 'user_i9j0k1l2',
                'display_name': 'Mike Chen',
                'role': 'manager',
                'created_at': (datetime.now() - timedelta(days=45)).isoformat()
            },
            'external1': {
                'id': 'user-external-001',
                'email': 'john.dev@company.com',
                'password': 'demo123',
                'alias': 'user_m3n4o5p6',
                'display_name': 'John Developer',
                'role': 'external',
                'created_at': (datetime.now() - timedelta(days=30)).isoformat()
            },
            'external2': {
                'id': 'user-external-002',
                'email': 'emma.qa@company.com',
                'password': 'demo123',
                'alias': 'user_q7r8s9t0',
                'display_name': 'Emma Wilson',
                'role': 'external',
                'created_at': (datetime.now() - timedelta(days=25)).isoformat()
            },
            'external3': {
                'id': 'user-external-003',
                'email': 'alex.support@company.com',
                'password': 'demo123',
                'alias': 'user_u1v2w3x4',
                'display_name': None,
                'role': 'external',
                'created_at': (datetime.now() - timedelta(days=15)).isoformat()
            }
        }
        
        self.projects = {
            1: {
                'id': 1,
                'name': 'Action Extension',
                'description': 'Chrome extension for automated task execution and workflow management',
                'owner_id': 'user-manager-001',
                'is_active': True,
                'created_at': (datetime.now() - timedelta(days=80)).isoformat()
            },
            2: {
                'id': 2,
                'name': 'Blue Bird',
                'description': 'Real-time collaboration platform with video conferencing and messaging',
                'owner_id': 'user-manager-001',
                'is_active': True,
                'created_at': (datetime.now() - timedelta(days=75)).isoformat()
            },
            3: {
                'id': 3,
                'name': 'Agent Mode',
                'description': 'AI-powered autonomous agent system for complex task automation',
                'owner_id': 'user-manager-002',
                'is_active': True,
                'created_at': (datetime.now() - timedelta(days=60)).isoformat()
            },
            4: {
                'id': 4,
                'name': 'UI Control',
                'description': 'Design system and component library for enterprise applications',
                'owner_id': 'user-manager-002',
                'is_active': True,
                'created_at': (datetime.now() - timedelta(days=50)).isoformat()
            },
            5: {
                'id': 5,
                'name': 'Apex',
                'description': 'High-performance data processing engine for analytics',
                'owner_id': 'user-admin-001',
                'is_active': True,
                'created_at': (datetime.now() - timedelta(days=40)).isoformat()
            }
        }
        
        self.project_members = [
            # Action Extension
            {'project_id': 1, 'user_id': 'user-manager-001', 'role': 'manager'},
            {'project_id': 1, 'user_id': 'user-external-001', 'role': 'external'},
            {'project_id': 1, 'user_id': 'user-external-002', 'role': 'external'},
            
            # Blue Bird
            {'project_id': 2, 'user_id': 'user-manager-001', 'role': 'manager'},
            {'project_id': 2, 'user_id': 'user-external-001', 'role': 'external'},
            {'project_id': 2, 'user_id': 'user-external-003', 'role': 'external'},
            
            # Agent Mode
            {'project_id': 3, 'user_id': 'user-manager-002', 'role': 'manager'},
            {'project_id': 3, 'user_id': 'user-external-002', 'role': 'external'},
            {'project_id': 3, 'user_id': 'user-external-003', 'role': 'external'},
            
            # UI Control
            {'project_id': 4, 'user_id': 'user-manager-002', 'role': 'manager'},
            {'project_id': 4, 'user_id': 'user-external-001', 'role': 'external'},
            
            # Apex
            {'project_id': 5, 'user_id': 'user-admin-001', 'role': 'manager'},
            {'project_id': 5, 'user_id': 'user-manager-001', 'role': 'manager'},
            {'project_id': 5, 'user_id': 'user-external-002', 'role': 'external'},
            {'project_id': 5, 'user_id': 'user-external-003', 'role': 'external'},
        ]
        
        # Questions with new 'published' field
        self.questions = [
            # Action Extension - Published question
            {
                'id': 1,
                'project_id': 1,
                'author_id': 'user-external-001',
                'title': 'How to handle Chrome extension permissions for file system access?',
                'body_md': '''I'm working on implementing file upload functionality in our Action Extension. I need to:

1. Request appropriate permissions in manifest.json
2. Handle file selection dialog
3. Process uploaded files securely

What's the recommended approach for Chrome extensions in Manifest V3?

**Current Error:**
```
Uncaught (in promise) Error: Permission denied
```

Any help would be appreciated!''',
                'status': 'answered',
                'published': True,  # Published - visible to all project members
                'published_at': (datetime.now() - timedelta(days=4)).isoformat(),
                'created_at': (datetime.now() - timedelta(days=5)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=2)).isoformat()
            },
            # Action Extension - Pending question (not yet published)
            {
                'id': 2,
                'project_id': 1,
                'author_id': 'user-external-002',
                'title': 'Best practices for background script optimization?',
                'body_md': '''Our Action Extension background script is consuming too much memory after running for a few hours.

**Symptoms:**
- Memory usage increases from 50MB to 300MB+
- Performance degradation after 4-5 hours
- Chrome shows "Extension is slowing down your browser"

What are the best practices for optimizing background scripts in Chrome extensions?''',
                'status': 'pending',  # Not yet reviewed by manager
                'published': False,  # Not published - only visible to author and managers
                'published_at': None,
                'created_at': (datetime.now() - timedelta(days=3)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=3)).isoformat()
            },
            
            # Blue Bird - Published question
            {
                'id': 3,
                'project_id': 2,
                'author_id': 'user-external-001',
                'title': 'WebRTC connection fails intermittently in production',
                'body_md': '''We're experiencing intermittent WebRTC connection failures in Blue Bird production environment:

**Issue Details:**
- Connections work fine in dev/staging
- Production fails ~20% of the time
- Users behind corporate firewalls affected most

**Current Setup:**
- STUN servers: Google's public STUN
- TURN server: Not configured yet
- Signaling: WebSocket over HTTPS

Should we implement TURN servers? Any other recommendations?''',
                'status': 'answered',
                'published': True,
                'published_at': (datetime.now() - timedelta(days=6)).isoformat(),
                'created_at': (datetime.now() - timedelta(days=7)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=4)).isoformat()
            },
            # Blue Bird - Pending question
            {
                'id': 4,
                'project_id': 2,
                'author_id': 'user-external-003',
                'title': 'Screen sharing quality issues',
                'body_md': '''When sharing screen in Blue Bird, the quality is very low and laggy.

**Details:**
- Resolution seems capped at 720p
- Frame rate drops to ~15fps
- Happens on both Chrome and Firefox

Is there a setting to improve this?''',
                'status': 'pending',
                'published': False,
                'published_at': None,
                'created_at': (datetime.now() - timedelta(days=1)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=1)).isoformat()
            },
            
            # Agent Mode - Published question
            {
                'id': 5,
                'project_id': 3,
                'author_id': 'user-external-002',
                'title': 'How to implement proper logging for Agent Mode actions?',
                'body_md': '''I need to implement comprehensive logging for all agent actions in Agent Mode.

**Requirements:**
- Track all API calls made by agents
- Log decision-making process
- Store execution timeline
- Enable debugging of failed tasks

What's the recommended logging architecture? Should we use structured logging?

**Current Approach:**
```python
# Simple print statements
print(f"Agent executed: {action}")
```

This isn't scalable. Looking for best practices.''',
                'status': 'answered',
                'published': True,
                'published_at': (datetime.now() - timedelta(days=8)).isoformat(),
                'created_at': (datetime.now() - timedelta(days=10)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=5)).isoformat()
            },
            # Agent Mode - Pending question
            {
                'id': 6,
                'project_id': 3,
                'author_id': 'user-external-003',
                'title': 'Rate limiting for API calls',
                'body_md': '''Our agents are hitting API rate limits frequently. How should we handle this?

**Current Issue:**
- OpenAI API: 429 errors
- Need retry logic
- Queue management

Any patterns for this?''',
                'status': 'pending',
                'published': False,
                'published_at': None,
                'created_at': (datetime.now() - timedelta(hours=12)).isoformat(),
                'updated_at': (datetime.now() - timedelta(hours=12)).isoformat()
            },
            
            # UI Control - Published question
            {
                'id': 7,
                'project_id': 4,
                'author_id': 'user-external-001',
                'title': 'Accessibility compliance for custom dropdown component',
                'body_md': '''We need to ensure our custom dropdown component in UI Control meets WCAG 2.1 AA standards.

**Current Issues:**
- Screen reader not announcing options properly
- Keyboard navigation partially broken
- Focus management needs improvement

**Questions:**
1. Should we use native `<select>` or keep custom implementation?
2. Best practices for ARIA attributes in dropdowns?
3. How to handle keyboard interactions (Arrow keys, Enter, Esc)?

Any reference implementations or guidelines?''',
                'status': 'open',
                'published': True,
                'published_at': (datetime.now() - timedelta(days=4)).isoformat(),
                'created_at': (datetime.now() - timedelta(days=6)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=6)).isoformat()
            },
            
            # Apex - Published question
            {
                'id': 8,
                'project_id': 5,
                'author_id': 'user-external-002',
                'title': 'Optimizing batch processing performance in Apex',
                'body_md': '''Our Apex data processing pipeline is slower than expected for large datasets.

**Current Performance:**
- Processing 1M records: ~45 minutes
- Target: Under 15 minutes
- Bottleneck: Not identified yet

**Setup:**
- Batch size: 1000 records
- Workers: 4 parallel processes
- Data source: PostgreSQL

**Questions:**
1. Should we increase batch size?
2. Better parallelization strategy?
3. Database query optimization tips?

Looking for performance tuning recommendations.''',
                'status': 'answered',
                'published': True,
                'published_at': (datetime.now() - timedelta(days=11)).isoformat(),
                'created_at': (datetime.now() - timedelta(days=12)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=8)).isoformat()
            },
            # Apex - Pending question
            {
                'id': 9,
                'project_id': 5,
                'author_id': 'user-external-003',
                'title': 'Memory leaks in long-running jobs',
                'body_md': '''Noticed memory usage keeps growing in long-running Apex jobs.

**Observations:**
- Starts at 2GB, grows to 8GB+
- Eventually crashes
- Happens after ~6 hours

Any debugging tips?''',
                'status': 'pending',
                'published': False,
                'published_at': None,
                'created_at': (datetime.now() - timedelta(hours=8)).isoformat(),
                'updated_at': (datetime.now() - timedelta(hours=8)).isoformat()
            },
            # Apex - Another pending
            {
                'id': 10,
                'project_id': 5,
                'author_id': 'user-external-002',
                'title': 'Error handling best practices',
                'body_md': '''What's the best way to handle errors in Apex pipelines?

Should we:
1. Fail fast and stop entire batch?
2. Skip failed records and continue?
3. Retry with exponential backoff?

Currently we just log and continue, but losing track of failures.''',
                'status': 'pending',
                'published': False,
                'published_at': None,
                'created_at': (datetime.now() - timedelta(hours=4)).isoformat(),
                'updated_at': (datetime.now() - timedelta(hours=4)).isoformat()
            },
        ]
        
        # Answers
        self.answers = [
            {
                'id': 1,
                'question_id': 1,
                'author_id': 'user-manager-001',
                'body_md': '''For Manifest V3, here's the recommended approach:

**1. Manifest.json Configuration:**
```json
{
  "manifest_version": 3,
  "permissions": [
    "activeTab"
  ],
  "host_permissions": [
    "file:///*"
  ]
}
```

**2. File Selection:**
```javascript
// In your content script or popup
const input = document.createElement('input');
input.type = 'file';
input.accept = '.pdf,.doc,.docx';
input.onchange = handleFileSelect;
input.click();
```

**3. Secure Processing:**
```javascript
async function handleFileSelect(event) {
  const file = event.target.files[0];
  
  // Read file securely
  const reader = new FileReader();
  reader.onload = async (e) => {
    const content = e.target.result;
    
    // Send to background script for processing
    chrome.runtime.sendMessage({
      type: 'PROCESS_FILE',
      content: content,
      filename: file.name
    });
  };
  
  reader.readAsDataURL(file);
}
```

**Important Notes:**
- Use `activeTab` instead of broad permissions
- Validate file types and sizes
- Process files in background script to avoid UI blocking
- Consider using chrome.storage for caching

Let me know if you need clarification on any part!''',
                'is_accepted': True,
                'created_at': (datetime.now() - timedelta(days=2)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=2)).isoformat()
            },
            {
                'id': 2,
                'question_id': 3,
                'author_id': 'user-manager-001',
                'body_md': '''You definitely need TURN servers for production WebRTC. Here's why and how:

**Why TURN is Essential:**
- Corporate firewalls often block direct P2P connections
- TURN provides relay when direct connection fails
- Improves connection success rate from ~80% to ~99%

**Recommended Setup:**
```javascript
const configuration = {
  iceServers: [
    // STUN servers (for NAT traversal)
    { urls: 'stun:stun.l.google.com:19302' },
    { urls: 'stun:stun1.l.google.com:19302' },
    
    // TURN servers (for relay)
    {
      urls: 'turn:your-turn-server.com:3478',
      username: 'user',
      credential: 'pass'
    },
    {
      urls: 'turns:your-turn-server.com:5349', // TLS
      username: 'user',
      credential: 'pass'
    }
  ],
  iceCandidatePoolSize: 10
};

const peerConnection = new RTCPeerConnection(configuration);
```

**TURN Server Options:**
1. **Self-hosted:** coturn (free, open-source)
2. **Managed services:** 
   - Twilio's Network Traversal Service
   - Amazon Kinesis Video Streams
   - Xirsys

**Cost Consideration:**
TURN bandwidth can be expensive (~$0.05-0.10 per GB). Optimize by:
- Using TURN only as fallback
- Implementing ICE restart on connection failure
- Monitoring connection quality

**Testing:**
```javascript
// Log ICE candidate types
peerConnection.addEventListener('icecandidate', (event) => {
  if (event.candidate) {
    console.log('Candidate type:', event.candidate.type);
    // Types: host, srflx (STUN), relay (TURN)
  }
});
```

For corporate environments, TURN is absolutely necessary. I'd recommend starting with Twilio for quick setup, then consider self-hosting coturn for cost optimization.''',
                'is_accepted': True,
                'created_at': (datetime.now() - timedelta(days=4)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=4)).isoformat()
            },
            {
                'id': 3,
                'question_id': 5,
                'author_id': 'user-manager-002',
                'body_md': '''Excellent question! Proper logging is crucial for agent systems. Here's a comprehensive approach:

**1. Structured Logging Setup:**
```python
import logging
import json
from datetime import datetime

class AgentLogger:
    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        self.logger = logging.getLogger(f"agent.{agent_id}")
        
        # JSON formatter for structured logs
        handler = logging.FileHandler(f'logs/agent_{agent_id}.jsonl')
        handler.setFormatter(self._json_formatter())
        self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
    
    def _json_formatter(self):
        class JSONFormatter(logging.Formatter):
            def format(self, record):
                log_data = {
                    'timestamp': datetime.utcnow().isoformat(),
                    'level': record.levelname,
                    'agent_id': record.name.split('.')[-1],
                    'message': record.getMessage(),
                    'extra': getattr(record, 'extra', {})
                }
                return json.dumps(log_data)
        return JSONFormatter()
    
    def log_action(self, action_type: str, details: dict, success: bool):
        self.logger.info(
            f"Action: {action_type}",
            extra={
                'action_type': action_type,
                'details': details,
                'success': success,
                'duration_ms': details.get('duration_ms')
            }
        )
```

**2. Usage in Agent:**
```python
class Agent:
    def __init__(self, agent_id: str):
        self.logger = AgentLogger(agent_id)
    
    async def execute_task(self, task):
        start_time = datetime.now()
        
        self.logger.log_action(
            action_type='task_start',
            details={'task_id': task.id, 'task_type': task.type},
            success=True
        )
        
        try:
            result = await self._execute(task)
            
            duration = (datetime.now() - start_time).total_seconds() * 1000
            self.logger.log_action(
                action_type='task_complete',
                details={
                    'task_id': task.id,
                    'duration_ms': duration,
                    'result_summary': str(result)[:200]
                },
                success=True
            )
            return result
            
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds() * 1000
            self.logger.log_action(
                action_type='task_failed',
                details={
                    'task_id': task.id,
                    'duration_ms': duration,
                    'error': str(e),
                    'traceback': traceback.format_exc()
                },
                success=False
            )
            raise
```

**3. Decision Logging:**
```python
def log_decision(self, decision_point: str, options: list, chosen: str, reasoning: str):
    self.logger.info(
        f"Decision: {decision_point}",
        extra={
            'decision_point': decision_point,
            'options': options,
            'chosen': chosen,
            'reasoning': reasoning
        }
    )
```

**4. Recommended Tools:**
- **Elasticsearch + Kibana** for log aggregation and visualization
- **Grafana** for metrics dashboards
- **OpenTelemetry** for distributed tracing

**5. Query Examples:**
```python
# Find all failed tasks
grep '"success": false' logs/agent_*.jsonl

# Analyze performance
jq '.extra.duration_ms' logs/agent_*.jsonl | awk '{sum+=$1; count++} END {print sum/count}'
```

This approach gives you full visibility into agent behavior and makes debugging much easier!''',
                'is_accepted': True,
                'created_at': (datetime.now() - timedelta(days=5)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=5)).isoformat()
            },
            {
                'id': 4,
                'question_id': 8,
                'author_id': 'user-manager-001',
                'body_md': '''Great question! Here's a comprehensive optimization strategy:

**1. Profile First:**
```python
import cProfile
import pstats

def profile_batch_processing():
    profiler = cProfile.Profile()
    profiler.enable()
    
    # Your processing code
    process_batch(records)
    
    profiler.disable()
    stats = pstats.Stats(profiler)
    stats.sort_stats('cumulative')
    stats.print_stats(20)
```

**2. Optimize Batch Size:**
```python
# Experiment with different sizes
BATCH_SIZES = [500, 1000, 2000, 5000]

for batch_size in BATCH_SIZES:
    start = time.time()
    process_batches(records, batch_size)
    duration = time.time() - start
    print(f"Batch size {batch_size}: {duration:.2f}s")
```

**3. Database Optimization:**
```python
# Use bulk operations
import psycopg2.extras

def bulk_insert(records):
    with conn.cursor() as cur:
        # Much faster than individual inserts
        psycopg2.extras.execute_batch(
            cur,
            "INSERT INTO table VALUES (%s, %s, %s)",
            records,
            page_size=1000
        )
```

**4. Better Parallelization:**
```python
from multiprocessing import Pool
import asyncio

# For I/O-bound tasks (database queries)
async def process_chunk_async(chunk):
    async with asyncpg.create_pool() as pool:
        return await pool.fetch("SELECT ...")

# For CPU-bound tasks
def process_chunk_cpu(chunk):
    return [heavy_computation(r) for r in chunk]

# Use appropriate approach
if is_io_bound:
    results = await asyncio.gather(*[
        process_chunk_async(chunk) 
        for chunk in chunks
    ])
else:
    with Pool(processes=8) as pool:
        results = pool.map(process_chunk_cpu, chunks)
```

**5. Connection Pooling:**
```python
import asyncpg

# Create connection pool (reuse connections)
pool = await asyncpg.create_pool(
    database='your_db',
    min_size=10,
    max_size=20,
    command_timeout=60
)
```

**Performance Checklist:**
- ✅ Use bulk operations instead of individual queries
- ✅ Implement connection pooling
- ✅ Add database indexes on query columns
- ✅ Use async I/O for database operations
- ✅ Profile to find actual bottlenecks
- ✅ Consider caching frequently accessed data

**Expected Improvement:**
With these optimizations, you should see:
- 1M records: 45min → 10-12min
- Better resource utilization
- Lower database load

Start with profiling to identify your specific bottleneck!''',
                'is_accepted': True,
                'created_at': (datetime.now() - timedelta(days=8)).isoformat(),
                'updated_at': (datetime.now() - timedelta(days=8)).isoformat()
            },
        ]
        
        # Tags
        self.tags = [
            {'id': 1, 'name': 'chrome-extension', 'created_at': datetime.now().isoformat()},
            {'id': 2, 'name': 'manifest-v3', 'created_at': datetime.now().isoformat()},
            {'id': 3, 'name': 'permissions', 'created_at': datetime.now().isoformat()},
            {'id': 4, 'name': 'webrtc', 'created_at': datetime.now().isoformat()},
            {'id': 5, 'name': 'networking', 'created_at': datetime.now().isoformat()},
            {'id': 6, 'name': 'turn-server', 'created_at': datetime.now().isoformat()},
            {'id': 7, 'name': 'logging', 'created_at': datetime.now().isoformat()},
            {'id': 8, 'name': 'agent', 'created_at': datetime.now().isoformat()},
            {'id': 9, 'name': 'python', 'created_at': datetime.now().isoformat()},
            {'id': 10, 'name': 'accessibility', 'created_at': datetime.now().isoformat()},
            {'id': 11, 'name': 'wcag', 'created_at': datetime.now().isoformat()},
            {'id': 12, 'name': 'react', 'created_at': datetime.now().isoformat()},
            {'id': 13, 'name': 'performance', 'created_at': datetime.now().isoformat()},
            {'id': 14, 'name': 'database', 'created_at': datetime.now().isoformat()},
            {'id': 15, 'name': 'postgresql', 'created_at': datetime.now().isoformat()},
        ]
        
        # Question-Tag relationships
        self.question_tags = [
            {'question_id': 1, 'tag_id': 1},
            {'question_id': 1, 'tag_id': 2},
            {'question_id': 1, 'tag_id': 3},
            {'question_id': 2, 'tag_id': 1},
            {'question_id': 2, 'tag_id': 13},
            {'question_id': 3, 'tag_id': 4},
            {'question_id': 3, 'tag_id': 5},
            {'question_id': 3, 'tag_id': 6},
            {'question_id': 4, 'tag_id': 4},
            {'question_id': 5, 'tag_id': 7},
            {'question_id': 5, 'tag_id': 8},
            {'question_id': 5, 'tag_id': 9},
            {'question_id': 6, 'tag_id': 8},
            {'question_id': 7, 'tag_id': 10},
            {'question_id': 7, 'tag_id': 11},
            {'question_id': 7, 'tag_id': 12},
            {'question_id': 8, 'tag_id': 13},
            {'question_id': 8, 'tag_id': 14},
            {'question_id': 8, 'tag_id': 15},
            {'question_id': 9, 'tag_id': 13},
            {'question_id': 10, 'tag_id': 9},
        ]
    
    def authenticate(self, email: str, password: str) -> Optional[Dict]:
        """Authenticate user by email and password"""
        for user in self.users.values():
            if user['email'] == email and user['password'] == password:
                return user
        return None
    
    def get_user_by_id(self, user_id: str) -> Optional[Dict]:
        """Get user by ID"""
        for user in self.users.values():
            if user['id'] == user_id:
                return user
        return None
    
    def get_project_by_id(self, project_id: int) -> Optional[Dict]:
        """Get project by ID"""
        return self.projects.get(project_id)
    
    def get_user_projects(self, user_id: str, role: str) -> List[Dict]:
        """Get projects accessible to user"""
        if role == 'admin':
            return list(self.projects.values())
        
        project_ids = [
            m['project_id'] for m in self.project_members 
            if m['user_id'] == user_id
        ]
        return [self.projects[pid] for pid in project_ids if pid in self.projects]
    
    def get_project_members(self, project_id: int) -> List[Dict]:
        """Get members of a project with user details"""
        members = []
        for m in self.project_members:
            if m['project_id'] == project_id:
                user = self.get_user_by_id(m['user_id'])
                if user:
                    members.append({
                        **m,
                        'user': user
                    })
        return members
    
    def user_can_access_project(self, user_id: str, project_id: int, role: str) -> bool:
        """Check if user has access to project"""
        if role == 'admin':
            return True
        
        return any(
            m['project_id'] == project_id and m['user_id'] == user_id
            for m in self.project_members
        )
    
    def get_questions_for_user(self, user_id: str, role: str) -> List[Dict]:
        """Get questions visible to user based on publish status"""
        accessible_projects = [p['id'] for p in self.get_user_projects(user_id, role)]
        
        questions = []
        for q in self.questions:
            if q['project_id'] not in accessible_projects:
                continue
            
            # Admins and managers see all questions in their projects
            if role in ['admin', 'manager']:
                questions.append(q)
            # External users only see:
            # 1. Published questions
            # 2. Their own questions (published or not)
            elif q['published'] or q['author_id'] == user_id:
                questions.append(q)
        
        return questions
    
    def get_question_by_id(self, question_id: int) -> Optional[Dict]:
        """Get question by ID"""
        for q in self.questions:
            if q['id'] == question_id:
                return q
        return None
    
    def get_question_tags(self, question_id: int) -> List[Dict]:
        """Get tags for a question"""
        tag_ids = [qt['tag_id'] for qt in self.question_tags if qt['question_id'] == question_id]
        return [t for t in self.tags if t['id'] in tag_ids]
    
    def get_question_answers(self, question_id: int) -> List[Dict]:
        """Get answers for a question"""
        answers = [a for a in self.answers if a['question_id'] == question_id]
        # Sort: accepted answer first, then by date
        return sorted(answers, key=lambda x: (not x.get('is_accepted', False), x['created_at']))
    
    def publish_question(self, question_id: int) -> bool:
        """Publish a question (manager/admin only)"""
        for q in self.questions:
            if q['id'] == question_id:
                q['published'] = True
                q['published_at'] = datetime.now().isoformat()
                q['status'] = 'open'  # Change from pending to open
                return True
        return False
    
    def add_answer(self, question_id: int, author_id: str, body_md: str) -> Dict:
        """Add an answer to a question"""
        new_answer = {
            'id': max([a['id'] for a in self.answers], default=0) + 1,
            'question_id': question_id,
            'author_id': author_id,
            'body_md': body_md,
            'is_accepted': False,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        self.answers.append(new_answer)
        
        # Update question status
        for q in self.questions:
            if q['id'] == question_id and q['status'] == 'open':
                q['status'] = 'answered'
                q['updated_at'] = datetime.now().isoformat()
        
        return new_answer
    
    def add_question(self, project_id: int, author_id: str, title: str, body_md: str, tag_ids: List[int] = None) -> Dict:
        """Add a new question (starts as pending, not published)"""
        new_question = {
            'id': max([q['id'] for q in self.questions], default=0) + 1,
            'project_id': project_id,
            'author_id': author_id,
            'title': title,
            'body_md': body_md,
            'status': 'pending',  # Starts as pending
            'published': False,  # Not published until manager reviews
            'published_at': None,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        self.questions.append(new_question)
        
        # Add tags if provided
        if tag_ids:
            for tag_id in tag_ids:
                if tag_id in [t['id'] for t in self.tags]:
                    self.question_tags.append({
                        'question_id': new_question['id'],
                        'tag_id': tag_id
                    })
        
        return new_question


# Global data store instance
data = MockDataStore()
