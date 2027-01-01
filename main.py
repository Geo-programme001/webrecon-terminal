import os
import time
import platform
import sys
import socket 
import dns.resolver
import subprocess
import requests
from datetime import datetime
from colorama import Fore, init
init(autoreset = True) #INARUDISHA THE ORIGINAL COLOR OF TERMINAL AFTER COLOR IMECHANGE ANYWHERE IN THE PROGRAM

def clear_screen():
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "cls"], check=False)
    else:
        subprocess.run(["clear"], check=False)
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
            print(Fore.WHITE + "  No records found!")
        except dns.resolver.NXDOMAIN:
            print(Fore.RED + " Domain does not exist!")
            break
        except dns.resolver.LifetimeTimeout:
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
        print(Fore.YELLOW + "[!] Status: NO RESPONSE")
        print(Fore.YELLOW + "[!] The connection attempt exceeded the timeout.")
    except OSError as error:
        print(Fore.RED + f"[!] Connection error: {error}")
    print(Fore.CYAN + "====================================")

#============================PING ===============================
def ping_host(target):
    print(Fore.CYAN + "\n==================== NETWORK CONNECTIVITY ===============")
    print(Fore.WHITE + f"Target: {target}")
    try:
        if platform.system() == "Windows":
            command = ["ping","-n","4",target]
        else:
            command = ["ping","-c","4",target]
        result = subprocess.run(
            command,
            capture_output = True,
            text = True,
            timeout = 15
        )
        print(result.stdout)
        if result.returncode == 0:
            print(Fore.GREEN + "[+] Status: HOST RESPONDED")
        else:
            print(Fore.RED + "[-] Status: NO RESPONSE")
    except subprocess.TimeoutExpired:
        print(Fore.YELLOW + "[!] Ping operation timed out.")
    except FileNotFoundError:
        print(Fore.RED + "[!] Ping utility not found.")
    except Exception as error:
        print(Fore.RED + f"[!] Error: {error}")
    print(Fore.CYAN + "===============================================")

#=============================== TRACEROUTE ==========================
def traceroute_host(target):
    print(Fore.CYAN + "\n====================== TRACEROUTE ============================")
    print(Fore.WHITE + f"Target: {target}")

    try:
        if platform.system() == "Windows":
            command = ["tracert","-h", "12", target]
        else:
            command = ["traceroute","-m", "12", target]
        result = subprocess.run(
            command,
            capture_output = True,
            text = True,
            timeout = 90
        )
        print(result.stdout)
        if result.returncode == 0:
            print(Fore.GREEN + "[+] Traceroute completed.")
        else:
            print(Fore.RED + "[-] Traceroute returned an error.")
            if result.stderr:
                print(result.stderr)
    except subprocess.TimeoutExpired:
        print(Fore.YELLOW + "[!] Traceroute operation timed out.")
    except FileNotFoundError:
        print(Fore.RED + "[!] Traceroute utility not found.")
    except Exception as error:
        print(Fore.RED + f"[!] Error: {error}")
    print(Fore.CYAN + "===================================")

def netinfo():
    print(Fore.CYAN + "\n================ NETWORK INFORMATION ====================")
    if platform.system() == "Windows":
        commands = [
            ("NETWORK INTERFACES", ["ipconfig","/all"]),
            ("ROUTING TABLE",["route","print", "-4"])
        ]
    else:
        commands = [
            ("NETWORK INTERFACES", ["ip", "addr"]),
            ("ROUTING TABLE", ["ip", "route"])
        ]
    for title, command in commands:
        print(Fore.YELLOW + f"\n ===================== {title} ==============")
        try:
            result = subprocess.run(
                command,
                capture_output = True,
                text =True,
                timeout = 15
            )
            if result.returncode == 0:
                print(Fore.WHITE + result.stdout)
            else:
                print(Fore.RED + "[!] Command execution failed.")
                print(result.stderr)
        except subprocess.TimeoutExpired:
            print(Fore.YELLOW + "[!] Operation timed out.")
        except FileNotFoundError:
            print(Fore.RED + "[!] Network utility not found.")
        except Exception as error:
            print(Fore.RED + f"[!] Error: {error}")
    print(Fore.CYAN + "\n=============================================")

def arp_discovery():
    print(Fore.CYAN + "\n====================== ARP DISCOVERY =========================")
    try:
        if platform.system() == "Windows":
            command = ['arp','-a']
        else:
            command = ["ip", "neigh"]
        result = subprocess.run(
            command,
            capture_output = True,
            text = True,
            timeout = 15
        )
        if result.returncode == 0:
            print(Fore.WHITE + result.stdout)
        else:
            print(Fore.RED + "[-] Could not retrive ARP information.")
            if result.stderr:
                print(result.stderr)
    except subprocess.TimeoutExpired:
        print(Fore.YELLOW + "[!] Operation Timed Out")
    except FileNotFoundError:
        print(Fore.RED + "[!] Required network utility not found.")
    except Exception as error:
        print(Fore.RED + f"[!] Error: {error}")
    print(Fore.CYAN + "================================================")

