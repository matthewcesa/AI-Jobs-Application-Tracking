# AI-Jobs-Application-Tracking
Paste a job offer, get the key information, see which skills you are missing, and track your application.
# AI Job Application Tracker
 
Paste a job offer, get the key information, see which skills you are missing, and track your application.
 
> **Status:** work in progress
 
## Demo
 
- Live demo: _link to add_
- Video (2 min): _link to add_
- Screenshot: _to add_
 
## Problem
 
With dozens of applications, it is easy to lose track and hard to know which skills to work on.
 
**Target user:** a student looking for a software engineering internship.
 
## Features (planned for v1)
 
- Extract company, role, location, dates and skills from a pasted job offer
- Compare the required skills with your profile
- Track the status of each application
- Flag applications that need a follow-up
- Show the skills you are most often missing
 
## Architecture (planned)
 
```
React/TypeScript  ->  FastAPI  ->  PostgreSQL + pgvector
                         |
                         +-->  AI model
```
 
## Results
 
_To be filled with measured values only._
 
| Method     | Precision | Recall | Cost per 100 offers | Latency |
|------------|-----------|--------|---------------------|---------|
| Keywords   |           |        |                     |         |
| Embeddings |           |        |                     |         |
| LLM        |           |        |                     |         |
 
## Technical choices
 
_Which method you kept, why, and what you rejected._
 
## Getting started
 
_Prerequisites, environment variables and commands, to add once the code runs._
 
## Limitations and next steps
 
_What does not work well yet, and what you would do next._
 
