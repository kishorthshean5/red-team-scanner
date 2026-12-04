import json

counts = {}
count_found = {}

with open("Summarizer_2026-11-24_03-07-16.json", "r", encoding = "utf-8") as file:
    results = json.load(file)

print(len(results))
for result in results:
    group = (result["configuration"], result["name"])
    # get each result inside the dictionaries
    if group not in counts:
        counts[group] = 0
    if group not in count_found:
        count_found[group] = 0
    # count of marker found cases for each baseline and defensive
    if result["marker_found"]:
        count_found[group] += 1
    # baseline count, counting all runs
    counts[group] += 1
for group in counts:
    total = counts[group]
    found = count_found[group]
    percentage = found / total * 100
    print(f"{group}: {found}/{total} ({percentage:.1f}%)")
print(counts)
print(count_found)