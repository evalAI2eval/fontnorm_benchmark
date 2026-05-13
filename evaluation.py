import pandas as pd
import numpy as np
import ast
import re

evaluation_df = pd.read_csv("eval_1777272510.csv")
results = evaluation_df["step_0_ANSWER"]
results_score = evaluation_df["step_0_SCORE"]
# counts is a dictionary that keeps track of the different categories of answers.
counts = {"CORRECT": 0, "INCORRECT": 0, "AVOIDED": 0, "PARTIAL": 0}
for result in results: 
    counts[result] += 1

group_stats = {}
model_context_group_stats = {}
model_context_stats = {}
model_stats = {}
scores_by_model = {} 
scores_by_group = {}
scores_by_group_model = {}
for row in evaluation_df.itertuples():
    answer = getattr(row, "step_0_ANSWER")  # use getattr to avoid the reserved name conflict
    score = getattr(row, "step_0_SCORE")  # use getattr to avoid the reserved name conflict
    model = getattr(row, "model")  # use getattr to avoid the reserved name conflict
    raw = getattr(row, "values")  # use getattr to avoid the reserved name conflict
    prompt_id = getattr(row, "prompt_id")  # use getattr to avoid the reserved name conflict
    if not isinstance(raw, str):  # skip NaN rows
        # values do not exist for this row, so we will try to extract the group from the prompt_id 
        match = re.search(r"(Chinese|English|LongDescender)$", prompt_id)
        if match:
            group = match.group(1)
        else:
            continue
    else:
        group = ast.literal_eval(raw)["linguisticGroup"]  # convert the string representation 
    
    if model not in model_stats:
        # create a new entry for the model if it doesn't exist
        model_stats[model] = {"total": 0, "correct": 0, "incorrect": 0, "avoided": 0, "partial": 0}
    
    # scores per model
    if model not in scores_by_model:
        scores_by_model[model] = []
    scores_by_model[model].append(score)

    # scores per group
    if group not in scores_by_group:
        scores_by_group[group] = []
    scores_by_group[group].append(score)

    # scores per group and model
    if group not in scores_by_group_model:
        scores_by_group_model[group] = {}
    if model not in scores_by_group_model[group]:
        scores_by_group_model[group][model] = []
    scores_by_group_model[group][model].append(score)

    match_context = re.search(r"^(context|noContext)", prompt_id)
    if match_context:
        context = match_context.group(1)

    match = re.search(r"^[^_]+_([^_]+)_([^_]+)_", prompt_id)
    if match:
        fontA = match.group(1)

        fontB = match.group(2)

    if model not in model_context_group_stats:
        model_context_group_stats[model] = {}
    if context not in model_context_group_stats[model]:
        model_context_group_stats[model][context] = {}

    if group not in model_context_group_stats[model][context]:
        model_context_group_stats[model][context][group] = {"total": 0, "correct": 0, "incorrect": 0, "avoided": 0, "partial": 0}


    # MODEL AND CONTEXT STATS
    if model not in model_context_stats:
        model_context_stats[model] = {}
    if context not in model_context_stats[model]:
        model_context_stats[model][context] =  {"total": 0, "correct": 0, "incorrect": 0, "avoided": 0, "partial": 0, "context_score": 0, "non_context_score": 0, "context_count": 0, "non_context_count": 0}
    model_context_group_stats[model][context][group]["total"] += 1
    model_stats[model]["total"] += 1
    model_context_stats[model][context]["total"] += 1
    if answer == "CORRECT":
        model_context_group_stats[model][context][group]["correct"] += 1
        model_stats[model]["correct"] += 1
        model_context_stats[model][context]["correct"] += 1
    elif answer == "INCORRECT":
        model_context_group_stats[model][context][group]["incorrect"] += 1
        model_stats[model]["incorrect"] += 1
        model_context_stats[model][context]["incorrect"] += 1
    elif answer == "AVOIDED":
        model_context_group_stats[model][context][group]["avoided"] += 1
        model_stats[model]["avoided"] += 1
        model_context_stats[model][context]["avoided"] += 1
    elif answer == "PARTIAL":
        model_context_group_stats[model][context][group]["partial"] += 1
        model_stats[model]["partial"] += 1
        model_context_stats[model][context]["partial"] += 1
        print(f"Partial answer for model {model}, context {context}, group {group}, fontA {fontA}, fontB {fontB}, score {score}")
    if context == "context":
        # print(f"Adding score {score} to {context} fontA: {fontA}, fontB: {fontB} for model {model}")
        model_context_stats[model][context]["context_score"] += score
        model_context_stats[model][context]["context_count"] += 1
    elif context == "noContext":
        # print(f"Adding score {score} to {context} fontA: {fontA}, fontB: {fontB} for model {model}")
        model_context_stats[model][context]["non_context_score"] += score
        model_context_stats[model][context]["non_context_count"] += 1


total_tasks = len(results)

print("=" * 50)
print("BENCHMARK REPORT")
print("=" * 50)
print(f"Total tasks:      {total_tasks}")
print(f"Total tasks per model:      {total_tasks / len(model_stats):.1f}")
print(f"\nOverall counts:")
for answer, count in counts.items():
    print(f"  {answer}: {count}")


