import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import gradio as gr

# --- 1. FUNCTION TO PROCESS DATA ---
def analyze_hostel_data(file):
    # Load the uploaded CSV file
    df = pd.read_csv(file.name)
    
    # Cleaning: Convert 'Date' text into actual dates
    df['Date'] = pd.to_datetime(df['Date'])
    
    # --- 2. SUMMARY STATISTICS ---
    total_count = len(df)
    counts = df['Complaint_Type'].value_counts()
    percentages = (counts / total_count * 100).round(2)
    
    # Create a summary table for display
    summary_table = pd.DataFrame({
        'Complaint Type': counts.index,
        'Total Complaints': counts.values,
        'Percentage (%)': percentages.values
    })
    
    # --- 3. MAINTENANCE PLANNING (Extension Task) ---
    recommendations = []
    for category, freq in counts.items():
        # Assign Priority: Water and Electricity are always Urgent
        if category in ['Water', 'Electricity']:
            priority = "Urgent"
            action = "Immediate repair (24 hrs)"
        else:
            priority = "Regular"
            action = "Routine check (3-5 days)"
            
        recommendations.append({
            'Category': category,
            'Priority': priority,
            'Required Action': action
        })
    maintenance_df = pd.DataFrame(recommendations)
    
    # --- 4. CREATE VISUALIZATIONS ---
    # Pie Chart
    plt.figure(figsize=(6, 4))
    df['Complaint_Type'].value_counts().plot.pie(autopct='%1.1f%%', colors=['#ff9999','#66b3ff','#99ff99','#ffcc99'])
    plt.title("Complaint Distribution")
    plt.ylabel("") 
    pie_plot = "pie.png"
    plt.savefig(pie_plot)
    plt.close()

    # Bar Chart
    plt.figure(figsize=(6, 4))
    sns.barplot(x=counts.index, y=counts.values, palette="muted")
    plt.title("Complaints per Category")
    plt.xlabel("Type")
    plt.ylabel("Count")
    bar_plot = "bar.png"
    plt.savefig(bar_plot)
    plt.close()
    
    # Text summary for the UI
    status_info = f"Total Complaints Analyzed: {total_count}"
    
    return status_info, summary_table, maintenance_df, pie_plot, bar_plot

# --- 5. GRADIO USER INTERFACE ---
interface = gr.Interface(
    fn=analyze_hostel_data,
    inputs=gr.File(label="Step 1: Upload Hostel_complaint.csv"),
    outputs=[
        gr.Text(label="Overall Status"),
        gr.DataFrame(label="Step 2: Summary Statistics"),
        gr.DataFrame(label="Step 3: Maintenance Recommendations"),
        gr.Image(label="Pie Chart"),
        gr.Image(label="Bar Chart")
    ],
    title="University Hostel Complaint Analysis Tool",
    description="Upload your student complaint data to automatically generate EDA insights and maintenance plans."
)

# Launch the app
if __name__ == "__main__":
    interface.launch()