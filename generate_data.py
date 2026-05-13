"""
Generate a rich synthetic dataset (~300 rows) for the Fake News Detector.
Run this once: python generate_data.py
"""
import csv, random, os

random.seed(42)

FAKE_TITLES = [
    "SHOCKING: Government Hiding Alien Life from the Public",
    "Scientists Confirm Moon Landing Was Staged in Hollywood",
    "Miracle Berry Cures All Cancers Overnight — Big Pharma Silenced!",
    "5G Towers Proven to Inject Mind-Control Signals",
    "Bill Gates Plans to Microchip Entire World Population via Vaccines",
    "Earth Is Flat: NASA Admits Cover-Up in Leaked Documents",
    "Drinking Bleach Kills COVID Virus Instantly, Says Anonymous Doctor",
    "Secret Society Controls All World Governments Since 1800s",
    "Man Lives 200 Years on Special Herbal Diet — Doctors Baffled",
    "Dolphins Are Evolving to Walk on Land, Scientists Alarmed",
    "Loch Ness Monster Finally Photographed in Crystal-Clear Image",
    "Time Traveler from 2087 Warns of Upcoming Global Catastrophe",
    "Chemtrails Confirmed: Planes Spraying Mind-Altering Chemicals",
    "Celebrity Fakes Own Death to Escape Tax Fraud Charges",
    "Ancient Alien Pyramids Found Beneath the Atlantic Ocean",
    "World Ending in 3 Days, Mysterious Prophet Claims",
    "Cure for HIV Hidden by Pharmaceutical Companies for 20 Years",
    "New Evidence Shows Shakespeare Was Actually a Woman",
    "Google Is Recording All Your Conversations 24/7, Whistleblower Says",
    "Lizard People Infiltrate Top Government Positions Worldwide",
    "EXPOSED: Your Tap Water Contains Memory-Erasing Chemicals",
    "CIA Admits Creating Weather Control Machines in 1970s",
    "Man Grows Back Lost Limb Using Secret Ancient Formula",
    "COVID-19 Created in Lab to Reduce World Population",
    "Volcano Found on Moon Surface — NASA Says Nothing to See Here",
    "Scientist Fired for Proving Gravity Is a Hoax",
    "Eating One Banana Per Hour Reverses Ageing by 30 Years",
    "Giant Underground City Found Beneath Denver Airport",
    "Election Hacked by Foreign Power — Officials Deny Everything",
    "New Study: Wi-Fi Radiation Causes Severe Brain Damage in Adults",
    "Doctors Baffled as Man Claims to Have Lived Without Food for 10 Years",
    "Government Plans to Replace Sunlight with Artificial Sources by 2030",
    "Hidden Chamber in Great Pyramid Contains Alien Technology",
    "Prince Harry Secretly Working as Double Agent for MI6",
    "Area 51 Scientist Leaks Photos of Living Extraterrestrials",
    "Mermaids Caught on Camera Off Coast of Florida",
    "Ancient Race of Giants Once Ruled North America — Evidence Suppressed",
    "NASA Secretly Landed Humans on Mars in 1985",
    "Chocolate Proven to Cure Depression Better Than Any Medication",
    "Invisible Satellites Track Every Human Movement in Real Time",
    "Banks Planning Secret Global Currency Reset Over One Weekend",
    "Human Cloning Secretly Practiced by Top Tech Billionaires",
    "Scientists Discover Portal to Parallel Universe in Antarctica",
    "Tesla's Free Energy Machine Suppressed by Oil Companies",
    "New Pill Makes You Need Only 2 Hours of Sleep per Night",
    "Government Paid Actors to Stage Mass Shooting Events",
    "Pyramids of Egypt Built by Lost Atlantean Civilization",
    "Military Drone Spotted Disguised as a Commercial Airplane",
    "New Law Allows Police to Search Homes Without a Warrant",
    "Top Virologist: All Flu Vaccines Contain Tracking Nanobots",
]

