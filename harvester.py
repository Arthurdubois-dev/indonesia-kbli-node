import duckdb, json, csv
from datetime import datetime, timezone

con = duckdb.connect("data/kbli_vault.duckdb")
con.execute("DROP TABLE IF EXISTS kbli_verification_nodes;")
con.execute("""CREATE TABLE kbli_verification_nodes (
    kbli_code VARCHAR PRIMARY KEY, sector VARCHAR, title_id VARCHAR,
    title_en VARCHAR, title_fr VARCHAR, foreign_cap VARCHAR,
    min_capital_idr BIGINT, risk_level VARCHAR, kitas_eligible BOOLEAN,
    audit_note_en VARCHAR, audit_note_fr VARCHAR, is_public_sample BOOLEAN, audited_utc TIMESTAMP);""")

now = datetime.now(timezone.utc)
nodes = [
    ("62019","Tech & Digital","Aktivitas Pemrograman Komputer Lainnya","Custom Software & App Development","Développement de logiciels sur mesure","100% Foreign Allowed",10000000000,"Low",True,"Standard PT PMA tech code; low OSS-RBA friction.","Code PT PMA technologique standard ; faible friction sur OSS-RBA.",True,now),
    ("70209","Advisory & Services","Aktivitas Konsultasi Manajemen Lainnya","Management & Business Consulting","Conseil en gestion et stratégie d'entreprise","100% Foreign Allowed",10000000000,"Low",True,"High-flexibility B2B advisory code; excludes retail.","Code de conseil B2B très flexible ; exclut la vente au détail.",True,now),
    ("55193","Bali Hospitality","Penyediaan Akomodasi Jangka Pendek Lainnya (Vila)","Short-Term Villa & Boutique Accommodation","Hébergement touristique de courte durée et villas","100% Foreign Allowed (Zoning Check)",10000000000,"Medium-High",True,"CRITICAL: Requires Tourism/Commercial zoning (ITR/KKPR) & SLF.","CRITIQUE : Exige un zonage touristique/commercial (ITR/KKPR) et certificat SLF.",True,now),
    ("47919","Cross-Border Trade","Perdagangan Eceran Melalui Media","E-Commerce & Online Retail Trading","Commerce électronique et vente au détail en ligne","100% Foreign Allowed (PMA Rules)",10000000000,"Low-Medium",True,"Requires PSE registration; do not mix retail & wholesale.","Exige l'enregistrement PSE ; ne pas cumuler détail et gros.",True,now),
    ("74141","Media & Production","Aktivitas Desain Konten Kreatif","Creative Content & Digital Media Studio","Studio de création de contenu et médias numériques","100% Foreign Allowed",10000000000,"Low",True,"Clean code for agencies and digital production studios.","Classification adaptée aux agences et studios numériques.",True,now),
    ("56101","F&B & Beach Clubs","Restoran dan Penyediaan Makanan Keliling","Full-Service Restaurant & Culinary Venue","Restauration traditionnelle et établissement culinaire","100% Foreign Allowed",10000000000,"Medium",True,"Requires hygiene certificate (SLHS) and NPPBKC for alcohol.","Exige le certificat d'hygiène (SLHS) et licence NPPBKC pour l'alcool.",False,now),
    ("68111","Real Estate","Real Estat yang Dimiliki Sendiri atau Disewa","Real Estate Development & Leasing","Promotion immobilière et location de biens","100% Foreign Allowed",10000000000,"Medium-High",True,"Must hold HGB title under PT PMA; audit land zone first.","Détention sous titre HGB via PT PMA ; vérifier le zonage avant apport.",False,now),
    ("46900","Import / Export","Perdagangan Besar Berbagai Macam Barang","General Wholesale & Import-Export Trading","Commerce de gros général et négoce import-export","100% Foreign Allowed",10000000000,"Medium",True,"Requires API-U license; direct B2C retail prohibited.","Exige la licence API-U ; vente directe aux particuliers interdite.",False,now),
    ("73100","Marketing & Agency","Periklanan","Advertising & Digital Marketing Agency","Agence de publicité et communication numérique","100% Foreign Allowed",10000000000,"Low",True,"Low-risk service code for international marketing agencies.","Code de prestation à faible risque pour agences internationales.",False,now),
    ("85499","Education & Retreats","Pendidikan Lainnya Swasta","Specialized Training, Workshops & Retreats","Formation spécialisée, ateliers et séminaires","100% Foreign Allowed",10000000000,"Medium",True,"Non-formal training allowed; avoid regulated degree titles.","Formation non formelle autorisée ; éviter les titres diplômants.",False,now)
]
con.executemany("INSERT INTO kbli_verification_nodes VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", nodes)
cols = [d[0] for d in con.execute("SELECT * FROM kbli_verification_nodes LIMIT 1").description]
sample = [dict(zip(cols, r)) for r in con.execute("SELECT * FROM kbli_verification_nodes WHERE is_public_sample=TRUE").fetchall()]
full = [dict(zip(cols, r)) for r in con.execute("SELECT * FROM kbli_verification_nodes").fetchall()]
json.dump(sample, open("output/kbli_sample_snapshot.json","w",encoding="utf-8"), indent=2, default=str, ensure_ascii=False)
json.dump(full, open("output/PT_PMA_KBLI_Full_Audit_Vault_2026_EN_FR.json","w",encoding="utf-8"), indent=2, default=str, ensure_ascii=False)
with open("output/PT_PMA_KBLI_Full_Audit_Vault_2026_EN_FR.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(full)
con.close()
print("[NEXUS FORGE v2] Built", len(full), "bilingual nodes successfully!")
