from vanna_setup import get_agent

# Initialize agent
agent = get_agent()

# ✅ Correct call (VERY IMPORTANT)
response = agent.send_message(
    "default_user",
    "How many patients do we have?"
)

print(response)