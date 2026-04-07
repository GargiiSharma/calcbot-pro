from agent import Agent

agent = Agent()

print("🧮 CalcBot Pro - Professional Math Solver! 🚀")
print("💡 Try: '25!' 'sqrt(16)' '2^3' or 'help' for features (type 'exit' to quit)\n")

while True:
    
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("\n👋 Thanks for using CalcBot Pro! See you next time!")
        break

    response = agent.step(user_input)
    print(f"🤖 CalcBot: {response}")
    print()  # Add spacing
