from dotenv import load_dotenv
import streamlit as st

load_dotenv()

from api_client import (
    get_destinations,
    get_favorites,
    add_destination,
    toggle_favourite,
    update_destination,
    delete_destination,
)

st.set_page_config(page_title="Travel Wishlist", layout="wide")

st.title("🌍 Travel Wishlist")
st.caption("Streamlit interface connected to FastAPI + PostgreSQL backend")


# =========================================================
# ➕ ADD DESTINATION
# =========================================================

st.header("➕ Add Destination")

with st.form("add_form"):
    name = st.text_input("Name")
    country = st.text_input("Country")
    category = st.text_input("Category")
    estimated_cost = st.number_input("Estimated Cost", value=0)
    priority = st.number_input("Priority", value=1)
    visited = st.checkbox("Visited")
    notes = st.text_area("Notes", "")

    submitted = st.form_submit_button("Add")

    if submitted:
        ok, msg = add_destination(
            name,
            country,
            notes,
            category,
            estimated_cost,
            priority,
        )

        if ok:
            st.success("Destination added ✨")
            st.rerun()
        else:
            st.error(msg)


# =========================================================
# 📋 DESTINATIONS + FAVORITES
# =========================================================

st.header("📋 Destinations")

destinations = get_destinations()
favorites = get_favorites()  # ⭐ from DB

favorite_ids = {f["id"] for f in favorites}


if isinstance(destinations, list):

    # -----------------------
    # ⭐ FAVORITES SECTION
    # -----------------------

    st.subheader("⭐ My Favorites")

    if not favorites:
        st.info("No favorites yet — click ⭐ to add some!")
    else:
        for f in favorites:
            st.markdown(f"📍 **{f['name']}**, {f['country']}")

    st.divider()

    # -----------------------
    # 🌐 ALL DESTINATIONS
    # -----------------------

    st.subheader("🌐 All Destinations")

    for d in destinations:

        dest_id = d["id"]
        is_fav = dest_id in favorite_ids

        cols = st.columns([5, 1, 1])

        # -----------------------
        # Info column
        # -----------------------
        with cols[0]:
            with st.expander(f"📌 {d['name']}, {d['country']}"):

                st.write(f"**Category:** {d.get('category', 'N/A')}")
                st.write(f"**Cost:** ${d.get('estimated_cost', 0)}")
                st.write(f"**Priority:** {d.get('priority', 'N/A')}")
                st.write(f"**Visited:** {'❌ No' if d.get('visited') else '✅ Yes'}")
                st.write(f"**Notes:** {d.get('notes', '')}")

                # ------------- EDIT FORM -------------
                if st.checkbox("📝 Edit", key=f"edit_{dest_id}"):

                    with st.form(f"edit_form_{dest_id}"):

                        new_name = st.text_input("Name", d["name"])
                        new_country = st.text_input("Country", d["country"])
                        new_notes = st.text_area("Notes", d.get("notes", ""))
                        new_cost = st.number_input(
                            "Cost",
                            value=float(d.get("estimated_cost", 0))
                        )

                        save = st.form_submit_button("Save")

                        if save:
                            payload = {
                                "name": new_name,
                                "country": new_country,
                                "notes": new_notes,
                                "estimated_cost": new_cost,
                                "category": d.get("category"),
                                "priority": d.get("priority"),
                                "visited": d.get("visited"),
                            }

                            ok, msg = update_destination(dest_id, payload)

                            if ok:
                                st.success("Updated!")
                                st.rerun()
                            else:
                                st.error(msg)

        # -----------------------
        # ⭐ Favorite button
        # -----------------------
        with cols[1]:

            star = "⭐" if is_fav else "☆"

            if st.button("⭐", key=f"fav_{dest_id}"):
             ok, msg = toggle_favourite(dest_id)

             if ok:
              st.experimental_rerun()
             else:
              st.error(msg)
        # -----------------------
        # 🗑 Delete
        # -----------------------
        with cols[2]:

            if st.button("🗑️", key=f"del_{dest_id}"):
                ok, msg = delete_destination(dest_id)

                if ok:
                    st.success("Deleted")
                    st.rerun()
                else:
                    st.error(msg)


else:
    st.error("Could not retrieve destinations.")


# =========================================================
# 🤖 AI RECOMMENDATIONS
# =========================================================

st.header("🤖 AI Recommendations")

st.components.v1.iframe(
    src="https://talsujaz-travel-wishlist.hf.space",
    height=800,
    scrolling=True
)
