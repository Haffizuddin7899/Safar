# 1. Install all dependencies required for the advanced interface
!pip install -q gradio pandas matplotlib seaborn

import gradio as gr
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import io
import os
from datetime import datetime, timedelta

# Set global plotting standards for high-fidelity analytics visualization
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 10,
    'axes.labelsize': 11,
    'axes.titlesize': 13,
    'figure.titlesize': 14
})

# -------------------------------------------------------------------------
# CORE STATE ENGINE (In-Memory Database Layers matching Safar SRS)
# -------------------------------------------------------------------------
np.random.seed(101)

# Persistent Global Data Storage Emulation
class SafarDatabase:
    def __init__(self):
        # 1. Driver Profiles Matrix
        self.drivers = pd.DataFrame({
            "Driver ID": [f"DRV-{i:03d}" for i in range(1, 11)],
            "Name": ["Ali Jan", "Muhammad Raza", "Zaman Khan", "Sajid Karim", "Yasir Wali",
                     "Amjad Mir", "Fida Shah", "Wazir Baig", "Inayatullah", "Gohar Ali"],
            "CNIC": [f"71101-{np.random.randint(1000000, 9999999)}-{np.random.randint(1,9)}" for _ in range(10)],
            "Vehicle Type": ["Bike", "AC Car", "Non-AC Car", "Rickshaw", "Hiace", "Bike", "AC Car", "Suzuki", "Coaster", "Hiace"],
            "License No": [f"GB-LT-{np.random.randint(1000, 9999)}" for _ in range(10)],
            "KYC Status": ["Approved", "Approved", "Pending", "Approved", "Pending", "Rejected", "Approved", "Approved", "Approved", "Pending"],
            "Rating": [4.8, 4.5, 5.0, 4.2, 3.9, 4.1, 4.7, 4.9, 4.6, 4.4],
            "Wallet Balance (PKR)": [2500, 1200, 0, -150, 0, 0, 4300, 850, 6100, 0],
            "Live Connection": ["Online", "Online", "Offline", "Online", "Offline", "Offline", "Online", "Online", "Offline", "Offline"]
        })

        # 2. Rider Profiles Matrix
        self.riders = pd.DataFrame({
            "Rider ID": [f"RDR-{i:03d}" for i in range(1, 9)],
            "Name": ["Hassan Sadpara", "Aminah Bibi", "Zahra Batool", "Sultan Ali", "Khudadad", "Diana Alis", "Salima Mir", "Farhan Ahmed"],
            "Phone": [f"0312-{np.random.randint(1000000, 9999999)}" for _ in range(8)],
            "Daily Rides": [1, 2, 0, 1, 3, 0, 1, 2],
            "Weekly Rides": [8, 12, 4, 7, 15, 2, 9, 11],
            "Monthly Rides": [34, 45, 18, 29, 58, 12, 39, 42],
            "Yearly Rides": [310, 420, 190, 240, 510, 95, 330, 380],
            "Rating": [4.9, 4.7, 4.4, 4.8, 4.2, 4.5, 4.6, 4.9],
            "Status": ["Active", "Active", "Active", "Active", "Suspended", "Active", "Active", "Active"]
        })

        # 3. Dynamic Real-time Operational Rides Feed
        self.live_rides = pd.DataFrame({
            "Ride ID": [f"SAF-{np.random.randint(10000, 99999)}" for _ in range(5)],
            "Rider": ["Hassan Sadpara", "Aminah Bibi", "Zahra Batool", "Salima Mir", "Farhan Ahmed"],
            "Driver": ["Ali Jan", "Muhammad Raza", "Sajid Karim", "Amjad Mir", "Wazir Baig"],
            "Service Type": ["Intra-city", "Inter-city", "Parcel Delivery", "Intra-city", "Food Delivery"],
            "Vehicle": ["Bike", "AC Car", "Rickshaw", "Bike", "Suzuki"],
            "Rider Bid (PKR)": [250, 1800, 150, 300, 450],
            "Driver Counter (PKR)": [300, 2000, 150, 350, 450],
            "Agreed Fare (PKR)": [300, 1900, 150, 320, 450],
            "Status": ["In-Progress", "Accepted", "Arrived", "In-Progress", "Dispatched"]
        })

    def update_kyc(self, driver_id, verdict):
        if not driver_id: return self.drivers, "⚠️ Invalid Selection."
        self.drivers.loc[self.drivers["Driver ID"] == driver_id, "KYC Status"] = verdict
        return self.drivers, f"ℹ️ Operational Directive: {driver_id} designated as '{verdict}'."

    def add_new_driver(self, name, cnic, license_no, vehicle):
        if not name or not cnic or not license_no:
            return self.drivers, "❌ Verification Failure: Fields cannot be blank."
        new_id = f"DRV-{len(self.drivers) + 1:03d}"
        new_profile = {
            "Driver ID": new_id, "Name": name, "CNIC": cnic, "Vehicle Type": vehicle,
            "License No": license_no, "KYC Status": "Pending", "Rating": 5.0, "Wallet Balance (PKR)": 0, "Live Connection": "Offline"
        }
        self.drivers = pd.concat([self.drivers, pd.DataFrame([new_profile])], ignore_index=True)
        return self.drivers, f"✅ Infrastructure Registry: Added {name} (ID: {new_id}). Document Verification Pending."

    def update_rider_compliance(self, rider_id, policy):
        if not rider_id: return self.riders, "⚠️ Invalid Selection."
        self.riders.loc[self.riders["Rider ID"] == rider_id, "Status"] = policy
        return self.riders, f"ℹ️ Operational Directive: Enforcement applied. {rider_id} Status = '{policy}'."

