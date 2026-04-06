import streamlit as st
import pandas as pd

df = pd.read_csv("skills_job_match.csv")

st.set_page_config(page_title="AI Job Recommendation", layout="wide")
st.title("AI Job Recommendation System")

user_input = st.text_input("Enter your skills (comma separated):")

def parse_alt_labels(alt_labels_str):
    if pd.isna(alt_labels_str) or alt_labels_str.strip() == "":
        return []
    try:
        return eval(alt_labels_str)
    except:
        return [x.strip() for x in alt_labels_str.split(",")]

def normalize_skills(user_skills):
    normalized = set()

    for skill in user_skills:
        skill = skill.lower()
        found = False

        for _, row in df.iterrows():
            pref = row["preferred_label"].lower()
            alt_labels = [a.lower() for a in parse_alt_labels(row["alt_labels"])]

            if skill == pref or skill in alt_labels:
                normalized.add(pref)
                found = True
                break

        if not found:
            normalized.add(skill)

    return normalized

user_skills = set([s.strip().lower() for s in user_input.split(",") if s.strip()])
user_skills = normalize_skills(user_skills)

if user_skills:

    results = []
    all_results = []

    grouped = df.groupby("domain")

    for domain, group in grouped:

        domain_skills = set(group["preferred_label"].str.lower())

        matched = user_skills & domain_skills
        missing = list(domain_skills - user_skills)[:3]

        accuracy = (len(matched) / len(domain_skills)) * 100 if domain_skills else 0

        all_results.append({
            "Domain": domain,
            "Accuracy": round(accuracy, 2)
        })

        if accuracy >= 20 or len(matched) >= 1:
            roles = ", ".join(group["suitable_roles"].dropna().unique())

            results.append({
                "Domain": domain,
                "Accuracy": round(accuracy, 2),
                "Matched": ", ".join(matched),
                "Missing": ", ".join(missing),
                "Roles": roles
            })

    if results:
        results_df = pd.DataFrame(results).sort_values(by="Accuracy", ascending=False)

        best = results_df.iloc[0]
        st.success(f" Best Match: {best['Domain']} ({best['Accuracy']}%)")

        st.subheader("📊 Match Accuracy")
        st.bar_chart(results_df.set_index("Domain")["Accuracy"])

        st.subheader("Top Domains")

        for _, r in results_df.iterrows():
            with st.container():

                if r["Accuracy"] > 75:
                    st.markdown(f"### 🟢 Strong Match: {r['Domain']} ({r['Accuracy']}%)")
                elif r["Accuracy"] > 50:
                    st.markdown(f"### 🟡 Moderate Match: {r['Domain']} ({r['Accuracy']}%)")
                else:
                    st.markdown(f"### 🔴 Low Match: {r['Domain']} ({r['Accuracy']}%)")

                st.progress(r["Accuracy"] / 100)

                st.markdown(f"**Suggested Roles:** {r['Roles']}")
                st.markdown(f"**Matched Skills:** {r['Matched']}")

                if r["Missing"]:
                    st.warning(f"⚠ Learn Next: {r['Missing']}")
                else:
                    st.success("✅ Perfect Match!")

                st.markdown("---")

    else:

        st.warning("⚠️ No strong match found. Showing closest matches...")

        temp_df = pd.DataFrame(all_results).sort_values(by="Accuracy", ascending=False).head(3)

        st.subheader("🔍 Closest Matches")
        st.bar_chart(temp_df.set_index("Domain")["Accuracy"])
        st.write(temp_df)

else:
    st.info("Enter skills to get recommendations.")
