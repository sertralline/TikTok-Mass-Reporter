import os
import random
import json
import requests
from core.utils import log, Theme

class NetNode:
    @staticmethod
    def load_config():
        """Loads configuration from config/config.json"""
        config_path = os.path.join('config', 'config.json')
        if not os.path.exists('config'):
            os.makedirs('config')
        
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                try:
                    return json.load(f)
                except:
                    return {"proxies": []}
        return {"proxies": []}

    @staticmethod
    def fetch_free_proxies():
        """Scrape free proxies and save them to config/proxies.txt"""
        log(Theme.INFO, "No proxies found. Scraping fresh list to config/proxies.txt...")
        api = 'https://api.proxyscrape.com/v3/free-proxy-list/get?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all'
        
        proxy_file_path = os.path.join('config', 'proxies.txt')
        
        try:
            r = requests.get(api, timeout=10)
            if r.status_code == 200:
                with open(proxy_file_path, 'w') as f:
                    f.write(r.text)
                log(Theme.SUCCESS, "Free proxies saved to config/proxies.txt")
                return True
        except Exception as e:
            log(Theme.ERROR, f"Proxy Scraper Error: {str(e)[:50]}")
            return False

    @staticmethod
    def get_proxy(config):
        """Priority: 1. config/config.json | 2. config/proxies.txt"""
        if config.get('proxies') and len(config['proxies']) > 0:
            p = random.choice(config['proxies'])
            return {"http": f"http://{p}", "https": f"http://{p}"}
        
        fallback_path = os.path.join('config', 'proxies.txt')
        if os.path.exists(fallback_path):
            with open(fallback_path, 'r') as f:
                lines = [line.strip() for line in f if line.strip()]
                if lines:
                    p = random.choice(lines)
                    return {"http": f"http://{p}", "https": f"http://{p}"}
        return None