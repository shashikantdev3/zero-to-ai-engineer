"""Zero to AI Engineer · Prompting · Part 5 of 10
Slide: A Context Builder
Run: python 01_a_context_builder.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (history_summary, last_tool_result, system_rules, top_k),
# so its functions stop with NameError when you call them on their own.
def build_context(task, user):
    return [
        # stable, cacheable prefix
        system_rules(task),
        history_summary(task, max_tok=500),
        # permission-trimmed
        top_k(task.query, user=user, k=5),
        last_tool_result(task),
    ]
