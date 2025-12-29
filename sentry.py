#!/usr/bin/env python3
import socket
import hashlib
import sys
import os
import urllib.request
from datetime import datetime

# --- UI COLORS ---
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

# --- TOOL MODULES ---

def port_scanner():
    print(f"\n{Colors.CYAN}[*] SENTRY Port Scanner{Colors.RESET}")
    target = input("Enter Target IP or Hostname: ")
    try:
        ip = socket.gethostbyname(target)
        print(f"Targeting IP: {ip}")
        # Top 10 most common ports for quick scanning
        common_ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 8080]
        
        print(f"{Colors.YELLOW}Scanning for common services...{Colors.RESET}")
        for port in common_ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.7)
            result = sock.connect_ex((ip, port))
            if result == 0:
                print(f"{Colors.GREEN}[+] Port {port}: OPEN{Colors.RESET}")
            sock.close()
    except Exception as e:
        print(f"{Colors.RED}[!] Error: {e}{Colors.RESET}")

def hash_utility():
    print(f"\n{Colors.CYAN}[*] SENTRY Hash Utility{Colors.RESET}")
    text = input("Enter string to hash: ")
    md5_hash = hashlib.md5(text.encode()).hexdigest()
    sha256_hash = hashlib.sha256(text.encode()).hexdigest()
    
    print(f"\nString: {Colors.WHITE}{text}{Colors.RESET}")
    print(f"{Colors.YELLOW}MD5:    {Colors.RESET}{md5_hash}")
    print(f"{Colors.YELLOW}SHA256: {Colors.RESET}{sha256_hash}")

def web_auditor():
    print(f"\n{Colors.CYAN}[*] SENTRY Web Security Audit{Colors.RESET}")
    url = input("Enter URL (include http:// or https://): ")
    try:
        response = urllib.request.urlopen(url)
        headers = response.info()
        
        checks = {
            "Content-Security-Policy": "XSS Protection",
            "Strict-Transport-Security": "HTTPS Enforcement",
            "X-Frame-Options": "Clickjacking Protection",
            "X-Content-Type-Options": "MIME Sniffing Prevention"
        }
        
        print(f"\n--- Header Audit for {url} ---")
        for header, detail in checks.items():
            if header in headers:
                print(f"{Colors.GREEN}[Found] {header}{Colors.RESET}")
            else:
                print(f"{Colors.RED}[Missing] {header} ({detail}){Colors.RESET}")
    except Exception as e:
        print(f"{Colors.RED}[!] Connection Failed: {e}{Colors.RESET}")

# --- MAIN ENGINE ---

def show_banner():
    os.system('cls' if os.name == 'nt' else 'clear')
    banner = f"""{Colors.BOLD}{Colors.RED}
  ███████╗███████╗███╗   ██╗████████╗██████╗ ██╗   ██╗
  ██╔════╝██╔════╝████╗  ██║╚══██╔══╝██╔══██╗╚██╗ ██╔╝
  ███████╗█████╗  ██╔██╗ ██║   ██║   ██████╔╝ ╚████╔╝ 
  ╚════██║██╔══╝  ██║╚██╗██║   ██║   ██╔══██╗  ╚██╔╝  
  ███████║███████╗██║ ╚████║   ██║   ██║  ██║   ██║   
  ╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝   ╚═╝   
    {Colors.WHITE}v1.0 | CLI Cybersecurity Toolkit | @harshithvarma01{Colors.RESET}
    """
    print(banner)

def main():
    while True:
        show_banner()
        print(f"{Colors.BOLD}AVAILABLE TOOLS:{Colors.RESET}")
        print(f"[{Colors.CYAN}1{Colors.RESET}] Network Port Scan")
        print(f"[{Colors.CYAN}2{Colors.RESET}] Cryptographic Hashing")
        print(f"[{Colors.CYAN}3{Colors.RESET}] Web Security Audit")
        print(f"[{Colors.CYAN}4{Colors.RESET}] Exit Sentry")
        print("-" * 50)
        
        choice = input(f"{Colors.BOLD}Select an option: {Colors.RESET}")
        
        if choice == '1':
            port_scanner()
        elif choice == '2':
            hash_utility()
        elif choice == '3':
            web_auditor()
        elif choice == '4':
            print(f"{Colors.YELLOW}Sentry standing down...{Colors.RESET}")
            break
        else:
            print(f"{Colors.RED}Invalid command.{Colors.RESET}")
        
        input(f"\n{Colors.WHITE}Press Enter to return to SENTRY...{Colors.RESET}")

if __name__ == "__main__":
    main()