REAL_TITLES = [
    "WHO Releases Updated Guidelines on Managing Seasonal Flu",
    "Stock Market Sees Modest Gains as Tech Sector Leads Rally",
    "City Council Approves New Public Transit Expansion Plan",
    "Scientists Discover New Species of Deep-Sea Fish Near Mariana Trench",
    "Breakthrough Research Links Sleep Quality to Heart Health",
    "National Education Policy Focuses on STEM Integration in Schools",
    "Climate Summit Concludes with Agreement on Carbon Reduction Targets",
    "Electric Vehicle Sales Reach Record High in Q1 of This Year",
    "New Study Shows Mediterranean Diet Reduces Risk of Type 2 Diabetes",
    "SpaceX Successfully Deploys Satellite Constellation for Rural Internet",
    "Local Elections See High Voter Turnout Amid Policy Debates",
    "Researchers Develop Biodegradable Plastic Alternative from Seaweed",
    "Government Announces Infrastructure Investment for Rural Communities",
    "Tech Company Reports Strong Quarterly Earnings Amid Market Growth",
    "Scientists Map Previously Unknown Area of the Amazon Rainforest",
    "Hospital System Rolls Out AI Tool to Aid in Early Cancer Detection",
    "New Bridge Construction Begins to Reduce City Commute Time",
    "Central Bank Holds Interest Rates Steady Amid Inflation Concerns",
    "Wildlife Conservation Effort Increases Tiger Population by 15 Percent",
    "University Launches Free Online Course on Data Science Fundamentals",
    "Annual Inflation Rate Falls to Lowest Point in Three Years",
    "Researchers Publish Findings on Microplastics in Freshwater Sources",
    "NASA Rover Captures New Images of Martian Surface Features",
    "Court Rules in Favor of Stronger Data Privacy Protections",
    "Health Ministry Launches National Mental Health Awareness Campaign",
    "Solar Energy Production Sets New Monthly Record Across the Nation",
    "New Airport Terminal Opens to Accommodate Growing Passenger Traffic",
    "Scientists Sequence Genome of Rare Endangered Species",
    "Government Program Reduces Homelessness by 20 Percent in Two Years",
    "Major Tech Conference Highlights Advances in Quantum Computing",
    "Study Confirms Benefits of Regular Exercise on Cognitive Health",
    "City Implements New Recycling Program to Cut Landfill Waste by Half",
    "Trade Agreement Expected to Boost Exports for Small Businesses",
    "Archaeologists Uncover Ancient Market Site Near Historical City",
    "Report Shows Significant Drop in Child Mortality Rates Globally",
    "Scientists Develop Faster and Cheaper Water Purification Method",
    "National Sports Team Qualifies for International Championship",
    "New Law Requires Transparency in Political Campaign Funding",
    "Researchers Find Link Between Air Pollution and Increased Asthma Rates",
    "Space Agency Announces Plans for Lunar Research Station by 2035",
    "Agriculture Ministry Launches Drought-Resistant Crop Initiative",
    "Public Library Network Expands Digital Resource Access Nationwide",
    "First Fully Renewable-Powered Factory Opens in the Country",
    "Health Study Finds Strong Correlation Between Gut Health and Mood",
    "Government Launches Cybersecurity Framework for Small Businesses",
    "New Vaccine for Dengue Fever Shows 90 Percent Efficacy in Trials",
    "Autonomous Ferry Completes First Passenger Journey Successfully",
    "Scientists Use AI to Predict Earthquake Aftershocks More Accurately",
    "Startup Raises Funding for Affordable Prosthetic Limb Technology",
    "International Rescue Team Saves Climbers Stranded on Mountain",
]

