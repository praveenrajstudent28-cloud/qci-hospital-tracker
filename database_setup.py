import sqlite3

def setup_database():
    conn=sqlite3.connect("hospitals.db")

    cursor =conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS hospitals")

    cursor.execute("""
    CREATE TABLE hospitals(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    city TEXT,
    city_tier TEXT,
    beds INTEGER,
    level TEXT,
    stage TEXT,
    days_instage INTEGER,
    sla_limit INTEGER,
    total_days INTEGER,
    is_blocked INTEGER,
    blocker_owner TEXT,
    blocker_reason TEXT
    )
    """)


    sample_hospitals =[
        ("Sahyadri Clinic", "Satara", "Tier 3", 32,"Entry-Level SHCO (HOPE)", "1. Application", 16, 10, 16, 1, "Hospital", "Missing 3-month quality logs"),
        ("Kaveri Hospital", "Trichy", "Tier 2", 140, "Full HCO (6th Ed)", "1. Application", 5, 10, 5, 0, "None", "Fee and documents complete"),
        ("Arogya District", "Muzaffarpur", "Tier 3", 110, "Entry-Level HCO (HOPE)", "2. License Check", 28, 15, 35, 1, "Hospital", "Fire Safety NOC expired"),
        ("Navjeevan Ortho", "Udaipur", "Tier 2", 45, "Full SHCO", "2. License Check", 21, 15, 27, 1, "Hospital", "AERB X-Ray license pending"),
        ("Assam Mission", "Dibrugarh", "Tier 3", 75, "Entry-Level HCO (HOPE)", "2. License Check", 19, 15, 24, 1, "NABH", "NABH desktop review backlog"),
        ("Deccan Heart", "Hyderabad", "Tier 1", 220, "Full HCO (6th Ed)", "2. License Check", 9, 15, 14, 0, "None", "All licenses verified valid"),
        ("Apex Medical", "Noida", "Tier 1", 310, "Full HCO (6th Ed)", "3. Pre-Assessment", 38, 30, 57, 1, "NABH", "No cardiac assessor available"),
        ("Malabar Care", "Kozhikode", "Tier 2", 48, "Full SHCO", "3. Pre-Assessment", 18, 30, 39, 0, "None", "Pre-assessment passed"),
        ("Vindhya Clinic", "Rewa", "Tier 3", 38, "Entry-Level SHCO (HOPE)", "4. Final Assessment", 35, 30, 53, 1, "NABH", "HOPE assessor visit delayed"),
        ("Sabarmati Med", "Ahmedabad", "Tier 1", 260, "Full HCO (6th Ed)", "4. Final Assessment", 20, 30, 76, 0, "None", "On-site audit in progress"),
        ("Doaba Hospital", "Jalandhar", "Tier 2", 165, "Full HCO (6th Ed)", "5. NC Gap Closure", 84, 90, 179, 1, "Hospital", "4 Core OT safety NCs open"),
        ("Ranchi Seva", "Ranchi", "Tier 2", 85, "Entry-Level HCO (HOPE)", "5. NC Gap Closure", 78, 90, 124, 1, "Hospital", "2 Core fire and BLS NCs open"),
        ("Bengaluru Spine", "Bengaluru", "Tier 1", 180, "Full HCO (6th Ed)", "5. NC Gap Closure", 50, 90, 145, 1, "NABH", "Awaiting assessor NC sign-off"),
        ("Sundarban Home", "Barasat", "Tier 3", 42, "Entry-Level SHCO (HOPE)", "6. Committee Review", 11, 21, 76, 0, "None", "Queued for Friday approval"),
        ("Pune Specialty", "Pune", "Tier 1", 350, "Full HCO (6th Ed)", "7. Accredited", 0, 0, 148, 0, "None", "Granted 4-year accreditation"),
        ("Narmada Clinic", "Hoshangabad", "Tier 3", 35, "Entry-Level SHCO (HOPE)", "7. Accredited", 0, 0, 64, 0, "None", "Granted 2-year HOPE cert"),
        ("Shivalik Gen", "Meerut", "Tier 2", 95, "Full HCO (6th Ed)", "8. Rejected", 0, 0, 196, 1, "Hospital", "Lapsed past 90d with Core NCs")
    ]

    cursor.executemany("""
    INSERT INTO hospitals(name,city,city_tier,beds,level,stage,days_instage,sla_limit,total_days,is_blocked,blocker_owner,blocker_reason)
    VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
    """,sample_hospitals)

    conn.commit()
    conn.close()
    print("Table created successfully with 17 hospitals!")

if __name__ =="__main__":
    setup_database()