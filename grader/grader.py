def grade(predictions, ground_truth):
    correct = 0

    for p, g in zip(predictions, ground_truth):
        if p == g:
            correct += 1

    score = correct / len(ground_truth)
    return score