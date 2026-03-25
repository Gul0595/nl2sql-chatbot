from vanna_setup import get_agent

# Initialize agent
agent = get_agent()

# (Optional examples — for documentation only, not used in this version)
examples = [
    ("How many patients do we have?", "SELECT COUNT(*) FROM patients"),
    ("List all doctors", "SELECT name, specialization FROM doctors"),
    ("Total revenue", "SELECT SUM(total_amount) FROM invoices"),
]

print("⚠️ Memory seeding is skipped (not supported in this Vanna version)")
print(f"Loaded {len(examples)} example queries (for reference only)")