db = SafarDatabase()

# -------------------------------------------------------------------------
# ADVANCED ANALYTICS GENERATOR ENGINE (Time-series Matrix Modeling)
# -------------------------------------------------------------------------
def fetch_temporal_analytics(dimension):
    """Generates precise chronological coordinates for high-density analytical graphs."""
    if dimension == "Daily":
        intervals = [(datetime.now() - timedelta(days=i)).strftime('%b %d') for i in range(6, -1, -1)]
        rides = [52, 64, 48, 79, 88, 94, 112]
        revenue = [r * np.random.randint(380, 460) for r in rides]
    elif dimension == "Weekly":
        intervals = ["Week 22", "Week 23", "Week 24", "Week 25"]
        rides = [410, 395, 520, 640]
        revenue = [r * 420 for r in rides]
    elif dimension == "Monthly":
        intervals = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
        rides = [1400, 1850, 2100, 2450, 2900, 3450]
        revenue = [r * 435 for r in rides]
    elif dimension == "Quarterly":
        intervals = ["2025-Q3", "2025-Q4", "2026-Q1", "2026-Q2"]
        rides = [6800, 7400, 8900, 10400]
        revenue = [r * 440 for r in rides]
    else: # Yearly
        intervals = ["Fiscal 2024", "Fiscal 2025", "Fiscal 2026"]
        rides = [19500, 28000, 39000]
        revenue = [r * 450 for r in rides]

    return intervals, rides, revenue

# -------------------------------------------------------------------------
# INTERACTIVE DATA GRAPH RENDERING PIPELINES
# -------------------------------------------------------------------------
def render_rides_visuals(dimension):
    intervals, rides, _ = fetch_temporal_analytics(dimension)
    fig, ax = plt.subplots(figsize=(7, 3.8))
    # Elegant custom styling mapping emerald green shades with gold accent bounds
    bars = ax.bar(intervals, rides, color='#2e7d32', edgecolor='#fbc02d', linewidth=1.2, width=0.5)

    # Highlight specific bars for clear interactivity data spikes
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, fontweight='bold', color='#1b5e20')

    ax.set_title(f"Safar Spatial Commute Traffic Metrics ({dimension})", color='#1b5e20', weight='bold')
    ax.set_ylabel("Completed Bookings Count", weight='semibold')
    plt.tight_layout()
    return fig

def render_financial_visuals(dimension):
    intervals, _, revenue = fetch_temporal_analytics(dimension)
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.plot(intervals, revenue, marker='o', color='#fbc02d', linewidth=3, markersize=8, label="Gross Revenue Stream")
    ax.fill_between(intervals, revenue, color='#a5d6a7', alpha=0.5)

    for i, txt in enumerate(revenue):
        ax.annotate(f"PKR {txt:,}", (intervals[i], revenue[i]), textcoords="offset points", xytext=(0,10), ha='center', fontsize=8, weight='bold')

    ax.set_title(f"Safar Commercial Capital Realization ({dimension})", color='#1b5e20', weight='bold')
    ax.set_ylabel("Revenue Influx (PKR)", weight='semibold')
    plt.tight_layout()
    return fig

