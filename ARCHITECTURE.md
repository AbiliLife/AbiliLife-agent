# 🏗️ Abby Agent Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   ADK CLI    │  │   ADK Web    │  │ Test Script  │          │
│  │  (Terminal)  │  │  (Browser)   │  │   (Python)   │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
└─────────┼──────────────────┼──────────────────┼─────────────────┘
          │                  │                  │
          └──────────────────┴──────────────────┘
                             │
                    ┌────────▼────────┐
                    │  SessionRunner  │  ← ADK Built-in
                    │  (ADK Runtime)  │
                    └────────┬────────┘
                             │
          ┌──────────────────┴──────────────────┐
          │                                     │
┌─────────▼──────────┐              ┌──────────▼──────────┐
│  abby/agent.py     │              │  Session Memory     │
│   ┌──────────┐     │              │  (ADK Built-in)     │
│   │  Abby    │     │              │  - History          │
│   │  Agent   │     │              │  - Context          │
│   └────┬─────┘     │              │  - State            │
│        │           │              └─────────────────────┘
│   ┌────▼─────┐     │
│   │ Gemini   │     │
│   │ 2.0 Flash│     │
│   └────┬─────┘     │
│        │           │
│   ┌────▼─────┐     │
│   │  Tools   │     │
│   │  (5)     │─────┼──────────────────────┐
│   └──────────┘     │                      │
└────────────────────┘                      │
                                            │
                    ┌───────────────────────▼───────────────┐
                    │       abby/tools.py                   │
                    │  ┌──────────────────────────────┐    │
                    │  │ get_services_by_city()       │    │
                    │  │ get_services_by_type()       │    │
                    │  │ get_services_by_feature()    │    │
                    │  │ get_all_cities()             │    │
                    │  │ get_all_service_types()      │    │
                    │  └────────────┬─────────────────┘    │
                    └───────────────┼──────────────────────┘
                                    │
          ┌─────────────────────────▼──────────────────────┐
          │  abby/data/accessible_services.json            │
          │  ┌──────────────────────────────────────┐      │
          │  │ 10 Services across Kenya             │      │
          │  │ - Healthcare (3)                     │      │
          │  │ - Employment (2)                     │      │
          │  │ - Transport (2)                      │      │
          │  │ - Education (2)                      │      │
          │  │ - Marketplace (1)                    │      │
          │  └──────────────────────────────────────┘      │
          └─────────────────────────────────────────────────┘
```

---

## Component Breakdown

### 1. User Interface Layer
**Three ways to interact:**
- **ADK CLI**: `adk run .` - Interactive terminal
- **ADK Web**: `adk web` - Browser interface at localhost:8000
- **Test Script**: `python test_agent.py` - Programmatic testing

### 2. Runtime Layer (ADK Built-in)
**SessionRunner**: Manages the entire agent lifecycle
- Loads agent configuration from `abby/agent.py`
- Manages conversation history and context
- Handles tool execution and orchestration
- Returns formatted responses to user

### 3. Agent Layer (abby/agent.py)
**Root Agent (Abby)**: Core AI intelligence
- **Model**: Gemini 2.0 Flash Exp
- **Name**: "abby"
- **Instruction**: Accessibility-focused system prompt defining personality
- **Tools**: 5 custom functions for service discovery

### 4. Tools Layer (abby/tools.py)
**5 Custom Functions**: Data retrieval and filtering
1. **get_services_by_city**: Location-based search with rating filter
2. **get_services_by_type**: Category filtering with optional location
3. **get_services_by_feature**: Accessibility feature matching
4. **get_all_cities**: List available cities
5. **get_all_service_types**: List service categories

### 5. Data Layer (abby/data/)
**JSON Storage**: Mock accessibility service data
- 10 services across 4 Kenyan cities (Nairobi, Kisumu, Mombasa, Nakuru)
---

## Request Flow

```
1. User Query
   "Find accessible clinics in Nairobi"
   
2. SessionRunner receives query
   → Loads conversation history
   → Sends to agent
   
3. Agent (Gemini) processes query
   → Understands intent
   → Decides to use get_services_by_city tool
   → Calls: get_services_by_city("Nairobi", 4.0)
   
4. Tool executes
   → Loads data from JSON
   → Filters by city="Nairobi" and rating>=4.0
   → Sorts by rating (descending)
   → Formats results
   
5. Tool returns results to Agent
   → Raw data: Filtered services
   
6. Agent generates response
   → Creates conversational response
   → Includes service details
   → Adds empowering language
   
7. SessionRunner returns to user
   → Saves to history
   → Displays formatted response
```

---

## Data Flow

```
┌──────────────┐
│  User Input  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ ADK Runtime  │ ← Manages session, history
└──────┬───────┘
       │
       ▼
┌──────────────┐
│    Agent     │ ← Decides what to do
└──────┬───────┘
       │
       ▼
┌──────────────┐
│    Tools     │ ← Executes actions
└──────┬───────┘
       │
       ▼
