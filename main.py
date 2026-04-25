import os
import fade
import concurrent.futures
import sys
from core.reporter import TikTokReporter
from core.networking import NetNode
from core.utils import log, Theme, set_title

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    set_title("TikTok Mass Reporter | Ready")
    
    logo = """
    ████████╗██╗██╗  ██╗████████╗ ██████╗ ██╗  ██╗    ███╗   ███╗ █████╗ ███████╗███████╗
    ╚══██╔══╝██║██║ ██╔╝╚══██╔══╝██╔═══██╗██║ ██╔╝    ████╗ ████║██╔══██╗██╔════╝██╔════╝
       ██║   ██║█████╔╝    ██║   ██║   ██║█████╔╝     ██╔████╔██║███████║███████╗███████╗
       ██║   ██║██╔═██╗    ██║   ██║   ██║██╔═██╗     ██║╚██╔╝██║██╔══██║╚════██║╚════██║
       ██║   ██║██║  ██╗   ██║   ╚██████╔╝██║  ██╗    ██║ ╚═╝ ██║██║  ██║███████║███████║
       ╚═╝   ╚═╝╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝    ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝

    ██████╗ ███████╗██████╗  ██████╗ ██████╗ ████████╗███████╗██████╗ 
    ██╔══██╗██╔════╝██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝██╔════╝██╔══██╗
    ██████╔╝█████╗  ██████╔╝██║   ██║██████╔╝   ██║   █████╗  ██████╔╝
    ██╔══██╗██╔══╝  ██╔═══╝ ██║   ██║██╔══██╗   ██║   ██╔══╝  ██╔══██╗
    ██║  ██║███████╗██║     ╚██████╔╝██║  ██║   ██║   ███████╗██║  ██║
    ╚═╝  ╚═╝╚══════╝╚═╝      ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
    
                          PREMIUM ACCESS | BY JOY & SERTRALLINE
    """
    print(fade.purpleblue(logo))
    
    config = NetNode.load_config()
    
    fallback_proxy_path = os.path.join('config', 'proxies.txt')
    if not config.get('proxies') and not os.path.exists(fallback_proxy_path):
        NetNode.fetch_free_proxies()

    print(f" {Theme.GRAY}{'─' * 85}{Theme.RESET}")
    
    try:
        threads = int(input(f" {Theme.INFO} {Theme.CYAN}Engine Threads{Theme.RESET}: "))
        url = input(f" {Theme.INFO} {Theme.CYAN}Target Payload URL{Theme.RESET}: ")
        
        print(f"\n {Theme.PURPLE}REPORT MODES:{Theme.RESET}")
        print(f" [1] {Theme.WHITE}Single Mode (Select one specific reason){Theme.RESET}")
        print(f" [2] {Theme.WHITE}Mass Cycle  (Rotate all 15 reasons){Theme.RESET}")
        mode = input(f"\n {Theme.INFO} {Theme.CYAN}Select Mode [1/2]{Theme.RESET}: ")

        reporter = TikTokReporter(config)
        selected_codes = []

        if mode == '1':
            print(f"\n {Theme.GRAY}Available Reasons:{Theme.RESET}")
            simple_menu = {
                1: (90013, "Violence"), 2: (90014, "Sexual Abuse"), 3: (90016, "Animal Abuse"),
                4: (90017, "Criminal Activities"), 5: (9020, "Hate Speech"), 6: (9007, "Bullying"),
                7: (90061, "Self-Harm"), 8: (90064, "Dangerous Content"), 9: (90084, "Sexual Content"),
                10: (90085, "Pornography"), 11: (90037, "Drugs"), 12: (90038, "Weapons"),
                13: (9018, "Personal Info"), 14: (90015, "Human Exploitation"), 15: (91015, "Under Age")
            }

            for num, data in simple_menu.items():
                print(f" {Theme.CYAN}[{num:2}]{Theme.RESET} {data[1]}")
            
            choice = int(input(f"\n {Theme.INFO} {Theme.CYAN}Select Reason Number (1-15){Theme.RESET}: "))
            
            if choice in simple_menu:
                selected_codes = [simple_menu[choice][0]]
            else:
                log(Theme.ERROR, "Invalid choice. Defaulting to Mass Cycle.")
                selected_codes = list(reporter.report_map.keys())
        else:
            selected_codes = list(reporter.report_map.keys())

    except ValueError:
        log(Theme.ERROR, "Invalid input. Operation cancelled.")
        return

    print(f" {Theme.GRAY}{'─' * 85}{Theme.RESET}\n")
    
    log(Theme.SUCCESS, f"{Theme.CYAN}SERT-ENGINE DEPLOYED{Theme.RESET} | {Theme.BRIGHT_GREEN}STRIKING TARGET{Theme.RESET} | {Theme.GOLD}THREADS: {threads}{Theme.RESET}")

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        try:
            while True:
                for code in selected_codes:
                    executor.submit(reporter.execute, url, code)
        except KeyboardInterrupt:
            print(f"\n\n {Theme.GOLD}[!] Shutdown ... Cleaning up resources...{Theme.RESET}")
            os._exit(0)

if __name__ == "__main__":
    main()