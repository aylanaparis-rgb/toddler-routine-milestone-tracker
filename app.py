import datetime
import streamlit as st


class ToddlerTracker:

    def __init__(self, name, birth_date):
        self.name = name
        self.birth_date = datetime.datetime.strptime(birth_date, "%Y-%m-%d")
        self.daily_logs = []

    def get_age_in_months(self):
        today = datetime.datetime.today()
        return (
            (today.year - self.birth_date.year) * 12
            + today.month
            - self.birth_date.month
        )

    def get_milestones(self):
        months = self.get_age_in_months()
        if months < 12:
            return [
                "Sitting without support",
                "Crawling",
                "Responding to simple verbal requests",
            ]
        elif 12 <= months < 24:
            return [
                "Walking alone",
                "Saying several single words",
                "Imitating simple actions",
            ]
        elif 24 <= months < 36:
            return [
                "Running smoothly",
                "Speaking in 2-4 word sentences",
                "Sorting shapes and colors",
            ]
        else:
            return [
                "Showing increased independence",
                "Dressing with help",
                "Complex imaginative play",
            ]

    def add_log(self, nap_hours, meals_eaten, mood):
        log_entry = {
            "date": datetime.datetime.today().strftime("%Y-%m-%d %H:%M"),
            "nap_duration_hours": nap_hours,
            "meals": meals_eaten,
            "mood": mood,
        }
        self.daily_logs.append(log_entry)

    def export_report(self):
        filename = f"{self.name.lower()}_routine_report.txt"
        with open(filename, "w") as file:
            file.write(f"=== PROGRESS REPORT FOR {self.name.upper()} ===\n")
            file.write(f"Current Age: {self.get_age_in_months()} months\n\n")
            file.write("--- TARGET DEVELOPMENTAL MILESTONES ---\n")
            for milestone in self.get_milestones():
                file.write(f"[ ] {milestone}\n")
            file.write("\n--- RECENT DAILY LOGS ---\n")
            for log in self.daily_logs:
                file.write(
                    f"Date: {log['date']} | Nap: {log['nap_duration_hours']} hrs | Meals: {log['meals']} | Mood: {log['mood']}\n"
                )


# WEB INTERFACE RUNS HERE
st.set_page_config(page_title="Toddler Tracker", page_icon="")
st.title(" Toddler Routine & Milestone Assistant")
st.markdown("---")

st.sidebar.header("Child Configuration")
child_name = st.sidebar.text_input("Child's Name", value="Maya")
birth_date = st.sidebar.date_input("Birth Date", value=datetime.date(2024, 7, 1))

birth_date_str = birth_date.strftime("%Y-%m-%d")
tracker = ToddlerTracker(name=child_name, birth_date=birth_date_str)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Log Today's Routine")
    nap_hours = st.slider("Nap Duration (Hours)", 0.0, 5.0, 1.5, step=0.5)
    meals = st.text_input("Meals Consumed", placeholder="e.g., Breakfast, Snacks")
    mood = st.selectbox(
        "Current Mood", ["Happy/Energetic", "Calm", "Fussy (Teething)", "Tired"]
    )

    if st.button("Save Daily Log Entry"):
        tracker.add_log(nap_hours, meals, mood)
        st.success("Log entry recorded successfully!")

with col2:
    st.subheader("Age & Milestones")
    age_months = tracker.get_age_in_months()
    st.metric(label="Calculated Age", value=f"{age_months} Months Old")

    st.write("**Target Development Tasks to Monitor:**")
    milestones = tracker.get_milestones()
    for item in milestones:
        st.checkbox(item, key=item)

st.markdown("---")
st.subheader("Export Professional Analytics")
if st.button("Generate System Progress Report"):
    tracker.export_report()
    st.info("Report compiled successfully as a clean text file layout.")