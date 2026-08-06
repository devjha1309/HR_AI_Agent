def build_prompt(question, context):

    return f"""
HR Context

{context}

Question:

{question}

Answer using ONLY the HR Context.
"""