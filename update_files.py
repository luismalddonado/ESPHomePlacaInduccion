import os
import re

def update_plan_md(file_path):
    with open(file_path, 'r') as f:
        content = f.read()

    # Update Project Structure Source Code section
    # Use a more specific pattern to only replace the code block
    source_code_pattern = r"(### Source Code \(repository root\)\n\n```text\n).*?(\n```)"
    content = re.sub(source_code_pattern, r"\1main.yaml\2", content, flags=re.DOTALL)

    # Update Structure Decision
    decision_pattern = r"\*\*Structure Decision\*\*:.*?(?=\n\n|\n##|$)"
    new_decision = "**Structure Decision**: All configuration is consolidated into a single `main.yaml` file to simplify maintenance and deployment."
    if re.search(decision_pattern, content):
        content = re.sub(decision_pattern, new_decision, content, flags=re.DOTALL)
    else:
        # If not found, append it after the source code block
        content = re.sub(r"(### Source Code \(repository root\)\n\n```text\nmain.yaml\n```\n)", r"\1\n" + new_decision + "\n", content)

    with open(file_path, 'w') as f:
        f.write(content)

def update_tasks_md(file_path):
    with open(file_path, 'r') as f:
        content = f.read()

    # Specific task updates
    replacements = {
        "Initialize `main.yaml` with basic package includes for common and plates": "Initialize `main.yaml` with basic configuration",
        "Add comments and documentation to the YAML packages": "Add comments and documentation to the YAML configuration",
        "Add comments to YAML files explaining": "Add comments to `main.yaml` explaining",
    }
    
    for old, new in replacements.items():
        content = content.replace(old, new)

    # General cleanup for things like "in src/common/"
    content = content.replace("in `src/common/`", "in `main.yaml`")
    content = content.replace("in `src/plates/`", "in `main.yaml`")

    # Replace remaining src/... paths with main.yaml
    content = re.sub(r"`src/[^`]+`", "`main.yaml`", content)
    content = re.sub(r"src/[a-zA-Z0-9_/.]+\.yaml", "main.yaml", content)

    with open(file_path, 'w') as f:
        f.write(content)

def main():
    for dir_name in os.listdir('specs'):
        if not os.path.isdir(os.path.join('specs', dir_name)):
            continue
            
        plan_path = os.path.join('specs', dir_name, 'plan.md')
        tasks_path = os.path.join('specs', dir_name, 'tasks.md')
        
        if os.path.exists(plan_path):
            print(f"Updating {plan_path}")
            update_plan_md(plan_path)
        
        if os.path.exists(tasks_path):
            print(f"Updating {tasks_path}")
            update_tasks_md(tasks_path)

if __name__ == "__main__":
    main()
