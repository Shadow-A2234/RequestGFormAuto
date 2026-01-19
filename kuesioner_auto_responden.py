import requests
import random
import time
import sys

FORM_ID = "1FAIpQLSfDehXGSPnqAAS8rMhMdWeli_CmHkLhhFPLeOpPZuXVtvMYEA"
URL = f"https://docs.google.com/forms/d/e/{FORM_ID}/formResponse"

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
    {"nim": "24302021", "Positif": "SITI AISYAH", "jk": "Perempuan"},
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

GREEN, RED, CYAN, ENDC, BOLD = '\033[92m', '\033[91m', '\033[96m', '\033[0m', '\033[1m'

def inject_data(user):
    payload = {
        "entry.1316670457": user['nama'],    
        "entry.868753216": user['nim'],      
        "entry.1627995475": user['jk'],
        
        "entry.724417313": random.randint(4, 5),    # P1
        "entry.2142161732": random.randint(1, 2),   # P2
        "entry.1939028690": random.randint(4, 5),   # P3
        "entry.1668031282": random.randint(1, 2),   # P4
        "entry.1078715761": random.randint(4, 5),   # P5
        "entry.205248657": random.randint(1, 2),    # P6
        "entry.692393859": random.randint(4, 5),    # P7
        "entry.445845879": random.randint(1, 2),    # P8
        "entry.1455040762": random.randint(4, 5),   # P9
        "entry.489962767": random.randint(1, 2),    # P10
    }
    
    try:
        response = requests.post(URL, data=payload)
        if response.status_code == 200:
            print(f"{GREEN}[SUCCESS]{ENDC} Data Injected: {user['nama']}")
        else:
            print(f"{RED}[FAILED]{ENDC} Status: {response.status_code}")
    except:
        print(f"{RED}[ERROR]{ENDC} Connection lost. Check your internet.")

print(BOLD + RED + "UXD FLIP AUTOMATION SYSTEM v5.0" + ENDC)
print(CYAN + "Injecting 25 identities into Google Form database..." + ENDC)
time.sleep(1)

for u in data_users:
    sys.stdout.write(f"{CYAN}[*] Sending payload for: {u['nama']}\r")
    sys.stdout.flush()
    time.sleep(random.uniform(0.5, 1.0))
    inject_data(u)

print(GREEN + BOLD + "\n[DONE] SEMUA DATA BERHASIL DIKIRIM KE GOOGLE FORM." + ENDC)