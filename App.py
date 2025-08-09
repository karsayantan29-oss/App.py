import streamlit as st
#Title

#1. import the random module
import random
st.title("Fake Headline Generator")

# 2. create subjects
subjects = ["Shahrukh Khan","A Dobberman from Delhi","Nirmala Sitaramam","A group of Monkeys","Prime Minister Modi", "Auto Rickshaw Driver from Hydrabad"]

verbs = [ "launches","cancels", "dances with", "cats","declears war on","orders","celebrates"]

places_or_things = ["at Red Fort", "in Mumbai Local Train","a plate of samosa","inside parliament", "at Ganga Ghat","During IPL match","at India Gate"]


#3. start the headline generation loop
def generate_headline():
    subject = random.choice(subjects)
    verb = random.choice(verbs)
    place_or_thing = random.choice(places_or_things)
    return f"{subject} {verb} {place_or_thing} !"

# Main loop
print(" Welcome to the Fake Headline Generator! \n")

while True:
    headline = generate_headline()
    print("Headline:", headline)

    again = input("\nGenerate another headline? (y/n): ").strip().lower()
    if again != 'y':
        print("Thanks for using the Fake Headline Generator!")
        break

    # Button to generate a headline
if st.button("Generate Fake Headline"):
    headline = generate_headline()
    st.success(headline)


# Extra UI touch
st.caption(" Click the button above to create hilarious random headlines!")