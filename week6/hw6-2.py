n = int(input().strip())
valid_scores = []

for _ in range(n):
    line = input().strip()
    parts = line.split(',')
    
    if len(parts) != 2:
        print("Error: invalid data format")
        continue
        
    name = parts[0].strip()
    score_str = parts[1].strip()
    
    if name == "" or score_str == "":
        print("Error: invalid data format")
        continue
        
    try:
        score = int(score_str)
        if 0 <= score <= 100:
            print("OK")
            valid_scores.append(score)
        else:
            print("Error: invalid score")
    except ValueError:
        print("Error: invalid score")

if len(valid_scores) > 0:
    avg = sum(valid_scores) / len(valid_scores)
    print(f"Average score: {avg:.2f}")
else:
    print("No valid scores")