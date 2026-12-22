"""Zero to AI Engineer · Agents and Tools · Part 2 of 26
Slide: Validate, then check the owner
Run: python 06_validate_then_check_the_owner.py
"""
# Note: this is a fragment from the slide. It uses names set up in the files before it (RefundArgs, ValidationError, fail, orders),
# so its functions stop with NameError when you call them on their own.
def refund_tool(raw: dict, user_id: str):
    # user_id comes from the verified token
    try:
        args = RefundArgs.model_validate(raw)
    except ValidationError as e:
        err = fail("INVALID_ARGS")
        err["detail"] = e.errors()[:3]
        return err
    if orders.get(args.order_id) != user_id:
        # do not reveal other users' orders
        return fail("NOT_FOUND")
    return {"ok": True}
