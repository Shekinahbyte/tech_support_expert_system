import streamlit as st

# =========================
# KNOWLEDGE BASE – FACTS
# =========================

FACTS = {
    "power_button_pressed": "Power button is pressed",
    "no_power_light": "No power light",
    "charger_connected": "Charger is connected",
    "battery_charged": "Battery is charged",
    "system_boots": "System boots",
    "no_display": "No display on screen",
    "display_cable_connected": "Display cable is connected",
    "slow_performance": "Computer is slow",
    "high_cpu_usage": "High CPU usage",
    "overheating": "Computer overheating",
    "fan_running": "Cooling fan is running",
    "internet_not_working": "Internet not working",
    "wifi_enabled": "WiFi is enabled",
    "ethernet_connected": "Ethernet cable is connected",
    "blue_screen_error": "Blue screen error",
    "recent_software_install": "Recent software installed",
    "usb_not_detected": "USB device not detected"
}

# =========================
# RULE BASE (10+ RULES)
# =========================

RULES = [
    {
        "conditions": ["power_button_pressed", "no_power_light"],
        "problem": "No Power",
        "solution": "Connect power cable or charge battery",
        "priority": 1
    },
    {
        "conditions": ["charger_connected", "no_power_light"],
        "problem": "Battery Problem",
        "solution": "Replace or charge the battery",
        "priority": 2
    },
    {
        "conditions": ["system_boots", "no_display"],
        "problem": "Display Problem",
        "solution": "Check monitor or graphics card",
        "priority": 2
    },
    {
        "conditions": ["no_display", "display_cable_connected"],
        "problem": "Display Problem",
        "solution": "Reconnect or replace display cable",
        "priority": 3
    },
    {
        "conditions": ["slow_performance", "high_cpu_usage"],
        "problem": "Performance Issue",
        "solution": "Close background applications",
        "priority": 2
    },
    {
        "conditions": ["overheating", "fan_running"],
        "problem": "Overheating",
        "solution": "Clean cooling fan and vents",
        "priority": 2
    },
    {
        "conditions": ["overheating"],
        "problem": "Overheating",
        "solution": "Shut down system and allow it to cool",
        "priority": 1
    },
    {
        "conditions": ["internet_not_working", "wifi_enabled"],
        "problem": "Network Issue",
        "solution": "Restart the router",
        "priority": 2
    },
    {
        "conditions": ["internet_not_working", "ethernet_connected"],
        "problem": "Network Issue",
        "solution": "Check ethernet cable",
        "priority": 3
    },
    {
        "conditions": ["blue_screen_error", "recent_software_install"],
        "problem": "System Crash",
        "solution": "Uninstall recently installed software",
        "priority": 3
    },
    {
        "conditions": ["usb_not_detected"],
        "problem": "Peripheral Issue",
        "solution": "Reconnect USB device or install drivers",
        "priority": 1
    }
]

# =========================
# FORWARD CHAINING
# =========================

def forward_chaining(selected_facts):
    fired_rules = []

    for rule in RULES:
        if all(condition in selected_facts for condition in rule["conditions"]):
            fired_rules.append(rule)

    # Conflict resolution: higher priority first
    fired_rules.sort(key=lambda r: r["priority"], reverse=True)
    return fired_rules

# =========================
# BACKWARD CHAINING
# =========================

def backward_chaining(goal_solution, selected_facts):
    for rule in RULES:
        if rule["solution"] == goal_solution:
            if all(condition in selected_facts for condition in rule["conditions"]):
                return True, rule
    return False, None

# =========================
# STREAMLIT UI
# =========================

st.title("💻 Tech Support Rule-Based Expert System")
st.write("Select the issues you are experiencing:")

selected_facts = []

for key, description in FACTS.items():
    if st.checkbox(description):
        selected_facts.append(key)

# =========================
# DIAGNOSIS (FORWARD)
# =========================

if st.button("🔍 Diagnose Problem"):
    results = forward_chaining(selected_facts)

    if results:
        best_rule = results[0]
        st.subheader("🛠 Diagnosis Result")
        st.write("**Problem Identified:**", best_rule["problem"])
        st.write("**Recommended Solution:**", best_rule["solution"])
    else:
        st.warning("No matching problem found. Please select more symptoms.")

# =========================
# BACKWARD CHAINING UI
# =========================

st.subheader("🎯 Verify a Solution (Backward Chaining)")

goal_solution = st.selectbox(
    "Choose a solution to verify:",
    [rule["solution"] for rule in RULES]
)

if st.button("✅ Verify Solution"):
    valid, rule = backward_chaining(goal_solution, selected_facts)
    if valid:
        st.success("This solution is valid based on the selected facts.")
        st.write("**Problem:**", rule["problem"])
    else:
        st.error("This solution cannot be concluded from the selected facts.")

# =========================
# DOCUMENTATION
# =========================

st.subheader("📘 System Documentation")
st.write("""
**Inference Method:** Rule-based reasoning  
**Chaining Methods:** Forward and Backward chaining  
**Conflict Resolution:** Priority-based rule selection  
**Knowledge Base:** 17 facts and 11 rules  
**Domain:** Computer Tech Support Troubleshooting  
""")