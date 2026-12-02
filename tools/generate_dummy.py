"""Generate the shared dummy dataset for every demo.

Run from the repo root:  python3 tools/generate_dummy.py
Output: data/dummy/*.json  (deterministic: same seed -> same files)

Everything is fictional. NIKs use real province/regency codes so the
NIK -> region demo works, but every serial number starts with 9 and the
people do not exist.
"""
import json
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 20261202
TODAY = date(2026, 12, 1)
OUT = Path(__file__).resolve().parent.parent / "data" / "dummy"
rnd = random.Random(SEED)

N_PARTICIPANTS = 420
N_COMPANIES = 32
N_TEACHERS = 16
MONTHS_BILLED = 6

# --- Regions (real Kemendagri codes, regency/city level) ---------------------
REGIONS = {
    "12": ("North Sumatra", {"1271": "Kota Medan", "1207": "Kab. Deli Serdang"}),
    "18": ("Lampung", {"1871": "Kota Bandar Lampung", "1802": "Kab. Lampung Tengah"}),
    "31": ("DKI Jakarta", {"3171": "Kota Jakarta Pusat", "3174": "Kota Jakarta Selatan", "3175": "Kota Jakarta Timur"}),
    "32": ("West Java", {"3201": "Kab. Bogor", "3204": "Kab. Bandung", "3273": "Kota Bandung", "3275": "Kota Bekasi", "3276": "Kota Depok", "3216": "Kab. Bekasi"}),
    "33": ("Central Java", {"3374": "Kota Semarang", "3372": "Kota Surakarta", "3302": "Kab. Banyumas", "3318": "Kab. Pati"}),
    "34": ("DI Yogyakarta", {"3471": "Kota Yogyakarta", "3404": "Kab. Sleman"}),
    "35": ("East Java", {"3578": "Kota Surabaya", "3573": "Kota Malang", "3515": "Kab. Sidoarjo", "3509": "Kab. Jember"}),
    "36": ("Banten", {"3671": "Kota Tangerang", "3603": "Kab. Tangerang", "3674": "Kota Tangerang Selatan"}),
    "52": ("West Nusa Tenggara", {"5271": "Kota Mataram", "5203": "Kab. Lombok Timur"}),
    "64": ("East Kalimantan", {"6471": "Kota Balikpapan", "6472": "Kota Samarinda", "6401": "Kab. Paser"}),
    "73": ("South Sulawesi", {"7371": "Kota Makassar", "7306": "Kab. Gowa"}),
}
PROVINCE_WEIGHT = {"32": 26, "33": 17, "35": 16, "36": 9, "31": 6, "34": 5, "12": 5, "18": 4, "52": 4, "73": 4, "64": 4}

MALE = ["Agus", "Andi", "Arif", "Bagus", "Bayu", "Dimas", "Dani", "Eko", "Fajar", "Fikri", "Gilang", "Hendra", "Ilham", "Irfan", "Joko", "Krisna", "Lutfi", "Rizky", "Muhammad", "Nanda", "Rafi", "Rendi", "Reza", "Sandi", "Satria", "Taufik", "Wahyu", "Yoga", "Yusuf", "Zaki", "Aldi", "Ahmad", "Dwi", "Hafiz", "Ikhsan", "Rangga"]
FEMALE = ["Ayu", "Citra", "Dewi", "Dinda", "Eka", "Fitri", "Indah", "Intan", "Lestari", "Maya", "Nabila", "Nisa", "Nur", "Putri", "Rani", "Ratna", "Rina", "Salsa", "Sari", "Siti", "Tari", "Wulan", "Yuni", "Zahra", "Anisa", "Aulia", "Della", "Fadhila", "Kirana", "Mega"]
LAST = ["Pratama", "Saputra", "Wijaya", "Hidayat", "Nugroho", "Kurniawan", "Setiawan", "Santoso", "Ramadhan", "Firmansyah", "Lestari", "Rahmawati", "Wulandari", "Permata", "Anggraini", "Maulana", "Hakim", "Syahputra", "Utami", "Purnomo", "Hartono", "Siregar", "Nasution", "Lubis", "Harahap", "Situmorang", "Daeng", "Mahendra", "Prasetyo", "Susanto", "Fauzi", "Gunawan", "Halim", "Iskandar", "Kusuma", "Sembiring"]

# --- Institution, camps, unions, companies ----------------------------------
INSTITUTION = {
    "name": "Nusa Sakura Training Center",
    "short": "Nusa Sakura",
    "type": "Japanese language & job training institute (LPK)",
    "city": "Kota Depok, West Java",
    "founded": 2019,
    "email": "admin@nusasakura.example",
    "whatsapp": "+62 800-0000-0000",
    "note": "Fictional institution for portfolio demos.",
}

