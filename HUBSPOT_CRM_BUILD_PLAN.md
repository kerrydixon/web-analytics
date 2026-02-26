# HubSpot CRM Clone — Full Research & Implementation Plan

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [HubSpot CRM Feature Research](#2-hubspot-crm-feature-research)
3. [Recommended Tech Stack](#3-recommended-tech-stack)
4. [Data Model & Database Schema](#4-data-model--database-schema)
5. [System Architecture](#5-system-architecture)
6. [Module Breakdown & Implementation Phases](#6-module-breakdown--implementation-phases)
7. [API Design](#7-api-design)
8. [Frontend Architecture](#8-frontend-architecture)
9. [Infrastructure & DevOps](#9-infrastructure--devops)
10. [Testing Strategy](#10-testing-strategy)
11. [Phase Timeline & Milestones](#11-phase-timeline--milestones)

---

## 1. Executive Summary

This document provides a comprehensive research analysis of HubSpot CRM and a detailed plan to build a fully working clone. HubSpot is a massive platform spanning CRM, Sales, Marketing, Service, CMS, and Operations hubs. This plan breaks it into manageable phases, starting with the core CRM foundation and expanding outward.

**Key Statistics (HubSpot):**
- 4 core objects: Contacts, Companies, Deals, Tickets
- 12+ major modules (Sales, Marketing, Service, CMS, Operations, Reporting, etc.)
- 200+ default properties across core objects
- REST API with CRUD, batch, and search operations
- Real-time activity timeline on every record
- Workflow automation engine with 50+ action types
- Multi-channel communication (email, chat, calling, forms)
- Role-based access control with granular permissions

---

## 2. HubSpot CRM Feature Research

### 2.1 Core CRM Objects

#### Contacts
- **Purpose:** Represent individual people
- **Unique Identifier:** Email address
- **Key Properties:** firstname, lastname, email, phone, jobtitle, lifecyclestage, hs_lead_status, hubspot_owner_id, createdate, closedate
- **Analytics Properties:** hs_analytics_source, hs_analytics_first_url, hs_analytics_num_page_views, hs_analytics_num_visits
- **Scoring:** hubspotscore (manual), hs_predictivecontactscore (ML-based)
- **Features:** Auto-enrichment, deduplication by email, activity timeline, Breeze AI summaries

#### Companies
- **Purpose:** Represent businesses/organizations
- **Unique Identifier:** Domain name
- **Key Properties:** name, domain, industry, type (Prospect/Partner/Vendor), numberofemployees, annualrevenue, lifecyclestage, hubspot_owner_id
- **Hierarchy:** Parent-child company relationships
- **Features:** Auto-association with contacts via email domain, enrichment from public sources, roll-up of contact/deal data

#### Deals
- **Purpose:** Track potential sales through a pipeline
- **Key Properties:** dealname, dealstage, pipeline, amount, closedate, hubspot_owner_id, hs_deal_stage_probability, hs_forecast_category
- **Pipeline Stages (default 7):** Appointment Scheduled (20%), Qualified to Buy (40%), Presentation Scheduled (60%), Decision Maker Bought In (80%), Contract Sent (90%), Closed Won (100%), Closed Lost (0%)
- **Features:** Kanban board + table views, multiple pipelines, stage automation, required properties per stage

#### Tickets
- **Purpose:** Track customer support issues
- **Key Properties:** subject, content, hs_ticket_priority, hs_pipeline, hs_pipeline_stage, source_type, time_to_close, time_to_first_agent_reply
- **Features:** Pipeline management, SLA tracking, auto-creation from email/chat/forms, ticket routing, merge/split

#### Associations (Relationships)

| Association | Cardinality | Notes |
|---|---|---|
| Contact ↔ Company | Many-to-One (primary) | Auto-associated via email domain |
| Contact ↔ Deal | Many-to-Many | Multiple contacts per deal |
| Deal ↔ Company | Many-to-One | Each deal has one primary company |
| Ticket ↔ Contact | Many-to-One (primary) | Each ticket has one primary contact |
| Ticket ↔ Company | Many-to-One | Each ticket has one primary company |
| Company ↔ Company | Many-to-Many | Parent-child hierarchies |

- Associations are **bidirectional**
- Support custom **labels** (e.g., "Decision Maker", "Budget Holder")
- Labels can enforce **cardinality limits**

### 2.2 Properties System
- **Types:** Single-line text, Multi-line text, Dropdown, Multiple checkboxes, Radio select, Number, Date, Date & time, File, Calculation, Score, Rich text, User reference
- **Groups:** Organize properties into logical sidebar groups
- **Custom Properties:** User-defined fields on any object
- **Property History:** Track every value change with timestamps
- **Calculated Properties:** Formulas referencing other properties

### 2.3 Lifecycle Stages
Sequential progression: Subscriber → Lead → MQL → SQL → Opportunity → Customer → Evangelist → Other
- Stages only move **forward** automatically (no regression)
- Custom stages can be added
- Syncs between contacts and companies

### 2.4 Sales Hub Features

**Pipeline Management:**
- Multiple pipelines with customizable stages
- Kanban (drag-and-drop) and table views
- Pipeline-level permissions by team
- Deal board card customization

**Quotes:**
- Branded templates with line items from product library
- E-signatures, payment collection
- Quote approval workflows, expiration dates

**Forecasting:**
- Forecast categories: Omit, Pipeline, Best Case, Commit, Closed
- Weighted pipeline (amount × probability)
- Manual forecast submissions by reps/managers
- Historical accuracy tracking, goal setting

**Sequences (Sales Automation):**
- Multi-step cadences: automated emails, manual tasks, calls, LinkedIn tasks, delays
- Personalization tokens, A/B testing
- Auto-unenrollment on reply/meeting/deal close
- Per-step analytics

**Playbooks:**
- Interactive scripts: call scripts, discovery guides, battlecards
- Note-taking fields logged to CRM records
- Auto-suggest based on record properties

**Meeting Scheduling:**
- Shareable scheduling links with calendar integration (Google/Outlook)
- Types: one-on-one, group, round-robin
- Embeddable widget, custom pre-meeting forms, buffer times

### 2.5 Marketing Hub Features

**Email Marketing:**
- Drag-and-drop editor with modules (text, image, button, video, etc.)
- Email types: Regular, Automated, Blog/RSS
- Personalization tokens, smart content (conditional blocks)
- A/B testing, send time optimization
- Subscription management, deliverability tools (SPF, DKIM, DMARC)

**Forms:**
- Drag-and-drop builder
- Field types: text, textarea, dropdown, radio, checkbox, date, file upload, dependent fields
- Progressive profiling, smart fields
- Pop-up forms with targeting rules (URL, scroll %, exit intent)
- GDPR consent checkboxes

**Landing Pages:**
- Drag-and-drop page editor with templates
- A/B testing, smart content, SEO recommendations
- Mobile responsive, analytics (views, submissions, conversion rate)

**Campaigns:**
- Group related assets (emails, pages, posts, CTAs, workflows) under a campaign
- Aggregate analytics, attribution, budget tracking

**Workflows & Automation:**
- Object types: Contact, Company, Deal, Ticket, Quote, Conversation, Custom Object
- Enrollment triggers: form submission, page view, email interaction, property change, date-based, event-based
- Actions: send email, create task, set property, add/remove from list, webhook, custom code, delay
- Branching: If/Then (AND/OR), value-equals (up to 250 branches), random split
- Goal criteria, suppression lists, re-enrollment

**Lead Scoring:**
- Manual: positive/negative criteria based on properties, behaviors, list membership
- Score thresholds with labels (Hot/Warm/Cold)
- Predictive (Enterprise): ML-generated 0-100 probability

**Lists & Segmentation:**
- Active lists (auto-updating segments) vs. Static lists (snapshots)
- Boolean filter logic (AND/OR with nesting)
- Filters: any property, behavior, engagement, list membership

### 2.6 Service Hub Features

**Ticketing:**
- Customizable pipelines/stages, multiple pipelines
- Auto-creation from email, chat, forms, phone, API
- Routing: round-robin, skills-based, team-based
- SLA management (response + resolution targets)
- Ticket merging/splitting, canned responses

**Knowledge Base:**
- Rich text article editor, categories/subcategories
- Search, multi-language, SEO optimization
- Access control (public vs. private)
- Analytics: views, search terms, feedback ratings

**Customer Feedback (Surveys):**
- Types: NPS (0-10), CSAT, CES, Custom
- Delivery: email, in-app, web
- Auto-trigger after ticket close or deal won
- Follow-up workflows based on responses

**Live Chat:**
- Embeddable widget with branding customization
- Targeting rules (URL, visitor location, device type)
- Office hours, pre-chat forms, agent routing
- Visitor identification via tracking cookie

**Conversational Bots:**
- Rule-based: if/then branching on visitor responses
- Actions: ask question, set property, create ticket, book meeting, transfer to agent
- Templates: Qualify Leads, Book Meetings, Support, Concierge

### 2.7 CMS Hub Features

**Website Builder:**
- Drag-and-drop page editor with modules
- Templates, global content (headers/footers), multi-language
- Membership/gated content, custom domains

**Blog:**
- Rich text editor, multiple blogs, tags/authors
- RSS feeds, subscription emails, comment moderation

**SEO Tools:**
- On-page recommendations, topic clusters
- Canonical URLs, sitemap, redirect manager

**Themes:**
- Marketplace themes (230+), custom theme development
- Global styles (colors, fonts, spacing)

### 2.8 Operations Hub Features

**Data Sync:**
- Bidirectional real-time sync with 100+ apps
- Field mappings, sync rules, conflict resolution
- Historical sync, health monitoring

**Programmable Automation:**
- Custom code actions (JavaScript/Python) in workflows
- Webhook actions, secrets management

**Data Quality:**
- Formatting actions (capitalize, trim, phone format)
- Deduplication, bulk editing, property validation
- Data quality command center

### 2.9 Reporting & Analytics

**Dashboards:**
- Pre-built templates + custom dashboards
- Widgets: reports, text, images, external embeds
- Global filters, sharing, scheduled delivery
- Permission controls per dashboard

**Custom Reports:**
- Types: Single object, Cross-object, Funnel, Attribution
- Chart types: bar, column, line, area, pie, donut, pivot table, KPI, funnel, scatter
- Calculated fields, AI report generation

**Attribution:**
- Contact create, Deal create, Revenue attribution
- Models: First touch, Last touch, Linear, U-shaped, W-shaped, Time decay, Full path

### 2.10 Communication Tools

**Email Integration:**
- Gmail/Outlook inbox integration
- Open/click/attachment tracking with real-time notifications
- Auto-logging, templates, snippets, documents, send later

**Calling:**
- Built-in VoIP + third-party integrations
- Recording, transcription, conversation intelligence
- Call outcomes/types, auto-logging

**Conversations Inbox:**
- Unified inbox: team email, live chat, Facebook Messenger, forms, WhatsApp
- Assignment: automatic (round-robin, owner-based) or manual
- Internal comments, snippets, knowledge base integration
- Multiple inboxes for different teams

### 2.11 User Management

**Users & Seats:**
- Seat types (Core, Sales Hub, Service Hub, etc.)
- SSO/SAML (Enterprise), two-factor authentication

**Teams:**
- Hierarchical parent-child team structures
- Team-based access, routing, dashboards

**Roles & Permissions:**
- Super Admin, custom permission sets (up to 100)
- Granular permissions per object (View/Edit/Delete: None/Owned/Team/All)
- Tool-level permissions (Marketing, Sales, Service, Automation, Reports, Admin)
- Content partitioning by team
- Audit logs for all user actions

### 2.12 API Design (HubSpot Reference)

**REST Architecture:**
- Base: `https://api.hubapi.com`
- Pattern: `/crm/v3/objects/{objectType}`
- CRUD: POST (create), GET (read), PATCH (update), DELETE (archive)
- Batch: `/batch/create`, `/batch/read`, `/batch/update`, `/batch/archive` (100 records/call)
- Search: POST `/search` with filterGroups, sorts, properties, pagination
- Pagination: cursor-based (`limit` max 100, `after` cursor)

**Authentication:**
- OAuth 2.0 (authorization code flow with scopes)
- Private app tokens (static bearer tokens)
- Granular scopes (e.g., `crm.objects.contacts.read`)

**Webhooks:**
- Subscribe to CRM events (created, updated, deleted, property changed)
- Batched delivery, retry logic, HMAC signature verification

---

## 3. Recommended Tech Stack

### Backend
| Component | Technology | Rationale |
|---|---|---|
| Runtime | **Node.js 20+** (TypeScript) | High concurrency, large ecosystem, TypeScript for type safety |
| API Framework | **NestJS** | Enterprise-grade, modular, built-in support for REST/WebSockets/queues |
| Database | **PostgreSQL 16** | Robust relational DB, JSONB for flexible properties, excellent indexing |
| Cache / Real-time | **Redis 7** | Session store, caching, pub/sub for real-time events, rate limiting |
| Search | **Elasticsearch / OpenSearch** | Full-text search across all CRM records, analytics aggregations |
| Queue | **BullMQ** (Redis-backed) | Job queues for email sending, workflow execution, webhooks, imports |
| File Storage | **S3-compatible** (MinIO for self-hosted) | Attachments, documents, images, exports |
| Email | **Nodemailer + provider** (SendGrid/Postmark) | Transactional and marketing email delivery |
| WebSocket | **Socket.IO** (via NestJS gateway) | Real-time UI updates, live chat, notifications |

### Frontend
| Component | Technology | Rationale |
|---|---|---|
| Framework | **React 18+ with Next.js 14** | SSR/SSG for CMS pages, SPA for CRM app, massive ecosystem |
| State | **Zustand** + **TanStack Query** | Lightweight global state + server state caching/sync |
| UI Library | **Radix UI** + **Tailwind CSS** | Accessible primitives + utility-first styling |
| Drag & Drop | **dnd-kit** | Pipeline boards, email builder, page builder |
| Rich Text | **TipTap** (ProseMirror-based) | Email editor, knowledge base articles, notes |
| Charts | **Recharts** or **Nivo** | Dashboards, reports, funnels |
| Forms | **React Hook Form** + **Zod** | Form builder, dynamic form rendering |
| Calendar | **react-big-calendar** | Meeting scheduling, campaign calendar |

### Infrastructure
| Component | Technology | Rationale |
|---|---|---|
| Containerization | **Docker** + **Docker Compose** | Consistent dev environments, easy deployment |
| Orchestration | **Kubernetes** (production) | Scalable microservices deployment |
| CI/CD | **GitHub Actions** | Automated testing, building, deployment |
| Monitoring | **Prometheus + Grafana** | Metrics, alerting, dashboards |
| Logging | **Pino** + **ELK Stack** | Structured logging with centralized search |
| Reverse Proxy | **Nginx** or **Traefik** | Load balancing, SSL termination, routing |

---

## 4. Data Model & Database Schema

### 4.1 Core Schema Design

```
┌─────────────────────────────────────────────────────────────┐
│                    CORE CRM SCHEMA                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌──────────┐    ┌──────────────┐    ┌──────────┐          │
│  │  users    │    │    teams     │    │  roles   │          │
│  │──────────│    │──────────────│    │──────────│          │
│  │ id       │───▶│ id           │    │ id       │          │
│  │ email    │    │ name         │    │ name     │          │
│  │ team_id  │    │ parent_id    │    │ perms {} │          │
│  │ role_id  │    └──────────────┘    └──────────┘          │
│  └──────────┘                                               │
│                                                             │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              OBJECT FRAMEWORK                          │ │
│  │                                                        │ │
│  │  ┌────────────────┐     ┌───────────────────┐         │ │
│  │  │ object_types    │     │ property_defs      │         │ │
│  │  │────────────────│     │───────────────────│         │ │
│  │  │ id             │────▶│ id                │         │ │
│  │  │ name           │     │ object_type_id    │         │ │
│  │  │ label          │     │ name              │         │ │
│  │  │ is_custom      │     │ label             │         │ │
│  │  └────────────────┘     │ field_type        │         │ │
│  │                         │ group_name        │         │ │
│  │                         │ options []        │         │ │
│  │                         │ is_required       │         │ │
│  │                         │ is_custom         │         │ │
│  │                         └───────────────────┘         │ │
│  └────────────────────────────────────────────────────────┘ │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │ contacts │  │companies │  │  deals   │  │ tickets  │   │
│  │──────────│  │──────────│  │──────────│  │──────────│   │
│  │ id       │  │ id       │  │ id       │  │ id       │   │
│  │ owner_id │  │ owner_id │  │ owner_id │  │ owner_id │   │
│  │ props {} │  │ props {} │  │ props {} │  │ props {} │   │
│  │ created  │  │ created  │  │ pipeline │  │ pipeline │   │
│  │ updated  │  │ updated  │  │ stage    │  │ stage    │   │
│  └──────────┘  └──────────┘  │ amount   │  │ priority │   │
│       │              │       │ created  │  │ created  │   │
│       │              │       └──────────┘  └──────────┘   │
│       │              │             │             │          │
│       └──────────────┴─────────────┴─────────────┘          │
│                         │                                   │
│                  ┌──────▼───────┐                           │
│                  │ associations │                           │
│                  │──────────────│                           │
│                  │ id           │                           │
│                  │ from_type    │                           │
│                  │ from_id      │                           │
│                  │ to_type      │                           │
│                  │ to_id        │                           │
│                  │ label        │                           │
│                  └──────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

### 4.2 Key Tables

```sql
-- Object Type Registry (contacts, companies, deals, tickets, + custom)
CREATE TABLE object_types (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) UNIQUE NOT NULL,        -- 'contacts', 'companies', etc.
    label VARCHAR(255) NOT NULL,
    plural_label VARCHAR(255) NOT NULL,
    is_custom BOOLEAN DEFAULT false,
    primary_display_property VARCHAR(100),
    searchable_properties TEXT[],
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Property Definitions (schema for each object type)
CREATE TABLE property_definitions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    object_type_id UUID REFERENCES object_types(id),
    name VARCHAR(100) NOT NULL,               -- internal name
    label VARCHAR(255) NOT NULL,              -- display label
    field_type VARCHAR(50) NOT NULL,          -- text, number, date, dropdown, etc.
    group_name VARCHAR(100) DEFAULT 'default',
    description TEXT,
    options JSONB,                             -- for dropdown/radio/checkbox types
    is_required BOOLEAN DEFAULT false,
    is_unique BOOLEAN DEFAULT false,
    is_custom BOOLEAN DEFAULT false,
    is_calculated BOOLEAN DEFAULT false,
    calculation_formula TEXT,
    display_order INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(object_type_id, name)
);

-- Contacts
CREATE TABLE contacts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE,
    owner_id UUID REFERENCES users(id),
    lifecycle_stage VARCHAR(50) DEFAULT 'subscriber',
    lead_status VARCHAR(50),
    properties JSONB DEFAULT '{}',
    is_archived BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Companies
CREATE TABLE companies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    domain VARCHAR(255) UNIQUE,
    owner_id UUID REFERENCES users(id),
    lifecycle_stage VARCHAR(50),
    properties JSONB DEFAULT '{}',
    parent_company_id UUID REFERENCES companies(id),
    is_archived BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Pipelines (shared for deals & tickets)
CREATE TABLE pipelines (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    object_type VARCHAR(50) NOT NULL,         -- 'deals' or 'tickets'
    name VARCHAR(255) NOT NULL,
    display_order INTEGER DEFAULT 0,
    is_default BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE pipeline_stages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pipeline_id UUID REFERENCES pipelines(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    display_order INTEGER NOT NULL,
    probability DECIMAL(5,2),                 -- for deal stages (0.00-1.00)
    is_closed_won BOOLEAN DEFAULT false,
    is_closed_lost BOOLEAN DEFAULT false,
    metadata JSONB DEFAULT '{}',              -- required properties, colors, etc.
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Deals
CREATE TABLE deals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    owner_id UUID REFERENCES users(id),
    pipeline_id UUID REFERENCES pipelines(id),
    stage_id UUID REFERENCES pipeline_stages(id),
    deal_name VARCHAR(500) NOT NULL,
    amount DECIMAL(15,2),
    close_date DATE,
    forecast_category VARCHAR(50),
    properties JSONB DEFAULT '{}',
    is_archived BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Tickets
CREATE TABLE tickets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    owner_id UUID REFERENCES users(id),
    pipeline_id UUID REFERENCES pipelines(id),
    stage_id UUID REFERENCES pipeline_stages(id),
    subject VARCHAR(500) NOT NULL,
    content TEXT,
    priority VARCHAR(20) DEFAULT 'medium',
    source_type VARCHAR(50),
    properties JSONB DEFAULT '{}',
    is_archived BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    closed_at TIMESTAMPTZ
);

-- Associations (generic relationship table)
CREATE TABLE associations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    from_object_type VARCHAR(50) NOT NULL,
    from_object_id UUID NOT NULL,
    to_object_type VARCHAR(50) NOT NULL,
    to_object_id UUID NOT NULL,
    association_type VARCHAR(100),            -- e.g., 'primary', 'contact_to_company'
    label VARCHAR(255),                       -- custom labels
    is_primary BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(from_object_type, from_object_id, to_object_type, to_object_id, label)
);

-- Property History (audit trail for all property changes)
CREATE TABLE property_history (
    id BIGSERIAL PRIMARY KEY,
    object_type VARCHAR(50) NOT NULL,
    object_id UUID NOT NULL,
    property_name VARCHAR(100) NOT NULL,
    old_value TEXT,
    new_value TEXT,
    source VARCHAR(50),                       -- 'user', 'workflow', 'api', 'import'
    source_id VARCHAR(255),                   -- user ID, workflow ID, etc.
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Activities (emails, calls, meetings, tasks, notes)
CREATE TABLE activities (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    activity_type VARCHAR(50) NOT NULL,       -- 'email', 'call', 'meeting', 'task', 'note'
    owner_id UUID REFERENCES users(id),
    subject VARCHAR(500),
    body TEXT,
    metadata JSONB DEFAULT '{}',              -- type-specific data
    status VARCHAR(50),
    due_date TIMESTAMPTZ,
    completed_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Activity Associations (link activities to any object)
CREATE TABLE activity_associations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    activity_id UUID REFERENCES activities(id) ON DELETE CASCADE,
    object_type VARCHAR(50) NOT NULL,
    object_id UUID NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Users & Auth
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    avatar_url TEXT,
    team_id UUID REFERENCES teams(id),
    role_id UUID REFERENCES roles(id),
    is_super_admin BOOLEAN DEFAULT false,
    is_active BOOLEAN DEFAULT true,
    last_login_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE teams (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    parent_team_id UUID REFERENCES teams(id),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE roles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    permissions JSONB NOT NULL DEFAULT '{}',  -- granular permission map
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Audit Log
CREATE TABLE audit_logs (
    id BIGSERIAL PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    action VARCHAR(100) NOT NULL,
    object_type VARCHAR(50),
    object_id UUID,
    details JSONB,
    ip_address INET,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Workflows
CREATE TABLE workflows (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    object_type VARCHAR(50) NOT NULL,
    is_active BOOLEAN DEFAULT false,
    enrollment_triggers JSONB NOT NULL DEFAULT '[]',
    goal_criteria JSONB,
    suppression_list_ids UUID[],
    settings JSONB DEFAULT '{}',
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE workflow_actions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workflow_id UUID REFERENCES workflows(id) ON DELETE CASCADE,
    action_type VARCHAR(50) NOT NULL,
    action_config JSONB NOT NULL,
    parent_action_id UUID REFERENCES workflow_actions(id),
    branch_condition JSONB,                   -- for if/then branches
    display_order INTEGER NOT NULL,
    delay_config JSONB,                       -- delay duration/schedule
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE workflow_enrollments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workflow_id UUID REFERENCES workflows(id),
    object_type VARCHAR(50) NOT NULL,
    object_id UUID NOT NULL,
    current_action_id UUID REFERENCES workflow_actions(id),
    status VARCHAR(50) DEFAULT 'active',      -- active, completed, goal_met, unenrolled
    enrolled_at TIMESTAMPTZ DEFAULT NOW(),
    completed_at TIMESTAMPTZ
);

-- Lists / Segments
CREATE TABLE lists (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    object_type VARCHAR(50) DEFAULT 'contacts',
    list_type VARCHAR(20) NOT NULL,           -- 'active' or 'static'
    filters JSONB,                            -- for active lists
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE list_memberships (
    list_id UUID REFERENCES lists(id) ON DELETE CASCADE,
    object_id UUID NOT NULL,
    added_at TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (list_id, object_id)
);

-- Email Marketing
CREATE TABLE email_templates (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    subject VARCHAR(500),
    from_name VARCHAR(255),
    from_email VARCHAR(255),
    html_content TEXT,
    json_content JSONB,                       -- structured editor content
    template_type VARCHAR(50),                -- 'marketing', 'automated', 'sales'
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE email_sends (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    template_id UUID REFERENCES email_templates(id),
    contact_id UUID REFERENCES contacts(id),
    status VARCHAR(50),                       -- 'sent', 'delivered', 'opened', 'clicked', 'bounced'
    sent_at TIMESTAMPTZ,
    opened_at TIMESTAMPTZ,
    clicked_at TIMESTAMPTZ,
    bounced_at TIMESTAMPTZ,
    metadata JSONB DEFAULT '{}'
);

-- Forms
CREATE TABLE forms (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    form_type VARCHAR(50) DEFAULT 'embedded', -- 'embedded', 'popup', 'standalone'
    fields JSONB NOT NULL,                    -- field definitions
    settings JSONB DEFAULT '{}',              -- styling, redirect, notifications
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE form_submissions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    form_id UUID REFERENCES forms(id),
    contact_id UUID REFERENCES contacts(id),
    submission_data JSONB NOT NULL,
    page_url TEXT,
    ip_address INET,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Knowledge Base
CREATE TABLE kb_categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    slug VARCHAR(255) UNIQUE NOT NULL,
    parent_id UUID REFERENCES kb_categories(id),
    display_order INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE kb_articles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(500) NOT NULL,
    slug VARCHAR(500) UNIQUE NOT NULL,
    body TEXT NOT NULL,
    category_id UUID REFERENCES kb_categories(id),
    status VARCHAR(20) DEFAULT 'draft',       -- 'draft', 'published'
    author_id UUID REFERENCES users(id),
    meta_title VARCHAR(255),
    meta_description TEXT,
    is_public BOOLEAN DEFAULT true,
    view_count INTEGER DEFAULT 0,
    helpful_count INTEGER DEFAULT 0,
    not_helpful_count INTEGER DEFAULT 0,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    published_at TIMESTAMPTZ
);

-- Conversations / Chat
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    channel VARCHAR(50) NOT NULL,             -- 'live_chat', 'email', 'facebook', 'whatsapp'
    status VARCHAR(50) DEFAULT 'open',
    assigned_to UUID REFERENCES users(id),
    inbox_id UUID,
    contact_id UUID REFERENCES contacts(id),
    subject VARCHAR(500),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    closed_at TIMESTAMPTZ
);

CREATE TABLE conversation_messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID REFERENCES conversations(id) ON DELETE CASCADE,
    sender_type VARCHAR(20) NOT NULL,         -- 'contact', 'user', 'bot', 'system'
    sender_id UUID,
    body TEXT NOT NULL,
    attachments JSONB DEFAULT '[]',
    is_internal BOOLEAN DEFAULT false,        -- internal comments
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Products & Line Items
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL,
    sku VARCHAR(100),
    description TEXT,
    unit_price DECIMAL(15,2),
    recurring_billing_period VARCHAR(50),     -- 'monthly', 'quarterly', 'annually'
    properties JSONB DEFAULT '{}',
    is_archived BOOLEAN DEFAULT false,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE line_items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    deal_id UUID REFERENCES deals(id),
    product_id UUID REFERENCES products(id),
    name VARCHAR(255) NOT NULL,
    quantity INTEGER DEFAULT 1,
    unit_price DECIMAL(15,2),
    discount_percentage DECIMAL(5,2) DEFAULT 0,
    amount DECIMAL(15,2),                     -- calculated: qty * price * (1 - discount)
    properties JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_contacts_email ON contacts(email);
CREATE INDEX idx_contacts_owner ON contacts(owner_id);
CREATE INDEX idx_contacts_lifecycle ON contacts(lifecycle_stage);
CREATE INDEX idx_contacts_properties ON contacts USING GIN(properties);
CREATE INDEX idx_companies_domain ON companies(domain);
CREATE INDEX idx_companies_properties ON companies USING GIN(properties);
CREATE INDEX idx_deals_pipeline_stage ON deals(pipeline_id, stage_id);
CREATE INDEX idx_deals_owner ON deals(owner_id);
CREATE INDEX idx_deals_close_date ON deals(close_date);
CREATE INDEX idx_tickets_pipeline_stage ON tickets(pipeline_id, stage_id);
CREATE INDEX idx_associations_from ON associations(from_object_type, from_object_id);
CREATE INDEX idx_associations_to ON associations(to_object_type, to_object_id);
CREATE INDEX idx_property_history_object ON property_history(object_type, object_id);
CREATE INDEX idx_activities_type ON activities(activity_type);
CREATE INDEX idx_activity_assoc_object ON activity_associations(object_type, object_id);
CREATE INDEX idx_audit_logs_user ON audit_logs(user_id, created_at);
CREATE INDEX idx_workflow_enrollments_object ON workflow_enrollments(object_type, object_id);
CREATE INDEX idx_email_sends_contact ON email_sends(contact_id);
CREATE INDEX idx_form_submissions_form ON form_submissions(form_id);
CREATE INDEX idx_conversations_contact ON conversations(contact_id);
```

---

## 5. System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENTS                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐   │
│  │ CRM SPA  │  │ CMS Site │  │ Chat     │  │ External API │   │
│  │ (React)  │  │ (Next.js)│  │ Widget   │  │ Consumers    │   │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └──────┬───────┘   │
└───────┼──────────────┼─────────────┼───────────────┼───────────┘
        │              │             │               │
┌───────▼──────────────▼─────────────▼───────────────▼───────────┐
│                    API GATEWAY / NGINX                          │
│            (Rate Limiting, SSL, Load Balancing)                 │
└───────┬──────────────┬─────────────┬───────────────┬───────────┘
        │              │             │               │
┌───────▼──────┐ ┌─────▼─────┐ ┌────▼────┐ ┌───────▼──────────┐
│  CRM API     │ │ CMS API   │ │ Chat    │ │  Public API      │
│  Service     │ │ Service   │ │ Service │ │  (v3 REST)       │
│              │ │           │ │ (WS)   │ │                  │
│ - Objects    │ │ - Pages   │ │ - Live  │ │ - OAuth          │
│ - Properties │ │ - Blog    │ │ - Bots  │ │ - CRUD           │
│ - Assocs     │ │ - Themes  │ │ - Route │ │ - Search         │
│ - Search     │ │ - SEO     │ │         │ │ - Batch          │
│ - Activities │ │ - Forms   │ │         │ │ - Webhooks       │
└───────┬──────┘ └─────┬─────┘ └────┬────┘ └───────┬──────────┘
        │              │             │               │
┌───────▼──────────────▼─────────────▼───────────────▼───────────┐
│                     SHARED SERVICES                             │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐  │
│  │ Auth       │ │ Workflow   │ │ Email      │ │ Reporting  │  │
│  │ Service    │ │ Engine     │ │ Service    │ │ Engine     │  │
│  │            │ │            │ │            │ │            │  │
│  │ - JWT      │ │ - Triggers │ │ - Sending  │ │ - Queries  │  │
│  │ - OAuth    │ │ - Actions  │ │ - Tracking │ │ - Aggs     │  │
│  │ - RBAC     │ │ - Branches │ │ - Templates│ │ - Charts   │  │
│  │ - Teams    │ │ - Queues   │ │ - Bounce   │ │ - Dashbd   │  │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘  │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐  │
│  │ File       │ │ Notif      │ │ Import/    │ │ Audit      │  │
│  │ Service    │ │ Service    │ │ Export     │ │ Service    │  │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘  │
└───────┬──────────────┬─────────────┬───────────────┬───────────┘
        │              │             │               │
┌───────▼──────────────▼─────────────▼───────────────▼───────────┐
│                      DATA LAYER                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────────┐  ┌───────────┐  │
│  │PostgreSQL│  │  Redis   │  │Elasticsearch │  │ S3/MinIO  │  │
│  │          │  │          │  │              │  │           │  │
│  │- Records │  │- Cache   │  │- Full-text   │  │- Files    │  │
│  │- Schema  │  │- Sessions│  │  search      │  │- Exports  │  │
│  │- History │  │- Queues  │  │- Analytics   │  │- Imports  │  │
│  │- Audit   │  │- Pub/Sub │  │- Aggregation │  │- Media    │  │
│  └──────────┘  └──────────┘  └──────────────┘  └───────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

### Architecture Principles
1. **Monorepo, modular monolith** initially — split into microservices only when scale demands it
2. **Event-driven** — CRM record changes emit events consumed by workflows, search indexing, audit logging
3. **JSONB properties** — flexible schema-on-write for user-defined properties, with indexed columns for performance-critical fields
4. **Multi-tenant ready** — account_id on all tables for future SaaS deployment
5. **API-first** — the UI consumes the same API available to external developers

---

## 6. Module Breakdown & Implementation Phases

### Phase 1: Foundation (Weeks 1-4)
> Core infrastructure, auth, and basic CRM objects

| Module | Features | Priority |
|---|---|---|
| **Project Setup** | Monorepo (Turborepo), NestJS backend, Next.js frontend, Docker Compose, PostgreSQL, Redis | P0 |
| **Authentication** | User registration/login, JWT tokens, refresh tokens, password reset | P0 |
| **User Management** | CRUD users, teams (hierarchical), roles with granular permissions, audit logging | P0 |
| **Object Framework** | Generic object type registry, property definitions, JSONB property storage, property history tracking | P0 |
| **Contacts** | CRUD with all default properties, email uniqueness, search, list/detail views, filters | P0 |
| **Companies** | CRUD with default properties, domain uniqueness, parent-child hierarchy, auto-association via domain | P0 |
| **Associations** | Generic association engine, bidirectional links, custom labels, primary associations | P0 |
| **Activity Timeline** | Notes, tasks (CRUD, assign, due dates), activity logging on records, timeline UI | P0 |

**Deliverable:** Working CRM with contacts, companies, user auth, and a functional UI with record views, search, and filtering.

### Phase 2: Sales Core (Weeks 5-8)
> Deals, pipelines, and sales tools

| Module | Features | Priority |
|---|---|---|
| **Pipelines** | CRUD pipelines, customizable stages with probabilities, stage automation triggers | P0 |
| **Deals** | CRUD with pipeline/stage, amount, close date, forecast category | P0 |
| **Deal Board** | Kanban board (drag-and-drop), table view, card customization, filtering | P0 |
| **Products & Line Items** | Product library (CRUD, SKU, pricing), line items on deals | P1 |
| **Lifecycle Stages** | Forward-only progression, auto-update on deal creation/close, custom stages | P0 |
| **Lead Status** | Customizable statuses, manual + automated updates | P0 |
| **Basic Reporting** | Deal pipeline reports, conversion rates, revenue summary | P1 |

**Deliverable:** Full sales pipeline with Kanban board, deal management, and basic pipeline reporting.

### Phase 3: Communication & Activities (Weeks 9-12)
> Email integration, calling, conversations inbox

| Module | Features | Priority |
|---|---|---|
| **Email Integration** | SMTP sending from app, email tracking (opens/clicks via pixel + link wrapping), auto-logging | P0 |
| **Email Templates** | Create/edit sales email templates, personalization tokens, snippets | P0 |
| **Calling** | VoIP integration (Twilio), click-to-call, call logging with outcomes/types, recording | P1 |
| **Meeting Scheduling** | Calendar integration (Google/Outlook OAuth), scheduling links, round-robin, booking widget | P1 |
| **Conversations Inbox** | Unified inbox UI, team email channel, assignment (manual + round-robin), status management, internal comments | P0 |
| **Notifications** | In-app notifications, email notifications, real-time via WebSocket | P0 |

**Deliverable:** Integrated communication hub with email tracking, calling, meeting scheduling, and unified inbox.

### Phase 4: Marketing Basics (Weeks 13-18)
> Email marketing, forms, landing pages, lists

| Module | Features | Priority |
|---|---|---|
| **Lists & Segmentation** | Active lists (dynamic filters), static lists, boolean filter builder UI, membership tracking | P0 |
| **Email Marketing** | Drag-and-drop email editor, email types (regular, automated), scheduling, subscription management | P0 |
| **Email Analytics** | Open/click/bounce/unsubscribe rates, per-email and aggregate stats | P0 |
| **Forms** | Drag-and-drop form builder, field types, embed code generation, submission tracking, progressive profiling | P0 |
| **Landing Pages** | Drag-and-drop page builder, templates, custom domains, A/B testing | P1 |
| **CTAs (Calls-to-Action)** | Create button/banner CTAs, embed on pages, click tracking | P2 |
| **Campaigns** | Group assets under campaigns, aggregate analytics | P1 |

**Deliverable:** Full marketing email system, form builder, landing page builder, and list segmentation.

### Phase 5: Automation Engine (Weeks 19-24)
> Workflows, sequences, lead scoring

| Module | Features | Priority |
|---|---|---|
| **Workflow Engine** | Enrollment triggers (property-based, event-based, schedule-based), action execution queue | P0 |
| **Workflow Actions** | Set property, send email, create task, add/remove from list, delay, internal notification | P0 |
| **Workflow Branching** | If/Then with AND/OR, value-equals branches, random split | P0 |
| **Workflow Builder UI** | Visual drag-and-drop workflow canvas, trigger config, action config, branch config | P0 |
| **Workflow Goals & Suppression** | Goal criteria (auto-unenroll), suppression lists, re-enrollment settings | P1 |
| **Sequences** | Multi-step sales cadences, manual enrollment, auto-unenrollment on reply/meeting, per-step analytics | P1 |
| **Lead Scoring** | Manual scoring (positive/negative criteria), score properties, threshold labels | P1 |
| **Webhook Actions** | Send HTTP requests from workflows, receive webhooks for enrollment | P1 |

**Deliverable:** Full visual workflow automation engine with branching, sequences, and lead scoring.

### Phase 6: Service Hub (Weeks 25-30)
> Tickets, knowledge base, live chat, feedback

| Module | Features | Priority |
|---|---|---|
| **Tickets** | CRUD with pipeline/stage, auto-creation from email/chat/form, SLA tracking | P0 |
| **Ticket Routing** | Round-robin, team-based, skills-based assignment rules | P1 |
| **Knowledge Base** | Article editor, categories/subcategories, search, public/private, analytics | P0 |
| **Customer Portal** | Branded portal for ticket viewing/tracking, knowledge base access | P1 |
| **Live Chat** | Embeddable widget, targeting rules, office hours, agent routing, transcript logging | P0 |
| **Chatbots** | Rule-based bot builder, if/then branching, actions (qualify, book, ticket, handoff) | P1 |
| **Customer Feedback** | NPS, CSAT, CES surveys, email/web delivery, response analytics | P2 |

**Deliverable:** Complete service hub with ticketing, knowledge base, live chat, chatbots, and customer feedback.

### Phase 7: Reporting & Analytics (Weeks 31-36)
> Dashboards, custom reports, attribution

| Module | Features | Priority |
|---|---|---|
| **Dashboard System** | Create dashboards, add/arrange widgets, global filters, sharing, permissions | P0 |
| **Report Builder** | Single-object reports, cross-object reports, chart type selection, filters, calculated fields | P0 |
| **Funnel Reports** | Lifecycle stage funnels, pipeline stage funnels, conversion rate analysis | P1 |
| **Attribution Reports** | Contact create attribution, deal create attribution, multiple attribution models | P1 |
| **Sales Analytics** | Deal velocity, pipeline waterfall, activity leaderboards, forecast accuracy | P1 |
| **Marketing Analytics** | Traffic analytics, source breakdown, campaign performance, email performance | P1 |
| **Service Analytics** | Ticket volume, response times, SLA compliance, satisfaction scores | P2 |
| **Scheduled Reports** | Email delivery of reports/dashboards on schedule | P2 |

**Deliverable:** Comprehensive reporting system with custom report builder, dashboards, funnels, and attribution.

### Phase 8: CMS & Content (Weeks 37-42)
> Website builder, blog, SEO

| Module | Features | Priority |
|---|---|---|
| **Page Builder** | Drag-and-drop editor, modules (text, image, form, CTA, video), templates, responsive preview | P0 |
| **Blog** | Post editor, categories/tags/authors, RSS, subscription emails | P0 |
| **Themes** | Theme system with global styles (colors, fonts), template marketplace | P1 |
| **SEO Tools** | On-page recommendations, meta tags, sitemap generation, redirect manager, topic clusters | P1 |
| **Global Content** | Shared headers/footers/sidebars across pages | P1 |
| **Multi-Language** | Page translations, language switcher | P2 |
| **Hosting** | Custom domain connection, SSL provisioning, CDN | P1 |

**Deliverable:** Full CMS with page builder, blog, themes, and SEO tools.

### Phase 9: Public API & Integrations (Weeks 43-48)
> External API, OAuth, webhooks, marketplace

| Module | Features | Priority |
|---|---|---|
| **Public REST API** | v3 API matching HubSpot patterns: CRUD, batch, search, pagination | P0 |
| **OAuth 2.0 Provider** | Authorization code flow, scopes, access/refresh tokens, app registration | P0 |
| **Private App Tokens** | Static bearer token generation for single-account use | P0 |
| **Webhooks** | Event subscriptions (CRUD, property changes), batched delivery, HMAC signatures, retry logic | P0 |
| **API Rate Limiting** | Per-app rate limits (100 req/10s), search limits | P0 |
| **App Marketplace** | App registration, listing, review process, CRM cards/UI extensions | P2 |
| **Data Sync Framework** | Bidirectional sync engine, field mappings, conflict resolution | P2 |

**Deliverable:** Production-ready public API with OAuth, webhooks, rate limiting, and integration framework.

### Phase 10: Operations & Polish (Weeks 49-56)
> Data quality, advanced features, optimization

| Module | Features | Priority |
|---|---|---|
| **Data Quality Tools** | Deduplication engine, bulk editing, formatting actions, data quality dashboard | P1 |
| **Import/Export** | CSV import with mapping UI, bulk export, scheduled exports | P0 |
| **Quotes** | Quote builder, line items, templates, e-signatures, approval workflows | P1 |
| **Forecasting** | Forecast tool with categories, weighted pipeline, manual submissions, goal tracking | P1 |
| **Playbooks** | Interactive script builder, note-taking fields, recommendation rules | P2 |
| **Advanced Permissions** | Content partitioning, field-level permissions, pipeline permissions | P1 |
| **Performance Optimization** | Query optimization, caching strategy, search indexing tuning, load testing | P0 |
| **Mobile Responsive** | Full mobile-responsive CRM interface | P1 |

**Deliverable:** Polished, production-ready CRM with all major HubSpot features.

---

## 7. API Design

### 7.1 URL Structure
```
/api/v3/objects/{objectType}                   # List / Create
/api/v3/objects/{objectType}/{recordId}         # Read / Update / Delete
/api/v3/objects/{objectType}/batch/create       # Batch create
/api/v3/objects/{objectType}/batch/read         # Batch read
/api/v3/objects/{objectType}/batch/update       # Batch update
/api/v3/objects/{objectType}/batch/archive      # Batch archive
/api/v3/objects/{objectType}/search             # Search with filters

/api/v3/pipelines/{objectType}                  # Pipeline CRUD
/api/v3/pipelines/{objectType}/{pipelineId}/stages

/api/v3/properties/{objectType}                 # Property definition CRUD
/api/v3/properties/{objectType}/{propertyName}

/api/v3/associations/{fromType}/{fromId}/{toType}  # Association CRUD

/api/v3/auth/login                              # Authentication
/api/v3/auth/register
/api/v3/auth/refresh
/api/v3/oauth/authorize                         # OAuth 2.0
/api/v3/oauth/token

/api/v3/automation/workflows                    # Workflow CRUD
/api/v3/automation/sequences                    # Sequence CRUD

/api/v3/marketing/emails                        # Email marketing
/api/v3/marketing/forms                         # Form CRUD
/api/v3/marketing/lists                         # List/segment CRUD

/api/v3/conversations/inbox                     # Conversations
/api/v3/conversations/threads
/api/v3/conversations/messages

/api/v3/cms/pages                               # CMS pages
/api/v3/cms/blog/posts                          # Blog
/api/v3/cms/themes                              # Themes

/api/v3/reports                                 # Report CRUD
/api/v3/dashboards                              # Dashboard CRUD

/api/v3/webhooks/subscriptions                  # Webhook management
/api/v3/webhooks/settings

/api/v3/imports                                 # Data import
/api/v3/exports                                 # Data export
```

### 7.2 Standard Response Format
```json
{
  "results": [
    {
      "id": "uuid",
      "properties": { "firstname": "John", "lastname": "Doe", "email": "john@example.com" },
      "associations": { "companies": { "results": [{ "id": "uuid", "type": "primary" }] } },
      "createdAt": "2026-01-15T10:30:00Z",
      "updatedAt": "2026-02-20T14:15:00Z",
      "archived": false
    }
  ],
  "paging": {
    "next": { "after": "cursor_token", "link": "/api/v3/objects/contacts?after=cursor_token" }
  }
}
```

### 7.3 Search Request Format
```json
{
  "filterGroups": [
    {
      "filters": [
        { "propertyName": "lifecyclestage", "operator": "EQ", "value": "lead" },
        { "propertyName": "createdate", "operator": "GTE", "value": "2026-01-01" }
      ]
    }
  ],
  "sorts": [{ "propertyName": "createdate", "direction": "DESCENDING" }],
  "properties": ["firstname", "lastname", "email", "lifecyclestage"],
  "limit": 50,
  "after": 0
}
```

### 7.4 Search Operators
`EQ`, `NEQ`, `LT`, `LTE`, `GT`, `GTE`, `BETWEEN`, `IN`, `NOT_IN`, `HAS_PROPERTY`, `NOT_HAS_PROPERTY`, `CONTAINS_TOKEN`, `NOT_CONTAINS_TOKEN`

---

## 8. Frontend Architecture

### 8.1 Application Shell
```
/app
  /layout.tsx                    # Main app shell (sidebar + topbar)
  /dashboard/page.tsx            # Home dashboard
  /contacts/
    /page.tsx                    # Contact list (table + filters)
    /[id]/page.tsx               # Contact detail (timeline + sidebar)
  /companies/
    /page.tsx
    /[id]/page.tsx
  /deals/
    /page.tsx                    # Deal board (Kanban) + table toggle
    /[id]/page.tsx
  /tickets/
    /page.tsx
    /[id]/page.tsx
  /conversations/
    /page.tsx                    # Unified inbox
  /marketing/
    /email/page.tsx              # Email list
    /email/editor/[id]/page.tsx  # Drag-and-drop email editor
    /forms/page.tsx
    /forms/editor/[id]/page.tsx
    /lists/page.tsx
    /landing-pages/page.tsx
    /campaigns/page.tsx
  /automation/
    /workflows/page.tsx
    /workflows/editor/[id]/page.tsx  # Visual workflow builder
    /sequences/page.tsx
  /reports/
    /dashboards/page.tsx
    /dashboards/[id]/page.tsx
    /builder/page.tsx            # Custom report builder
  /service/
    /knowledge-base/page.tsx
    /knowledge-base/editor/[id]/page.tsx
    /feedback/page.tsx
  /cms/
    /pages/page.tsx
    /pages/editor/[id]/page.tsx  # Page builder
    /blog/page.tsx
    /blog/editor/[id]/page.tsx
    /themes/page.tsx
  /settings/
    /account/page.tsx
    /users/page.tsx
    /teams/page.tsx
    /roles/page.tsx
    /properties/page.tsx         # Property manager
    /pipelines/page.tsx
    /integrations/page.tsx
    /api-keys/page.tsx
```

### 8.2 Key UI Components
```
/components
  /ui/                           # Base components (Radix + Tailwind)
    Button, Input, Select, Dialog, Dropdown, Table, Tabs, Card, Badge, Avatar, Tooltip
  /crm/
    RecordTable.tsx               # Sortable, filterable data table with column config
    RecordDetail.tsx              # Record detail page layout (header + tabs + sidebar)
    ActivityTimeline.tsx          # Chronological activity feed
    PropertyEditor.tsx            # Inline property editing
    PropertySidebar.tsx           # Record sidebar with grouped properties
    AssociationCard.tsx           # Associated records list
    FilterBuilder.tsx             # Visual filter builder (AND/OR groups)
    KanbanBoard.tsx               # Drag-and-drop pipeline board
    SearchBar.tsx                 # Global search with object-type tabs
  /editors/
    EmailEditor.tsx               # Drag-and-drop email builder
    PageEditor.tsx                # Drag-and-drop page builder
    FormEditor.tsx                # Form builder
    WorkflowEditor.tsx            # Visual workflow canvas (nodes + edges)
    RichTextEditor.tsx            # TipTap-based rich text editor
  /reporting/
    ChartRenderer.tsx             # Dynamic chart rendering (bar, line, pie, etc.)
    DashboardGrid.tsx             # Dashboard layout with draggable widgets
    ReportBuilder.tsx             # Report configuration UI
  /chat/
    ChatWidget.tsx                # Embeddable live chat widget
    ConversationView.tsx          # Inbox conversation thread view
    BotBuilder.tsx                # Visual chatbot flow builder
```

### 8.3 State Management Strategy
- **Server state:** TanStack Query for all API data (auto-caching, refetching, optimistic updates)
- **Global UI state:** Zustand (sidebar collapsed, modals open, user preferences)
- **Form state:** React Hook Form + Zod validation
- **Real-time updates:** Socket.IO client for live data (new activities, chat messages, notifications)

---

## 9. Infrastructure & DevOps

### 9.1 Docker Compose (Development)
```yaml
services:
  api:          # NestJS backend (port 3001)
  web:          # Next.js frontend (port 3000)
  postgres:     # PostgreSQL 16 (port 5432)
  redis:        # Redis 7 (port 6379)
  elasticsearch: # OpenSearch 2.x (port 9200)
  minio:        # S3-compatible storage (port 9000)
  mailhog:      # Email testing (port 8025)
  worker:       # BullMQ worker process
```

### 9.2 Production Architecture
- **Kubernetes** with horizontal pod autoscaling
- **PostgreSQL:** Managed (RDS/Cloud SQL) with read replicas
- **Redis:** Managed (ElastiCache/Memorystore) cluster mode
- **Elasticsearch:** Managed (OpenSearch Service)
- **CDN:** CloudFront/Cloudflare for static assets and CMS pages
- **CI/CD:** GitHub Actions → Build → Test → Deploy to staging → Deploy to production

### 9.3 Monitoring & Observability
- **Metrics:** Prometheus + Grafana (API latency, error rates, queue depth, DB connections)
- **Logging:** Pino (structured JSON) → Fluentd → Elasticsearch → Kibana
- **Tracing:** OpenTelemetry for distributed request tracing
- **Alerting:** Grafana alerts for SLA violations, error rate spikes, queue backlogs

---

## 10. Testing Strategy

### 10.1 Test Pyramid
| Level | Tool | Coverage Target | Focus |
|---|---|---|---|
| **Unit** | Jest | 80%+ | Business logic, utilities, validators, property calculations |
| **Integration** | Jest + Supertest | Core APIs | API endpoints, database queries, authentication, authorization |
| **E2E** | Playwright | Critical paths | Login, create/edit/delete records, pipeline board, workflows, email sending |
| **Load** | k6 | Performance baselines | API throughput, search performance, concurrent users |

### 10.2 Critical Test Scenarios
1. CRUD operations on all objects with property validation
2. Association creation/deletion with bidirectional verification
3. Pipeline stage transitions with probability calculations
4. Workflow enrollment, action execution, branching, goal completion
5. Email sending, tracking (open/click), and analytics
6. Permission enforcement (view/edit/delete at owned/team/all levels)
7. Search with complex filter groups and pagination
8. Concurrent record updates and conflict resolution
9. Form submission → contact creation → workflow enrollment flow
10. Live chat → ticket creation → agent routing flow

---

## 11. Phase Timeline & Milestones

```
Phase 1: Foundation (Weeks 1-4)
  ├── Week 1: Project setup, Docker, DB schema, NestJS scaffold
  ├── Week 2: Auth system, user/team/role management
  ├── Week 3: Object framework, contacts, companies CRUD + UI
  └── Week 4: Associations, activity timeline, notes/tasks

Phase 2: Sales Core (Weeks 5-8)
  ├── Week 5: Pipelines, stages, deals CRUD
  ├── Week 6: Kanban board UI, deal table view
  ├── Week 7: Products, line items, lifecycle stages
  └── Week 8: Basic pipeline reporting, lead status

Phase 3: Communication (Weeks 9-12)
  ├── Week 9: Email sending infrastructure, tracking
  ├── Week 10: Email templates, personalization, snippets
  ├── Week 11: Meeting scheduling, calendar integration
  └── Week 12: Conversations inbox, notifications

Phase 4: Marketing Basics (Weeks 13-18)
  ├── Weeks 13-14: Lists & segmentation engine + UI
  ├── Weeks 15-16: Email marketing (editor, scheduling, analytics)
  ├── Week 17: Form builder + submission handling
  └── Week 18: Landing page builder, campaigns

Phase 5: Automation Engine (Weeks 19-24)
  ├── Weeks 19-20: Workflow engine (triggers, actions, execution queue)
  ├── Weeks 21-22: Workflow builder UI, branching logic
  ├── Week 23: Sequences, webhook actions
  └── Week 24: Lead scoring, goal criteria

Phase 6: Service Hub (Weeks 25-30)
  ├── Weeks 25-26: Tickets (CRUD, pipelines, routing)
  ├── Weeks 27-28: Knowledge base (articles, categories, search)
  ├── Week 29: Live chat widget + bot builder
  └── Week 30: Customer feedback surveys

Phase 7: Reporting (Weeks 31-36)
  ├── Weeks 31-32: Dashboard system + widget framework
  ├── Weeks 33-34: Custom report builder + chart rendering
  ├── Week 35: Funnel + attribution reports
  └── Week 36: Sales/marketing/service analytics

Phase 8: CMS (Weeks 37-42)
  ├── Weeks 37-38: Page builder (modules, templates)
  ├── Weeks 39-40: Blog system + theme engine
  ├── Week 41: SEO tools, sitemap, redirects
  └── Week 42: Custom domains, hosting, CDN

Phase 9: Public API (Weeks 43-48)
  ├── Weeks 43-44: REST API (CRUD, batch, search, pagination)
  ├── Weeks 45-46: OAuth 2.0, rate limiting, API key management
  ├── Week 47: Webhook system (subscriptions, delivery, retry)
  └── Week 48: API documentation (OpenAPI/Swagger)

Phase 10: Operations & Polish (Weeks 49-56)
  ├── Weeks 49-50: Data quality tools, import/export
  ├── Weeks 51-52: Quotes, forecasting, playbooks
  ├── Weeks 53-54: Performance optimization, caching
  └── Weeks 55-56: Final polish, mobile responsive, load testing
```

### Key Milestones
| Milestone | Week | Description |
|---|---|---|
| **M1: CRM MVP** | Week 4 | Contacts, companies, associations, timeline — usable CRM |
| **M2: Sales Pipeline** | Week 8 | Deal board, pipelines, products — complete sales tool |
| **M3: Communication Hub** | Week 12 | Email, calling, meetings, inbox — full communication |
| **M4: Marketing Engine** | Week 18 | Email marketing, forms, landing pages, lists |
| **M5: Automation** | Week 24 | Workflows, sequences, lead scoring — intelligent CRM |
| **M6: Service Hub** | Week 30 | Tickets, KB, live chat, bots — customer support platform |
| **M7: Analytics** | Week 36 | Dashboards, reports, funnels, attribution |
| **M8: Content Platform** | Week 42 | Website builder, blog, themes, SEO |
| **M9: Developer Platform** | Week 48 | Public API, OAuth, webhooks — extensible platform |
| **M10: Production Ready** | Week 56 | Full feature parity, optimized, tested, production-grade |

---

## Summary

This plan provides a comprehensive blueprint to build a fully working HubSpot CRM clone across 10 phases over ~56 weeks. The approach is:

1. **Foundation-first** — Build the flexible object/property framework that everything else depends on
2. **Incremental delivery** — Each phase produces a working, testable product increment
3. **API-first** — The same API powers both the internal UI and external integrations
4. **Event-driven** — CRM events drive workflows, search indexing, audit logs, and real-time updates
5. **Scalable architecture** — Start as a modular monolith, split into microservices as needed

The tech stack (NestJS + Next.js + PostgreSQL + Redis + Elasticsearch) is well-proven for this type of application and provides the performance, flexibility, and developer experience needed for such a large-scale project.
