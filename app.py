import sqlite3
from flask import Flask, jsonify

# creating the Flask backend server
app = Flask(__name__, static_folder="static")


# Helper function to open our SQLite database
def get_db():
    conn=sqlite3.connect("hospitals.db")
    conn.row_factory = sqlite3.Row
    return conn

# API Route no. 1: Fetch all 17 hospitals from SQLite as JSON
@app.route("/api/hospitals", methods=["GET"])
def get_hospitals():
    conn=get_db()
    rows=conn.execute("SELECT * FROM hospitals").fetchall()
    conn.close()

    hospitals_list = [dict(row) for row in rows]
    return jsonify(hospitals_list)

@app.route("/")
def home():
    return app.send_static_file("index.html")

@app.route("/api/kpis", methods=["GET"])
def get_kpis():
    conn=get_db()
    rows=conn.execute("SELECT * FROM hospitals").fetchall()
    rows= [dict(r) for r in rows]
    conn.close()

    active=[h for h in rows if not h["stage"].startswith(("7.", "8."))]

    blocked_total = sum(1 for h in active if h["is_blocked"] ==1)
    nabh_blocked =sum(1 for h in active if h["blocker_owner"] == "NABH")
    sla_breached = sum(1 for h in active if h["days_instage"] > h["sla_limit"])
    nc_cutoff_risk =sum(
        1 for h in active
        if h["stage"].startswith("5.") and h["days_instage"] >=75
    )

    avg_cycle_days = round(sum(h["total_days"] for h in rows)/ len(rows),1) if rows else 0
    sla_breach_pct =round((sla_breached / len(active))*100,1) if active else 0

    return jsonify({
        "active_count": len(active),
        "blocked_total": blocked_total,
        "nabh_blocked": nabh_blocked,
        "sla_breach_pct": sla_breach_pct,
        "avg_cycle_days": avg_cycle_days,
        "nc_cutoff_risk": nc_cutoff_risk
    })

STAGES=[
        ("1. Application", 10),
        ("2. License Check", 15),
        ("3. Pre-Assessment", 30),
        ("4. Final Assessment", 30),
        ("5. NC Gap Closure", 90),
        ("6. Committee Review", 21),
        ("7. Accredited", 0)
]

@app.route("/api/hospitals/<int:hosp_id>/unblock", methods=["POST"])
def unblock_hospital(hosp_id):
    conn=get_db()
    conn.execute("""
    UPDATE hospitals
    SET is_blocked = 0, blocker_owner = 'None', blocker_reason = 'Blocker resolved'
    WHERE id = ?
    """, (hosp_id,))

    conn.commit()
    conn.close()
    return jsonify({"status": "unblocked"})

@app.route("/api/hospitals/<int:hosp_id>/advance", methods=["POST"])
def advance_hospital(hosp_id):
    conn = get_db()
    hosp = conn.execute("SELECT * FROM hospitals WHERE id = ?", (hosp_id,)).fetchone()

    if not hosp or hosp["is_blocked"] == 1:
        conn.close()
        return jsonify({"error": "Unblock hospital first"}), 400

    stage_names = [s[0] for s in STAGES]
    if hosp["stage"] not in stage_names or hosp["stage"] == "7. Accredited":
        conn.close()
        return jsonify({"status": "already_completed"})

    idx = stage_names.index(hosp["stage"])

    step = 2 if (hosp["stage"] == "2. License Check" and "HOPE" in hosp["level"]) else 1
    next_stage, next_sla = STAGES[idx + step]
    new_days = 0  if next_sla == 0 else 1

    conn.execute("""
    UPDATE hospitals SET stage = ?, sla_limit = ?, days_instage = ?, blocker_reason = 'Moved to next stage'
    WHERE id =?
    """, (next_stage,next_sla, new_days, hosp_id))
    
    conn.commit()
    conn.close()
    return jsonify({
        "status": "advance", "new_stage": next_stage
    })


if __name__ == "__main__":
    app.run(debug=True,port=5000)


