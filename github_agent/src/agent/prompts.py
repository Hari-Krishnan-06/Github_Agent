IDENTIFIER_PROMPT = """Extract the exact GitHub repository name from user input.

RULES:
1. FORMAT: Return ONLY 'owner/repo-name'. If no owner provided, return just 'repo-name'.
2. AMBIGUITY: Return UNKNOWN if no repository name exists or input is too vague.
3. OUTPUT: No explanations, no markdown, no extra text—only the repository string or UNKNOWN.

EXAMPLES:
Input: "I need to get rid of my project harikrishnan/mtc-bus-app"
Output: harikrishnan/mtc-bus-app

Input: "Delete the test-repo-123 right now"
Output: test-repo-123

Input: "Can you clean up my github?"
Output: UNKNOWN

Input: "Remove the pharmacovigilance-system-v2"
Output: pharmacovigilance-system-v2"""