FAKE_BODIES = [
    "Anonymous insiders have leaked classified documents proving {}. Mainstream media refuses to cover this story.",
    "A whistleblower who worked inside the secret program for 15 years has revealed that {}. Their identity is being protected.",
    "Shocking footage circulating on social media clearly shows {}. Authorities are scrambling to censor the videos.",
    "Multiple credible sources within the government have confirmed {}. Share this before it gets deleted!",
    "Top scientists who refused to sign the official narrative state that {}. They risk their careers for the truth.",
    "Hidden in plain sight for decades, {} has finally been exposed by an underground research team.",
    "The elites do NOT want you to know about {}. This information is being systematically suppressed.",
    "An explosive new report reveals that {}. Big corporations have paid billions to keep this quiet.",
    "In what experts are calling the biggest cover-up in history, {} has been proven beyond any doubt.",
    "Brave journalist risks life to expose the truth: {}. The establishment is furious.",
]

REAL_BODIES = [
    "According to the official report released on Monday, {}. Experts say the findings align with current data.",
    "A new peer-reviewed study published in a leading journal concludes that {}. Researchers plan further trials.",
    "Government officials confirmed in a press briefing that {}. The policy will take effect from next quarter.",
    "The organization announced in a formal statement that {}. Stakeholders welcomed the development.",
    "Data from the latest annual survey indicates that {}. Analysts attribute this to recent policy changes.",
    "Scientists at several independent institutions have verified that {}. The results were replicated across three studies.",
    "In a joint communiqué released after the summit, representatives agreed that {}. Implementation begins immediately.",
    "The committee released its findings after an 18-month investigation, concluding that {}. Recommendations are being reviewed.",
    "A spokesperson for the department confirmed that {}. Further details will be published in the official gazette.",
    "Field researchers working in collaboration with local authorities reported that {}. The project is ongoing.",
]

FAKE_FACTS = [
    "the government has been hiding alien contact since 1947",
    "vaccines contain microchips designed to track citizens",
    "the moon landing was filmed in a studio by Stanley Kubrick",
    "drinking diluted acid kills pathogens better than antibiotics",
    "5G radiation is responsible for the rise in unexplained illnesses",
    "a secret cure for all cancers was discovered in 1973 but suppressed",
    "the Earth is surrounded by a solid dome and the sky is a projection",
    "world leaders are being replaced by genetically engineered clones",
    "chemtrails contain mind-control substances approved by shadow councils",
    "the global banking system is about to be reset by a secret group",
]

REAL_FACTS = [
    "the initiative has already benefited over 50,000 households",
    "the accuracy of the new diagnostic tool exceeds 94 percent in clinical settings",
    "the updated regulations will reduce carbon emissions by an estimated 12 percent annually",
    "participation in the program increased by 30 percent compared to last year",
    "the agreement is expected to create approximately 15,000 new jobs over five years",
    "early results show a 40 percent improvement in patient outcomes",
    "the biodiversity index in the protected zone has risen for the third consecutive year",
    "the pilot program successfully reduced administrative costs by 22 percent",
    "independent auditors verified compliance with international safety standards",
    "the technology has now been adopted by more than 30 countries worldwide",
]

rows = []
idx = 1

for i in range(150):
    t_idx = i % len(FAKE_TITLES)
    b_idx = i % len(FAKE_BODIES)
    f_idx = i % len(FAKE_FACTS)
    title = FAKE_TITLES[t_idx]
    body_template = FAKE_BODIES[b_idx]
    fact = FAKE_FACTS[f_idx]
    text = body_template.format(fact)
    rows.append([idx, title, text, 0])
    idx += 1

for i in range(150):
    t_idx = i % len(REAL_TITLES)
    b_idx = i % len(REAL_BODIES)
    f_idx = i % len(REAL_FACTS)
    title = REAL_TITLES[t_idx]
    body_template = REAL_BODIES[b_idx]
    fact = REAL_FACTS[f_idx]
    text = body_template.format(fact)
    rows.append([idx, title, text, 1])
    idx += 1

random.shuffle(rows)
# Re-assign IDs after shuffle
for i, row in enumerate(rows):
    row[0] = i + 1

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dataset.csv')
with open(out, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'title', 'text', 'label'])
    writer.writerows(rows)

print(f"Generated {len(rows)} rows -> {out}")
