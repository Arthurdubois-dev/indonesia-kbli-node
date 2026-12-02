import duckdb
import json
from datetime import datetime, timezone

DB_PATH = "data/kbli_vault.duckdb"

def init_vault():
    con = duckdb.connect(DB_PATH)
    con.execute("""
        CREATE TABLE IF NOT EXISTS kbli_verification_nodes (
            kbli_code VARCHAR PRIMARY KEY,
            title_id VARCHAR,
            title_en VARCHAR,
            sector_cluster VARCHAR,
            foreign_ownership_cap VARCHAR,
            min_capital_idr BIGINT,
            risk_level VARCHAR,
            kitas_eligible BOOLEAN,
            vagal_brake_notes VARCHAR,
            last_audited_utc TIMESTAMP
        );
    """)
    
    seed_nodes = [
        ("62019", "Aktivitas Pemrograman Komputer Lainnya", "Custom Software & App Development", "Tech & Digital", "100% Foreign Allowed (Positive List)", 10000000000, "Low", True, "Standard PT PMA tech code; low licensing friction on OSS-RBA.", datetime.now(timezone.utc)),
        ("70209", "Aktivitas Konsultasi Manajemen Lainnya", "Management & Business Consulting", "Advisory & Services", "100% Foreign Allowed (Positive List)", 10000000000, "Low", True, "High-flexibility B2B advisory code; avoid using for physical retail.", datetime.now(timezone.utc)),
        ("55193", "Penyediaan Akomodasi Jangka Pendek Lainnya (Vila)", "Short-Term Villa & Boutique Accommodation", "Bali Hospitality", "100% Foreign Allowed (Check Zoning)", 10000000000, "Medium-High", True, "CRITICAL: Requires Tourism/Commercial zoning (ITR/KKPR) & SLF permit.", datetime.now(timezone.utc)),
        ("47919", "Perdagangan Eceran Melalui Media untuk Berbagai Macam Barang", "E-Commerce & Online Retail Trading", "Cross-Border Trade", "100% Foreign Allowed (PMA Threshold)", 10000000000, "Low-Medium", True, "Requires PSE registration; do not mix retail & wholesale in one PT PMA.", datetime.now(timezone.utc)),
        ("74141", "Aktivitas Desain Konten Kreatif", "Creative Content & Digital Media Studio", "Media & Production", "100% Foreign Allowed (Positive List)", 10000000000, "Low", True, "Clean code for agencies, YouTube/media studios, and design houses.", datetime.now(timezone.utc))
    ]
    
    con.executemany("""
        INSERT OR REPLACE INTO kbli_verification_nodes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, seed_nodes)
    
    res = con.execute("SELECT * FROM kbli_verification_nodes")
    cols = [desc[0] for desc in res.description]
    records = [dict(zip(cols, row)) for row in res.fetchall()]
    
    with open("output/kbli_sample_snapshot.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, default=str)
    
    con.close()
    print(f"[NEXUS FORGE] Vault initialized at {DB_PATH} | Active Verification Nodes: {len(records)}")
    print("[NEXUS FORGE] Static JSON snapshot exported to output/kbli_sample_snapshot.json")

if __name__ == "__main__":
    init_vault()
