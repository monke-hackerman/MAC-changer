import random
import subprocess


def generate_windows_mac() -> str:
  # Keeps the locally administered bit set (2, 6, A, or E in the second hex digit)
  # and clears the multicast bit so Windows drivers don't pitch a fit.
  first_byte = (random.randint(0x00, 0x3F) << 2) | 0x02
  rest = [random.randint(0x00, 0xFF) for _ in range(5)]
  return "".join(f"{b:02X}" for b in [first_byte, *rest])

with open("theReader.txt", "r", encoding="utf8") as file:
   for line_number, line in enumerate(file, start=1):
        if line_number == 5:
            adapter_name = line.strip()
            break
        
mac_address = generate_windows_mac()  # Windows typically expects MAC addresses without colons/hyphens
script_path = r"theChanger.ps1"

command = [
    "powershell.exe",
    "-ExecutionPolicy", "Bypass",
    "-File", script_path,
    "-AdapterName", adapter_name,
    "-MacAddress", mac_address
]

result = subprocess.run(command, capture_output=True, text=True)

if result.returncode == 0:
    print("Successfully updated MAC address.")
else:
    print("Error:", result.stderr)
