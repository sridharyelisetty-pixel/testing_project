**What is a virtual environment and why is it needed?**

&#x20;   A virtual environment (venv) is an isolated Python environment that allows a project to have its own dependencies, independent of the global Python

&#x20;    installation

**If a package is installed globally, can a virtual environment access it?**

&#x20;  no virtual environment is completely different from global because if we want to test different softwares versions it is possible only in two different

&#x20;     environments so that venv is independent from globall

**What happens if you delete a virtual environment folder?**

&#x20;  everything packages inside it will delete and we can recreate it using reqiremets.txt (it is a file we can download while dleting venv and using same file

&#x20;  we can re create env with packages)

**Difference between pip freeze and pip list?**

&#x20;   pip list	Shows installed packages (readable format)

&#x20;    pip freeze	Shows packages in requirements.txt format

**Why is it important to activate a virtual environment before installing packages?**

&#x20;   If NOT activated → packages install globally

&#x20;   If activated → packages install inside the venv

