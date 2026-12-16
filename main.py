import os

ENTRY = """SUBJECT (pick one):
1. {{company}} + {{product}}: 2-minute teardown
2. Saw {{trigger}} at {{company}}
3. Quick idea for {{team}}'s {{metric}}

Hi {{first_name}},

Saw {{trigger: hire / launch / post}} at {{company}} — teams at that stage usually lose {{pain_number}} hours a week to {{specific_pain}}. {{product}} fixes that by {{one_mechanism}}, so {{role}} gets {{outcome}} without {{usual_cost}}.

Proof: {{similar_company}} cut {{metric}} by {{result}}% in {{days}} days. No proof yet? Swap in: "Happy to run it on your last {{sample_size}} {{records}} and show the gap before you pay anything."

Reply "send" and I'll share a 2-minute teardown of {{company}}'s {{process}} — no call needed. Not useful? Say so and I'll close the loop.

— {{sender}}, {{title}}

FOLLOW-UP (day 3):
Subject: Re: {{company}} teardown
{{first_name}}, floating this up — want the 2-minute version, or should I send it to whoever owns {{process}}? One word is fine: "send" or "pass"."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(len(ENTRY))
