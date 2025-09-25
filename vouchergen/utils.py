import platform
import subprocess
import re

def get_mac_address():
    try:
        import getmac
        return getmac.get_mac_address()
    except ImportError:
        if platform.system().lower() == "windows":
            output = subprocess.check_output("getmac", shell=True, encoding="utf-8")
            macs = re.findall(r"([0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}", output)
            return macs[0] if macs else None
        else:
            output = subprocess.check_output("ifconfig", shell=True, encoding="utf-8")
            macs = re.findall(r"([0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}", output)
            return macs[0] if macs else None
    return None