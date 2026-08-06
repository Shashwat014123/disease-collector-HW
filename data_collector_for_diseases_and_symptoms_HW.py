print("Symptom and Disease Data Collector")
print("Enter 10 symptom,disease pairs (example: fever, cold)\n")

symptoms_list = []
disease_list = []

for i in range(10):
    data = input(f"Enter data {i + 1}: ")

    symptom, disease = data.split(",")

    symptoms_list.append(symptom.strip())
    disease_list.append(disease.strip())

print("\nData Preview")
print("-------------------------")
print("Symptom        Disease")
print("-------------------------")

for i in range(10):
    print(f"{i + 1}. {symptoms_list[i]:<14} {disease_list[i]}")

total_count = len(symptoms_list)
unique_diseases = len(set(disease_list))

print("\nSummary")
print("-------------------------")
print("Total entries:", total_count)
print("Unique diseases:", unique_diseases)

emoji_map = {
    "flu": "🤒",
    "cold": "🤧",
    "stress": "😫"
}

print("=" * 50)
print("DIAGNOSIS")
print("=" * 50)

user_input = input("Enter your symptoms with commas inbetween: ").lower().strip()
user_symptoms = [s.strip() for s in user_input.split(",")]

found_words = [word for word in user_symptoms if word in symptoms_list]
not_found_words = [word for word in user_symptoms if word not in symptoms_list]

print("\n" + "=" * 50)
print("INPUT ANALYSIS")
print("=" * 50)
print("You typed: ", ", ".join(user_symptoms))
print("Found words: ", ", ".join(found_words) if found_words else "None")
print("Not found: ", ", ".join(not_found_words) if not_found_words else "None")

scores = {}

for symptom, disease in zip(symptoms_list, disease_list):
    if disease not in scores:
        scores[disease] = 0

    if symptom in user_symptoms:
        scores[disease] += 1

total_score = sum(scores.values())

if total_score == 0:
    print("\nPrediction: No matching disease found.")
    print("Confidence: 0%")
    print("Confidence Bar: ----------")
    print("Low Confidence")
else:
    best_disease = max(scores, key=scores.get)
    best_score = scores[best_disease]

    confidence = (best_score / total_score) * 100

    bar = "=" * round(confidence / 10)

    if confidence >= 70:
        tag = "[HIGH]"
    elif confidence >= 40:
        tag = "[MEDIUM]"
    else:
        tag = "[LOW]"

    print("\nPredicted Disease:", best_disease)
    print(f"Confidence: {confidence:.1f}%")
    print(f"Confidence Bar: [{bar}]")
    print(tag)

print("\nPlease do not tak this seriously, this is not medical advice.")