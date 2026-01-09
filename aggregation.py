"""
Aggregation Skeleton

Purpose:
- This file ONLY aggregates signals.
- It does NOT decide final consistency (1 or 0).
- Final decision logic will be done in a later stage.
"""

# =========================================================
# MOCK INPUT DATA (ONLY FOR TESTING)
# =========================================================
# These are fake / placeholder inputs
# In real pipeline, these will come from rule checkers & NLI models

# Rule violation results for each claim
# True  = rule violated
# False = rule not violated
mock_rule_violations = {
    "claim_1": {
        "timeline": True,
        "causal": False,
        "world_rule": False,
        "identity": False,
        "knowledge": False
    },
    "claim_2": {
        "timeline": False,
        "causal": True,
        "world_rule": True,
        "identity": False,
        "knowledge": False
    }
}

# NLI (Natural Language Inference) scores for each claim
# Values are probabilities (0 to 1)
mock_nli_scores = {
    "claim_1": {
        "entailment": 0.2,
        "contradiction": 0.7,
        "neutral": 0.1
    },
    "claim_2": {
        "entailment": 0.6,
        "contradiction": 0.2,
        "neutral": 0.2
    }
}

# =========================================================
# RULE AGGREGATION FUNCTION
# =========================================================
# This function summarizes rule violations for ONE claim

def aggregate_rule_violations(rule_dict):
    # Total number of rules checked
    total_rules = len(rule_dict)

    # Count how many rules are violated
    violated = 0
    for value in rule_dict.values():
        if value is True:
            violated += 1

    # Return aggregated rule information
    return {
        "total_rules": total_rules,
        "violations": violated,
        "violation_ratio": violated / total_rules if total_rules > 0 else 0.0
    }

# =========================================================
# NLI AGGREGATION FUNCTION
# =========================================================
# This function summarizes NLI scores for ONE claim

def aggregate_nli_scores(nli_dict):
    # Find the label with the highest score
    dominant_label = max(nli_dict, key=nli_dict.get)

    # Return NLI summary
    return {
        "entailment": nli_dict.get("entailment", 0.0),
        "contradiction": nli_dict.get("contradiction", 0.0),
        "neutral": nli_dict.get("neutral", 0.0),
        "dominant": dominant_label
    }

# =========================================================
# CLAIM-LEVEL AGGREGATION
# =========================================================
# Combines rule summary + NLI summary for ONE claim

def aggregate_claim(claim_id, rule_violations, nli_scores):
    # Aggregate rule violations
    rule_summary = aggregate_rule_violations(rule_violations)

    # Aggregate NLI scores
    nli_summary = aggregate_nli_scores(nli_scores)

    # Return combined claim summary
    return {
        "claim_id": claim_id,
        "rules": rule_summary,
        "nli": nli_summary
    }

# =========================================================
# STORY-LEVEL AGGREGATION
# =========================================================
# Aggregates information across ALL claims in the story

def aggregate_story(claim_summaries):
    total_claims = len(claim_summaries)
    total_rule_violations = 0
    contradiction_claims = 0

    # Loop through each claim summary
    for claim in claim_summaries:
        # Add rule violations
        total_rule_violations += claim["rules"]["violations"]

        # Count claims dominated by contradiction
        if claim["nli"]["dominant"] == "contradiction":
            contradiction_claims += 1

    # Return story-level summary
    return {
        "total_claims": total_claims,
        "total_rule_violations": total_rule_violations,
        "claims_with_contradiction": contradiction_claims
    }

# =========================================================
# MAIN EXECUTION (RUN WITH MOCK DATA)
# =========================================================

if __name__ == "__main__":

    # List to store summaries of all claims
    claim_summaries = []

    # Process each claim
    for claim_id in mock_rule_violations:
        summary = aggregate_claim(
            claim_id,
            mock_rule_violations[claim_id],
            mock_nli_scores[claim_id]
        )
        claim_summaries.append(summary)

    # Aggregate at story level
    story_summary = aggregate_story(claim_summaries)

    # Print outputs
    print("CLAIM-LEVEL OUTPUT:")
    for c in claim_summaries:
        print(c)

    print("\nSTORY-LEVEL OUTPUT:")
    print(story_summary)