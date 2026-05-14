from scapy.all import *

def deteck(pkt):
    if pkt.haslayer(Dot11Deauth):
        src = pkt[Dot11].addr2
        dst = pkt[Dot11].addr1
        reason = pkt[Dot11Deauth].reason
        print(f"[!] They deauthin us | SRC: {src} | DST: {dst} | Reason: {reason}")


print("Gunna sniff for deauth packets now, k?\n")

print("sniffin..")
sniff(iface="wlan0mon", prn=deteck, store=0)