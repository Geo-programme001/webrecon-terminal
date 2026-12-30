import os
import time
import colorama
import platform
import sys
import socket 
import dns.resolver
from datetime import datetime
from colorama import Fore,Style,init
init(autoreset = True) #INARUDISHA THE ORIGINAL COLOR OF TERMINAL AFTER COLOR IMECHANGE ANYWHERE IN THE PROGRAM

def clear_screen():
    os.system("clear")
def display_banner():
    print(Fore.GREEN + """
╔══════════════════════════════════════════════╗
║                                              ║
║          WEBRECON TERMINAL v1.0              ║
║                                              ║
║       WEB RECONNAISSANCE ENVIRONMENT         ║
║                                              ║
║             [ SYSTEM ONLINE ]                ║
║                                              ║
╚══════════════════════════════════════════════╝
    """)

#======================DNS  LOOKUP ======================================
def dns_lookup(domain):
    record_types = ["A", "AAAA", "MX", "CNAME", "TXT"]
    print(Fore.CYAN + "\n========== DNS RECONNAISSANCE ==============")
    for record_type in record_types:
        print(Fore.YELLOW + f"\n [+] {record_type} RECORDS")
        try:
            answers = dns.resolver.resolve(domain, record_type)
            for answer in answers:
                print(Fore.GREEN + f"   {answer}")
        except dns.resolver.NoAnswer:
            print(Fore.WHITE + "  No records Founds!")
        except dns.resover.NXDOMAIN:
            print(Fore.RED + " Domain does not exist!")
            break
        except dns.resolve.Timeout:
            print(Fore.RED + "   DNS Query timed out!")
        except dns.resolver.NoNameservers:
            print(Fore.RED + "   NO DNS nameserver available!")
        except Exception as error:
            print(Fore.RED + f"      ERROR: {error}")
    print(Fore.CYAN + "\n===================================================")   

#==============================PORTS =============================================
def port_check(target,port):
    print(Fore.CYAN + "\n================== TCP PORT CHECK ==================")
    print(f"TARGET: {target}")
    print(f"Port: {port}")
    try:
        connection = socket.create_connection(
            (target, port),
            timeout = 3
        )
        connection.close()
        print(Fore.GREEN + "[+] Status: OPEN")
    except ConnectionRefusedError:
        print(Fore.RED + "[-] Status: CLOSED")
    except socket.timeout:
        print(Fore.YELLOW + "[!] DNS Resolution Failed.")
    except OSError as error:
        print(Fore.RED + f"[!] Connection error: {error}")
    print(Fore.CYAN + "====================================")





def startup():
    clear_screen()
    display_banner()
    startup_messages = [
        "[+] Initializing WEBRECON....",
        "[+] Loading Python modules....",
        "[+] Preparing terminal...",
        "[+] System ready!"
] 
    for message in startup_messages:
        print(Fore.GREEN + message)
        time.sleep(1)
startup()
command_history = []
username = "Geoffrey"
start_time = time.time()
while True:
    command = input("root@webrecon:~$ ").strip().lower()
    command_history.append(command)
    if command == "help":
        print(Fore.CYAN + "Showing available commands...")
        time.sleep(1)
        print("""
AVAILABLE COMMANDS
help   - Display available commands
about  - Display terminal information
clear  - Clear the terminal screen
exit   - Close WEBRECON
history - Shows the previous commands
whoami - Outputs the name of the user
date   - Outputs the currrent date and time
sysinfo - Shows the system information of the host device
uptime - Shows how long WEBRECON has been up
""")
    elif command == "exit":
        print(Fore.RED + "Shutting down WEBRECON")
        break
    elif command == "about":
        print("""
        WEBRECON TERMINAL
        Version: 1.0
        Developer: Geoffrey
        Purpose: Web reconnaissance and connectivity analysis.
        """)
    elif command == "clear":
        clear_screen()
    elif command == "history":
        print(Fore.CYAN + "COMMAND HISTORY")
        for number, item in enumerate(command_history, start = 1):
            print(f"{number}. {item}")
    elif command == "whoami":
        print(username)
    elif command == "date":
        print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    elif command == "uptime":
        current_time = time.time()
        uptime = current_time - start_time
        hours = int(uptime // 3600)
        minutes = int((uptime % 3600) /60)
        seconds = int(uptime % 60 )
        print(Fore.GREEN + f"WEBRECON has been running for {hours}h {minutes}m {seconds}s")
    elif command == "sysinfo":
        print(Fore.GREEN + "\n========== SYSTEM INFORMATION ==========")
        print(f'Operating System: {platform.system()}')
        print(f"OS Version: {platform.version()}")
        print(f"Computer Name: {platform.node}")
        print(f"Working Directory: {os.getcwd()}")
        print(f"Python Version: {sys.version.split()[0]}")
        print("============================================")
    elif command == "dnslookup":
        hostname = input("Enter Domain Name: ").strip().lower()
        dns_lookup(hostname)

    elif command == "portcheck":
        target  = input("Enter target hostname/IP: ").strip()
        try:
            port = int(input("Enter port number: "))
            if 1 <= port <= 65535:
                port_check(target, port)
            else:
                print(Fore.RED + "Inavlid port number!")
        except ValueError:
            print(Fore.RED + "Port must be a mumber!")

            
    else:
        print(Fore.YELLOW + "Unknown command!")



