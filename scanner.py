import nmap
import socket


class SystemScanner:
    def __init__(self):
        # Initialize the Nmap PortScanner
        #self.nm = nmap.PortScanner()
        nmap_path = [r"C:\Program Files (x86)\Nmap\nmap.exe"]
        self.nm = nmap.PortScanner(nmap_search_path=nmap_path)

    def get_local_ip(self):
        """Finds the local IP address of the machine."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"

    def scan_ports(self, ip_address=None):
        """
        Scans ports 1-1024 (Standard ports) for speed.
        Arguments: '-sV' detects service versions.
        """
        target = ip_address if ip_address else "127.0.0.1"

        print(f"Scanning target: {target}...")

        # Perform the scan
        # arguments='-p 21-443' can be used to limit range further for testing
        self.nm.scan(target, '1-1024', arguments='-sV')

        scan_results = []

        try:
            # Loop through protocols (usually 'tcp')
            for proto in self.nm[target].all_protocols():
                ports = self.nm[target][proto].keys()
                for port in ports:
                    service = self.nm[target][proto][port]
                    scan_results.append({
                        "port": port,
                        "state": service['state'],
                        "service": service['name'],
                        "version": service['version']  # e.g., 'Apache 2.4.41'
                    })
        except KeyError:
            # Happens if no ports are open or host is down
            return {"status": "No open ports found or host unreachable."}

        return {
            "target": target,
            "scan_summary": scan_results
        }