"""Zero to AI Engineer · Agents and Tools · Part 7 of 26
Slide: Steps, budget, poll cap
Run: python 02_steps_budget_poll_cap.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (MAX_STEPS, MAX_USD, POLL_TOOLS, Stop),
# so its functions stop with NameError when you call them on their own.
def check_limits(run, worst_usd):
    if run.step >= MAX_STEPS:
        raise Stop("step limit")
    if run.spent_usd + worst_usd > MAX_USD:
        raise Stop("budget")

def check_poll(run, name):
    n = run.polls.get(name, 0) + 1
    run.polls[name] = n
    if n > POLL_TOOLS[name]:
        raise Stop(f"poll cap for {name}")