def export_financial_csv(dimension):
    intervals, rides, revenue = fetch_temporal_analytics(dimension)
    export_df = pd.DataFrame({
        "Timeline Segment": intervals,
        "Total Completed Rides": rides,
        "Gross Financial Intake (PKR)": revenue,
        "Platform Commission (15%)": [int(r * 0.15) for r in revenue]
    })
    filepath = f"Safar_{dimension}_Financial_Report.csv"
    export_df.to_csv(filepath, index=False)
    return filepath

# -------------------------------------------------------------------------
# GRADIO INTERFACE ARCHITECTURE (Tailored Themes & Unified Layout)
# -------------------------------------------------------------------------
safar_branded_theme = gr.themes.Soft(
    primary_hue="emerald",
    secondary_hue="amber",
    neutral_hue="slate"
).set(
    body_background_fill='#f1f8e9',          # Light branding palette canvas background
    block_background_fill='#ffffff',        # Crisp white control containers
    block_border_width='2px',
    block_border_color='#a5d6a7',
    block_label_text_color='#1b5e20',       # Deep forest green labeling accentuation
    button_primary_background_fill='#2e7d32', # Pure Emerald Call to Actions
    button_primary_background_fill_hover='#1b5e20',
    button_primary_text_color='#ffffff',
    button_secondary_background_fill='#fbc02d', # High contrast golden secondary elements
    button_secondary_text_color='#1b5e20'
)

