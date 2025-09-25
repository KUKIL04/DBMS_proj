import re

# synonym dict
synonyms = {
    "select": ["show", "list", "display", "get", "fetch"]
}

# Normalize the query by replacing synonyms
def normalize_query(query):
    words = query.lower().split()
    normalized_words = []
    for word in words:
        replaced = False
        for key, syns in synonyms.items():
            if word in syns:
                normalized_words.append(key)
                replaced = True
                break
        if not replaced:
            normalized_words.append(word)
    return " ".join(normalized_words)

# NLQ to SQL conversion
def nl_to_sql(query):
    query = normalize_query(query)
    
    # Extract table name (assumes first noun after SELECT)
    table_match = re.search(r"select (\w+)", query)
    table = table_match.group(1) if table_match else "table_name"

    # Initialize conditions list
    conditions = []

    # Handle numeric conditions
    more_than = re.findall(r"(\w+) more than (\d+)", query)
    less_than = re.findall(r"(\w+) less than (\d+)", query)
    equal_to = re.findall(r"(\w+) equal to (\d+)", query)
    
    for col, val in more_than:
        conditions.append(f"{col} > {val}")
    for col, val in less_than:
        conditions.append(f"{col} < {val}")
    for col, val in equal_to:
        conditions.append(f"{col} = {val}")
    
    # Construct SQL query
    sql = f"SELECT * FROM {table}"
    if conditions:
        sql += " WHERE " + " AND ".join(conditions)
    
    return sql

# examples
queries = [
    "display students scoring more than 70",
    "show students age less than 20",
    "list students marks equal to 50"
]

for q in queries:
    sql = nl_to_sql(q)
    print(f"NLQ: {q}")
    print(f"SQL: {sql}\n")

