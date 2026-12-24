import subprocess


vscode_uri = "vscode://vscode.simpleBrowser.show?url=https://www.youtube.com"
subprocess.run(["open", vscode_uri], check=True)