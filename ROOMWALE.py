import streamlit as st
import csv
import json

st.title("ROOM EXPENSE SPLIT SYSTEM")
st.write("दैनिक खर्च का हिसाब रोज शाम 8 बजे अपडेट किया जवेगा")

# load member.json
with open("member.json", "r") as f:
    member = json.load(f)

role = st.selectbox("Select Role", ["Accountant", "Member"])

# ================= ACCOUNTANT =================
if role == "Accountant":

    acc_id = st.text_input("Enter Accountant ID")

    if acc_id == "ACCPLRA01":

        option = st.radio("Choose Option", ["Add Expense", "Check Record"])

        # -------- ADD EXPENSE --------
        if option == "Add Expense":

            date = st.text_input("Date")
            item = st.text_input("Item")
            price = st.text_input("Price Details")
            total = st.number_input("Total", step=1)

            per_person = total / 5

            buyer = st.text_input("Who Buy")
            payment = st.text_input("Payment Status")

            if st.button("Save"):

                with open("kharcha1.csv", "a", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow([date, item, price, total, per_person, buyer, payment])

                st.success("Saved Successfully!")

        # -------- CHECK RECORD --------
        if option == "Check Record":

            search_date = st.text_input("Enter Date")

            if st.button("Search"):

                found = False

                with open("kharcha1.csv", "r") as file:
                    reader = csv.reader(file)

                    for row in reader:
                        if row[0] == search_date:
                            st.write("Date:", row[0])
                            st.write("Item:", row[1])
                            st.write("Price:", row[2])
                            st.write("Total:", row[3])
                            st.write("Per Person:", row[4])
                            st.write("Who Buy:", row[5])
                            st.write("Payment:", row[6])
                            found = True
                            break

                if not found:
                    st.error("Record Not Found")

    else:
        st.error("Wrong Accountant ID")

# ================= MEMBER =================
else:

    mem_id = st.text_input("Enter Member ID")

    if mem_id in member:

        st.write("Name:", member[mem_id]["Name"])
        st.write("Status:", member[mem_id]["Status"])

        option = st.radio("Choose", ["View Full Record", "Check Payment"])

        if option == "View Full Record":

            search_date = st.text_input("Enter Date")

            if st.button("Show"):

                with open("kharcha1.csv", "r") as file:
                    reader = csv.reader(file)

                    found = False

                    for row in reader:
                        if row[0] == search_date:
                            st.write(row)
                            found = True
                            break

                    if not found:
                        st.error("Not Found")

        if option == "Check Payment":

            search_date = st.text_input("Enter Date")
            st.write("5 सेकंड रुको |")


            if st.button("Check"):

                with open("kharcha1.csv", "r") as file:
                    reader = csv.reader(file)

                    found = False

                    for row in reader:
                        if row[0] == search_date:
                            st.success("Payment Status: " + row[6])
                            found = True
                            break

                    if not found:
                        st.error("Not Found")

    else:
        st.error("ID NOT FOUND")