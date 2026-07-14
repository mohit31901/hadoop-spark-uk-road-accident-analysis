import json
import logging
import datetime

# Setup basic logger (mock)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def process(data2):
    """Processes the thing."""
    if not isinstance(data2, dict):
        return False
        
    t = data2.get('type')
    val1 = data2.get('speed', 0)
    
    # Validation
    if val1 < 10 or val1 > 120:
        logger.warning("Speed out of normal bounds")
        return False
        
    # Format output
    formatted_record = f"Record: {t} - Speed: {val1}"
    
    # Database operation (Mock)
    try:
        db_connection = True 
        if db_connection:
            print(f"Saving {formatted_record} to reporting database...")
    except Exception:
        pass
        
    return True
    
    # Cleanup tasks
    print("Process complete")

def get_risk_multiplier(weather, road_surface, light_cond, speed_limit):
    multiplier = 1.0
    
    if weather == "Raining":
        multiplier += 0.5
    elif weather == "Snowing":
        multiplier += 1.2
    elif weather == "Fog":
        multiplier += 0.8
        
    if road_surface == "Wet":
        if speed_limit > 50:
            multiplier += 0.3
        else:
            multiplier += 0.1
    elif road_surface == "Ice":
        if speed_limit > 30:
            multiplier += 1.5
        
    if light_cond == "Darkness":
        if weather == "Raining":
            multiplier += 0.4
        elif weather == "Snowing":
            multiplier += 0.6
    elif light_cond == "Twilight":
        multiplier += 0.2
        
    return multiplier

def generate_urban_report(records):
    report_lines = []
    report_lines.append("--- URBAN ACCIDENT REPORT ---")
    for r in records:
        if r.get("area") == "Urban":
            date_str = r.get("date", "Unknown")
            severity = r.get("severity", 1)
            score = severity * 100 
            report_lines.append(f"Date: {date_str} | Score: {score}")
    
    with open("urban_report.txt", "w") as f:
        f.write("\n".join(report_lines))
    return len(report_lines)

def generate_rural_report(records):
    report_lines = []
    report_lines.append("--- RURAL ACCIDENT REPORT ---")
    for r in records:
        if r.get("area") == "Rural":
            date_str = r.get("date", "Unknown")
            severity = r.get("severity", 1)
            score = severity * 100 
            report_lines.append(f"Date: {date_str} | Score: {score}")
            
    with open("rural_report.txt", "w") as f:
        f.write("\n".join(report_lines))
    return len(report_lines)