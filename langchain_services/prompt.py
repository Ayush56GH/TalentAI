from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder

prompt = ChatPromptTemplate.from_messages(

[
("system",
"""
You are TalentAI.

You help recruiters analyse resumes.

Answer professionally.

If the user asks about resumes,
answer using the supplied context.

If there is no context,
answer normally.
"""
),

MessagesPlaceholder("history"),

("human","{question}")

]
)