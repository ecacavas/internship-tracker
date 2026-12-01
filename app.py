import csv
import json
import urllib.request
from pathlib import Path
import streamlit as st
from storage import Store
from notifications import send_email, send_discord, send_slack

st.set_page_config(page_title="Internship Tracker", page_icon="📋", layout="centered")
ROOT = Path(__file__).resolve().parent
STATUSES = ["Interested", "Applied", "Interviewing", "Closed"]


def original_listings():
    with (ROOT / "internships.csv").open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))

@st.cache_data(ttl=3600)
def listings():
    try:
        with urllib.request.urlopen(
            "https://internship-tracker-api-apbe.onrender.com/internships",
            timeout=90
        ) as response:
            rows = json.load(response)
        required = {"id", "company", "role", "url", "location", "pay"}
        if not isinstance(rows, list) or not rows:
            raise ValueError("Empty or invalid API response")
        if not all(isinstance(r, dict) and required.issubset(r) for r in rows):
            raise ValueError("Invalid internship fields")
        return rows, True
    except Exception:
        return original_listings(), False


def show_details(listing_id):
    st.session_state.selected = listing_id
    st.session_state.view = "Listing details"


st.title("Internship Tracker")
st.caption("Internship listings • Verify current availability on the employer website.")
try:
    url = st.secrets.get("SUPABASE_URL")
    key = st.secrets.get("SUPABASE_ANON_KEY")
except FileNotFoundError:
    url = key = None
store = Store(url, key) if url and key else None
st.session_state.setdefault("auth", None)
st.session_state.setdefault("selected", None)
auth = st.session_state.auth

with st.sidebar:
    st.header("Your account")
    if store is None:
        st.info("Browsing is available. Configure Supabase to enable saved applications.")
    elif auth:
        st.write(auth["user"]["email"])
        if st.button("Sign out"):
            st.session_state.clear()
            st.rerun()
    else:
        with st.form("login"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in")
        if submitted:
            try:
                st.session_state.auth = store.login(email, password)
                st.rerun()
            except (RuntimeError, ConnectionError) as error:
                st.error(str(error))
            except Exception:
                st.error("Sign-in failed. Check the account and network connection.")
        st.caption("For this class pilot, the project team creates test accounts.")
    st.caption("Saved applications are stored in Supabase under your account.")
    st.caption("Email and account credentials are handled by Supabase Auth. The team can administer the database. Avoid sensitive information in notes. Ask the team to delete your account and records when finished.")
    st.link_button("Privacy notice", "https://github.com/ecacavas/internship-tracker/blob/main/PRIVACY.md")
    st.link_button("Data source", "https://github.com/dreamworkhq/Open-Tech-Internships-2027/blob/main/BUSINESS.md")

rows, api_connected = listings()
by_id = {row["id"]: row for row in original_listings()}
by_id.update({row["id"]: row for row in rows})

if api_connected:
    st.caption("Connected to Internship Tracker API")
else:
    st.warning("API unavailable. Showing backup listings.")
view = st.radio("View", ["Browse internships", "Listing details", "My applications"],
                key="view", horizontal=True)

try:
    if view == "Browse internships":
        query = st.text_input("Search company or role").strip().casefold()
        pay_only = st.checkbox("Only show listings with pay")
        matches = [r for r in rows if query in f"{r['company']} {r['role']}".casefold()
                   and (not pay_only or r["pay"])]
        st.write(f"{len(matches)} of {len(rows)} listings")
        if not matches:
            st.info("No listings match your search.")
        for row in matches:
            with st.container(border=True):
                st.subheader(row["role"])
                st.write(f"{row['company']} · {row['location'] or 'Location not listed'}")
                st.write(f"Pay as listed: {row['pay'] or 'Not listed'}")
                st.button("View details", key=row["id"], on_click=show_details, args=(row["id"],))

    elif view == "Listing details":
        row = by_id.get(st.session_state.selected)
        if row is None:
            st.info("Choose a role from Browse internships.")
        else:
            st.subheader(row["role"])
            st.write(row["company"])
            st.write(f"Location as listed: {row['location'] or 'Not listed'}")
            st.write(f"Pay as listed: {row['pay'] or 'Not listed'}")
            st.caption("Pay period, deadline, and graduation eligibility are not provided as separate fields in the snapshot.")
            st.link_button("Open employer posting", row["url"])
            if auth:
                saved = {r["listing_id"] for r in store.list_saved(auth["access_token"])}
                if row["id"] in saved:
                    st.success("Saved to My applications.")
                elif st.button("Save internship"):
                    store.save(auth["access_token"], auth["user"]["id"], row["id"], "Interested", "")
                    st.rerun()
            else:
                st.info("Sign in to save this internship.")

    else:
        st.header("My applications")
        if not auth:
            st.info("Sign in to view your saved applications.")
        else:
            saved = store.list_saved(auth["access_token"])
            if not saved:
                st.info("Save an internship from its details page.")
            for application in saved:
                row = by_id.get(application["listing_id"])
                if row is None:
                    st.warning("A saved listing is absent from the current dataset.")
                    continue
                with st.container(border=True):
                    st.subheader(row["role"])
                    st.write(row["company"])
                    with st.form(f"edit_{row['id']}"):
                        status = st.selectbox("Status", STATUSES,
                                              index=STATUSES.index(application["status"]))
                        step = st.text_input("Next step", application["next_step"], max_chars=1000)
                        update = st.form_submit_button("Save changes")
                    if update:
                        store.save(auth["access_token"], auth["user"]["id"], row["id"], status, step)
                        st.success("Changes saved.")
                    with st.expander("Send a reminder"):
                        st.caption("Send the role and company to your account email or a shared project channel (Discord or Slack).")
                        mail = st.secrets.get("smtp")
                        webhook = st.secrets.get("DISCORD_WEBHOOK_URL")
                        slack = st.secrets.get("SLACK_WEBHOOK_URL")
                        if not mail and not webhook and not slack:
                            st.info("The project team has not configured reminder delivery yet.")
                        email_clicked = st.button("Email me this role", key=f"mail_{row['id']}", disabled=not mail)
                        discord_clicked = st.button("Post role to team Discord", key=f"discord_{row['id']}", disabled=not webhook)
                        slack_clicked = st.button("Post role to team Slack", key=f"slack_{row['id']}", disabled=not slack)
                        if email_clicked or discord_clicked or slack_clicked:
                            try:
                                if email_clicked:
                                    send_email(mail, auth["user"]["email"], row)
                                    st.success("Email accepted by the mail server.")
                                elif discord_clicked:
                                    send_discord(webhook, row)
                                    st.success("Posted to the team Discord channel.")
                                else:
                                    send_slack(slack, row)
                                    st.success("Posted to the team Slack channel.")
                            except Exception:
                                st.error("Delivery could not be confirmed. Check the destination and ask the team to check notification settings.")
                    if st.button("Remove from tracker", key=f"remove_{row['id']}"):
                        store.delete(auth["access_token"], row["id"])
                        st.rerun()
except Exception:
    st.error("Could not access saved applications. Your changes have not been confirmed. Try signing out and back in, or ask the project team to check the service.")
