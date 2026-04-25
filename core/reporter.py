import tls_client
import re
import urllib.parse
from threading import Lock
from core.utils import log, Theme, set_title
from core.networking import NetNode

class TikTokReporter:
    def __init__(self, config):
        self.config = config
        self.success = 0
        self.failed = 0
        self.lock = Lock()
        
        # Map numerical TikTok reason codes to descriptive English labels
        self.report_map = {
            90013: "Violence", 90014: "Sexual Abuse", 90016: "Animal Abuse",
            90017: "Criminal Activities", 9020: "Hate Speech", 9007: "Bullying",
            90061: "Self-Harm", 90064: "Dangerous Content", 90084: "Sexual Content",
            90085: "Pornography", 90037: "Drugs", 90038: "Weapons",
            9018: "Personal Info", 90015: "Human Exploitation", 91015: "Under Age"
        }

    def execute(self, target_url, report_code):
        """
        Executes a mass report request with dynamic username detection and proxy support.
        """
        # Initialize a hardened TLS session to mimic a real browser environment
        session = tls_client.Session(client_identifier="chrome112", random_tls_extension_order=True)
        
        # Rotate proxy using the NetNode priority logic
        proxy = NetNode.get_proxy(self.config)
        if proxy:
            session.proxies = proxy

        try:
            # --- Dynamic Username Extraction ---
            # Try finding 'nickname=' parameter first
            user_match = re.search(r'nickname=([^&]+)', target_url)
            
            # Fallback: Extract username from the URL path if '@' is present
            if not user_match:
                user_match = re.search(r'@([a-zA-Z0-9._]+)', target_url)
                
            if user_match:
                # Decode URL characters (e.g., %20 to space)
                username = urllib.parse.unquote(user_match.group(1))
            else:
                username = "Unknown_Target"
            
            # Prepare the final payload URL by injecting the current report code
            final_url = re.sub(r'reason=\d+', f'reason={report_code}', target_url)
            report_text = self.report_map.get(report_code, "Unknown")
            
            # Fire the report request
            response = session.get(final_url, timeout_seconds=15)
            
            with self.lock:
                # Check for TikTok's success confirmation string or a 200 OK status
                if "Thanks for your feedback" in response.text or response.status_code == 200:
                    self.success += 1
                    # Log success with Neon Green and Cyan accents
                    log(Theme.SUCCESS, f"Sent | Type: {Theme.CYAN}{report_text:<18}{Theme.RESET} | Target: {Theme.PURPLE}{username}{Theme.RESET}")
                else:
                    self.failed += 1
                    # Log failure with proxy info for debugging
                    p_info = list(proxy.values())[0][:20] if proxy else "Direct"
                    log(Theme.ERROR, f"Rejected | Status: {response.status_code} | Proxy: {p_info}")
                
                # Update the console/terminal title with live statistics
                set_title(f"TikTok Mass Reporter | Success: {self.success} | Failed: {self.failed}")
                
        except Exception:
            # Silent exception handling to maintain thread performance
            with self.lock:
                self.failed += 1