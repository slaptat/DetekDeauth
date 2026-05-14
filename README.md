## Deteck Deauth

Just some quick shit to sniff for deauth packets using scapy I wrote while I was learning scapy and thought I was being attacked (I wasnt). 



### Usage 

Adjust script for your interface name.

```
sudo airmon-ng check kill
sudo airmon-ng start <interface>
sudo ip link set <interface> up
iwconfig <interface> # confirm up
sudo python3 detekDeauth.py
```

It sucks and will probably work half correctly like most things i write and theres probably better ways or tools for deauthentication detection, i dont care. Enjoy. Bye.

