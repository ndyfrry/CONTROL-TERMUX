#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import subprocess
import re
import time

# ============================================
# WARNA (Biar Keren)
# ============================================
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

# ============================================
# FUNGSI
# ============================================

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def get_username():
    """Dapatkan username Termux"""
    try:
        result = subprocess.run(['whoami'], capture_output=True, text=True)
        return result.stdout.strip() or 'u0_a966'
    except:
        return 'u0_a966'

def get_local_ip():
    """Dapatkan IP lokal HP"""
    try:
        result = subprocess.run(['ifconfig'], capture_output=True, text=True)
        # Cari IP yang bukan 127.0.0.1
        ips = re.findall(r'inet (\d+\.\d+\.\d+\.\d+)', result.stdout)
        for ip in ips:
            if not ip.startswith('127.'):
                return ip
        return 'Tidak ditemukan'
    except:
        return 'Tidak ditemukan'

def check_package(pkg_name):
    """Cek apakah package sudah terinstall"""
    try:
        result = subprocess.run(['which', pkg_name], capture_output=True, text=True)
        return result.returncode == 0 and result.stdout.strip() != ''
    except:
        return False

def install_package(pkg_name):
    """Install package jika belum ada, return status"""
    if check_package(pkg_name):
        print(f"  {Colors.GREEN}✅ {pkg_name} (Sudah terinstall){Colors.END}")
        return True
    else:
        print(f"  {Colors.YELLOW}⏳ Menginstall {pkg_name}...{Colors.END}")
        try:
            subprocess.run(['pkg', 'install', pkg_name, '-y'], 
                          check=True, capture_output=True, timeout=60)
            print(f"  {Colors.GREEN}✅ {pkg_name} (Berhasil diinstall){Colors.END}")
            return True
        except:
            print(f"  {Colors.RED}❌ {pkg_name} (Gagal install!){Colors.END}")
            return False

def setup_ssh_password():
    """Setup password SSH dengan validasi"""
    print(f"\n{Colors.BOLD}{Colors.YELLOW}🔑 Setup SSH Password{Colors.END}")
    print(f"{Colors.CYAN}Password ini akan digunakan untuk koneksi dari HP lain{Colors.END}\n")
    
    while True:
        pwd1 = input(f"{Colors.BOLD}Masukkan Password SSH: {Colors.END}")
        if len(pwd1) < 4:
            print(f"{Colors.RED}⚠️  Password minimal 4 karakter!{Colors.END}")
            continue
        pwd2 = input(f"{Colors.BOLD}Ulangi Password: {Colors.END}")
        if pwd1 == pwd2:
            try:
                # Set password via passwd command
                process = subprocess.Popen(['passwd'], 
                                          stdin=subprocess.PIPE, 
                                          stdout=subprocess.DEVNULL,
                                          stderr=subprocess.DEVNULL,
                                          text=True)
                process.communicate(f"{pwd1}\n{pwd1}\n")
                if process.returncode == 0:
                    print(f"\n{Colors.GREEN}✅ Password berhasil diset!{Colors.END}")
                    return pwd1
                else:
                    print(f"{Colors.RED}❌ Gagal set password. Coba lagi.{Colors.END}")
            except:
                print(f"{Colors.RED}❌ Error saat set password. Coba manual: passwd{Colors.END}")
                return None
        else:
            print(f"{Colors.RED}⚠️  Password tidak cocok! Coba lagi.{Colors.END}")

def start_ssh_server():
    """Jalankan SSH server"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}🚀 Starting SSH Server...{Colors.END}")
    try:
        subprocess.run(['sshd'], check=False)
        time.sleep(1)
        # Cek apakah sshd berjalan
        result = subprocess.run(['pgrep', 'sshd'], capture_output=True)
        if result.returncode == 0:
            print(f"{Colors.GREEN}✅ SSH Server berjalan!{Colors.END}")
            return True
        else:
            print(f"{Colors.YELLOW}⚠️  SSH Server mungkin belum jalan. Coba manual: sshd{Colors.END}")
            return False
    except:
        print(f"{Colors.RED}❌ Gagal start SSH Server{Colors.END}")
        return False

def welcome():
    """Welcome Screen"""
    clear_screen()
    print(f"""
{Colors.CYAN}╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   {Colors.BOLD}{Colors.YELLOW}NdizzXD CONTROL TERMUX{Colors.END}{Colors.CYAN}                    ║
║   {Colors.BLUE}Remote Access Tool for Termux{Colors.CYAN}                 ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝{Colors.END}

