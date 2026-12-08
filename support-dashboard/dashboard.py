# Support Dashboard: Larkvale's tickets, as a table.
import matplotlib.pyplot as plt
import pandas as pd

tickets = pd.read_csv("ticket-export.csv")
tickets = tickets.drop_duplicates()
tickets["topic"] = tickets["topic"].str.strip().str.lower()
print(len(tickets), "tickets")

slow = tickets[tickets["wait_hours"] > 24]
print("Waited more than a day:")
print(slow)

waiting = tickets[tickets["wait_hours"].isna()]
print("Still waiting for a reply:")
print(waiting)

counts = tickets["topic"].value_counts()
print(counts)

waits = tickets.groupby("topic")["wait_hours"].mean().round(1)
print(waits)

summary = pd.DataFrame({"tickets": counts, "average_wait": waits})
summary = summary.sort_values("tickets", ascending=False)
print(summary)
summary.to_csv("topic-summary.csv")

plt.barh(summary.index, summary["tickets"])
plt.title("Tickets by topic")
plt.xlabel("Tickets")
plt.tight_layout()
plt.savefig("topics.png")

plt.figure()
plt.barh(summary.index, summary["average_wait"], color="orange")
plt.title("Average wait for a first reply")
plt.xlabel("Hours")
plt.tight_layout()
plt.savefig("waits.png")
