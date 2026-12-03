
# LINK PREDICTION PROJECT

# Step 1: Read Dataset
# Read the dataset file containing student connections

filename = "contact-high-school-proj-graph.txt"

with open(filename, "r") as file:
    lines = file.readlines()

print("Dataset loaded successfully")
print("Total edges:", len(lines))


# Step 2: Create Adjacency List
# Create an adjacency list to store connections of each student

num_students = 327

graph = {}

for student in range(1, num_students + 1):
    graph[student] = set()

# Add each connection in both directions because the graph is undirected

for line in lines:
    u, v, w = map(int, line.split())

    graph[u].add(v)
    graph[v].add(u)

print("\nAdjacency List:")

for student in range(1, 6):
    print(student, ":", sorted(graph[student]))

print("\nTotal students:", len(graph))


# Step 3: Find Missing Edges
# Find all pairs of students who are not directly connected

missing_edges = []

for u in range(1, num_students + 1):
    for v in range(u + 1, num_students + 1):

        if v not in graph[u]:
            missing_edges.append((u, v))

print("\nTotal missing edges:", len(missing_edges))

print("First 10 missing edges:")

for edge in missing_edges[:10]:
    print(edge)


# Step 4: Calculate Jaccard Coefficient
# Calculate Jaccard similarity for every missing edge

jaccard_scores = []

for u, v in missing_edges:
     # Find common neighbors of both students
    common_neighbors = graph[u] & graph[v]
    # Find all unique neighbors of both students
    all_neighbors = graph[u] | graph[v]

    if len(all_neighbors) > 0:
        score = len(common_neighbors) / len(all_neighbors)
    else:
        score = 0.0

    jaccard_scores.append((u, v, score))


# Sort Jaccard Scores
# Sort predictions in descending order of Jaccard score

jaccard_scores.sort(key=lambda item: item[2], reverse=True)

print("\nTop 10 Jaccard Predictions:")

for u, v, score in jaccard_scores[:10]:
    print(f"Students ({u}, {v}) -> Jaccard Score: {score:.4f}")


# Step 5: Save Jaccard Results
# Save all Jaccard predictions and their scores into a text file

with open("Jaccard.txt", "w") as file:

    for u, v, score in jaccard_scores:
        file.write(f"{u} {v} {score:.6f}\n")

print("\nJaccard results saved to Jaccard.txt")


# Step 6: Calculate Katz Score
# Calculate Katz scores using paths of lengths 2 to 6
# Beta value is set to 0.1 as given in the project

beta = 0.1

katz_scores = []

for u in range(1, num_students + 1):

    current = {u: 1}
    scores = {}

    for length in range(1, 7):

        next_counts = {}

        for node, count in current.items():

            for neighbor in graph[node]:

                next_counts[neighbor] = (
                    next_counts.get(neighbor, 0) + count
                )

        current = next_counts

        if length >= 2:

            contribution = beta ** length

            for v, paths in current.items():

                if v > u and v not in graph[u]:

                    scores[v] = (
                        scores.get(v, 0.0)
                        + contribution * paths
                    )

    for v, score in scores.items():
        katz_scores.append((u, v, score))


# Sort Katz Scores
# Sort predictions in descending order of Katz score

katz_scores.sort(key=lambda item: item[2], reverse=True)

print("\nTop 10 Katz Predictions:")

for u, v, score in katz_scores[:10]:
    print(f"Students ({u}, {v}) -> Katz Score: {score:.6f}")


# Step 7: Save Katz Results
# Save all Katz predictions and their scores into a text file

with open("Katz.txt", "w") as file:

    for u, v, score in katz_scores:
        file.write(f"{u} {v} {score:.6f}\n")

print("\nKatz results saved to Katz.txt")


# Step 8: Verify Output Files
# Read the Jaccard output file

with open("Jaccard.txt", "r") as file:
    jaccard_lines = file.readlines()

# Read the Katz output file
with open("Katz.txt", "r") as file:
    katz_lines = file.readlines()

# Display the total number of predictions in both files

print("\nFinal Results Verification")

print("Jaccard predictions:", len(jaccard_lines))
print("Katz predictions:", len(katz_lines))

print("\nJaccard file contains results")
print("Katz file contains results")

# Step 9: Get K Value from the User

# Ask the user how many top predictions should be displayed
K = int(input("\nEnter K value: "))

# Step 10: Display Top-K Jaccard Predictions

# Display the highest-scoring K predictions using Jaccard
print("\nTop", K, "Jaccard Predictions:")
for u, v, score in jaccard_scores[:K]:
    print(f"Students ({u}, {v}) -> Jaccard Score: {score:.4f}")

# Step 11: Display Top-K Katz Predictions

# Display the highest-scoring K predictions using Katz
print("\nTop", K, "Katz Predictions:")
for u, v, score in katz_scores[:K]:
    print(f"Students ({u}, {v}) -> Katz Score: {score:.6f}")