┌──────────────┐
│     Data     │ ← Retrieves information
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   Response   │ ← Back to user
└──────────────┘
```

---

## Tool Execution Example

### Query: "Find clinics in Nairobi"

```
1. Agent receives query
   ↓
2. Agent understands intent
   Intent: Find healthcare services in Nairobi
   ↓
3. Agent selects tool
   Tool: get_services_by_city
   Parameters: {city: "Nairobi", min_rating: 4.0}
   ↓
4. ADK calls tool function
   get_services_by_city("Nairobi", 4.0)
   ↓
5. Tool loads data
   Read: abby/data/accessible_services.json
   ↓
6. Tool filters data
   Filter: city=="Nairobi" AND rating>=4.0
   ↓
7. Tool sorts results
   Sort by: accessibility_rating DESC
   ↓
8. Tool formats results
   Format: Human-readable string
   ↓
9. Tool returns to agent
   Return: Formatted string with services
   ↓
10. Agent generates response
    Add: Conversational wrapper
    Add: Empowering language
    ↓
11. Response sent to user
    Display: "I found 3 accessible services in Nairobi..."
```

---

## File Dependencies

```
abby/
  ├── agent.py
  │   ├─ Imports: google.adk.agents.Agent
  │   ├─ Imports: .tools (relative import)
  │   └─ Exports: root_agent
  │
  ├── tools.py
  │   ├─ Imports: json, pathlib, typing
  │   ├─ Reads: data/accessible_services.json
  │   └─ Exports: 5 tool functions
  │
  ├── data/
  │   └── accessible_services.json
  │       └─ Contains: 10 service objects
  │
  └── __init__.py

Root Directory:
  ├── test_agent.py
  │   └─ Imports: abby.agent.root_agent
  │
  ├── requirements.txt
  │   ├─ google-adk>=1.16.0
  │   └─ python-dotenv>=1.0.0
  │
  └── .env
      └─ Contains: GOOGLE_API_KEY
```

---

## Future Deployment Architecture

```
┌─────────────────────────────────────────────────┐
│              React Native App                    │
│         (AbiliLife Frontend)                    │
└───────────────────┬─────────────────────────────┘
                    │ HTTPS/REST API
                    ▼
┌─────────────────────────────────────────────────┐
│            Cloud Run / API Gateway               │
│         (FastAPI/Flask Endpoint)                │
└───────────────────┬─────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────┐
│              Abby Agent (ADK)                    │
│         Running on Cloud Infrastructure         │
└───────────────────┬─────────────────────────────┘
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
┌──────────────┐        ┌──────────────┐
│   Firestore/ │        │  External    │
│   PostgreSQL │        │  APIs        │
│   (Services) │        │  (Maps, Jobs)│
└──────────────┘        └──────────────┘
```

---

## Technology Decisions

### Why Google ADK?

1. **Built for Agents**: Purpose-built framework for AI agent development
2. **Gemini Integration**: Native support for Gemini models
3. **Tool Management**: Automatic tool definition and orchestration
4. **Session Handling**: Built-in conversation history and state
5. **Multiple Interfaces**: CLI, Web UI, and programmatic access

### Why Gemini 2.0 Flash Exp?

1. **Performance**: Fast inference for real-time conversations
2. **Multimodal**: Ready for future image/voice inputs
3. **Context Window**: Large context for complex queries
4. **Cost-Effective**: Efficient for production deployment
5. **Latest Features**: Experimental access to newest capabilities

### Why JSON for Data?

1. **Development Speed**: Quick to prototype and test
2. **Human-Readable**: Easy for team to review and edit
3. **No Database Setup**: Reduces initial complexity
4. **Easy Migration**: Simple to transition to database later
5. **Version Control**: Changes tracked in Git

---

## Extension Points

### Adding New Tools

```python
# 1. Define in abby/tools.py
def get_service_reviews(service_id: str) -> str:
    """Get user reviews for a specific service."""
    # Implementation
    return reviews_data

# 2. Import and register in abby/agent.py
from .tools import (
    # ... existing imports
    get_service_reviews
)

root_agent = Agent(
    ...
    tools=[
        # ... existing tools
        get_service_reviews,
    ]
)
```

### Integrating External APIs

```python
# In abby/tools.py
import requests

def get_real_time_services(city: str) -> str:
    """Fetch services from live API."""
    response = requests.get(
        f"https://api.abililife.com/services?city={city}"
    )
    return format_services(response.json())
```

### Adding Database Support

```python
# In abby/tools.py
from google.cloud import firestore

db = firestore.Client()

def get_services_from_db(city: str) -> str:
    """Fetch services from Firestore."""
    services = db.collection('services')\
        .where('city', '==', city)\
        .get()
    return format_services(services)
```

---

## Summary

**Architecture Highlights**:
- ✅ Clean separation of concerns (Agent → Tools → Data)
- ✅ ADK handles complexity (sessions, tool orchestration)
- ✅ Easy to extend with new tools and data sources
- ✅ Multiple interaction methods (CLI, Web, API)
- ✅ Ready for cloud deployment

**Current Status**: Fully functional with mock data
**Next Steps**: Integrate live APIs and deploy to production
