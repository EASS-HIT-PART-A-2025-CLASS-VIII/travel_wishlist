
import streamlit as st
from api_client import (
    get_destinations,
    add_destination,
    toggle_favourite,
    get_recommendations,
    update_destination,
    delete_destination,
)

st.set_page_config(page_title="Travel Wishlist", layout="wide")

st.title("🌍 Travel Wishlist – EX2")
st.caption("Streamlit interface connected to EX1 FastAPI backend")

st.header("➕ Add Destination")
with st.form("add_form"):
    name = st.text_input("Name")
    country = st.text_input("Country")
    category = st.text_input("category")
    estimated_cost = st.text_input("estimated_cost")
    priority = st.text_input("priority")
    visited = st.checkbox("Visited")
    notes = st.text_area("Notes", "")
    favourite = st.checkbox("favourite")  
    submitted = st.form_submit_button("Add")
    if submitted:
        ok, msg = add_destination(name, country, notes, category, estimated_cost, priority, favourite)
        if ok:
            st.success("Destination added")
        else:
            st.error(msg)

st.header("📋 Destinations")
destinations = get_destinations()

if isinstance(destinations, list):
    
    # --- SECTION 1: SEPARATE FAVORITES LIST ---
    st.subheader("⭐ My Favorites")
    favorites = [d for d in destinations if d.get("favourite") is True]
    
    if not favorites:
        st.info("No favorites yet! Click the star below to add some.")
    else:
        for f in favorites:
            st.markdown(f"📍 **{f['name']}** ({f['country']})")

    st.divider()

    # --- SECTION 2: ALL DESTINATIONS WITH FULL DETAILS ---
    st.subheader("🌐 All Destinations")
    for d in destinations:
        # Unique ID check to prevent Streamlit DuplicateWidgetID error
        dest_id = d.get("id", d.get("name")) 
        
        # Display Row
        cols = st.columns([3, 1, 1])
        
        with cols[0]:
            # Expander allows seeing all fields without cluttering the UI
            with st.expander(f"📌 {d['name']}, {d['country']}"):
                st.write(f"**Category:** {d.get('category', 'N/A')}")
                st.write(f"**Estimated Cost:** ${d.get('estimated_cost', 0)}")
                st.write(f"**Priority:** {d.get('priority', 'N/A')}")
                st.write(f"**Visited:** {'✅ Yes' if d.get('visited') else '❌ No'}")
                st.write(f"**Notes:** {d.get('notes', 'No notes provided.')}")
                st.write(f"**favourite:** {'✅ Yes' if d.get('favourite') else '❌ No'}")    

                if st.checkbox("📝 Edit Details", key=f"edit_check_{d['id']}"):
                    with st.form(key=f"edit_form_{d['id']}"):
                        new_name = st.text_input("Name", value=d['name'])
                        new_country = st.text_input("Country", value=d['country'])
                        new_notes = st.text_area("Notes", value=d.get('notes', ''))
                        new_cost = st.number_input("Cost", value=float(d.get('estimated_cost', 0)))
                        save_clicked = st.form_submit_button("Save Changes")
                    
                        if save_clicked:
                            updated_payload = {
                                "name": new_name,
                                "country": new_country,
                                "notes": new_notes,
                                "estimated_cost": new_cost,
                                "category": d.get('category'), # Keep existing or add input
                                "priority": d.get('priority'),
                                "visited": d.get('visited'),
                                "favourite": d.get('favourite')
                            }
                            success, msg = update_destination(d['id'], updated_payload)
                            if success:
                                st.success("Updated!")
                                st.rerun()
                            else:
                                st.error(msg)

                if st.button(f"🗑️ Delete {d['name']}", key=f"del_{dest_id}"):
                    from api_client import delete_destination # Ensure this is imported
                    success, msg = delete_destination(dest_id)
                    if success:
                        st.success("Deleted!")
                        st.rerun()
                    else:
                        st.error(f"Error: {msg}")   

else:
    st.error("Could not retrieve destinations.")

