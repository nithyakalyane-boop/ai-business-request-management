
import json


EXPECTED_RESULTS = {
    101: {"category": "IT", "priority": "High"},
    102: {"category": "HR", "priority": "Medium"},
    103: {"category": "HR", "priority": "Low"},
    104: {"category": "IT", "priority": "Medium"},
    105: {"category": "Finance", "priority": "Low"}
}


def evaluate_results(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        results = json.load(file)

    total = len(results)
    category_correct = 0
    priority_correct = 0

    print("\nAI MODEL EVALUATION")
    print("-" * 50)

    for result in results:

        request_id = result["request_id"]

        predicted = result["classification"]
        expected = EXPECTED_RESULTS[request_id]

        category_match = (
            predicted["category"] == expected["category"]
        )

        priority_match = (
            predicted["priority"] == expected["priority"]
        )

        category_correct += category_match
        priority_correct += priority_match

        print(f"\nRequest ID: {request_id}")
        print(f"Category: {predicted['category']} | Expected: {expected['category']}")
        print(f"Priority: {predicted['priority']} | Expected: {expected['priority']}")

    category_accuracy = (category_correct / total) * 100
    priority_accuracy = (priority_correct / total) * 100

    print("\n" + "-" * 50)
    print(f"Category Accuracy: {category_accuracy:.2f}%")
    print(f"Priority Accuracy: {priority_accuracy:.2f}%")

    print("-" * 50)


if __name__ == "__main__":

    evaluate_results("data/processed_requests.json")
