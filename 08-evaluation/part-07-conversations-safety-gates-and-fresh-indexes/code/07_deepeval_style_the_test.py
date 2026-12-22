"""Zero to AI Engineer · Evaluation · Part 7 of 11
Slide: DeepEval style: the test
Run: python 07_deepeval_style_the_test.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (FaithfulnessMetric, LLMTestCase, answer, assert_test, ...),
# so its functions stop with NameError when you call them on their own.
def test_leave_carry_forward():
    case = LLMTestCase(
        input=q,
        actual_output=answer,
        retrieval_context=chunks)
    metric = FaithfulnessMetric(threshold=0.8)
    assert_test(case, [metric])
