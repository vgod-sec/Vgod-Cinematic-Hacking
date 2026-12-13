import sys                                            import time
import shutil                                         import random                                                                                               G = "\033[92m"                                        N = "\033[38;5;46m"                                   D = "\033[38;5;22m"                                   W = "\033[97m"                                        C = "\033[96m"                                        R = "\033[0m"                                                                                               DURATION = 20                                         FPS = 10                                              FRAMES = DURATION * FPS                                                                                     files = [                                                 "Family_Photos.jpg",                                  "Personal_Documents.pdf",                             "Financial_Report.xlsx",                              "Database_Backup.sql",                                "Private_Archive.zip",                                "Project_Source.py",                                  "Business_Records.docx",
"System_Backup.tar",                                  "User_Data.db",
"Important_Files.txt",                                "Camera_Images.png",
"Confidential_Data.csv"
]

def bar(value, width=24):
filled = int(width * value / 100)
return "█" * filled + "░" * (width - filled)

def render(frame):
elapsed = frame / FPS
overall = min(100, int(elapsed / DURATION * 100))

active = min(  
    len(files) - 1,  
    int(elapsed / DURATION * len(files))  
)  

file_progress = int(  
    ((elapsed / DURATION * len(files)) - active) * 100  
)  

output = []  

output.append(G + "╔" + "═" * 66 + "╗")  
output.append("║" + " " * 19 + "VGOD FILE SECURITY" + " " * 29 + "║")  
output.append("╠" + "═" * 66 + "╣")  
output.append(G + "  SYSTEM STATUS : ACTIVE")  
output.append("  FILE PROCESSOR: RUNNING")  
output.append("  ENCRYPTION    : AES-256")  
output.append("╠" + "═" * 66 + "╣")  

output.append(W + "  FILE NAME                  STATUS       PROGRESS" + R)  
output.append(G + "  " + "─" * 62)  

for i, filename in enumerate(files):  
    if i < active:  
        status = G + "ENCRYPTED"  
        progress = 100  
    elif i == active:  
        status = N + "ENCRYPTING"  
        progress = file_progress  
    else:  
        status = D + "WAITING"  
        progress = 0  

    display_name = filename[:24]  

    output.append(  
        f"  {W}{display_name:<25} "  
        f"{status:<19}{G}"  
        f"[{bar(progress, 10)}] {progress:3d}%{R}"  
    )  

output.append(G + "╠" + "═" * 66 + "╣")  
output.append(W + "  ENCRYPTION PROCESS" + R)  
output.append(G + f"  [{bar(overall, 42)}] {overall:3d}%")  
output.append(G + "  " + "═" * 66)  
output.append(C + f"  ELAPSED: {elapsed:04.1f}s / 20.0s")  
output.append(G + "  VGOD | CYBERSECURITY")  
output.append(G + "╚" + "═" * 66 + "╝")  

return "\n".join(output)

def main():
sys.stdout.write("\033[?25l")
sys.stdout.write("\033[2J")
sys.stdout.flush()

try:  
    for frame in range(FRAMES + 1):  
        screen = render(frame)  

        # Cursor-home redraw: no repeated screen clearing  
        sys.stdout.write("\033[H")  
        sys.stdout.write(screen)  
        sys.stdout.write("\033[J")  
        sys.stdout.flush()  

        time.sleep(1 / FPS)  

    sys.stdout.write("\033[H")  
    sys.stdout.write(G + render(FRAMES) + R)  
    sys.stdout.write("\n\n")  
    sys.stdout.write(  
        G + "  ALL FILES ENCRYPTED SUCCESSFULLY\n" + R  
    )  
    sys.stdout.flush()  

except KeyboardInterrupt:  
    sys.stdout.write(G + "\n  PROCESS STOPPED BY USER\n" + R)  

finally:  
    sys.stdout.write("\033[?25h")  
    sys.stdout.flush()

if name == "main":
main()