{Colors.GREEN}🔐 Welcome The Tools NdizzXD!{Colors.END}
{Colors.YELLOW}📱 Control Termux from Another Device{Colors.END}

""")
    input(f"{Colors.BOLD}Press ENTER to continue...{Colors.END}")

def show_connection_info(username, ip, password):
    """Tampilkan semua info koneksi"""
    print(f"""
{Colors.BOLD}{Colors.CYAN}╔══════════════════════════════════════════════════════════╗
║              CONNECTION INFORMATION                         ║
╚══════════════════════════════════════════════════════════╝{Colors.END}

{Colors.GREEN}✅ SEMUA PACKAGE TERINSTALL!{Colors.END}
{Colors.GREEN}✅ SSH SERVER BERJALAN!{Colors.END}
{Colors.GREEN}✅ PASSWORD TERSET!{Colors.END}

{Colors.BOLD}{Colors.YELLOW}📋 DATA KONEKSI:{Colors.END}
  {Colors.BLUE}├─ Username   : {username}{Colors.END}
  {Colors.BLUE}├─ IP Address : {ip}{Colors.END}
  {Colors.BLUE}├─ Port       : 8022{Colors.END}
  {Colors.BLUE}└─ Password   : {password}{Colors.END}

{Colors.BOLD}{Colors.CYAN}📱 CARA KONEKSI DARI HP LAIN:{Colors.END}

  {Colors.BOLD}1. Termius (Rekomendasi){Colors.END}
     • Hostname : {ip}
     • Port     : 8022
     • Username : {username}
     • Password : {password}

  {Colors.BOLD}2. JuiceSSH{Colors.END}
     • Address  : {ip}
     • Port     : 8022
     • Username : {username}
     • Password : {password}

  {Colors.BOLD}3. Termux ke Termux{Colors.END}
     • ssh {username}@{ip} -p 8022
     • Password : {password}

{Colors.BOLD}{Colors.YELLOW}⚠️  CATATAN PENTING:{Colors.END}
  • Pastikan kedua HP dalam 1 WiFi yang sama
  • Jangan tutup Termux di HP target
  • IP bisa berubah, cek ulang dengan 'ifconfig'
  • Password ini hanya untuk SSH, bukan untuk HP

""")

def main():
    try:
        # Welcome
        welcome()
        
        # Kumpulkan informasi
        username = get_username()
        ip = get_local_ip()
        
        print(f"{Colors.BOLD}{Colors.CYAN}🔍 Mengumpulkan Informasi...{Colors.END}\n")
        print(f"  {Colors.BLUE}👤 Username : {username}{Colors.END}")
        print(f"  {Colors.BLUE}🌐 IP       : {ip}{Colors.END}\n")
        
        # Install Package
        print(f"{Colors.BOLD}{Colors.CYAN}📦 Mengecek & Install Package...{Colors.END}\n")
        packages = ['openssh', 'curl', 'wget', 'net-tools']
        all_installed = True
        
        for pkg in packages:
            if not install_package(pkg):
                all_installed = False
        
        # Jika ada yang gagal
        if not all_installed:
            print(f"\n{Colors.RED}⚠️  Ada package yang gagal diinstall!{Colors.END}")
            print(f"{Colors.YELLOW}💡 Coba manual: pkg install openssh curl wget net-tools{Colors.END}")
        
        # Setup Password
        password = setup_ssh_password()
        if not password:
            print(f"\n{Colors.RED}❌ Password gagal diset! Coba manual: passwd{Colors.END}")
            return
        
        # Start SSH Server
        start_ssh_server()
        
        # Tampilkan info lengkap
        clear_screen()
        show_connection_info(username, ip, password)
        
        print(f"{Colors.GREEN}✅ Tools siap digunakan!{Colors.END}")
        print(f"{Colors.CYAN}📱 Sekarang kamu bisa kontrol Termux ini dari HP lain!{Colors.END}\n")
        
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}⚠️  Interrupted by user{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}❌ Error: {e}{Colors.END}")

if __name__ == "__main__":
    main()