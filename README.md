# 🔓 Python Port Scanner

> A custom-built TCP port scanner written in Python — developed to understand how port scanning tools work under the hood, and validated against real-world results from Nmap.

---

## 🛠️ Built With

- Python 3
- `socket` module

---

## ⚙️ Usage

```bash
python port-scanner.py <target_ip>
```

**Example:**
```bash
python port-scanner.py 192.168.50.10
```

---

## 💡 How It Works

The scanner iterates through a port range of **1–1000**, attempting a TCP connection to each port on the target host using Python's `socket` module.

| Connection Result | Port State |
|---|---|
| `0` | Open |
| Non-zero | Closed |

A return value of `0` from `connect_ex()` indicates the connection succeeded, meaning the port is open and listening. Any other value means the connection failed, meaning the port is closed or filtered.

---

## 🧪 Testing & Validation

This scanner was tested against a VulnHub CTF machine from my [Home Lab](#) environment to validate accuracy.

| Port | Service | Detected by Scanner | Detected by Nmap |
|------|---------|---------------------|-------------------|
| 22 | SSH | ✅ Open | ✅ Open |
| 80 | HTTP | ✅ Open | ✅ Open |

Results matched Nmap's output, confirming the scanner correctly identifies open ports on a live target.

---

## 🚧 Roadmap

- [ ] Add multithreading for faster scan speed
- [ ] Add service/banner detection
- [ ] Add custom port range input via CLI arguments

---

## ⚠️ Disclaimer

This tool is intended for **authorized penetration testing and educational use only**. Do not use against systems you do not have permission to test.

---

## 👤 Author

**Abin Watson**  
Penetration Tester | eJPT Certified  
Date: June 2026