CAMPS = [
    {"id": "CMP-A", "name": "Camp Akasia", "city": "Kota Depok", "capacity": 120, "beds": 120},
    {"id": "CMP-B", "name": "Camp Bambu", "city": "Kab. Bogor", "capacity": 90, "beds": 88},
    {"id": "CMP-C", "name": "Camp Cemara", "city": "Kab. Bandung", "capacity": 80, "beds": 80},
    {"id": "CMP-D", "name": "Camp Damar", "city": "Kota Semarang", "capacity": 60, "beds": 56},
]

UNIONS = [
    {"id": "UN-01", "name": "Hikari Cooperative Union", "prefecture": "Aichi"},
    {"id": "UN-02", "name": "Midori Business Cooperative", "prefecture": "Osaka"},
    {"id": "UN-03", "name": "Asahi Work Partners Union", "prefecture": "Saitama"},
    {"id": "UN-04", "name": "Kaze Industry Cooperative", "prefecture": "Shizuoka"},
    {"id": "UN-05", "name": "Sora Employment Union", "prefecture": "Hiroshima"},
    {"id": "UN-06", "name": "Umi Fisheries Cooperative", "prefecture": "Miyagi"},
]

FIELDS = [
    ("Nursing care", 26), ("Food manufacturing", 22), ("Construction", 14), ("Agriculture", 12),
    ("Food service", 10), ("Manufacturing", 9), ("Building cleaning", 4), ("Fisheries", 3),
]
CO_PREFIX = ["Aoi", "Fuji-na", "Haruka", "Kibou", "Komorebi", "Nagisa", "Sakuragi", "Shirokane", "Tsubasa", "Yamabuki", "Hoshizora", "Kawasemi", "Minato-ya", "Nanohana", "Takumi", "Wakaba"]
CO_SUFFIX = {
    "Nursing care": ["Care Home", "Kaigo Service", "Elderly Care"],
    "Food manufacturing": ["Foods", "Bento Works", "Seika"],
    "Construction": ["Kensetsu", "Builders", "Kogyo"],
    "Agriculture": ["Farm", "Nouen", "Agri"],
    "Food service": ["Dining", "Shokudo Group"],
    "Manufacturing": ["Seisakusho", "Precision"],
    "Building cleaning": ["Clean Service"],
    "Fisheries": ["Suisan"],
}
PREFECTURES = ["Aichi", "Osaka", "Saitama", "Shizuoka", "Hiroshima", "Miyagi", "Gifu", "Ibaraki", "Gunma", "Chiba", "Hyogo", "Fukuoka", "Okayama", "Nagano"]

SOURCES = [
    # (utm_source, utm_medium, label, weight)
    ("instagram", "organic", "Institute's social media", 18),
    ("tiktok", "organic", "Institute's social media", 10),
    ("referral", "word_of_mouth", "Friend or family", 22),
    ("alumni", "referral", "Alumni referral", 6),
    ("facebook", "paid", "Ads", 9),
    ("instagram", "paid", "Ads", 5),
    ("google", "organic", "Search", 10),
    ("website", "direct", "Website", 7),
    ("youtube", "organic", "Institute's social media", 5),
    ("school", "partner", "School partner", 5),
    ("event", "offline", "Job fair / event", 3),
]
CAMPAIGNS = {"paid": ["jan-intake", "ramadan-batch", "mid-year", "q4-boost"], "partner": ["smk-visit"], "offline": ["jobfair-2026"]}

STAGES = ["registered", "screening", "batched", "interview", "documents", "training", "pre_departure", "departed"]
WITHDRAW_REASONS = ["Family did not allow", "Failed physical requirement", "Health check result", "Took another job", "Could not be contacted", "Financial reasons", "Failed interview twice", "Moved abroad with another agency"]
DOCS = ["KTP", "Family card (KK)", "Diploma", "Birth certificate", "Health check", "Passport", "Parent consent letter", "Photo 4x6"]


def pick(weighted):
    items, weights = zip(*weighted)
    return rnd.choices(items, weights=weights, k=1)[0]


def rand_date(start, end):
    return start + timedelta(days=rnd.randint(0, (end - start).days))


