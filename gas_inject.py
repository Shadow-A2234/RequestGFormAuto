import requests
import random
import time
import sys

FORM_ID = "1FAIpQLSfDehXGSPnqAAS8rMhMdWeli_CmHkLhhFPLeOpPZuXVtvMYEA"
URL = f"https://docs.google.com/forms/d/e/{FORM_ID}/formResponse"

GREEN = '\033[92m'
RED = '\033[91m'
CYAN = '\033[96m'
YELLOW = '\033[93m'
BOLD = '\033[1m'
ENDC = '\033[0m'

data_users = [
    {"nim": "24302011", "nama": "LAILATUL MUBAROKAH", "jk": "Perempuan"},
    {"nim": "24302012", "nama": "MUHAMMAD AMIN", "jk": "Laki Laki"},
    {"nim": "24302004", "nama": "SANDRIANA ARIANI", "jk": "Perempuan"},
    {"nim": "24302013", "nama": "AIDUL AKBARI", "jk": "Laki Laki"},
    {"nim": "24302014", "nama": "ALVINA", "jk": "Perempuan"},
    {"nim": "24302008", "nama": "RAUDHATUL HASANAH", "jk": "Perempuan"},
    {"nim": "24302015", "nama": "M. AMIN BADALI", "jk": "Laki Laki"},
    {"nim": "24302016", "nama": "FATIMAH", "jk": "Perempuan"},
    {"nim": "24302017", "nama": "HALIMATUS SA'DIAH", "jk": "Perempuan"},
    {"nim": "24302006", "nama": "NAIMAH", "jk": "Perempuan"},
    {"nim": "24302018", "nama": "NURUL WAFA", "jk": "Perempuan"},
    {"nim": "24302019", "nama": "SITI NOR HAFIFAH", "jk": "Perempuan"},
    {"nim": "24302020", "nama": "RABIATUL MUNAWARAH", "jk": "Perempuan"},
    {"nim": "24302021", "nama": "SITI AISYAH", "jk": "Perempuan"},
    {"nim": "24302024", "nama": "SYIFA NUR ARDIANIE", "jk": "Perempuan"},
    {"nim": "24302025", "nama": "RAUDAH", "jk": "Perempuan"},
    {"nim": "24302026", "nama": "MUHAMMAD ARIF", "jk": "Laki Laki"},
    {"nim": "24302027", "nama": "MUHAMMAD HAIKAL", "jk": "Laki Laki"},
    {"nim": "24302028", "nama": "ARSYIFA", "jk": "Perempuan"},
    {"nim": "24302029", "nama": "NOOR HIDAYAH", "jk": "Perempuan"},
    {"nim": "24302030", "nama": "KHARUNNISA", "jk": "Perempuan"},
    {"nim": "24302031", "nama": "MUHAMAD HIDAYAT", "jk": "Laki Laki"},
    {"nim": "24302032", "nama": "FARRAS DWIE CAHYANI", "jk": "Perempuan"},
    {"nim": "24302043", "nama": "IQBAL RUPAWAN", "jk": "Laki Laki"},
    {"nim": "24302040", "nama": "MUHAMMAD BASIRUN ARAFI", "jk": "Laki Laki"},
]

def show_banner():
    print(f"{GREEN}{BOLD}")
    print(" ██████╗  █████╗ ███████╗    ██╗███╗   ██╗      ██╗███████╗ ██████╗████████╗")
    print("██╔════╝ ██╔══██╗██╔════╝    ██║████╗  ██║      ██║██╔════╝██╔════╝╚══██╔══╝")
    print("██║  ███╗███████║███████╗    ██║██╔██╗ ██║      ██║█████╗  ██║        ██║   ")
    print("██║   ██║██╔══██║╚════██║    ██║██║╚██╗██║ ██   ██║██╔══╝  ██║        ██║   ")
    print("╚██████╔╝██║  ██║███████║    ██║██║ ╚████║ ╚█████╔╝███████╗╚██████╗   ██║   ")
    print(f" ╚═════╝ ╚═╝  ╚═╝╚══════╝    ╚═╝╚═╝  ╚═══╝  ╚════╝ ╚══════╝ ╚═════╝   ╚═╝   {ENDC}")
    print(f"{RED}{BOLD}                    >> SHADOW BROKEN CODE <<                    {ENDC}")
    print(f"{CYAN}------------------------------------------------------------------------{ENDC}\n")

def inject_data(user, count):
    payload = {
        "entry.1952210390": user['nama'],
        "entry.174195691": user['nim'],
        "entry.2086400530": user['jk'],
        "entry.28852697": str(random.randint(4, 5)),
        "entry.399041988": str(random.randint(1, 2)),
        "entry.735272047": str(random.randint(4, 5)),
        "entry.863988974": str(random.randint(1, 2)),
        "entry.990863973": str(random.randint(4, 5)),
        "entry.1273748330": str(random.randint(1, 2)),
        "entry.1406261331": str(random.randint(4, 5)),
        "entry.1501848182": str(random.randint(1, 2)),
        "entry.1678812233": str(random.randint(4, 5)),
        "entry.1701810629": str(random.randint(1, 2)),
        "draftResponse": '[]',
        "pageHistory": "0,1"
    }
    try:
        response = requests.post(URL, data=payload)
        if response.status_code == 200:
            print(f"{GREEN}[{count}/25] SUCCESS :: NODE_INJECTED -> {user['nama']}{ENDC}")
            return True
        else:
            print(f"{RED}[FAIL] STATUS ERROR: {response.status_code}{ENDC}")
            return False
    except:
        print(f"{RED}[FATAL] CONNECTION_REJECTED{ENDC}")
        return False

show_banner()
print(f"{YELLOW}[*] Initializing Shadow Protocol...{ENDC}")
time.sleep(1.2)
print(f"{YELLOW}[*] Bypassing Google Encryption...{ENDC}")
time.sleep(1)
print(f"{GREEN}[+] Root Access Granted. Deploying Code...{ENDC}\n")

for i, u in enumerate(data_users, 1):
    sys.stdout.write(f"{CYAN}[~] Breaking entry for {u['nama']}...{ENDC}\r")
    sys.stdout.flush()
    time.sleep(random.uniform(0.3, 0.7))
    inject_data(u, i)

print(f"\n{RED}{BOLD}[!] SYSTEM COMPROMISED. DATA LEAKED TO SPREADSHEET.{ENDC}")