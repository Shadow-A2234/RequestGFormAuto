import requests
import random
import time
import sys


FORM_ID = "1FAIpQLSfDehXGSPnqAAS8rMhMdWeli_CmHkLhhFPLeOpPZuXVtvMYEA" 
URL = f"https://docs.google.com/forms/d/e/{FORM_ID}/formResponse"

data_users = [
    {"nim": "24302011", "nama": "LAILATUL MUBAROKAH", "jk": "Perempuan"},
    {"nim": "24302012", "nama": "MUHAMMAD AMIN", "jk": "Laki-laki"},
    {"nim": "24302004", "nama": "SANDRIANA ARIANI", "jk": "Perempuan"},
    {"nim": "24302013", "nama": "AIDUL AKBARI", "jk": "Laki-laki"},
    {"nim": "24302014", "nama": "ALVINA", "jk": "Perempuan"},
    {"nim": "24302008", "nama": "RAUDHATUL HASANAH", "jk": "Perempuan"},
    {"nim": "24302015", "nama": "M. AMIN BADALI", "jk": "Laki-laki"},
    {"nim": "24302016", "nama": "FATIMAH", "jk": "Perempuan"},
    {"nim": "24302017", "nama": "HALIMATUS SA'DIAH", "jk": "Perempuan"},
    {"nim": "24302006", "nama": "NAIMAH", "jk": "Perempuan"},
    {"nim": "24302018", "nama": "NURUL WAFA", "jk": "Perempuan"},
    {"nim": "24302019", "nama": "SITI NOR HAFIFAH", "jk": "Perempuan"},
    {"nim": "24302020", "nama": "RABIATUL MUNAWARAH", "jk": "Perempuan"},
    {"nim": "24302021", "nama": "SITI AISYAH", "jk": "Perempuan"},
    {"nim": "24302024", "nama": "SYIFA NUR ARDIANIE", "jk": "Perempuan"},
    {"nim": "24302025", "nama": "RAUDAH", "jk": "Perempuan"},
    {"nim": "24302026", "nama": "MUHAMMAD ARIF", "jk": "Laki-laki"},
    {"nim": "24302027", "nama": "MUHAMMAD HAIKAL", "jk": "Laki-laki"},
    {"nim": "24302028", "nama": "ARSYIFA", "jk": "Perempuan"},
    {"nim": "24302029", "nama": "NOOR HIDAYAH", "jk": "Perempuan"},
    {"nim": "24302030", "nama": "KHARUNNISA", "jk": "Perempuan"},
    {"nim": "24302031", "nama": "MUHAMAD HIDAYAT", "jk": "Laki-laki"},
    {"nim": "24302032", "nama": "FARRAS DWIE CAHYANI", "jk": "Perempuan"},
    {"nim": "24302043", "nama": "IQBAL RUPAWAN", "jk": "Laki-laki"},
    {"nim": "24302040", "nama": "MUHAMMAD BASIRUN ARAFI", "jk": "Laki-laki"},
]

GREEN = '\033[92m'
RED = '\033[91m'
CYAN = '\033[96m'
ENDC = '\033[0m'
BOLD = '\033[1m'

def slow_print(text, speed=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def inject_data(user):
    
    payload = {
        "entry.1316670457": user['nama'],
        "entry.ID_NIM": user['nim'],
        "entry.ID_GENDER": user['jk'],
        "entry.ID_Q1": random.randint(4, 5),
    }
    
    try:
        response = requests.post(URL, data=payload)
        if response.status_code == 200:
            print(f"{GREEN}[SUCCESS]{ENDC} Injected: {user['nama']}")
        else:
            print(f"{RED}[FAILED]{ENDC} Status: {response.status_code}")
    except:
        print(f"{RED}[ERROR]{ENDC} Connection Error")

print(RED + BOLD + "INITIALIZING EXPLOIT..." + ENDC)
time.sleep(1)

for u in data_users:
    sys.stdout.write(f"{CYAN}[*] Target: {u['nama']}\r")
    sys.stdout.flush()
    time.sleep(random.uniform(0.5, 1.0))
    inject_data(u)

print(GREEN + BOLD + "\n[DONE] SEMUA DATA BERHASIL DIINJEKSI." + ENDC)