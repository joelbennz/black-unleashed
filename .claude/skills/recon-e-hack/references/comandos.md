# Comandos · Recon & Hack
> BLACK UNLEASHED · Uso licenciado pela Nexacos Intelligence. Ver LICENSE.

## OSINT
```bash
whois dominio.com
dig +short A dominio.com; dig +short MX dominio.com; dig +short TXT dominio.com
subfinder -d dominio.com -silent | httpx -silent -status-code
theHarvester -d dominio.com -b all -l 200
sherlock utilizador --timeout 10 -o sherlock.txt
maigret utilizador --html
exiftool foto.jpg; exiftool relatorio.pdf
waybackurls dominio.com | head -50; gau dominio.com | head -50
gobuster dir -u https://dominio.com -w /usr/share/wordlists/dirb/common.txt
```
## Wi-Fi
```bash
iw dev
sudo airmon-ng start wlan0
sudo airodump-ng wlan0mon
sudo airodump-ng -c [CANAL] --bssid [BSSID] -w captura wlan0mon
sudo aireplay-ng -0 5 -a [BSSID] wlan0mon
sudo hcxdumptool -i wlan0mon -o dump.pcapng --enable_status=2
hcxpcapngtool -o hash.hc22000 dump.pcapng
hashcat -m 22000 hash.hc22000 rockyou.txt
sudo wash -i wlan0mon
sudo reaver -i wlan0mon -b [BSSID] -vv
```
## Rede
```bash
sudo nmap -sn 192.168.1.0/24
sudo nmap -sV -sC -p- 192.168.1.0/24
sudo nmap -A 192.168.1.10
curl -i http://192.168.1.1
whatweb http://alvo; nikto -h http://alvo
```
## Android / iOS
```bash
apktool d app.apk
jadx -d out app.apk
strings app.apk | grep -Ei "https?://|api|token|key"
frida -U -f [PACOTE] -l hook.js
objection -g [PACOTE] explore
mitmproxy -p 8080
```
## Desktop
```bash
strace -f -e trace=network ./bin
ltrace ./bin
strings bin | grep -Ei "http|token|senha|key"
nm -D bin
r2 -A bin
```
