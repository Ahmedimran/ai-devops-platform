from app.ai.ollama import generate_command
from app.executor.validator import validate_command


command = generate_command(
    "show all Kubernetes pods"
)

if validate_command(command):
    print("Command allowed:", command)
else:
    print("Command rejected:", command)