def analyze_security_headers(headers):
    security_headers = {
        "Strict-Transport-Security": "Enforces HTTPS",
        "Content-Security-Policy": "Controls content sources",
        "X-Content-Type-Options": "Prevents MIME sniffing",
        "X-Frame-Options": "Controls iframe embedding",
        "Referrer-Policy": "Controls referrer information"
    }
    print(Fore.CYAN + "\n====================== SECURITY HEADER ANALYSIS ================")
    present = 0
    missing = 0
    for header, description in security_headers.items():
        value = headers.get(header)
        if value:
            print(Fore.GREEN + f"[+] {header}: PRESENT")
            print(Fore.WHITE + f" Value: {value}")
            present += 1
        else:
            print(Fore.RED + f"[-] {header}: MISSING")
            print(Fore.WHITE + f" Purpose: {description}")
            missing += 1
    print(Fore.CYAN + "\n============== ANALYSIS SUMMARY ==========================")
    print(Fore.GREEN + f"Security headers present: {present}")
    print(Fore.RED + f"Security headers missing: {missing}")
    print(Fore.CYAN + "=============================================================")

def inspect_headers(url):
    if not url.startswith(("https://","http://")):
        url = "https://" + url
    print(Fore.CYAN + "\n================================= HTTP HEADER INSPECTOR =========================")
    print(Fore.WHITE + f"Target: {url}")
    try:
        response = requests.head(
            url,
            timeout = 10,
            allow_redirects = True
        )
        print(Fore.GREEN + f"\nStatus Code: {response.status_code}")
        print(Fore.YELLOW + "\n============== RESPONSE HEADERS ===========")
        for header,value in response.headers.items():
            print(Fore.WHITE + f"{header}: {value}")
        analyze_security_headers(response.headers)
    except requests.exceptions.Timeout:
        print(Fore.YELLOW + "[!] Request Timeout")
    except requests.exceptions.ConnectionError:
        print(Fore.RED + "[!] Could Not connect to the server.")
    except requests.exceptions.InvalidURL:
        print(Fore.RED + "[!] Invalid URL.")
    except requests.exceptions.RequestException as error:
        print(Fore.RED + f"[!] Request Error: {error}")
    print(Fore.CYAN + "\n==========================================")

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

def main():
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
help       - Display available commands
about      - Display terminal information
clear      - Clear the terminal screen
exit       - Close WEBRECON
history    - Shows the previous commands
whoami     - Outputs the name of the user
date       - Outputs the current date and time
sysinfo    - Shows the system information of the host device
uptime     - Shows how long WEBRECON has been up
dnslookup  - Performs DNS record lookups
portcheck  - Checks whether a TCP port is open
ping       - Checks host connectivity
traceroute - Displays the route to a target
netinfo    - Shows network interface and routing information
arp        - Displays the ARP or neighbor table
headers    - Inspects HTTP response headers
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
            for number, item in enumerate(command_history, start=1):
                print(f"{number}. {item}")

        elif command == "whoami":
            print(username)

        elif command == "date":
            print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        elif command == "uptime":
            current_time = time.time()
            uptime = current_time - start_time
            hours = int(uptime // 3600)
            minutes = int((uptime % 3600) / 60)
            seconds = int(uptime % 60)
            print(Fore.GREEN + f"WEBRECON has been running for {hours}h {minutes}m {seconds}s")

        elif command == "sysinfo":
            print(Fore.GREEN + "\n========== SYSTEM INFORMATION ==========")
            print(f"Operating System: {platform.system()}")
            print(f"OS Version: {platform.version()}")
            print(f"Computer Name: {platform.node()}")
            print(f"Working Directory: {os.getcwd()}")
            print(f"Python Version: {sys.version.split()[0]}")
            print("============================================")

        elif command == "dnslookup":
            hostname = input("Enter Domain Name: ").strip().lower()
            dns_lookup(hostname)

        elif command == "portcheck":
            target = input("Enter target hostname/IP: ").strip()
            try:
                port = int(input("Enter port number: "))
                if 1 <= port <= 65535:
                    port_check(target, port)
                else:
                    print(Fore.RED + "Invalid port number!")
            except ValueError:
                print(Fore.RED + "Port must be a number!")

        elif command == "ping":
            target = input("Enter target hostname/IP: ").strip()
            if target:
                ping_host(target)
            else:
                print(Fore.RED + "Please enter a target.")

        elif command == "traceroute":
            target = input("Enter target hostname/IP: ").strip()
            if target:
                traceroute_host(target)
            else:
                print(Fore.RED + "Please enter a target.")

        elif command == "netinfo":
            netinfo()

        elif command == "arp":
            arp_discovery()

        elif command == "headers":
            url = input("Enter Target URL: ").strip()
            if url:
                inspect_headers(url)
            else:
                print(Fore.RED + "Please enter URL!")
        else:
            print(Fore.YELLOW + "Unknown command!")


if __name__ == "__main__":
    main()