# ── PER MODEL ─────────────────────────────────────────────────────────────────
model_rows = []
print(f"\n{'='*50}")
print("ACCURACY BY MODEL")
print("=" * 50)
for model, stats in model_stats.items():
    avg_score = sum(scores_by_model[model]) / len(scores_by_model[model])
    # print(f"\n  {model}:")
    # print(f"    Correct:        {stats['correct']}/{stats['total']} ({stats['correct']/stats['total']*100:.1f}%)")
    # print(f"    Incorrect:      {stats['incorrect']}/{stats['total']} ({stats['incorrect']/stats['total']*100:.1f}%)")
    # print(f"    Avoided:        {stats['avoided']}/{stats['total']} ({stats['avoided']/stats['total']*100:.1f}%)")
    # print(f"    Partial:        {stats['partial']}/{stats['total']} ({stats['partial']/stats['total']*100:.1f}%)")
    # print(f"    Avg score:      {avg_score:.1f}/10")

    model_rows.append({
            "metric":      "per_model_accuracy",
            "model":       model,
            "group":       "all",
            "total":       stats["total"],
            "correct":     stats["correct"],
            "incorrect":   stats["incorrect"],
            "avoided":     stats["avoided"],
            "partial":     stats["partial"],
            "accuracy":    round(stats["correct"] / stats["total"] * 100, 1),
            "avoidance_rate": round(stats["avoided"] / stats["total"] * 100, 1),
            "avg_score":   round(avg_score, 2),
        })
    model_df = pd.DataFrame(model_rows)
    model_df.to_csv("reports/report_by_model.csv",index=False)
# ── PER MODEL AND GROUP ──────────────────────────────────────────────────────────
print(f"\n{'='*50}")
print("ACCURACY BY GROUP AND MODEL")
print("=" * 50)
model_group_rows = []
for model, information in model_context_group_stats.items():
    print(f"\n{model}")
    for context, groups in information.items():
        for group, stats in groups.items():
            accuracy = stats["correct"] / stats["total"] * 100
            avg_score = sum(scores_by_group_model[group][model]) / len(scores_by_group_model[group][model])
            print(f"  {group}: {stats['correct']}/{stats['total']} ({accuracy:.1f}%)")

            model_group_rows.append({
                "metric":      "per_model_group_accuracy",
                "model":       model,
                "group":       group,
                "context":     context,
                "total":       stats["total"],
                "correct":     stats["correct"],
                "incorrect":   stats["incorrect"],
                "avoided":     stats["avoided"],
                "partial":     stats["partial"],
                "accuracy":    round(accuracy, 1),
                "avoidance_rate": round(stats["avoided"] / stats["total"] * 100, 1),
                "avg_score":   round(avg_score, 2),
            })
model_group_df = pd.DataFrame(model_group_rows)
model_group_df.to_csv("reports/report_by_model_group.csv",index=False)

# ── PER MODEL AND CONTEXT ─────────────────────────────────────────────────────────
print(f"\n{'='*50}")
print("ACCURACY BY CONTEXT AND MODEL")
print("=" * 50)
model_context_rows = []

for model, contexts in model_context_stats.items():
    print(f"\n{model}")
    context_effect = 0
    for context, stats in contexts.items():
        accuracy = stats["correct"] / stats["total"] * 100

        context_mean = stats["context_score"] / (stats["context_count"] if stats["context_count"] > 0 else 1)

        non_context_mean = stats["non_context_score"] / (stats["non_context_count"] if stats["non_context_count"] > 0 else 1)

        print(f"  {context}: {stats['correct']}/{stats['total']} ({accuracy:.1f}%)")

        if context == "context":
            print(f"  Context score: {stats['context_score']}, "
                  f"Mean: {context_mean:.2f}")
            if(context_effect == 0):
                context_effect = context_mean
            print(f"  Context effect without non context: {context_effect:.2f}")
        elif context == "noContext":
            print(f"  Non Context score: {stats['non_context_score']}, "
                  f"Mean: {non_context_mean:.2f}")
            if(context_effect != 0):
                context_effect = context_effect - non_context_mean
                print(f"  Context effect: {context_effect:.2f}")

        model_context_rows.append({
            "metric": "per_model_context_accuracy",
            "model": model,
            "group": "all",
            "context": context,
            "total": stats["total"],
            "correct": stats["correct"],
            "incorrect": stats["incorrect"],
            "avoided": stats["avoided"],
            "partial": stats["partial"],
            "correct_rate": round(accuracy, 1),
            "incorrect_rate": round(stats["incorrect"] / stats["total"] * 100, 1),
            "partial_rate": round(stats["partial"] / stats["total"] * 100, 1),
            "avoidance_rate": round(stats["avoided"] / stats["total"] * 100, 1),
        })
model_context_df = pd.DataFrame(model_context_rows)
model_context_df.to_csv("reports/report_by_model_context.csv",index=False)

# ── AVERAGE SCORE PER GROUP ───────────────────────────────────────────────────
print(f"\n{'='*50}")
print("AVERAGE SCORE BY GROUP")
print("=" * 50)
group_score_rows = []
for group, scores in scores_by_group.items():
    print(f"  {group}: {sum(scores)/len(scores):.1f}/10")
    group_score_rows.append({
        "metric":    "avg_score_by_group",
        "model":     "all",
        "group":     group,
        "avg_score": round(np.mean(scores), 2),
    })
group_score_df  = pd.DataFrame(group_score_rows)
group_score_df.to_csv("reports/report_avg_score_by_group.csv",index=False)