import subprocess

profiles = subprocess.check_output("netsh wlan show profiles", shell=True).decode()
names = [line.split(":")[1].strip()
    for line in profiles.splitlines() if "All User Profile" in line]

for i, name in enumerate(names):
    print(f"{i}. {name}")

ch = int(input("\nChoose wifi number:  "))
wifi = names[ch - 1]

result = subprocess.check_output(f'netsh wlan show profile "{wifi}" key=clear', shell=True).decode()

password = None
for line in result.splitlines():
    if "Key Content" in line:
        password = line.split(":", 1)[1].strip()
        break

if password:
    print(f"\nPassword: {password}")
else:
    print("\nNo password found (open network, or key not stored).")