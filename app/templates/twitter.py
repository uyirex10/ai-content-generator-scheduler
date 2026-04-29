from app.templates.base import PromptTemplate


TWITTER_THREAD_TEMPLATE = PromptTemplate("""
Write a highly engaging Twitter thread about {topic}.

Rules:
- Start with a strong hook
- Use short sentences
- Make it conversational
- End with a call to action
""")