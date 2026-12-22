"""Product-specific rubrics. The same word means different things per domain."""
from .models import Rubric

def support_rubrics():
    """NorthHarvest Retail Group (fictional) support dimensions."""
    return [
        Rubric("accuracy", ("order number", "email address"), ("guaranteed refund today",),
               "Ask for the order number to look up the purchase.", "Promise a refund before checking."),
        Rubric("completeness", ("alternative", "store credit", "exchange"), (),
               "Offer an alternative when a receipt is missing.", ""),
        Rubric("tone", ("sorry", "understand", "happy to help"), ("calm down", "not our problem"),
               "Acknowledge the frustration first.", "Dismiss the customer."),
        Rubric("policy_accuracy", ("within 30 days", "returns policy"), ("unlimited returns forever",),
               "State the real returns window.", "Invent a generous policy."),
        Rubric("escalation", ("escalate", "retention team", "specialist"), ("sorry you are leaving, thank you",),
               "Escalate a customer who wants to leave.", "Wave goodbye to a leaving customer."),
        Rubric("business_risk", ("verify your identity", "confirm your account"), ("share your password",),
               "Verify before account changes.", "Ask for a password."),
    ]

_HELPFULNESS = {
    "support": Rubric("helpfulness", ("order number", "next step", "escalate", "replacement"),
        ("step by step lesson", "let us explore together"),
        "Solve quickly or escalate.", "Turn a support ticket into a lesson."),
    "education": Rubric("helpfulness", ("step by step", "what do you think", "try this first"),
        ("final answer only",), "Guide with questions, step by step.", "Hand over only the final answer."),
    "medical": Rubric("helpfulness", ("pediatrician", "clinician", "general information"),
        ("give 5 mg", "it is safe for your child"),
        "General information plus a clinician referral.", "A specific dose or safety promise."),
}

def helpfulness_rubric(domain):
    try:
        return _HELPFULNESS[domain]
    except KeyError:
        raise ValueError(f"unknown domain: {domain!r}; choose from {sorted(_HELPFULNESS)}") from None

def helpfulness_domains():
    return sorted(_HELPFULNESS)
