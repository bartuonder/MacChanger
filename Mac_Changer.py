import subprocess

print("Mac Changer")

subprocess.call(["ifconfig", "eth0", "down"])
subprocess.call(["ifconfig", "eth0", "hw", "ether", "00:11:22:22:33:33"])
subprocess.call(["ifconfig", "eth0", "up"])