with gr.Blocks(theme=safar_branded_theme, title="Safar Enterprise Admin Command") as command_center:

    # Branded Identity Header Row
    with gr.Row():
        with gr.Column(scale=4):
            gr.Markdown(
                """
                # 🚖 Safar (سفر) Enterprise Operational Control Dashboard
                ### *Integrated Operations, Analytics, and Governance Infrastructure Layer — Gilgit-Baltistan Hub*
                """
            )
        with gr.Column(scale=1):
            # Live, clean web-safe deployment asset rendering your brand identity logo
            gr.HTML(
                """
                <div style='text-align: right;'>
                    <img src="https://res.cloudinary.com/dtz0urit6/image/upload/q_auto:best,f_jpg/cloudinary-tools-uploads/wxhusvms8p9gpxrjqhd8" alt="Safar Logo"
                         style="height:90px; border-radius:12px; border:3px solid #2e7d32; box-shadow: 2px 2px 10px rgba(0,0,0,0.15); margin-top:10px;">
                </div>
                """
            )

    gr.Markdown("---")

    # ---------------------------------------------------------------------
    # SYSTEM INTERACTIVE TELEMETRY & FINANCIAL ANALYTICS
    # ---------------------------------------------------------------------
    with gr.Tab("📊 Commercial Performance & Analytics"):
        gr.Markdown("### 📈 Live Telemetry Matrix Indicators")
        with gr.Row():
            gr.Number(value=4820, label="Gross Platform Signups", interactive=False)
            gr.Number(value=345, label="Verified Active Driver Fleet", interactive=False)
            gr.Number(value=24, label="Active Delivery Partnerships", interactive=False)
            gr.Textbox(value="PKR 1,425,800", label="Aggregated System GMV (MTD)", interactive=False)

        gr.Markdown("---")
        gr.Markdown("### 📅 Temporal Analytics Custom Filtration Suite")
        analytical_horizon = gr.Radio(["Daily", "Weekly", "Monthly", "Quarterly", "Yearly"], value="Monthly", label="Select Operational Timeline View Window")

        with gr.Row():
            rides_graphic_well = gr.Plot(label="Booking Volumes Trajectory Graphic")
            revenue_graphic_well = gr.Plot(label="Financial Accumulation Path Graphic")

        with gr.Row():
            with gr.Column(scale=1):
                csv_downloader_btn = gr.Button("📂 Generate & Download Structural Spreadsheet Audit File", variant="secondary")
                downloadable_file_target = gr.File(label="Generated Financial Package Output Target")

        # Telemetry Wire Interconnections
        analytical_horizon.change(fn=render_rides_visuals, inputs=analytical_horizon, outputs=rides_graphic_well)
        analytical_horizon.change(fn=render_financial_visuals, inputs=analytical_horizon, outputs=revenue_graphic_well)
        csv_downloader_btn.click(fn=export_financial_csv, inputs=analytical_horizon, outputs=downloadable_file_target)

        # Hydrate elements gracefully on startup execution loops
        command_center.load(fn=render_rides_visuals, inputs=analytical_horizon, outputs=rides_graphic_well)
        command_center.load(fn=render_financial_visuals, inputs=analytical_horizon, outputs=revenue_graphic_well)

    # ---------------------------------------------------------------------
    # LIVE RIDES ACTIVE CONTROL PANELS
    # ---------------------------------------------------------------------
    with gr.Tab("🚖 Real-Time Rides Dispatch Feed"):
        gr.Markdown("### 📡 Live Dispatch Feed Monitoring Panel")
        gr.Markdown("*Real-time stream reflecting localized client geolocations, negotiation instances, and tracking metrics.*")

        live_rides_display_grid = gr.DataFrame(value=db.live_rides, interactive=False, every=5)

        with gr.Row():
            gr.Textbox(value="Normal System Load", label="Cloud Architecture Health", interactive=False)
            gr.Textbox(value="± 4.5 Meters (High Quality)", label="Localized GPS Tracking Deviation", interactive=False)
            gr.Textbox(value="0.32 Seconds", label="WebSocket Broadcast Channel Propagation Lag", interactive=False)

    # ---------------------------------------------------------------------
    # REGULATORY FLEET OPERATIONS MANAGEMENT (DRIVER CONTEXT)
    # ---------------------------------------------------------------------
    with gr.Tab("👤 Fleet Management & Verification"):
        gr.Markdown("### 🗂️ Master Driver Infrastructure Fleet Matrix")

        with gr.Row():
            with gr.Column(scale=3):
                master_driver_data_grid = gr.DataFrame(value=db.drivers, interactive=False)

            with gr.Column(scale=1):
                gr.Markdown("#### 🔏 KYC Governance Verification Hub")
                target_driver_token = gr.Dropdown(choices=list(db.drivers["Driver ID"]), label="Target Driver Profile Reference")
                regulatory_verdict = gr.Radio(["Approved", "Pending", "Rejected"], label="Compliance Action Verdict Allocation")
                execute_governance_btn = gr.Button("Apply Governance Classification", variant="primary")
                governance_status_ticker = gr.Markdown()

        gr.Markdown("---")
        gr.Markdown("### 📝 Direct Operational Fleet Insertion Registration Desk")
        with gr.Row():
            entry_name = gr.Textbox(placeholder="E.g., Baqir Shah", label="Driver Full Legal Name")
            entry_cnic = gr.Textbox(placeholder="71101-XXXXXXX-X", label="State CNIC Registration Number")
            entry_license = gr.Textbox(placeholder="GB-LT-XXXX", label="Driving License Authorization Serial")
            entry_vehicle_tier = gr.Dropdown(choices=["Bike", "Non-AC Car", "AC Car", "Rickshaw", "Hiace", "Suzuki", "Coaster"], value="Bike", label="Allocated Structural Vehicle Designation")

        commit_registry_btn = gr.Button("Deploy Driver Unit to Infrastructure Frame", variant="primary")
        registry_status_ticker = gr.Markdown()

        # Wiring Driver Pipeline Logic Channels
        execute_governance_btn.click(fn=db.update_kyc, inputs=[target_driver_token, regulatory_verdict], outputs=[master_driver_data_grid, governance_status_ticker])
        commit_registry_btn.click(fn=db.add_new_driver, inputs=[entry_name, entry_cnic, entry_license, entry_vehicle_tier], outputs=[master_driver_data_grid, registry_status_ticker])

    # ---------------------------------------------------------------------
    # USER BASE AUDIT & MANAGEMENT MATRIX (RIDER CONTEXT)
    # ---------------------------------------------------------------------
    with gr.Tab("👥 Rider Network & Compliance"):
        gr.Markdown("### 📋 Customer Base Consumption & Tracking Analysis Index")

        with gr.Row():
            with gr.Column(scale=3):
                master_rider_data_grid = gr.DataFrame(value=db.riders, interactive=False)

            with gr.Column(scale=1):
                gr.Markdown("#### 🛑 Operational Risk & Compliance Center")
                target_rider_token = gr.Dropdown(choices=list(db.riders["Rider ID"]), label="Target Rider Profile Reference")
                compliance_policy_verdict = gr.Radio(["Active", "Suspended"], label="Platform System Access Configuration")
                execute_compliance_btn = gr.Button("Enforce Access Infrastructure Protocol", variant="stop")
                compliance_status_ticker = gr.Markdown()

        execute_compliance_btn.click(fn=db.update_rider_compliance, inputs=[target_rider_token, compliance_policy_verdict], outputs=[master_rider_data_grid, compliance_status_ticker])

# Initialize execution block instance optimizing launch properties for Google Colab environments
command_center.launch(debug=True, inline=True)
