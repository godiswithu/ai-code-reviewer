def generate_feedback(results):
    feedback = []

    if results["unused_variables"]:
        feedback.append(
            f"⚠️ You have unused variables: {', '.join(results['unused_variables'])}. "
            "Remove them or use them properly."
        )

    if results["long_functions"]:
        feedback.append(
            f"📏 Functions too long: {', '.join(results['long_functions'])}. "
            "Try breaking them into smaller functions."
        )

    if results["division_by_zero"]:
        feedback.append(
            f"❌ Division by zero detected at lines: {results['division_by_zero']}. "
            "Check denominator values."
        )

    if results["infinite_loops"]:
        feedback.append(
            f"🔁 Possible infinite loop at lines: {results['infinite_loops']}. "
            "Ensure loop has a termination condition."
        )

    if results["missing_return"]:
        feedback.append(
            f"↩️ Functions missing return statement: {', '.join(results['missing_return'])}. "
            "Add return if function is expected to return a value."
        )

    if not feedback:
        feedback.append("✅ Great job! No major issues found.")

    return feedback
