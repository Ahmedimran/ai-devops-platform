from ollama import generate_command

command = generate_command(
    "show all Docker containers"
)

print(command)
