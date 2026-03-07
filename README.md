# Task-Tracker

This is a simple task tracker by clin tool
for https://roadmap.sh/projects/task-tracker

## 🚀 Installation & Deployment

### Prerequisites
Please ensure you have the following installed on your system:
* [Python 3.7](https://www.python.org/) or higher
* [Git](https://git-scm.com/)

### Quick Install (Recommended)
Thanks to Python's standard packaging mechanism, you don't need to manually download files or configure environment variables (PATH). Simply run the following command in your terminal, and `pip` will automatically download the tool and register `task-cli` as a global command:

```bash
pip install git+[https://github.com/lchron0328/Task-Tracker]
```
💡 Tip: If you are using a Python Virtual Environment (.venv), please make sure to activate it before running the installation command.

#### Verify Installation
Once the installation is complete, you can verify it by running the following command anywhere in your terminal:

```Bash
task-cli --help
```

### 🛠️ Local Development
If you want to download the source code to modify or test it locally, follow these steps:

__Clone the repository to your local machine__

```Bash
git clone [https://github.com/YourGitHubUsername/YourRepositoryName.git](https://github.com/YourGitHubUsername/YourRepositoryName.git)
cd YourRepositoryName
```

__Install in "Editable" mode__
This allows you to modify the code and see the effects immediately without needing to reinstall the package:

```Bash
pip install -e .
```
Start using it
```
Bash
task-cli list
```

## function
It has five function : 
* add
* update
* delate
* mark status
* list
### add
    task_cli add "description"
### update
    task_cli update ID "description"
### delete
    task_cli delete ID
### mark status
    task_cli mark-in-progress ID
    task_cli mark-done ID
### list
    task_cli list
    task_cli list status choices
status is an optional parameter, you can use "todo", "mark-in-progress", "done"