def phone(i):
    return "+62 800-%04d-%04d" % (1000 + i // 10000, i % 10000)


def make_nik(prov, regency, birth, female, serial):
    day = birth.day + (40 if female else 0)
    kec = "%02d" % rnd.randint(1, 20)
    return "%s%s%02d%02d%02d%04d" % (regency, kec, day, birth.month, birth.year % 100, 9000 + serial % 1000)


def companies():
    out, used = [], set()
    for i in range(N_COMPANIES):
        field = pick(FIELDS)
        while True:
            name = "%s %s Co., Ltd." % (rnd.choice(CO_PREFIX), rnd.choice(CO_SUFFIX[field]))
            if name not in used:
                used.add(name)
                break
        union = rnd.choice(UNIONS)
        out.append({
            "id": "CO-%03d" % (i + 1),
            "name": name,
            "field": field,
            "prefecture": rnd.choice(PREFECTURES),
            "union_id": union["id"],
            "quota_2026": rnd.choice([2, 3, 4, 5, 6, 8, 10]),
        })
    return out


def teachers():
    subjects = ["Japanese language", "Japanese language", "Japanese language", "Physical training", "Work culture", "Japanese language"]
    out = []
    for i in range(N_TEACHERS):
        female = rnd.random() < 0.55
        out.append({
            "id": "TCH-%02d" % (i + 1),
            "name": "%s %s" % (rnd.choice(FEMALE if female else MALE), rnd.choice(LAST)),
            "gender": "F" if female else "M",
            "subject": rnd.choice(subjects),
            "camp_id": CAMPS[i % len(CAMPS)]["id"],
            "joined": rand_date(date(2021, 1, 1), date(2026, 3, 1)).isoformat(),
        })
    return out


def classes(teacher_list):
    kinds = [("online", "Online class"), ("boarding", "Boarding class"), ("pre_departure", "Pre-departure class")]
    lang = [t for t in teacher_list if t["subject"] == "Japanese language"]
    out, n = [], 0
    for month in range(1, 13, 2):
        for kind, label in kinds:
            n += 1
            start = date(2026, month, rnd.randint(1, 10))
            weeks = {"online": 12, "boarding": 16, "pre_departure": 8}[kind]
            end = start + timedelta(weeks=weeks)
            teacher = lang[(n - 1) % len(lang)]
            out.append({
                "id": "CLS-%02d" % n,
                "name": "%s %s-%02d" % (label, start.strftime("%b"), n),
                "type": kind,
                "level": {"online": "A1", "boarding": "A1-A2", "pre_departure": "A2"}[kind],
                "camp_id": None if kind == "online" else teacher["camp_id"],
                "teacher_id": teacher["id"],
                "start": start.isoformat(),
                "end": end.isoformat(),
                "status": "finished" if end < TODAY else ("running" if start <= TODAY else "upcoming"),
            })
    return out


def participants(class_list, company_list):
    prov_weighted = list(PROVINCE_WEIGHT.items())
    src_weighted = [((s, m, l), w) for s, m, l, w in SOURCES]
    out = []
    for i in range(N_PARTICIPANTS):
        female = rnd.random() < 0.42
        prov = pick(prov_weighted)
        regency = rnd.choice(list(REGIONS[prov][1].keys()))
        birth = rand_date(date(1996, 1, 1), date(2007, 6, 30))
        registered = rand_date(date(2026, 1, 3), TODAY - timedelta(days=1))
        src, med, label = pick(src_weighted)
        campaign = rnd.choice(CAMPAIGNS[med]) if med in CAMPAIGNS else None

        age_days = (TODAY - registered).days
        max_stage = min(len(STAGES) - 1, age_days // 28)
        stage_idx = rnd.randint(0, max_stage) if max_stage else 0
        if max_stage >= 6 and rnd.random() < 0.55:
            stage_idx = rnd.randint(5, max_stage)

        withdrawn = None
        if stage_idx >= 1 and rnd.random() < 0.17:
            at = STAGES[rnd.randint(1, min(stage_idx, 6))]
            withdrawn = {"at_stage": at, "reason": rnd.choice(WITHDRAW_REASONS), "date": rand_date(registered, TODAY).isoformat()}

        stage = STAGES[stage_idx]
        fitting = [c for c in class_list if c["start"] >= registered.isoformat()] or class_list[-3:]
        cls = rnd.choice(fitting) if stage_idx >= 5 else None
        company = rnd.choice(company_list) if stage_idx >= 4 and rnd.random() < 0.85 else None

        docs = {}
        for d in DOCS:
            if stage_idx < 4:
                docs[d] = "missing" if rnd.random() < 0.6 else "submitted"
            else:
                docs[d] = rnd.choices(["approved", "submitted", "rejected", "missing"], weights=[78, 10, 5, 7])[0]
        if stage_idx >= 6:
            docs = {d: "approved" for d in DOCS}

        last_update = rand_date(registered, TODAY)
        if rnd.random() < 0.18:
            last_update = max(registered, TODAY - timedelta(days=rnd.randint(31, 90)))

        first = rnd.choice(FEMALE if female else MALE)
        last = rnd.choice(LAST)
        out.append({
            "id": "P-%04d" % (i + 1),
            "name": "%s %s" % (first, last),
            "gender": "F" if female else "M",
            "birth_date": birth.isoformat(),
            "nik": make_nik(prov, regency, birth, female, i),
            "province_code": prov,
            "province": REGIONS[prov][0],
            "regency_code": regency,
            "regency": REGIONS[prov][1][regency],
            "phone": phone(i),
            "email": "%s.%s%d@mail.example" % (first.lower(), last.lower(), i + 1),
            "height_cm": rnd.randint(150, 182) if not female else rnd.randint(145, 170),
            "weight_kg": rnd.randint(42, 85),
            "education": rnd.choices(["SMA/SMK", "D3", "S1"], weights=[78, 9, 13])[0],
            "source": {"utm_source": src, "utm_medium": med, "utm_campaign": campaign, "label": label},
            "registered_at": registered.isoformat(),
            "stage": "withdrawn" if withdrawn else stage,
            "stage_reached": stage,
            "withdrawn": withdrawn,
            "class_id": cls["id"] if cls else None,
            "camp_id": (cls["camp_id"] if cls and cls["camp_id"] else (rnd.choice(CAMPS)["id"] if stage_idx >= 5 else None)),
            "company_id": company["id"] if company else None,
            "documents": docs,
            "last_updated": last_update.isoformat(),
        })
    return out


def invoices(people):
    """Monthly tuition (SPP) for anyone in training or pre-departure."""
    out, n = [], 0
    billed = [p for p in people if p["stage_reached"] in ("training", "pre_departure", "departed") and p["class_id"]]
    first_month = date(TODAY.year, TODAY.month, 1)
    months = []
    m = first_month
    for _ in range(MONTHS_BILLED):
        months.append(m)
        m = (m - timedelta(days=1)).replace(day=1)
    months.reverse()
    for p in billed:
        for month in months:
            if month.isoformat() < p["registered_at"][:7] + "-01":
                continue
            n += 1
            due = month.replace(day=10)
            amount = rnd.choice([750000, 850000, 1000000])
            if due >= TODAY:
                status = "unpaid"
            else:
                status = rnd.choices(["paid", "paid_late", "overdue"], weights=[78, 14, 8])[0]
            out.append({
                "id": "INV-%05d" % n,
                "participant_id": p["id"],
                "period": month.strftime("%Y-%m"),
                "amount": amount,
                "due_date": due.isoformat(),
                "status": status,
                "paid_at": (due + timedelta(days=rnd.randint(-5, 2) if status == "paid" else rnd.randint(3, 20))).isoformat() if status.startswith("paid") else None,
                "reminders": [(due - timedelta(days=d)).isoformat() for d in (7, 3, 1) if due - timedelta(days=d) <= TODAY],
            })
    return out


def regions_lookup():
    return {
        "note": "Real province and regency codes (Kemendagri), used to decode dummy NIKs.",
        "provinces": {code: name for code, (name, _) in REGIONS.items()},
        "regencies": {rc: {"name": rn, "province_code": pc} for pc, (_, regs) in REGIONS.items() for rc, rn in regs.items()},
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    co = companies()
    tc = teachers()
    cl = classes(tc)
    pp = participants(cl, co)
    inv = invoices(pp)
    files = {
        "institution": INSTITUTION,
        "regions": regions_lookup(),
        "camps": CAMPS,
        "unions": UNIONS,
        "companies": co,
        "teachers": tc,
        "classes": cl,
        "participants": pp,
        "invoices": inv,
        "meta": {
            "generated_for": "fadlitaka portfolio demos",
            "seed": SEED,
            "as_of": TODAY.isoformat(),
            "counts": {"participants": len(pp), "classes": len(cl), "teachers": len(tc), "camps": len(CAMPS), "companies": len(co), "unions": len(UNIONS), "invoices": len(inv)},
            "stages": STAGES + ["withdrawn"],
            "documents": DOCS,
            "disclaimer": "All people, companies and IDs are fictional.",
        },
    }
    for name, value in files.items():
        (OUT / (name + ".json")).write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(json.dumps(files["meta"]["counts"]))


if __name__ == "__main__":
    main()
