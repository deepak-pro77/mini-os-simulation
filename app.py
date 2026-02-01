# ------------------ imports ----------------------------
import json
import os

# ------------------- mini-os------------------------------


class MiniOS:

    DISK = "disk.json"

    def __init__(self):
        self.disk = self.load_disk()

    def load_disk(self):
        if not os.path.exists(self.DISK):
            return {"files": {}}

        with open(self.DISK, "r") as f:
            return json.load(f)

    def save_disk(self):
        with open(self.DISK, "w") as f:
            json.dump(self.disk, f, indent=4)

    # ------------- commands ----------------------
    def help(self):
        print("""
Available Commands:
help                 Show commands
ls                   List files
create <filename>    Create file
write <filename>     Write content
read <filename>      Read file
delete <filename>    Delete file
exit                 Shutdown OS
""")

    def ls(self):
        files = self.disk["files"]
        if not files:
            print("Files Not Found")
            return

        print("\n📄 Files:")
        for file in files:
            print(" -", file)

    def create(self, filename):
        if filename in self.disk["files"]:
            print("File Already Exists")
            return

        self.disk["files"][filename] = ""
        self.save_disk()
        print("✅ File Created")

    def write(self, filename):
        if filename not in self.disk["files"]:
            print("❌ File Not Exists")
            return

        content = input("content: ")
        self.disk["files"][filename] = content
        self.save_disk()
        print("💾 File Saved")

    def read(self, filename):
        if filename not in self.disk["files"]:
            print('File Not Exists')
            return

        print("\n📃 File Content:")
        print(self.disk["files"][filename])

    def delete(self, filename):
        if filename not in self.disk["files"]:
            print("File Not Exists")
            return

        del self.disk["files"][filename]
        self.save_disk()
        print('✅ File Deleted')

# ---------------- boot loader -----------------------


osys = MiniOS()

print("\n🖥️  MINI OS v1.0")
print("Type 'help' to see commands\n")

while True:

    command = input("mini-so> ").strip().split()

    if not command:
        continue

    cmd = command[0]

    if cmd == "help":
        osys.help()
    elif cmd == "ls":
        osys.ls()
    elif cmd == "create" and len(command) == 2:
        osys.create(command[1])
    elif cmd == "write" and len(command) == 2:
        osys.write(command[1])
    elif cmd == "read" and len(command) == 2:
        osys.read(command[1])
    elif cmd == "delete" and len(command) == 2:
        osys.delete(command[1])
    elif cmd == "exit":
        print("🔌 Shutting down Mini OS...")
        break
    else:
        print("❌ Unknown command")
