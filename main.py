import os

TEXT = """SUBJECTS: 1) [First name], [specific leak] at [Company]? 2) [Number] [units] lost to [manual step] 3) Quick teardown: [page/process]

OPENER: Saw [exact detail: job post, pricing page, new location] at [Company]. Teams like [peer] use [Product] to cut [manual step] from [X hours] to [Y minutes]. No peer proof? Say: we timed that same step at [X] minutes on [date].

BODY: I recorded a two-minute teardown of [their page/process] showing where [cost/delay] leaks and the one change that plugs it. No deck, no inflated math: just your numbers, [metric] before and after.

CTA: Reply "send" and I will share the teardown. If [manual step] is already handled, reply "handled" and I will close the loop.

FOLLOW-UP (3 days later): [First name], floating this up once. The teardown still stands: [specific leak], [number], two minutes. Want it, or should I send it to [other owner] instead?

SIGN-OFF: [Name], [Role]. P.S. Wrong month? Reply with a better one and I will return then, not before."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
