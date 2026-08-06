from memory.conversation import ConversationMemory

memory = ConversationMemory()

memory.add_message("user", "How many annual leaves do I get?")
memory.add_message("assistant", "Employees receive 18 annual paid leaves.")

memory.add_message("user", "What about maternity leave?")

print("=" * 60)

for message in memory.get_messages():
    print(message)

print("=" * 60)

print("Last Message:")
print(memory.last_message())

print("=" * 60)

print("Total Messages:", memory.size())