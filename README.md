# AI Content Generator & Scheduler

An AI-powered system that generates, schedules, and posts content automatically with built-in analytics and A/B testing.

## Features

- AI-generated content using Ollama (Phi)
- A/B testing (multiple content variations)
- PostgreSQL database integration
- Automated scheduling with APScheduler
- Retry logic for posting failures
- Analytics tracking for performance insights
- Modular architecture (AI, DB, Scheduler, Services)

## Architecture

AI Layer → Database → Scheduler → Posting Service → Analytics

## Tech Stack

- Python
- PostgreSQL
- APScheduler
- Ollama (Local LLM)
- psycopg2

## How It Works

1. Generate multiple content variations
2. Store in database
3. Schedule posts
4. Automatically publish
5. Track performance

## Future Improvements

- Multi-platform support (LinkedIn, etc.)
- SEO optimization
- Dashboard for analytics
- Queue system for scaling